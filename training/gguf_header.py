import struct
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
