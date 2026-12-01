import os,sys,json,urllib.request as u
B=12000
N=0
TB={}
K={}
H={}
D=[(1,1),(1,-1),(-1,1),(-1,-1)]
def rc(i):
 return i//4,2*(i%4)+(i//4&1)
def ix(r,f):
 return r*4+f//2
NM=[chr(97+2*(i%4)+(i//4&1))+str(i//4+1) for i in range(32)]
def nb(i,dr,df):
 r,f=rc(i)
 r+=dr
 f+=df
 return r*4+f//2 if 0<=r<8 and 0<=f<8 and (r+f)%2==0 else -1
def cp(m):
 return sum(1 for a,z in zip(m,m[1:]) if abs(rc(z)[0]-rc(a)[0])==2)
def jp(b,s,i,p,q):
 o=[]
 for dr,df in (D if p.isupper() else D[:2] if s=='b' else D[2:]):
  m=nb(i,dr,df)
  l=nb(m,dr,df) if m>=0 else -1
  if m>=0 and l>=0 and b[l]=='.' and b[m]!='.' and b[m].lower()!=s:
   c=b[:]
   c[m]='.'
   c[i]='.'
   c[l]=p
   t=q+(l,)
   r=rc(l)[0]
   if not p.isupper() and ((s=='b' and r==7) or (s=='w' and r==0)):
    c[l]=p.upper()
    o.append(t)
   else:
    x=jp(c,s,l,p,t)
    o+=x if x else [t]
 return o
def gn(b,s):
 c=[]
 for i,p in enumerate(b):
  if p.lower()==s:
   c+=jp(b,s,i,p,(i,))
 if c:
  return c
 q=[]
 for i,p in enumerate(b):
  if p.lower()==s:
   for dr,df in (D if p.isupper() else D[:2] if s=='b' else D[2:]):
    j=nb(i,dr,df)
    if j>=0 and b[j]=='.':
     q.append((i,j))
 return q
def ap(b,m):
 c=b[:]
 p=c[m[0]]
 c[m[0]]='.'
 for a,z in zip(m,m[1:]):
  ra,fa=rc(a)
  rz,fz=rc(z)
  if abs(rz-ra)==2:
   c[ix((ra+rz)//2,(fa+fz)//2)]='.'
 r=rc(m[-1])[0]
 c[m[-1]]=p.upper() if not p.isupper() and ((p=='b' and r==7) or (p=='w' and r==0)) else p
 return c
def ev(b):
 n=sum(p!='.' for p in b)
 t=0
 for i,p in enumerate(b):
  if p=='.':
   continue
  r,f=rc(i)
  k=p.isupper()
  g=1 if p.lower()=='b' else -1
  a=r if g>0 else 7-r
  v=300 if k else 100
  if k:
   v+=6-abs(f-3)-abs(r-3)+(15 if n<=10 else 0)
  else:
   v+=a*6
   if (g>0 and r==0) or (g<0 and r==7):
    v+=8
  t+=v*g
  for dr,df in (D if k else [(g,1),(g,-1)]):
   j=nb(i,dr,df)
   if j>=0 and b[j]=='.':
    t+=2*g
 return t
class X(Exception):
 pass
def qs(b,s,a,be,q):
 global N
 N+=1
 if N>=B:
  raise X
 m=gn(b,s)
 if not m:
  return -9999
 v=ev(b)
 v=v+4 if s=='b' else -v+4
 if v>=be:
  return be
 if v>a:
  a=v
 if q<=0:
  return a
 for x in sorted([y for y in m if cp(y)],key=cp,reverse=True):
  v=-qs(ap(b,x),'w' if s=='b' else 'b',-be,-a,q-1)
  if v>=be:
   return be
  if v>a:
   a=v
 return a
def sr(b,s,d,a,be,pl):
 global N
 N+=1
 if N>=B:
  raise X
 m=gn(b,s)
 if not m:
  return -10000+pl
 if d<=0:
  return qs(b,s,a,be,2)
 o='w' if s=='b' else 'b'
 tb=TB.get((tuple(b),s))
 def od(x):
  return (x==tb)*10000+cp(x)*100+(x in K.get(pl,()))*500+H.get(x,0)
 w=-99999
 bm=m[0]
 for x in sorted(m,key=od,reverse=True):
  v=-sr(ap(b,x),o,d-1,-be,-a,pl+1)
  if v>w:
   w=v
   bm=x
  if v>a:
   a=v
  if a>=be:
   K[pl]=[x]+K.get(pl,[])[:1]
   H[x]=H.get(x,0)+d*d
   break
 TB[(tuple(b),s)]=bm
 return w
def rt(b,s):
 global N
 m=gn(b,s)
 if len(m)==1:
  return m[0]
 N=0
 o='w' if s=='b' else 'b'
 bs=0
 sc={x:0 for x in m}
 for d in range(1,13):
  try:
   cu={}
   for x in m:
    cu[x]=-sr(ap(b,x),o,d-1,-999999,999999,1)
  except X:
   break
  sc=cu
  bt=max(m,key=lambda x:cu[x])
  bs=cu[bt]
 def av(x):
  p=b[x[0]]
  return 0 if p.isupper() else rc(x[-1])[0]-rc(x[0])[0] if s=='b' else rc(x[0])[0]-rc(x[-1])[0]
 return max([x for x in m if sc[x]>=bs-15],key=lambda x:(av(x),sc[x]))
def ps(p,o):
 r=u.Request(os.environ['MAKEFUN_ENV_URL']+p,data=json.dumps(o).encode(),headers={'Content-Type':'application/json'})
 try:
  with u.urlopen(r) as f:
   return json.load(f)
 except Exception:
  return {'status':'err'}
while True:
 g=ps('/game',{})
 if g.get('status')=='done':
  break
 while g.get('status')=='your_move':
  z=g['position'].split()
  bd=list(z[0])
  sd=z[1]
  mv=rt(bd,sd)
  s=''.join(NM[i] for i in mv)
  lg=g.get('legal_moves') or []
  if lg and s not in lg:
   s=lg[0]
  h=ps('/move',{'game':g['game'],'move':s})
  if h.get('status')=='err':
   for t in lg[1:]:
    h=ps('/move',{'game':g['game'],'move':t})
    if h.get('status')!='err':
     break
  g=h
  if g.get('status')=='err':
   ps('/resign',{'game':g.get('game',0)})
   break
 if g.get('status')=='over':
  print(g.get('game'),g.get('outcome'),file=sys.stderr)
