# rev4
import json,os,urllib.request as u
E=os.environ.get("MAKEFUN_ENV_URL") or exit()
S=[-1]*128
J=[-1]*128;A="00247110";V=[[0]*32 for _ in range(4)]
for q in range(32):
 r=q>>2;f=(q&3)*2+r%2
 for d in range(4):
  a=1 if d<2 else -1;b=1 if d%2 else -1
  x,y=r+a,f+b
  if 0<=x<8 and 0<=y<8:S[q*4+d]=x*4+y//2
  x+=a;y+=b
  if 0<=x<8 and 0<=y<8:J[q*4+d]=x*4+y//2
 m=int(A[r])+3*(2<=r<=5)*(2<=f<=5)-(f%7==0)
 if r==0:m+=8 if f in(2,6) else 4 if f==4 else 0
 t=3*(min(f,7-f)+min(r,7-r))-6
 V[0][q]=100+m;V[1][q]=130+t;V[2][31-q]=-100-m;V[3][31-q]=-130-t
MA=100000;MP=128
def G(b,w,k,s):
 u=w if s else b;t=b if s else w;o=b|w;C=(15<<28,15)[s];O=[];P=[];m=u
 def jp(q,o,t,T,P,H):
  y=0
  for d in range(a,e+1):
   l=J[q*4+d]
   if l<0 or o>>l&1:continue
   m=S[q*4+d]
   if not t>>m&1:continue
   y=1;v=T|1<<m;Q=P|l<<H
   if not g and C>>l&1:O.append(f|l<<5|v<<10|1<<42|Q<<43)
   else:jp(l,o&~(1<<m),t&~(1<<m),v,Q,H+5)
  if not y and T:O.append(f|q<<5|T<<10|P<<43)
 while m:
  x=m&-m;q=x.bit_length()-1;m^=x;g=k>>q&1;a=0 if g else 2*s;e=3 if g else 1+2*s;f=q
  jp(q,o&~x,t,0,0,0)
  for d in range(a,e+1):
   v=S[q*4+d]
   if v>=0 and not o>>v&1:P.append(q|v<<5|(1<<42 if not g and C>>v&1 else 0))
 return list(dict.fromkeys(O)) if O else P
nm=lambda q:chr(97+(q&3)*2+(q>>2&1))+str((q>>2)+1)
def mt(m):
 f=m&31;c=m>>10&0xFFFFFFFF
 if not c:return nm(f)+nm(m>>5&31)
 p=m>>43;return nm(f)+"".join(nm(p>>5*i&31)for i in range(c.bit_count()))
class Y:
 def __init__(s,b,w,k,d,q):
  s.b=b;s.w=w;s.k=k;s.d=d;s.q=q;s.n=0;s.l=0;s.a=0;s.t={};s.K=[0]*(2*MP+2);s.U={}
 def ev(s,v):
  b,w,k=s.b,s.w,s.k;po=0;ma=0;m=b|w;n=m.bit_count()
  while m:
   x=m&-m;q=x.bit_length()-1;m^=x;j=(w>>q&1)*2+(k>>q&1);po+=V[j][q];ma+=(100,130,-100,-130)[j]
  r=po+int(ma*(24-n)/96)
  return r if s.d==0 else -r
 def mk(s,v,p):
  f=v&31;t=v>>5&31;c=v>>10&0xFFFFFFFF;s.U[p]=(s.b,s.w,s.k,s.d,s.q);g=s.k>>f&1;o=g or v>>42&1
  if s.d==0:s.b^=1<<f|1<<t;s.w&=~c
  else:s.w^=1<<f|1<<t;s.b&=~c
  s.k=(s.k&~c)^(1<<f|1<<t) if g else (s.k&~c)|(1<<t if o else 0);s.q=0 if c else s.q+1;s.d^=1
 def nx(s,D,A,B,p):
  s.n+=1
  if s.l and s.n>=s.l:s.a=1;return 0
  if s.q>=40:return 0
  v=G(s.b,s.w,s.k,s.d)
  if not v:return -MA+p
  if p>=MP or D<=0 and not v[0]>>10&0xFFFFFFFF:return s.ev(v)
  y=(s.b,s.w,s.k,s.d,s.q);e=s.t.get(y);tm=-1
  if e:
   tm=e[3]
   if e[0]>=D:
    r=e[1]+(-p if e[1]>MA-MP else p if e[1]<-MA+MP else 0)
    if e[2]==1 or e[2]==2 and r>=B or e[2]==3 and r<=A:return r
  R=[]
  for m in v:
   c=m>>10&0xFFFFFFFF
   r=130 if m==tm else 100+c.bit_count()*2+(m>>42&1) if c else 90 if m>>42&1 else 81 if m==s.K[p*2] else 80 if m==s.K[p*2+1] else 0
   R.append((-r,m))
  R.sort();A0=A;be=-MA-1;bm=v[0]
  for i,(_,m) in enumerate(R):
   c=m>>10&0xFFFFFFFF;W=D-2 if i>=3 and D>=3 and not c and not m>>42&1 else D-1
   s.mk(m,p)
   r=-s.nx(W,-A-1,-A,p+1) if i else -s.nx(D-1,-B,-A,p+1)
   if not s.a and r>A:r=-s.nx(D-1,-B,-A,p+1)
   s.b,s.w,s.k,s.d,s.q=s.U[p]
   if s.a:return 0
   if r>be:be=r;bm=m
   if r>A:A=r
   if A>=B:
    if not c and not m>>42&1:
     if s.K[p*2]!=m:s.K[p*2+1]=s.K[p*2];s.K[p*2]=m
    break
  r=be+(p if be>MA-MP else -p if be<-MA+MP else 0)
  if p==0:s.B=bm;s.C=be
  s.t[y]=(D,r,3 if be<=A0 else 2 if be>=B else 1,bm)
  return be
def post(p,b):
 try:
  with u.urlopen(E+p,json.dumps(b).encode()) as x:return json.load(x)
 except Exception:return {"_err":1}
g=post("/game",{})
while g.get("status")!="done":
 while g.get("status")=="your_move":
  p=g["position"].split();b=w=k=0
  for q,ch in enumerate(p[0]):
   if ch in"bB":b|=1<<q
   elif ch in"wW":w|=1<<q
   if ch in"BW":k|=1<<q
  s=p[1]=="w"
  L=g["legal_moves"][0]
  try:
   n=(b|w).bit_count();Y_=Y(b,w,k,s,int(p[2]));v=G(Y_.b,Y_.w,Y_.k,Y_.d)
   if len(v)==1:mv=v[0]
   else:
    Y_.B=v[0];Y_.C=0;N=8000 if n>=20 else 11500 if n>=12 else 8000
    for D in range(1,33):
     Y_.l=0 if D==1 else N;Y_.a=0;Y_.nx(D,-MA-1,MA+1,0)
     if Y_.a or Y_.C>=MA-MP:break
    mv=Y_.B
   t=mt(mv)
  except Exception:
   t=L
  h=post("/move",{"game":g["game"],"move":t})
  if "_err" in h:h=post("/move",{"game":g["game"],"move":L})
  g=h
 g=post("/game",{})
