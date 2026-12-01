import json,os,sys,urllib.request as r,urllib.error as E
V=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("no env")
A=[]
for i in range(32):
 q=i>>2;f=(i&3)*2+(q&1);A.append("abcdefgh"[f]+str(q+1))
S=[[-1]*4 for _ in range(32)];L=[[-1]*4 for _ in range(32)]
for s in range(32):
 q=s>>2;f=(s&3)*2+(q&1)
 for d,(a,b) in enumerate(((1,-1),(1,1),(-1,-1),(-1,1))):
  x,y=q+a,f+b
  if 0<=x<8 and 0<=y<8:
   S[s][d]=x*4+(y>>1);x+=a;y+=b
   if 0<=x<8 and 0<=y<8:L[s][d]=x*4+(y>>1)
K=[0]*32
for i in range(32):
 q=i>>2;f=(i&3)*2+(q&1);K[i]=8-(abs(f-3.5)+abs(q-3.5))
W=[0]*160
for i in range(32):
 q=i>>2;W[32+i]=100+q*6+(6 if i<4 else 0);W[64+i]=175+K[i];W[96+i]=-(100+(7-q)*6+(6 if i>27 else 0));W[128+i]=-(175+K[i])
def P(p):
 f=p.split();m={".":0,"b":1,"B":2,"w":3,"W":4}
 return bytearray(m[c] for c in f[0]),1 if f[1]=="b" else -1,int(f[2])
def J(b,s,q,h,c,o):
 p=b[q];d=(0,1,2,3) if p in(2,4) else((0,1) if s>0 else(2,3));a=0
 for x in d:
  m=S[q][x];l=L[q][x]
  if m>=0 and l>=0 and b[l]==0:
   v=b[m]
   if v and((s>0 and v>2)or(s<0 and 0<v<3)):
    a=1;b[m]=0;b[q]=0;b[l]=p;h.append(l);c.append(m);J(b,s,l,h,c,o);c.pop();h.pop();b[l]=0;b[q]=p;b[m]=v
 if not a and c:o.append((tuple(h),tuple(c)))
def G(b,s):
 c=[]
 for q in range(32):
  p=b[q]
  if p and((s>0 and p<3)or(s<0 and p>2)):J(b,s,q,[q],[],c)
 if c:
  c.sort(key=lambda m:(-sum(175 if b[x] in(2,4) else 100 for x in m[1]),-len(m[1])));return c,1
 m=[]
 for q in range(32):
  p=b[q]
  if p and((s>0 and p<3)or(s<0 and p>2)):
   d=(0,1,2,3) if p in(2,4) else((0,1) if s>0 else(2,3))
   for x in d:
    t=S[q][x]
    if t>=0 and b[t]==0:m.append(((q,t),()))
 def k(z):
  t=z[0][1];p=b[z[0][0]];w=1 if p in(1,3) and((s>0 and t>27)or(s<0 and t<4)) else 0
  return(-w,-(t>>2) if s>0 else(t>>2))
 m.sort(key=k);return m,0
def D(b,h,c):
 p=b[h[0]];v=[b[x] for x in c]
 for x in c:b[x]=0
 b[h[0]]=0;z=h[-1];n=p
 if p in(1,3) and((z>27 and p==1)or(z<4 and p==3)):n=p+1
 b[z]=n;return p,v
def U(b,h,c,p,v):
 b[h[-1]]=0;b[h[0]]=p
 for x,y in zip(c,v):b[x]=y
N=[0];T={}
def F(b,s,d,a,y,n,p):
 if n>=40:return 0
 N[0]+=1
 if N[0]>8000:raise StopIteration
 k=bytes(b)+(b"\x01" if s>0 else b"\x00")+bytes((n,))
 t=T.get(k)
 if t and t[0]>=d:return t[1]
 m,g=G(b,s)
 if not m:return -10000+p
 if d<=0 and not g:
  v=s*sum(W[(x<<5)+i] for i,x in enumerate(b) if x);T[k]=(0,v,None);return v
 if t and t[2]:
  for i,z in enumerate(m):
   if z==t[2]:m.insert(0,m.pop(i));break
 e=-10**9;w=None
 for h,c in m:
  q,v=D(b,h,c)
  try:z=-F(b,-s,d-1,-y,-a,0 if c else n+1,p+1)
  except StopIteration:U(b,h,c,q,v);raise
  U(b,h,c,q,v)
  if z>e:e=z;w=(h,c)
  if e>a:a=e
  if a>=y:break
 T[k]=(d,e,w);return e
def B(b,s,n,l):
 m,g=G(b,s)
 if len(m)==1:return m[0]
 d={}
 for h,c in m:d["".join(A[x] for x in h)]=(h,c)
 z=[d[x] for x in l if x in d] or m
 if len(z)==1:return z[0]
 j=None;v=-10**9;T.clear();N[0]=0
 for o in range(1,21):
  q=None;e=-10**9;a=-10**9
  try:
   for h,c in sorted(z,key=lambda x:0 if x==j else 1):
    f,u=D(b,h,c);w=-F(b,-s,o-1,-10**9,-a,0 if c else n+1,1);U(b,h,c,f,u)
    if w>e:e=w;q=(h,c)
    if w>a:a=w
  except StopIteration:break
  if q:j,v=q,e
  if v>9000:break
 # No depth-1 result (node budget died first): fall back to the engine's own
 # best-ordered move (captures by value, else kinging/advancement), not env order.
 return j or m[0]
def Q(p,b):
 q=r.Request(V+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 try:
  with r.urlopen(q) as x:return json.load(x)
 except E.HTTPError as x:sys.exit(f"{p}: HTTP {x.code}")
while 1:
 g=Q("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  b,s,n=P(g["position"]);m=B(b,s,n,g["legal_moves"]);g=Q("/move",{"game":g["game"],"move":"".join(A[x] for x in m[0])})
 print(f"game {g['game']}: {g['outcome']} by {g['reason']}",file=sys.stderr)
print(f"done: {g.get('wins')} won, {g.get('draws')} drawn, {g.get('losses')} lost",file=sys.stderr)
