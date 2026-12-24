"""Train attention LoRA, preserve PEFT, export separate llama.cpp adapter, keep benchmark out of checkpoint selection."""
import modal
from cloud import image, BASE, REV
app=modal.App("baihe-private-prose")

@app.function(image=image,gpu="H100",memory=24576,cpu=4,timeout=1850,max_containers=1,retries=0,
              scaledown_window=2)
def fit(groups,epochs,lr,seed,focus):
    import io,random,time,os,hashlib,json,re,math,zipfile,importlib.metadata
    from pathlib import Path
    import torch,peft,gguf
    from safetensors.torch import load_file
    from transformers import AutoTokenizer,Gemma4ForConditionalGeneration
    import lzma
    groups=json.loads(lzma.decompress(groups))
    start=time.monotonic()
    torch.manual_seed(seed)
    rng=random.Random(seed)
    tok=AutoTokenizer.from_pretrained("/gemma",local_files_only=True)
    stop=tok.convert_tokens_to_ids("<turn|>")
    def encode(row):
        messages=[dict(role="user",content=row["prompt"].strip())]
        prefix=tok.apply_chat_template(messages,add_generation_prompt=True,tokenize=False,enable_thinking=False)
        full=tok.apply_chat_template(messages+[dict(role="assistant",content=row["response"].strip())],tokenize=False,enable_thinking=False)
        assert full.startswith(prefix) and full.endswith("<turn|>\n"),row['id']
        ids=tok.encode(full[:-1],add_special_tokens=False)
        pi=tok.encode(prefix,add_special_tokens=False)
        assert ids[:len(pi)]==pi and ids[-1]==stop and len(pi)<len(ids)-1,(row["id"],'incorrect boundary')
        assert len(ids)<=2048,(row["id"],len(ids))
        # Extracts are unfinished scenes. Never teach the model to stop at the cut.
        if row.get("opening"):ids=ids[:-1]
        return row["id"],ids,[-100]*len(pi)+ids[len(pi):]
    packed={k:[encode(x) for x in v] for k,v in groups.items()}
    lengths={k:[[i,len(x),sum(t!=-100 for t in y)] for i,x,y in v] for k,v in packed.items()}
    print("Encoded", {k:len(v) for k,v in packed.items()},"stop id",stop,flush=True)
    model,loading=Gemma4ForConditionalGeneration.from_pretrained("/gemma",local_files_only=True,device_map={"":0},
        dtype=torch.bfloat16,output_loading_info=True,use_kernels=False)
    missing=loading.get("missing_keys",[])
    if missing:raise RuntimeError("Missing text tensors: "+str(list(missing)[:5]))
    assert not loading.get("mismatched_keys") and not loading.get("error_msgs")
    from safetensors import safe_open
    with safe_open("/gemma/model.safetensors",framework="pt",device="cpu") as sf:
        params=dict(model.named_parameters())
        for name in ("model.language_model.embed_tokens.weight","model.language_model.layers.0.self_attn.q_proj.weight",
                     "model.language_model.layers.34.self_attn.o_proj.weight"):
            actual=params[name][:6].detach().cpu()
            assert torch.equal(actual,sf.get_slice(name)[:6].to(actual.dtype)),name
    assert model.lm_head.weight.data_ptr()==model.model.language_model.embed_tokens.weight.data_ptr()
    print("Base checkpoint OK",type(model).__name__,model.config.text_config._attn_implementation,torch.cuda.get_device_name(),flush=True)
    model.config.use_cache=False
    config=peft.LoraConfig(r=16,lora_alpha=32,lora_dropout=0.05,bias="none",task_type="CAUSAL_LM",
                    target_modules=r".*\.language_model\.layers\.\d+\.self_attn\.(q_proj|k_proj|v_proj|o_proj)")
    model=peft.get_peft_model(model,config)
    trainable=[p for n,p in model.named_parameters() if p.requires_grad]
    assert trainable and all("lora_" in n and ".self_attn." in n for n,p in model.named_parameters() if p.requires_grad)
    npar=sum(p.numel() for p in trainable)
    print("Trainable",npar,flush=True)
    optim=torch.optim.AdamW(trainable,lr=lr,weight_decay=.01,betas=(.9,.95),fused=True)
    def batch(items):
        n=max(len(it[1]) for it in items)
        ids,labels,mask=[],[],[]
        for _,x,y in items:
            d=n-len(x)
            ids.append(x+[tok.pad_token_id]*d)
            labels.append(y+[-100]*d)
            mask.append([1]*len(x)+[0]*d)
        return {name:torch.tensor(arr,device="cuda",dtype=torch.long) for name,arr in
                [('input_ids',ids),('labels',labels),('attention_mask',mask)]}
    @torch.no_grad()
    def score(split):
        model.eval()
        scores=[]
        for x in packed[split]:
            val=model(**batch([x]),use_cache=False).loss.item()
            assert math.isfinite(val)
            scores.append(val)
        return {"per_scene":scores,"mean":sum(scores)/len(scores)}
    def objective(sub):
        inputs=batch(sub)
        labels=inputs.pop("labels")[:,1:]
        outputs=model(**inputs,use_cache=False)
        logits=outputs.logits[:,:-1,:].contiguous()
        token_losses=torch.nn.functional.cross_entropy(logits.view(-1,logits.size(-1)).float(),labels.reshape(-1),ignore_index=-100,reduction='none').view_as(labels)
        valid=labels.ne(-100)
        pos=valid.cumsum(1)
        weights=valid.float() * torch.where(pos<=24,focus,1.0)
        # Equal example weighting. Keep all full scene endings in the objective.
        return ((token_losses*weights).sum(1)/weights.sum(1).clamp(min=1)).mean()
    dev=[score("dev")]
    print("Dev at base",dev[0]["mean"],flush=True)
    trace=[]
    step=0
    def snapshot():
        return {n:p.detach().cpu().clone() for n,p in model.named_parameters() if p.requires_grad}
    best,weights,chosen=float('inf'),None,None
    seq=packed["train"].copy()
    total=epochs*((len(seq)+3)//4)
    for epoch in range(1,epochs+1):
        model.train()
        rng.shuffle(seq)
        by_length=sorted(seq,key=lambda x:len(x[1]) + rng.random()*65)
        batches=[by_length[j:j+4] for j in range(0,len(seq),4)]
        if len(batches[-1])==4:rng.shuffle(batches)
        else:
            final=batches.pop()
            rng.shuffle(batches)
            batches.append(final)
        seq=[it for block in batches for it in block]
        for b in range(0,len(seq),4):
            step+=1
            rows=seq[b:b+4]
            # Keep each optimizer step on a shuffled group. Reduce padding within a step.
            rows=sorted(rows,key=lambda x:len(x[1]))
            rate=lr*min(1.,step/20)*(.25+.75*.5*(1+math.cos(math.pi*max(0,step-20)/max(total-20,1))))
            optim.param_groups[0]["lr"]=rate
            optim.zero_grad(set_to_none=True)
            value=0.
            
            for i in range(0,len(rows),2):
                sub=rows[i:i+2]
                
                loss=objective(sub)*(len(sub)/len(rows))
                value+=loss.item()
                loss.backward()
                del loss
            norm=torch.nn.utils.clip_grad_norm_(trainable,1.,error_if_nonfinite=True).item()
            optim.step()
            trace.append([step,epoch,value,rate,norm])
            if step==1 or step%25==0:print("step",step,"loss",value,flush=True)
        v=score("dev");dev.append(v)
        print("epoch",epoch,"dev",v['mean'],flush=True)
        if epoch==epochs:
            best=v['mean'];weights=snapshot();chosen=epoch
    with torch.no_grad():
        for n,p in model.named_parameters():
            if p.requires_grad:p.copy_(weights[n])
        # No held-out generation cases here. The auxiliary reference set is diagnostic.
    with model.disable_adapter():before=score("test")
    after=score("test")
    print("Test",before["mean"],after["mean"],"epoch",chosen,flush=True)
    root=Path("/tmp/result")
    root.mkdir(exist_ok=True)
    model.save_pretrained(str(root),safe_serialization=True,save_embedding_layers=False)
    cfg=json.loads((root/"adapter_config.json").read_text())
    cfg['base_model_name_or_path']=BASE
    cfg['revision']=REV
    (root/"adapter_config.json").write_text(json.dumps(cfg,indent=2))
    assert not cfg.get("use_rslora") and not cfg.get("use_dora") and cfg["bias"]=="none"
    writer=gguf.GGUFWriter(str(root/"baihe.gguf"),"gemma4")
    writer.add_type("adapter")
    writer.add_string("adapter.type","lora")
    writer.add_float32("adapter.lora.alpha",float(cfg['lora_alpha']))
    tensorinfo={}
    for name,t in load_file(str(root/"adapter_model.safetensors")).items():
        match=re.search(r'\.layers\.(\d+)\.self_attn\.([qkvo])_proj\.lora_([AB])\.weight$',name)
        assert match and t.ndim==2 and t.isfinite().all().item(),name
        ix,pr,ab=match.groups()
        dest=f"blk.{ix}.attn_{'output' if pr=='o' else pr}.weight.lora_{ab.lower()}"
        assert dest not in tensorinfo
        arr=t.half().contiguous().numpy()
        writer.add_tensor(dest,arr)
        tensorinfo[dest]=list(arr.shape)
    assert len(tensorinfo)==len(trainable)
    writer.write_header_to_file()
    writer.write_kv_data_to_file()
    writer.write_tensors_to_file()
    writer.close()
    report=dict(prefix_weight=focus,messages="user-only",selection="fixed epoch",base=BASE,revision=REV,seed=seed,epochs=epochs,lr=lr,chosen=chosen,lengths=lengths,dev=dev,
       test_base=before,test_tuned=after,steps=trace,gpu=torch.cuda.get_device_name(),trainable=npar,stop_id=stop,
       wall_seconds=time.monotonic()-start,peak_cuda_bytes=torch.cuda.max_memory_allocated(),
       packages={p:importlib.metadata.version(p) for p in ("torch","transformers","peft","gguf","safetensors","accelerate","huggingface_hub")})
    (root/"results.json").write_text(json.dumps(report,indent=2))
    (root/"tensors.json").write_text(json.dumps(tensorinfo,indent=2))
    buf=io.BytesIO()
    with zipfile.ZipFile(buf,"w") as z:
        for n in ("baihe.gguf","adapter_model.safetensors","adapter_config.json","results.json","tensors.json"):
            z.write(root/n,n)
    return buf.getvalue()


@app.local_entrypoint()
def main(name:str='replay',dataset:str='mix',epochs:int=1,lr:float=.000115,seed:int=19271,focus:float=1.8):
    from pathlib import Path
    import io,zipfile,json
    def rows(fn):return [json.loads(x) for x in Path(fn).read_text(encoding="utf8").splitlines() if x]
    dest=Path('weights')/name
    if dest.exists():raise FileExistsError(dest)
    groups={"train":rows(dataset+'.jsonl'),"dev":rows('refdev.jsonl'),"test":rows('reftest.jsonl')}
    for split,rows_in in groups.items():
        groups[split]=[{k:v for k,v in x.items() if k in ('id','prompt','response','opening')} for x in rows_in]
    import lzma
    groups=lzma.compress(json.dumps(groups,ensure_ascii=False).encode('utf8'))
    path=Path(name+'.call')
    if path.exists():call=modal.FunctionCall.from_id(path.read_text())
    else:
        import time
        for attempt in range(10):
            try:
                call=fit.spawn(groups,epochs,lr,seed,focus)
                break
            except OSError as error:
                print(type(error).__name__,flush=True)
                time.sleep(3)
        else: raise ConnectionError("Could not connect to the Modal server")
        path.write_text(call.object_id)
    import time
    for attempt in range(8):
        try:
            blob=call.get()
            break
        except (OSError,TimeoutError):time.sleep(3)
    else:raise RuntimeError("Rerun with the same name to retrieve the saved call")
    with zipfile.ZipFile(io.BytesIO(blob)) as z:
        assert z.testzip() is None
        dest.mkdir(exist_ok=False,parents=True)
        for n in ("adapter_config.json","adapter_model.safetensors","tensors.json","baihe.gguf","results.json"):
            (dest/n).write_bytes(z.read(n))
    print('SAVED',name,flush=True)
