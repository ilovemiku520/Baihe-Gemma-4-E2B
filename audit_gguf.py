"""Independent on-disk check for the exact dense attention LoRA used in Baihe."""
from pathlib import Path
import sys,struct,json,re,hashlib
import numpy as np
from safetensors.numpy import load_file
root=Path(__file__).resolve().parent
model=root/'model'
adapter=model/'attention.gguf'
base=model/'separate.gguf'
def header(file):
    with file.open('rb') as f:
        def number(code):
            return struct.unpack('<'+code,f.read(struct.calcsize('<'+code)))[0]
        def string():
            n=number('Q')
            return f.read(n).decode()
        def value(t,skip=False):
            if t==8:
                if skip:
                    n=number('Q');f.seek(n,1);return
                return string()
            if t==9:
                typ=number('I');n=number('Q')
                for _ in range(n):value(typ,True)
                return
            return number({0:'B',1:'b',2:'H',3:'h',4:'I',5:'i',6:'f',7:'?',10:'Q',11:'q',12:'d'}[t])
        assert f.read(4)==b'GGUF' and number('I')==3
        count=number('Q');meta={}
        for _ in range(number('Q')):
            name=string();meta[name]=value(number('I'))
        tensors={}
        for _ in range(count):
            name=string()
            shape=[number('Q') for _ in range(number('I'))][::-1]
            tensors[name]=(shape,number('I'),number('Q'))
        alignment=meta.get('general.alignment',32)
        offset=(f.tell()+alignment-1)//alignment*alignment
        return meta,tensors,offset
m,b,_=header(base)
a,t,offset=header(adapter)
assert a['general.architecture']==m['general.architecture']=='gemma4'
assert a['general.type']=='adapter' and a['adapter.type']=='lora'
cfg=json.loads((root/'training/weights/novel/adapter_config.json').read_text())
assert a['adapter.lora.alpha']==cfg['lora_alpha']
ref=load_file(str(root/'training/weights/novel/adapter_model.safetensors'))
seen=set()
with adapter.open('rb') as f:
    for k,v in ref.items():
        i,proj,ab=re.search(r'layers\.(\d+)\.self_attn\.(.)_proj\.lora_([AB])\.weight$',k).groups()
        name='blk.'+i+'.attn_'+dict(o='output',q='q',k='k',v='v')[proj]+'.weight'
        target=name+'.lora_'+ab.lower()
        seen.add(target)
        shape,typ,pos=t[target]
        assert typ==1 and list(v.shape)==shape and np.isfinite(v).all()
        assert shape==([cfg['r'],b[name][0][1]] if ab=='A' else [b[name][0][0],cfg['r']])
        f.seek(offset+pos)
        w=np.frombuffer(f.read(v.size*2),dtype='<f2').reshape(shape)
        assert np.array_equal(v.astype('<f2'),w) and np.isfinite(w).all() and w.any(),k
assert set(t)==seen
print('Mapped attention adapter tensors:',len(seen))
print('All shapes agree with the installed GGUF base and all values agree with the PEFT file after float16 conversion.')
for path in [adapter,root/'training/weights/novel/adapter_model.safetensors',base]:
    with path.open('rb') as f: print(hashlib.file_digest(f,'sha256').hexdigest(),path.name)


h,t,offset=header(model/'opening.gguf')
assert h['general.architecture']=='gemma4' and h['adapter.lora.alpha']==12 and len(t)==2
with (model/'opening.gguf').open('rb') as f:
    for suffix,expected in [('a',[12,b['output.weight'][0][1]]),('b',[b['output.weight'][0][0],12])]:
        shape,ty,loc=t['output.weight.lora_'+suffix]
        assert shape==expected and ty==1
        f.seek(offset+loc)
        mat=np.frombuffer(f.read(2*shape[0]*shape[1]),dtype='<f2').reshape(shape)
        assert np.isfinite(mat).all() and np.any(mat!=0.)
print('Verified both output-projection matrices')
