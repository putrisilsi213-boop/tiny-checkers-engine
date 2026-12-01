import os,sys,json,urllib.request
def rf(i):
 r=i//4+1
 return r,(i%4)*2+(r%2==0)
def sq(r,f):
 return (r-1)*4+(f//2 if r%2 else (f-1)//2)
def jm(b,s,i,p):
 r,f=rf(i);o=[]
 for dr,df in ([(s,1),(s,-1)] if abs(b[i])==1 else [(1,1),(1,-1),(-1,1),(-1,-1)]):
  r3,f3=r+2*dr,f+2*df
  if 1<=r3<=8 and 0<=f3<8:
   m=sq(r+dr,f+df);t=sq(r3,f3)
   if b[m]*s<0 and not b[t]:
    q=b[:];q[m]=0;q[i]=0;q[t]=b[i]
    if abs(b[i])==1 and r3==(8 if s>0 else 1):o.append(p+(t,))
    else:
     x=jm(q,s,t,p+(t,));o+=x if x else [p+(t,)]
 return o
def cap(b,s):
 o=[]
 for i,p in enumerate(b):
  if p*s>0:o+=jm(b,s,i,(i,))
 return o
def mv(b,s):
 c=cap(b,s)
 if c:return c
 o=[]
 for i,p in enumerate(b):
  if p*s>0:
   r,f=rf(i)
   for dr,df in ([(s,1),(s,-1)] if abs(p)==1 else [(1,1),(1,-1),(-1,1),(-1,-1)]):
    r2,f2=r+dr,f+df
    if 1<=r2<=8 and 0<=f2<8:
     t=sq(r2,f2)
     if not b[t]:o.append((i,t))
 return o
def ap(b,m):
 c=b[:];p=c[m[0]];c[m[0]]=0
 for a,z in zip(m,m[1:]):
  ra,fa=rf(a);rz,fz=rf(z);c[sq((ra+rz)//2,(fa+fz)//2)]=0
 c[m[-1]]=p;r=m[-1]//4+1
 if p==1 and r==8:c[m[-1]]=2
 if p==-1 and r==1:c[m[-1]]=-2
 return c
def ev(b):
 n=sum(1 for p in b if p);K=260+(24-n)*5;s=0
 for i,p in enumerate(b):
  if p:
   r,f=rf(i);a=r if p>0 else 9-r;v=0
   if abs(p)==1:
    v=100+a*6+(3-abs(f-3))*3+(8 if a==1 else 0)
    dr=1 if p>0 else -1
    for df in(-1,1):
     r2,f2=r+dr,f+df
     if 1<=r2<=8 and 0<=f2<8 and not b[sq(r2,f2)]:v+=4
   else:v=K+(3-abs(f-3))*4
   s+=v if p>0 else -v
 return s
TT={};H={};KL={};N=[0]
class X(Exception):pass
def sr(b,s,d,a,be,q):
 N[0]+=1
 if N[0]>20000:raise X
 if d<=0:
  c=cap(b,s)
  if q<=0 or not c:return ev(b)*s+6
  ms=c
 else:
  ms=mv(b,s)
  if not ms:return -99999
 e=TT.get((tuple(b),s,d));tm=e[1] if e else None
 def ok(m):
  v=0
  for x,y in zip(m,m[1:]):
   ra,fa=rf(x);rz,fz=rf(y);w=b[sq((ra+rz)//2,(fa+fz)//2)];v+=100 if abs(w)==1 else 300
  return (0 if m==tm else 1 if m==KL.get(d) else 2,-v,-H.get(m,0))
 ms.sort(key=ok)
 bs=-10**9;bm=None
 for m in ms:
  v=-sr(ap(b,m),-s,d-1,-be,-a,q-1 if d<=0 else q)
  if v>bs:bs=v;bm=m
  if v>a:a=v
  if a>=be:
   if abs(m[1]//4-m[0]//4)!=2:KL[d]=m
   H[m]=H.get(m,0)+d*d
   break
 TT[(tuple(b),s,d)]=(bs,bm)
 return bs
def best(b,s):
 ms=mv(b,s)
 if len(ms)==1:return ms[0]
 N[0]=0;bm=ms[0];sc={};bs=-10**9
 for d in range(1,14):
  ms.sort(key=lambda m:-sc.get(m,0))
  try:
   a=-10**9;sc={}
   for m in ms:
    v=-sr(ap(b,m),-s,d-1,-10**9,-a,6)
    sc[m]=v
    if v>a:a=v;bm=m
   bs=a
  except X:break
 if abs(bs)<40:
  for m in ms:
   if sc.get(m,-10**9)>=bs-15 and abs(b[m[0]])==1 and ((m[-1]//4>m[0]//4) if s>0 else (m[-1]//4<m[0]//4)):return m
 return bm
U=os.environ['MAKEFUN_ENV_URL']
def post(p,d):
 q=urllib.request.Request(U+p,data=json.dumps(d).encode(),headers={'Content-Type':'application/json'})
 return json.load(urllib.request.urlopen(q))
def nm(i):
 r,f=rf(i);return chr(97+f)+str(r)
while 1:
 g=post('/game',{})
 if g.get('status')=='done':break
 while g.get('status')=='your_move':
  z=g['position'].split();bd=[{'b':1,'B':2,'w':-1,'W':-2}.get(c,0) for c in z[0]];s=1 if z[1]=='b' else -1
  m=best(bd,s)
  g=post('/move',{'game':g['game'],'move':''.join(nm(i) for i in m)})
 print(g.get('game'),g.get('outcome'),g.get('result'),file=sys.stderr)
