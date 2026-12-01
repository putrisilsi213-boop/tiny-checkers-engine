import os,json
from urllib.request import*
U=os.environ['MAKEFUN_ENV_URL']
def P(p,d):
 q=Request(U+p,data=json.dumps(d).encode(),headers={'Content-Type':'application/json'})
 return json.load(urlopen(q))
S=[]
for y in range(8):
 for x in range(8):
  if (x+y)%2==0:S.append((x,y))
ST=[[] for _ in range(32)]
JM=[[] for _ in range(32)]
for i,(x,y) in enumerate(S):
 for a,b in((1,1),(1,-1),(-1,1),(-1,-1)):
  c,d=x+a,y+b
  if 0<=c<8 and 0<=d<8:
   j=S.index((c,d));ST[i].append((j,b))
   e,f=x+2*a,y+2*b
   if 0<=e<8 and 0<=f<8:JM[i].append((j,S.index((e,f)),b))
def gen(b,s):
 C=[]
 def cp(i,p,pa,ca):
  f=0
  for m,d,dy in JM[i]:
   if abs(p)==1 and dy*s<0:continue
   if b[m]*s<0 and b[d]==0:
    q=b[m];b[m]=0;b[d]=p;b[i]=0
    if abs(p)==1 and d//4==(7 if s>0 else 0):C.append((pa+(d,),ca+(m,)));f=1
    else:f=1;cp(d,p,pa+(d,),ca+(m,))
    b[i]=p;b[d]=0;b[m]=q
  if not f and ca:C.append((pa,ca))
 for i,p in enumerate(b):
  if p*s>0:cp(i,p,(i,),())
 if C:return C
 M=[]
 for i,p in enumerate(b):
  if p*s>0:
   for d,dy in ST[i]:
    if b[d]==0 and (abs(p)==2 or dy*s>0):M.append(((i,d),()))
 return M
PM=[0]*32;PK=[0]*32;MW=[0]*32
for i,(x,y) in enumerate(S):
 c=x if x<4 else 7-x
 PM[i]=5*y+3*c+(5 if y==0 else 0)
 PK[i]=3*c+2*(y if y<4 else 7-y)
 MW[i]=PM[(7-y)*4+i%4]
TT={};KI=[[0,0] for _ in range(64)];HI={};ND=0;BG=20000
class X(Exception):pass
def ev(b,s):
 t=0;n=0;kb=0;kw=0;mo=0
 for i,p in enumerate(b):
  if p:
   n+=1
   if p==1:t+=100+PM[i]
   elif p==2:t+=300+PK[i];kb+=1
   elif p==-1:t-=100+MW[i]
   else:t-=300+PK[i];kw+=1
   for d,dy in ST[i]:
    if b[d]==0 and (abs(p)==2 or dy*(1 if p>0 else -1)>0):mo+=1 if p>0 else -1
 if n<=8:t+=(kb-kw)*40
 return s*(t+mo*3)+6
def ap(b,s,m):
 pa,ca=m;p=b[pa[0]];v=[]
 for c in ca:v.append(b[c]);b[c]=0
 b[pa[0]]=0;w=abs(p)==1 and pa[-1]//4==(7 if s>0 else 0)
 b[pa[-1]]=p*2 if w else p
 return p,v,w
def un(b,s,m,r):
 p,v,w=r;pa,ca=m;b[pa[-1]]=0;b[pa[0]]=p
 for c,q in zip(ca,v):b[c]=q
def od(b,ms,s,pl,tm):
 def k(m):
  v=0
  if m==tm:v+=9999
  for c in m[1]:v+=abs(b[c])*3
  if abs(b[m[0][0]])==1 and m[0][-1]//4==(7 if s>0 else 0):v+=90
  if m in KI[pl]:v+=400
  return v+HI.get((m[0][0],m[0][-1]),0)
 ms.sort(key=k,reverse=True);return ms
def qs(b,s,a,be,pl):
 global ND
 ND+=1
 if ND>BG:raise X
 v=ev(b,s)
 if v>=be:return v
 if v>a:a=v
 for m in od(b,gen(b,s),s,pl,0):
  if not m[1]:break
  r=ap(b,s,m);w=-qs(b,-s,-be,-a,pl+1);un(b,s,m,r)
  if w>=be:return w
  if w>a:a=w
 return a
def sr(b,s,d,a,be,pl):
 global ND
 ND+=1
 if ND>BG:raise X
 if d==0:return qs(b,s,a,be,pl)
 k=(tuple(b),s);e=TT.get(k);tm=0
 if e and e[0]>=d:
  tm=e[3]
  if e[2]==0:return e[1]
  if e[2]==1 and e[1]>=be:return e[1]
  if e[2]==2 and e[1]<=a:return e[1]
 ms=gen(b,s)
 if not ms:return -9999+pl
 od(b,ms,s,pl,tm)
 o=a;bm=ms[0]
 for m in ms:
  r=ap(b,s,m);w=-sr(b,-s,d-1,-be,-a,pl+1);un(b,s,m,r)
  if w>a:a=w;bm=m
  if a>=be:
   if not m[1]:
    if KI[pl][0]!=m:KI[pl][1]=KI[pl][0];KI[pl][0]=m
    HI[(m[0][0],m[0][-1])]=HI.get((m[0][0],m[0][-1]),0)+d*d
   break
 TT[k]=(d,a,0 if a>o and a<be else 1 if a>=be else 2,bm)
 return a
def rt(b,s):
 ms=gen(b,s)
 if len(ms)==1:return ms[0]
 global ND
 ND=0;bm=ms[0]
 try:
  for d in range(1,14):
   t=TT.get((tuple(b),s));od(b,ms,s,0,t[3] if t else 0);a=-99999;c=ms[0]
   for m in ms:
    r=ap(b,s,m);w=-sr(b,-s,d-1,-99999,-a,1);un(b,s,m,r)
    if w>a:a=w;c=m
   bm=c
 except X:pass
 return bm
def nm(i):return chr(97+S[i][0])+str(S[i][1]+1)
while True:
 g=P('/game',{})
 if g.get('status')=='done':break
 if g.get('status')!='your_move':continue
 p=g['position'].split();b=[0]*32
 for i,c in enumerate(p[0]):b[i]={'b':1,'B':2,'w':-1,'W':-2}.get(c,0)
 s=1 if p[1]=='b' else -1
 L=g.get('legal_moves') or []
 if len(L)==1:v=L[0]
 else:
  m=rt(b,s);v=''.join(nm(i)for i in m[0])
  if v not in L:v=L[0]
 try:P('/move',{'game':g['game'],'move':v})
 except:P('/move',{'game':g['game'],'move':L[0]})
