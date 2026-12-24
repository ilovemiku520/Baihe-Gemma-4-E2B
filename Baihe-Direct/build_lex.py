"""Build optional lexical projection locally. The general model is never modified."""
import os, tempfile, hashlib,struct
from pathlib import Path
ROOT=Path(__file__).resolve().parent
DIRECT=ROOT/'model/baihe-output.gguf'
LEX=ROOT/'model/baihe-lex.gguf'
SIZE=3912044704
OFFSET=3106738336
STRIDE=3072
def digest(file):
    with file.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def build():
    expected=(ROOT/'baihe-lex.sha256').read_text().split()[0] if (ROOT/'baihe-lex.sha256').exists() else ''
    if LEX.is_symlink():raise ValueError('词汇版文件不能是符号链接')
    if LEX.exists():
        if LEX.stat().st_size==SIZE and expected and digest(LEX)==expected:return
        raise ValueError('已有词汇版文件校验失败，请先移走 '+str(LEX))
    if DIRECT.stat().st_size!=SIZE:raise ValueError('请先运行首次安装。')
    patch=(ROOT/'lex.bin').read_bytes()
    if len(patch)% (STRIDE+4) or not patch: raise ValueError('词汇行损坏')
    rows={struct.unpack_from('<I',patch,i)[0]:patch[i+4:i+4+STRIDE] for i in range(0,len(patch),STRIDE+4)}
    if len(rows)!=34 or max(rows)>=262144:raise ValueError('词汇行编号有误')
    tmp=None
    try:
        with DIRECT.open('rb') as r, tempfile.NamedTemporaryFile(dir=LEX.parent,delete=False,suffix='.partial') as w:
            tmp=Path(w.name)
            h=hashlib.sha256(); new=hashlib.sha256()
            for token in sorted(rows):
                end=OFFSET+STRIDE*token
                while r.tell()<end:
                    block=r.read(min(end-r.tell(),8<<20))
                    if not block:raise EOFError('模型数据不完整')
                    h.update(block);new.update(block);w.write(block)
                h.update(r.read(STRIDE));new.update(rows[token]);w.write(rows[token])
            for block in iter(lambda:r.read(8<<20),b''):
                h.update(block);new.update(block);w.write(block)
        if h.hexdigest()!=(ROOT/'baihe-output.sha256').read_text().split()[0]:
            raise ValueError('常规模型校验失败。')
        if expected and new.hexdigest()!=expected:raise ValueError('词汇模型校验失败。')
        if LEX.exists():raise FileExistsError(LEX)
        tmp.rename(LEX);tmp=None
        print('Verified optional lexical model',new.hexdigest(),flush=True)
    finally:
        if tmp:tmp.unlink(missing_ok=True)
if __name__=='__main__':build()
