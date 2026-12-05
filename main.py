import json as J,os,sys,urllib.request as U
E=os.getenv("MAKEFUN_ENV_URL") or sys.exit(1)
F="abcdefgh"
def P(p,b):
 r=U.Request(E+p,data=J.dumps(b).encode(),headers={"content-type":"application/json"})
 try:
  with U.urlopen(r) as x:return J.load(x)
 except:sys.exit(1)
S=[[-1]*4 for _ in range(32)];M=[[-1]*4 for _ in range(32)];L=[[-1]*4 for _ in range(32)];A=[0,0,2,4,7,11,16,0];V=[0]*32;G=[0]*32
for q in range(32):
 r=q>>2;f=(q&3)*2+(r&1);v=A[r]
 if 2<=r<=5 and 2<=f<=5:v+=3
 if f in(0,7):v-=1
 if r==0:v+=8 if f in(2,6) else 4 if f==4 else 0
 V[q]=v;G[q]=3*(min(f,7-f)+min(r,7-r))-6
 for d,(a,b)in enumerate(((1,1),(1,-1),(-1,1),(-1,-1))):
  x=r+a;y=f+b
  if 0<=x<8 and 0<=y<8:
   t=x*4+(y-(x&1))//2;S[q][d]=t
   x+=a;y+=b
   if 0<=x<8 and 0<=y<8:M[q][d]=t;L[q][d]=x*4+(y-(x&1))//2
T=10**5;N=[0];C={};Z=[0]*256;H=[0]*2048
I=[[(0,1),(2,3)],[(0,1,2,3)]*2]
class X(Exception):pass
def j(q,s,g,d,o,t,a,z):
 n=0
 for w in d:
  l=L[q][w]
  if l>=0 and not(o>>l)&1:
   m=M[q][w]
   if(t>>m)&1:
    n=1;u=a|(1<<m)
    if not g and(l>=28 if d[0]<2 else l<4):z.append(s|l<<5|1<<10|u<<11)
    else:j(l,s,g,d,o&~(1<<m),t&~(1<<m),u,z)
 if not n and a:z.append(s|q<<5|a<<11)
def g(B,W,K,s):
 u=B if s==0 else W;t=W if s==0 else B;o=B|W;c=[];m=u
 while m:l=m&-m;q=l.bit_length()-1;m^=l;j(q,q,(K>>q)&1,I[(K>>q)&1][s],o^(1<<q),t,0,c)
 if c:return list(dict.fromkeys(c))
 z=[];m=u
 while m:
  l=m&-m;q=l.bit_length()-1;m^=l;k=(K>>q)&1
  for w in I[k][s]:
   y=S[q][w]
   if y>=0 and not(o>>y)&1:z.append(q|y<<5|(1<<10 if not k and(y>=28 if s==0 else y<4)else 0))
 return z
def Q(B,W,K,s,v):
 f=v&31;t=v>>5&31;c=v>>11
 if s==0:B=B^(1<<f)|(1<<t);W&=~c
 else:W=W^(1<<f)|(1<<t);B&=~c
 K&=~c
 if(K>>f)&1:K=K^(1<<f)|(1<<t)
 elif(v>>10)&1:K|=1<<t
 return B,W,K
def e(B,W,K,s):
 a=0;p=0;m=B|W
 while m:
  l=m&-m;q=l.bit_length()-1;m^=l;u=1 if(B>>q)&1 else-1
  if(K>>q)&1:a+=u*175;p+=u*2*G[q if u>0 else 31-q]
  else:a+=u*100;p+=u*V[q if u>0 else 31-q]
 n=(B|W).bit_count();y=a+p+int(a*(24-n)/96)
 return y if s==0 else-y
def s(B,W,K,d,a,b,p,q,y):
 N[0]+=1
 if N[0]>5000:raise X
 if q>=40:return 0
 if d<0:d=0
 v=g(B,W,K,y)
 if not v:return-T+p
 if d==0 and not v[0]>>11:return e(B,W,K,y)
 k=B|W<<32|K<<64|y<<96|q<<97;t=C.get(k);m=-1
 if t:
  m=t[3]
  if t[0]>=d:
   z=t[1]
   if z>T-200:z-=p
   elif z<-T+200:z+=p
   if t[2]==1:return z
   if t[2]==2 and z>=b:return z
   if t[2]==3 and z<=a:return z
 def o(v):
  if v==m:return 1<<30
  c=v>>11
  if c:return(1<<29)+c.bit_count()*8+(v>>10&1)
  if v==Z[p*2]or v==Z[p*2+1]:return 1<<28
  if(v>>10)&1:return 1<<27
  return H[y*1024+(v&1023)]
 v.sort(key=o,reverse=True);a0=a;w=-T-1;f=v[0]
 for u in v:
  B2,W2,K2=Q(B,W,K,y,u);z=-s(B2,W2,K2,d-1,-b,-a,p+1,0 if u>>11 else q+1,1-y)
  if z>w:w=z;f=u
  if z>a:a=z
  if a>=b:
   if not u>>11 and not(u>>10)&1:
    if Z[p*2]!=u:Z[p*2+1]=Z[p*2];Z[p*2]=u
    H[y*1024+(u&1023)]+=d*d+1
   break
 if len(C)>3e5:C.clear()
 z=w
 if z>T-200:z+=p
 elif z<-T+200:z-=p
 C[k]=(d,z,3 if w<=a0 else 2 if w>=b else 1,f)
 return w
def R(B,W,K,y,q):
 v=g(B,W,K,y)
 if len(v)==1:return v[0]
 o=v[:];b=o[0];D=1
 while D<=64:
  N[0]=0;a=-T-1
  try:
   z=[]
   for u in o:
    B2,W2,K2=Q(B,W,K,y,u);n=-s(B2,W2,K2,D-1,-T-1,-a,1,0 if u>>11 else q+1,1-y);z.append((n,u))
    if n>a:a=n
   z.sort(key=lambda a:-a[0]);o=[u for _,u in z];b=o[0]
   if z[0][0]>=T-200:break
  except X:break
  D+=1
 return b
def o(nm):
 f=ord(nm[0])-97;r=int(nm[1])-1;return r*4+(f-(r&1))//2
def Y(g):
 s,t,q=g["position"].split();B=W=K=0
 for i,c in enumerate(s):
  if c=='b':B|=1<<i
  elif c=='B':B|=1<<i;K|=1<<i
  elif c=='w':W|=1<<i
  elif c=='W':W|=1<<i;K|=1<<i
 y=0 if t=='b' else 1
 D={}
 for mv in g["legal_moves"]:
  h=[o(mv[i:i+2])for i in range(0,len(mv),2)];c=0
  for a,b in zip(h,h[1:]):
   ra,fa=a>>2,(a&3)*2+(a>>2&1);rb,fb=b>>2,(b&3)*2+(b>>2&1)
   if abs(rb-ra)==2:c|=1<<o(F[(fa+fb)//2]+str((ra+rb)//2+1))
  D.setdefault((h[0],h[-1],c),mv)
 v=R(B,W,K,y,int(q))
 return D.get((v&31,v>>5&31,v>>11)) or g["legal_moves"][0]
while True:
 W=P("/game",{})
 if W["status"]=="done":break
 while W["status"]=="your_move":W=P("/move",{"game":W["game"],"move":Y(W)})
