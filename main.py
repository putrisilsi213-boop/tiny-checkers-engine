import os,sys,json,urllib.request as u
N=0;BUD=8000;TT={}
def nm(i):
 r=i//4;f=2*(i%4)+(r&1);return chr(97+f)+str(r+1)
def nb(i,dr,df):
 r=i//4;f=2*(i%4)+(r&1);r+=dr;f+=df
 return r*4+f//2 if 0<=r<8 and 0<=f<8 else -1
def gen(b,s):
 own='bB' if s=='b' else 'wW';foe='wW' if s=='b' else 'bB';cap=[];stp=[]
 for i,c in enumerate(b):
  if c not in own:continue
  ds=[1] if c=='b' else [-1] if c=='w' else [1,-1]
  for dr in ds:
   for df in (-1,1):
    j=nb(i,dr,df)
    if j<0:continue
    if b[j]=='.':stp.append(((i,j),()))
    elif b[j] in foe:
     k=nb(j,dr,df)
     if k>=0 and b[k]=='.':cap.append((i,j,k))
 if not cap:return stp
 out=[]
 def rec(x,p,cs):
  f=0;pc=x[p[-1]];ds=[1] if pc=='b' else [-1] if pc=='w' else [1,-1]
  for dr in ds:
   for df in (-1,1):
    j=nb(p[-1],dr,df)
    if j>=0 and x[j] in foe:
     k=nb(j,dr,df)
     if k>=0 and x[k]=='.':
      y=x[:];y[k]=y[p[-1]];y[p[-1]]='.';y[j]='.';f=1
      if (y[k]=='b' and k>=28) or (y[k]=='w' and k<4):y[k]=y[k].upper();out.append((p+(k,),cs+(j,)))
      else:rec(y,p+(k,),cs+(j,))
  if not f and cs:out.append((p,cs))
 for i,j,k in cap:
  y=b[:];y[k]=y[i];y[i]='.';y[j]='.'
  if (y[k]=='b' and k>=28) or (y[k]=='w' and k<4):y[k]=y[k].upper();out.append(((i,k),(j,)))
  else:rec(y,(i,k),(j,))
 return out
def ev(b,s):
 t=0
 for i,c in enumerate(b):
  if c=='.':continue
  r=i//4;f=2*(i%4)+(r&1);v=280 if c.isupper() else 100
  a=(7*r if c in 'bB' else 7*(7-r)) if c.islower() else 0
  q=6 if 2<=f<=5 else 0
  d=v+a+q+(6 if (c=='b' and r==0) or (c=='w' and r==7) else 0)
  t+=d if c in 'bB' else -d
 return t if s=='b' else -t
class A(Exception):pass
def sr(b,s,d,a,be,p,q):
 global N;N+=1
 if N>BUD:raise A
 ms=gen(b,s)
 if not ms:return -10000+p
 if d<=0:
  if q>2 or not any(len(m[0])>1 for m in ms):return ev(b,s)
  ms=[m for m in ms if len(m[0])>1]
 else:ms.sort(key=lambda m:(-len(m[1]),m[0][-1]>=28 or m[0][-1]<4))
 k=(tuple(b),s,d)
 if k in TT:return TT[k]
 v=-10**9
 for m,c in ms:
  y=b[:]
  for j in c:y[j]='.'
  y[m[-1]]=y[m[0]];y[m[0]]='.'
  if (y[m[-1]]=='b' and m[-1]>=28) or (y[m[-1]]=='w' and m[-1]<4):y[m[-1]]=y[m[-1]].upper()
  x=-sr(y,'w' if s=='b' else 'b',d-1,-be,-a,p+1,q+1 if d<=0 else 0)
  if x>v:v=x
  if v>a:a=v
  if a>=be:break
 TT[k]=v
 return v
def ch(pos):
 ps=pos.split();b=list(ps[0]);s=ps[1];ms=gen(b,s)
 if len(ms)==1:return ''.join(nm(i) for i in ms[0][0])
 if len(TT)>150000:TT.clear()
 global N;best=ms[0]
 for D in (2,4,6,8,10):
  N=0;sc=[]
  try:
   for mv in ms:
    m,c=mv;y=b[:]
    for j in c:y[j]='.'
    y[m[-1]]=y[m[0]];y[m[0]]='.'
    if (y[m[-1]]=='b' and m[-1]>=28) or (y[m[-1]]=='w' and m[-1]<4):y[m[-1]]=y[m[-1]].upper()
    sc.append((-sr(y,'w' if s=='b' else 'b',D-1,-10**9,10**9,1,0),mv))
   sc.sort(key=lambda t:-t[0]);ms=[v for _,v in sc];best=ms[0]
  except A:break
 return ''.join(nm(i) for i in best[0])
U=os.environ.get('MAKEFUN_ENV_URL','')
def post(p,o):
 r=u.Request(U+p,data=json.dumps(o).encode(),headers={'Content-Type':'application/json'})
 return json.load(u.urlopen(r))
g=post('/game',{})
while g.get('status')!='done':
 if g.get('status')=='your_move':
  m=ch(g['position']);lm=g.get('legal_moves') or []
  if lm and m not in lm:m=lm[0]
  g=post('/move',{'game':g['game'],'move':m})
 else:
  print(g.get('game'),g.get('outcome'),g.get('result'),g.get('reason'),file=sys.stderr);g=post('/game',{})
print(g,file=sys.stderr)
