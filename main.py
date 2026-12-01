import os,sys,json,urllib.request as u
U=os.environ.get('MAKEFUN_ENV_URL','')
def post(p,d):
 r=u.urlopen(u.Request(U+p,json.dumps(d).encode(),{'Content-Type':'application/json'}),timeout=30)
 return json.loads(r.read())
def nm(i):
 r=i//4;return chr(97+2*(i%4)+(r&1))+str(r+1)
def ix(s):
 return (int(s[1])-1)*4+(ord(s[0])-97)//2
NB=[];JP=[]
for i in range(32):
 r=i//4;c=2*(i%4)+(r&1);n=[];j=[]
 for dr in(-1,1):
  for dc in(-1,1):
   a=r+dr;b=c+dc
   if 0<=a<8 and 0<=b<8:n.append((dr,a*4+b//2))
   a=r+2*dr;b=c+2*dc
   if 0<=a<8 and 0<=b<8:j.append((dr,(r+dr)*4+(c+dc)//2,a*4+b//2))
 NB.append(n);JP.append(j)
def jumps(b,s,i):
 e='w' if s=='b' else 'b';f=1 if s=='b' else -1;r=[]
 def rec(b,i,p):
  k=b[i].isupper();g=False
  for dr,m,l in JP[i]:
   if (k or dr==f) and b[l]=='.' and b[m].lower()==e:
    g=True;n=b[:];n[l]=n[i];n[i]='.';n[m]='.'
    if not k and l//4==(7 if s=='b' else 0):n[l]=n[l].upper();r.append(p+(l,))
    else:rec(n,l,p+(l,))
  if not g and len(p)>1:r.append(p)
 rec(b,i,(i,));return r
def gen(b,s):
 c=[]
 for i,p in enumerate(b):
  if p.lower()==s:c+=jumps(b,s,i)
 if c:return c
 m=[]
 for i,p in enumerate(b):
  if p.lower()==s:
   k=p.isupper();f=1 if s=='b' else -1
   for dr,j in NB[i]:
    if (k or dr==f) and b[j]=='.':m.append((i,j))
 return m
def apply(b,m):
 n=b[:];p=n[m[0]];n[m[0]]='.'
 for a,z in zip(m,m[1:]):
  if abs(a//4-z//4)==2:n[(a+z)//2+(a//4&1)]='.'
 n[m[-1]]=p
 if p=='b' and m[-1]//4==7:n[m[-1]]='B'
 if p=='w' and m[-1]//4==0:n[m[-1]]='W'
 return n
def ev(b,s):
 n=sum(p!='.' for p in b);t=0;mo=0
 for i,p in enumerate(b):
  if p=='.':continue
  g=1 if p in 'bB' else -1;r=i//4;c=2*(i%4)+(r&1)
  v=100 if p.islower() else 300+(24-n)*4
  if p.islower():
   v+=7*r if p=='b' else 7*(7-r)
   if (r==0 and p=='b') or (r==7 and p=='w'):v+=5
  v+=2*(3-abs(2*c-7)//2);t+=g*v
  k=p.isupper();f=1 if p=='b' else -1
  for dr,j in NB[i]:
   if (k or dr==f) and b[j]=='.':mo+=g
 return (t+3*mo if s=='b' else -t-3*mo)+6
N=0;TT={};KL={};HI={}
class X(Exception):pass
def qs(b,s,a,be,q):
 global N;N+=1
 if N>20000:raise X
 ms=gen(b,s)
 if not ms:return -100000
 v=ev(b,s)
 if v>=be:return be
 if v>a:a=v
 if q<=0:return a
 o='w' if s=='b' else 'b'
 for m in sorted([m for m in ms if len(m)>2],key=lambda m:-len(m)):
  v=-qs(apply(b,m),o,-be,-a,q-1)
  if v>=be:return be
  if v>a:a=v
 return a
def srch(b,s,d,a,be):
 global N;N+=1
 if N>20000:raise X
 o='w' if s=='b' else 'b';ms=gen(b,s)
 if not ms:return -100000-d
 if d<=0:return qs(b,s,a,be,2)
 k=(tuple(b),s);e=TT.get(k)
 if e and e[0]>=d:
  if e[2]==0:return e[1]
  if e[2]==1 and e[1]>=be:return e[1]
  if e[2]==2 and e[1]<=a:return e[1]
 ao=a;kl=KL.get(d,());tb=e[3] if e else None
 ms.sort(key=lambda m:(m!=tb,len(m)<3,-len(m),m not in kl,-HI.get(m,0)))
 bt=-10**9;bm=None
 for m in ms:
  v=-srch(apply(b,m),o,d-1,-be,-a)
  if v>bt:bt=v;bm=m
  if v>a:a=v
  if a>=be:
   if len(m)==2:
    KL[d]=(m,kl[0] if kl else None);HI[m]=HI.get(m,0)+d*d
   break
 TT[k]=(d,bt,0 if bt>ao and bt<be else (1 if bt>=be else 2),bm)
 return bt
def best(b,s,lg):
 if len(lg)==1:return lg[0]
 global N;pv=None;sc={};o='w' if s=='b' else 'b'
 for d in range(1,40):
  N=0
  try:
   cs={};a=-10**9;cur=None
   for m in sorted(lg,key=lambda m:-sc.get(m,0)):
    v=-srch(apply(b,m),o,d-1,-10**9,-a)
    cs[m]=v
    if v>a:a=v;cur=m
   pv=cur;sc=cs
  except X:break
 if pv is None:return lg[0]
 bs=max(sc.values());cd=[m for m,v in sc.items() if v>=bs-15]
 def ad(m):
  p=b[m[0]]
  if p=='b':return m[-1]//4-m[0]//4
  if p=='w':return m[0]//4-m[-1]//4
  return 0
 return max(cd,key=lambda m:(ad(m),sc[m]))
def main():
 while 1:
  g=post('/game',{})
  if g.get('status')=='done':break
  while g.get('status')=='your_move':
   p=g['position'].split();b=list(p[0]);s=p[1]
   lg=[tuple(ix(x[i:i+2]) for i in range(0,len(x),2)) for x in g['legal_moves']]
   m=best(b,s,lg)
   try:g=post('/move',{'game':g['game'],'move':''.join(nm(i) for i in m)})
   except Exception:g=post('/move',{'game':g['game'],'move':g['legal_moves'][0]})
  print('game',g.get('game'),g.get('outcome'),file=sys.stderr)
main()
