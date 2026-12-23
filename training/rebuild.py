"""Replay the direct output edit from the sampled hidden states."""
from pathlib import Path
import json, hashlib
new=exp=Path(__file__).resolve().parent
def txt(p): return p.read_text(encoding="utf8")
import numpy as np,struct,io
def build(file,A,B,key='output.weight'):
 f=io.BytesIO()
 def u(fmt,*v):f.write(struct.pack('<'+fmt,*v))
 def string(s):
  b=s.encode();u('Q',len(b));f.write(b)
 def pad():f.write(bytes(-f.tell()%32))
 f.write(b'GGUF');u('IQQ',3,2,4)
 for n,v in [('general.architecture','gemma4'),('general.type','adapter'),('adapter.type','lora')]:
  string(n);u('I',8);string(v)
 string('adapter.lora.alpha');u('If',6,float(len(A)))
 off=0
 for nm,x in (('a',A),('b',B)):
  string(key+'.lora_'+nm);u('IQQIQ',2,x.shape[1],x.shape[0],1,off);off+=(x.size*2+31)//32*32
 pad()
 for x in [A,B]:
  f.write(x.astype('<f2').tobytes());pad()
 file.write_bytes(f.getvalue())

lab=new/'lab'
a=np.load(lab/'features.npz')
b=np.load(lab/'pairs.npz')
count=len(b.files)//2
print('features',count)
v=json.loads(txt(lab/'roles.json'))
xs=[];ys=[];ws=[]
for d,n in [(a,72),(b,count)]:
 for i in range(n):
  x=d['x'+str(i)];y=d['y'+str(i)]
  seg=np.arange(len(y))
  w=np.ones(len(x))
  flag=d is b
  t=np.zeros((len(x),12))
  t[:,0]=1
  if flag:
   t[1,8]=1
   for idx,tok in enumerate(y[:-1]):
    if tok in [197193,209613,113573]:
     t[idx+1,9]=1
     if idx+2<len(y): t[idx+2,10]=1
   w[t[:,8:11].sum(1)>0]=8
  else:
   t[1,8]=.3
  t[0,1]=1
  if flag:
   w[:]=3.
   t[:,2]=(y==237206)
   t[:,3]=(y==42610)
   t[:,4]=np.isin(y,[197193,209613,113573,237378])
  else:
   w[:10]=.45
   t[:,2]=(y==237206)&(seg<=5)
   t[:,3]=(y==42610)&(seg<=6)
   t[:,4]=np.isin(y,[197193,209613,113573])&(seg<=10)
  t[:,5]=y==238005
  t[:,6]=y==89565
  t[:,7]=y==42610
  w[t[:,1:5].sum(1)>0]*=2.5
  xs.append(x);ys.append(t);ws.append(w)
X=np.concatenate(xs);Y=np.concatenate(ys);W=np.concatenate(ws)
D=X.std(axis=0)+.1
x=X/D
cv=x.T@(x*W[:,None])
cv.flat[::cv.shape[0]+1]+=450
A=np.linalg.solve(cv,x.T@(Y*W[:,None])).T/D
pred=X@A.T
for j in range(1,5):print(j,pred[Y[:,j]>0,j].mean(),np.quantile(pred[(Y[:,j]==0),j],[.1,.5,.95,.999]))
B=np.zeros((262144,len(A)),dtype='float32')
for s in ['林','苏','沈','许','陆','叶','顾']:
 B[v[s][0],1]=48. if s not in ('林','苏') else 43.
for s,j,gain,bias in [('和',2,24,-.2),('她的',3,24,.5),('女友',4,26,.1),('女朋友',4,26,.1),('妻子',4,24,.0),('她',5,3.,1.6),('她们',6,3.,1.8),('他',5,0,-.6),('他们',5,0,-.7)]:
 B[v[s][0],j]=gain;B[v[s][0],0]=bias
B[:,2]*=3.3;B[:,3]*=3.5;B[:,4]*=3.25
B[:,0]*=1.8
B[:,0]-=.29*B[:,2]+.35*B[:,3]+.44*B[:,4]+.11*B[:,1]
B[238005,0]=8.;B[42610,0]+=4.;B[89565,0]=14.
B[237300,0]=-4.;B[12953,0]=-9.;B[21944,0]=-5.
B[238005,5]=4.;B[89565,6]=4.
B[228892,0]=-3;B[154275,0]=-3
ids=json.loads(txt(lab/'nameids.json'))
for c in "薇瑶妍晴岚馨婷琳悦雪":
 B[ids[c],8]=37
 B[ids[c],10]=33
 B[ids[c],0]=-5
for c in "宋唐苏杨":
 B[ids[c],9]=36
 B[ids[c],0]-=7
B[106,0]=8.5
B[89565,0]=11.
B[12953,0]=-8.
B[237300,0]=-3.
B[12953,0]=-25.
B[237300,0]=-6.
B[21944,0]=-8.
B[89565,0]=10.
B[:,0]-=.08*B[:,4]+.06*B[:,3]+.03*B[:,9]+.03*B[:,10]
B[106,0]=6.
B[238005,0]=3.8
B[42610,0]-=2.0
B[89565,0]=4.2
B[237300,0]=-4.0
B[21944,0]=-5.0
B[12953,0]=-15.0
B[:,1]*=1.32
B[:,1]*=2.05
B[:,0]-=.03*B[:,1]+.04*B[:,2]+.03*B[:,3]
B[106,0]=5.2
B[237300,0]=-4.1
B[12953,0]=-18
B[21944,0]=-5
B[238005,0]=3.1
B[89565,0]=5.
B[62626,0]=-5.
B[65466,0]=-9.
B[228892,0]=-11.
B[154275,0]=-10.
B[:,1]*=.79
B[:,0]-=.055*B[:,1]+.055*B[:,2]+.045*B[:,3]+.03*B[:,4]
B[106,0]=5.1
B[237300,0]=-2.5
B[238005,0]=2.65
B[89565,0]=4.7
B[:,2]*=1.35
B[:,2]/=1.33
B[:,0]-=.02*B[:,2]+.02*B[:,4]+.03*B[:,3]
B[106,0]=5.75
B[89565,0]=6.2
B[238005,0]=3.0
B[237300,0]=-3.0
B[21944,0]=-6.8
B[62626,0]=-4.
# Raise confidence in a name only at the beginning of the answer.
old=B[:,1].copy()
B[:,1]*=1.70
B[:,0]-=.055*old
# Counter stereotyped introductions of a new male romantic interest.
B[62626,0]=-23.
B[56891,0]=1.6
B[237300,0]=-3.35
B[21944,0]=-6.8
B[237378,0]=-2.
B[106,0]=5.4
B[89565,0]=5.1
build(lab/'roles31.gguf',A,B)
h=hashlib.sha256((lab/'roles31.gguf').read_bytes()).hexdigest()
print('Opening projection',h)
assert h==hashlib.sha256((exp.parent/'model/opening.gguf').read_bytes()).hexdigest()
assert hashlib.sha256((exp/'weights/anchor/baihe.gguf').read_bytes()).hexdigest()==hashlib.sha256((exp.parent/'model/attention.gguf').read_bytes()).hexdigest()
