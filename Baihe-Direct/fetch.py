import hashlib,os,requests,zipfile,time,concurrent.futures as cf,sys
from pathlib import Path
os.chdir(Path(__file__).resolve().parent)
for folder in ('runtime','tmp','model'):
    Path(folder).mkdir(exist_ok=True)
def download(url,path,hexsum,size):
    path=Path(path)
    part=path.with_suffix('.part')
    def check(p):
        with p.open("rb") as f:
            if hashlib.file_digest(f,'sha256').hexdigest()!=hexsum:
                raise ValueError(f'Unexpected SHA256 for {p}')
        print(path,'SHA256 OK',flush=True)
    if path.exists():return check(path)
    for i in range(6):
        start=part.stat().st_size if part.exists() else 0
        if size and start==size:break
        try:
            with requests.get(url,stream=True,headers={'Range':f'bytes={start}-'} if start else {},timeout=(20,75)) as r:
                r.raise_for_status()
                if r.status_code==206:assert r.headers['Content-Range'].startswith(f'bytes {start}-')
                else:start=0
                with part.open('ab' if start else 'wb') as f:
                    for block in r.iter_content(1024*512):
                        f.write(block)
                        if f.tell()%(128*1024**2)<len(block):print(path,f.tell(),flush=True)
            if not size or part.stat().st_size==size:break
        except Exception as ex:
            print(path,type(ex).__name__,getattr(getattr(ex,'response',None),'status_code',None),flush=True)
            time.sleep(2+i)
    check(part)
    part.replace(path)
def runner():
    p='runtime.zip'
    download('https://github.com/ggml-org/llama.cpp/releases/download/b13656/llama-b13656-bin-win-cpu-x64.zip',p,'d31d5d1a9ee27524ddc0d0258175d0e36791558b55edda0cdc251f65d0354426',None)
    with zipfile.ZipFile(p) as z:
        for m in z.infolist():
            if m.is_dir():continue
            n=Path(m.filename).name
            if n.lower().endswith(('.dll','.txt','.md')) or n in ('LICENSE-LLVM-OpenMP','llama-server.exe','llama-completion.exe','llama-cli.exe'):
                (Path('runtime')/n).write_bytes(z.read(m))
    print("Runtime ready",flush=True)
with cf.ThreadPoolExecutor(2) as e:
    rt=e.submit(runner)
    mod=e.submit(download,'https://huggingface.co/unsloth/gemma-4-E2B-it-GGUF/resolve/0314792d7f1f7e229411f620751375812bb9faf2/gemma-4-E2B-it-Q4_K_M.gguf','model/gemma-4-E2B-it-Q4_K_M.gguf','740185b21d22ceb83a11c3aa62ad5842ef32c70f6096d756bbee85a1e4ec34b8',3106738272)
    rt.result()
    mod.result()

from separate import restore
restore()
