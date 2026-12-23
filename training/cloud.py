"""Reproducible CPU preparation. No local books or credentials enter this image."""
import modal

BASE = "google/gemma-4-E2B-it"
REV = "4adf15748de9e1a0097b6274cee9c15836c41c37"
app = modal.App("gemma4-prose")
def cache_public_checkpoint():
    from huggingface_hub import snapshot_download
    from transformers import Gemma4ForCausalLM, AutoTokenizer
    import gguf, peft, torch, hashlib
    from pathlib import Path
    path = snapshot_download("google/gemma-4-E2B-it",
        revision="4adf15748de9e1a0097b6274cee9c15836c41c37",local_dir="/gemma",
        allow_patterns=["*.safetensors","*.json","*.jinja"],max_workers=4)
    with open(Path(path)/"model.safetensors","rb") as f:
        assert hashlib.file_digest(f,"sha256").hexdigest()=="2db5482b20d746879bb3ef79b5203e9075a2e2b98f54ec7c2f281c1477ddc550"
    print("Verified public weights",torch.__version__,peft.__version__,flush=True)

image = (modal.Image.debian_slim(python_version="3.11")
    .uv_pip_install("torch==2.10.0","transformers==5.27.1","peft==0.22.0",
                    "accelerate==1.16.0","safetensors==0.8.0","huggingface_hub==2.8.0",
                    "gguf==0.19.0","numpy==2.2.6","jinja2==3.1.6")
    .env({"HF_HUB_DISABLE_TELEMETRY":"1","HF_HUB_DISABLE_PROGRESS_BARS":"1",
          "HF_HUB_DISABLE_IMPLICIT_TOKEN":"1","HF_HUB_DOWNLOAD_TIMEOUT":"120",
          "TOKENIZERS_PARALLELISM":"false","HF_XET_CHUNK_CACHE_SIZE_BYTES":"0"})
    .run_function(cache_public_checkpoint, timeout=1200, cpu=3, memory=8192)
    .env({"HF_HUB_OFFLINE":"1"}))

@app.function(image=image,timeout=120,block_network=True,restrict_modal_access=True,retries=0)
def check():
    from transformers import AutoTokenizer
    tok=AutoTokenizer.from_pretrained("/gemma",local_files_only=True)
    msgs=[dict(role="user",content="请续写。")]
    prefix=tok.apply_chat_template(msgs,tokenize=False,add_generation_prompt=True,enable_thinking=False)
    full=tok.apply_chat_template(msgs+[dict(role="assistant",content="她推开门。")],tokenize=False,enable_thinking=False)
    assert full.startswith(prefix) and full.endswith("<turn|>\n")
    return [prefix,full, tok.convert_tokens_to_ids("<turn|>")]

@app.local_entrypoint()
def main():
    print("Template check",check.remote())

