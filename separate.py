"""Prepare a byte-identical copy of the shared Q4_K projection under its own output tensor name.
The upstream file is read only. No weight values are changed here.
"""
from pathlib import Path
import struct,hashlib,shutil,sys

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
        alignment=meta.get('general.alignment',32);stop=f.tell()
        offset=(stop+alignment-1)//alignment*alignment
        return tensors,offset,stop

def digest(path):
    with path.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()

def separate(source,target):
    if digest(source)!='740185b21d22ceb83a11c3aa62ad5842ef32c70f6096d756bbee85a1e4ec34b8':
        raise ValueError("Requires the pinned Unsloth Q4_K_M base.")
    b,off,stop=header(source)
    assert 'output.weight' not in b and not target.exists()
    part=target.with_suffix('.partial')
    with source.open('rb') as f,part.open('xb') as w:
        head=bytearray(f.read(stop));struct.pack_into('<Q',head,8,len(b)+1)
        w.write(head)
        name=b'output.weight';sz=source.stat().st_size-off;pos=(sz+31)//32*32
        shape,typ,tok=b['token_embd.weight']
        assert shape==[262144,1536] and typ==12
        w.write(struct.pack('<Q',len(name))+name+struct.pack('<IQQIQ',2,1536,262144,typ,pos))
        w.write(bytes(-w.tell()%32));start=w.tell()
        f.seek(off);shutil.copyfileobj(f,w,length=4*1024*1024);w.write(bytes(-w.tell()%32));assert w.tell()==start+pos
        f.seek(tok+off)
        for step in range(256):
            block=f.read(144*6*1024)
            assert len(block)==144*6*1024
            w.write(block)
    if digest(part)!=CHECK:raise ValueError("Prepared base checksum mismatch")
    part.rename(target)

def restore():
    folder=Path(__file__).resolve().parent/'model'
    target=folder/'separate.gguf'
    if not target.exists():
        separate(folder/'gemma-4-E2B-it-Q4_K_M.gguf',target)
    if digest(target)!=CHECK:raise ValueError("Bad working base")
    print('Verified output projection and base',CHECK)

CHECK='a48b4240852cafdc0876246480b0cb1d93bd717d98c674273a3393726534a824'
if __name__=='__main__':restore()
