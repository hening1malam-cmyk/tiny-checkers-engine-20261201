import json,os,sys,urllib.request as u
E=os.environ.get("MAKEFUN_ENV_URL")or sys.exit()
Y=20000
I=10**6
def q(r,f):return 4*r+(f-(r&1))//2 if 0<=r<8 and 0<=f<8 and(f-r)%2==0 else-1
D=[]
for i in range(32):
 r=i//4;f=(i%4)*2+(r&1);D.append(tuple((q(r+a,f+b),q(r+2*a,f+2*b))for a,b in((1,-1),(1,1),(-1,-1),(-1,1))))
P=[];W=[]
for i in range(32):
 r=i//4;f=(i%4)*2+(r&1);e=-4 if f in(0,7)else 0;P.append(4*r+(8 if r==0 else 0)+e);W.append(4*(7-r)+(8 if r==7 else 0)+e)
def n(s):
 f=ord(s[0])-97;r=int(s[1])-1;return 4*r+(f-(r&1))//2
def p(s):
 a=s.split();m=k=w=v=0
 for i,c in enumerate(a[0]):
  if c=='b':m|=1<<i
  elif c=='B':k|=1<<i
  elif c=='w':w|=1<<i
  elif c=='W':v|=1<<i
 return(m,k,w,v),0 if a[1]=='b'else 1
def v(s):
 t=tuple(n(s[i:i+2])for i in range(0,len(s),2));c=[]
 for a,b in zip(t,t[1:]):
  if abs(b//4-a//4)==2:
   fa=(a%4)*2+(a//4&1);fb=(b%4)*2+(b//4&1);c.append(q((a//4+b//4)//2,(fa+fb)//2))
 return t,tuple(c)
def j(b,t,i,g,h,c):
 m,k,w,v=b;E=w|v if t==0 else m|k;O=m|k|w|v;o=[]
 for d in range(4)if g else(range(2)if t==0 else range(2,4)):
  a,l=D[i][d]
  if a>=0 and l>=0 and E>>a&1 and not O>>l&1:
   z=list(b)
   if t==0:
    if w>>a&1:z[2]&=~(1<<a)
    else:z[3]&=~(1<<a)
    z[1 if g else 0]=(z[1 if g else 0]&~(1<<i))|(1<<l)
   else:
    if m>>a&1:z[0]&=~(1<<a)
    else:z[1]&=~(1<<a)
    z[3 if g else 2]=(z[3 if g else 2]&~(1<<i))|(1<<l)
   r=l//4
   if not g and((t==0 and r==7)or(t==1 and r==0)):o.append((h+(l,),c+(a,)))
   else:
    s=j(tuple(z),t,l,g,h+(l,),c+(a,));o+=s if s else[(h+(l,),c+(a,))]
 return o
def M(b,t):
 m,k,w,v=b;N=m if t==0 else w;K=k if t==0 else v;c=[]
 for N_,g in((N,0),(K,1)):
  x=N_
  while x:
   y=x&-x;i=y.bit_length()-1;x^=y;c+=j(b,t,i,g,(i,),())
 if c:return c
 O=m|k|w|v;o=[]
 for N_,g in((N,0),(K,1)):
  x=N_
  while x:
   y=x&-x;i=y.bit_length()-1;x^=y
   for d in range(4)if g else(range(2)if t==0 else range(2,4)):
    a,l=D[i][d]
    if a>=0 and not O>>a&1:o.append(((i,a),()))
 return o
def A(b,v,t):
 h,c=v;m,k,w,x=b;s,e=h[0],h[-1]
 if t==0:
  if k>>s&1:k=k&~(1<<s)|(1<<e)
  else:
   m&=~(1<<s)
   if e//4==7:k|=1<<e
   else:m|=1<<e
  for a in c:
   if w>>a&1:w&=~(1<<a)
   else:x&=~(1<<a)
 else:
  if x>>s&1:x=x&~(1<<s)|(1<<e)
  else:
   w&=~(1<<s)
   if e//4==0:x|=1<<e
   else:w|=1<<e
  for a in c:
   if m>>a&1:m&=~(1<<a)
   else:k&=~(1<<a)
 return m,k,w,x
def e(b,t):
 m,k,w,v=b;s=100*(m.bit_count()-w.bit_count())+170*(k.bit_count()-v.bit_count());x=m
 while x:
  y=x&-x;s+=P[y.bit_length()-1];x^=y
 x=w
 while x:
  y=x&-x;s-=W[y.bit_length()-1];x^=y
 return(s if t==0 else-s)+5
T={};N=[0]
class X(Exception):pass
def S(b,d,a,be,t,pl):
 N[0]+=1
 if N[0]&1023==0 and N[0]>Y:raise X
 z=b+(t,);o=T.get(z)
 if o and o[0]>=d:
  if o[2]==0:return o[1]
  if o[2]==1:a=max(a,o[1])
  else:be=min(be,o[1])
  if a>=be:return o[1]
 ms=M(b,t)
 if not ms:return pl-999900
 if d<=0:
  q=[m for m in ms if m[1]]
  if not q:return e(b,t)
  ms=q
 ms.sort(key=lambda m:-len(m[1]))
 if o and o[3] in ms:ms.remove(o[3]);ms.insert(0,o[3])
 bs=-I;bm=None;fl=2
 for m in ms:
  s=-S(A(b,m,t),d-1,-be,-a,1-t,pl+1)
  if s>bs:bs=s;bm=m
  if bs>a:a=bs
  if a>=be:fl=1;break
 else:fl=0
 if len(T)>200000:T.clear()
 T[z]=(d,bs,fl,bm)
 return bs
def C(b,L,t):
 N[0]=0;r=[v(x)for x in L]
 if len(r)==1:return L[0]
 z=L[0];Q=list(range(len(r)));F=[0]*len(r)
 for d in range(1,13):
  try:
   bs=-I
   for k in Q:
    s=-S(A(b,r[k],t),d-1,-I,-bs,1-t,1);F[k]=s
    if s>bs:bs=s;z=L[k]
   Q.sort(key=lambda k:-F[k])
  except X:break
 return z
def G(p,bo):
 r=u.Request(E+p,data=json.dumps(bo).encode(),headers={'content-type':'application/json'})
 try:
  with u.urlopen(r,timeout=8)as s:return json.load(s)
 except:return None
while 1:
 g=G('/game',{})
 if g is None or g.get('status')=='done':break
 while g.get('status')=='your_move':
  b,t=p(g['position']);x=C(b,g['legal_moves'],t);h=G('/move',{'game':g['game'],'move':x})
  if h is None:
   h=G('/move',{'game':g['game'],'move':g['legal_moves'][0]})
   if h is None:sys.exit()
  g=h
print('done',g.get('wins'),g.get('draws'),g.get('losses'),file=sys.stderr)
