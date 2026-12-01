import json as j,urllib.request as u,os
M=100000;V=175;B=5500;F=(1<<64)-1;A=0x0101010101010101;E=A<<7
R0=255;R1=R0<<8;R6=R0<<48;R7=R0<<56;Z=85;Q=Z<<56
J=(~(A|A<<1|R6|R7)&F,~((A<<6)|E|R6|R7)&F,~((A|A<<1)|R0|R1)&F,~((A<<6)|E|R0|R1)&F)
N=(~(A|R7)&F,~(E|R7)&F,~(A|R0)&F,~(E|R0)&F);D=(7,9,-9,-7)
Y=[(0,0,2,4,7,11,16,0)[q>>3] for q in range(64)]
X=[3*(min(q&7,7-(q&7))+min(q>>3,7-(q>>3)))-6 for q in range(64)]
def C(q,s,g,a,b,o,t,T,m,p):
 j=0
 for d in range(a,b+1):
  if (J[d]>>q)&1==0:continue
  h=D[d];l=q+2*h;v=q+h
  if (o>>l)&1 or (t>>v)&1==0:continue
  j=1;u=T|(1<<v)
  if g==0 and (XC>>l)&1:m.append(s|(l<<6)|4096);p.append(u)
  else:C(l,s,g,a,b,o&~(1<<v),t&~(1<<v),u,m,p)
 if j==0 and T:m.append(s|(q<<6));p.append(T)
def G(b,w,k,y):
 global XC
 u=b if y==0 else w;t=w if y==0 else b;o=b|w;m=[];p=[];g=k&u;c=0;XC=Q if y==0 else Z
 for d in range(4):
  s=D[d];z=u if d//2==y else g
  if s>0:e=z&(t>>s)&~(o>>(2*s))&J[d];v=z&~(o>>s)&N[d]
  else:e=z&(t<<-s)&~(o<<(-2*s))&J[d];v=z&~(o<<-s)&N[d]
  c|=e;x=v
  while x:
   z=x&-x;q=z.bit_length()-1;x^=z;t2=q+s;e=(k>>q)&1
   m.append(q|(t2<<6)|((0 if e else XC>>t2&1)<<12));p.append(0)
 if c:
  m=[];p=[];x=c
  while x:
   z=x&-x;q=z.bit_length()-1;x^=z;e=(k>>q)&1
   C(q,q,e,0 if e else 2*y,3 if e else 2*y+1,o&~(1<<q),t,0,m,p)
 return m,p
def mk(b,w,k,y,f,t,c,r):
 g=(k>>f)&1
 if y==0:b=(b^(1<<f))|(1<<t);w&=~c
 else:w=(w^(1<<f))|(1<<t);b&=~c
 k&=~c
 if g:k^=(1<<f)|(1<<t)
 elif r:k|=1<<t
 return b,w,k
def ev(b,w,k,y):
 a=o=0
 for x,sg in ((b,1),(w,-1)):
  while x:
   z=x&-x;q=z.bit_length()-1;x^=z;v=q if sg>0 else 63-q
   if (k>>q)&1:a+=sg*V;o+=sg*X[v]
   else:a+=sg*100;o+=sg*Y[v]
 r=a+o
 return r if y==0 else -r
XC=Q;T=1<<18;tk=[0]*T;tv=[0]*T;td=[-1]*T;tf=[0]*T
nn=[0];ll=[0];aa=[False]
def od(mv,cp):
 return sorted(range(len(mv)),key=lambda i:(-cp[i].bit_count(),-((mv[i]>>12)&1)))
def nm(b,w,k,y,d,a,e,p,q,g):
 nn[0]+=1
 if nn[0]>=ll[0]:aa[0]=True;return 0
 if q>=40 or g>=400:return 0
 if d<0:d=0
 K=hash((b,w,k,y,q,g));S=K&(T-1)
 if tk[S]==K and td[S]>=d:
  s=tv[S];L=tf[S]
  if L==1 or (L==2 and s>=e) or (L==3 and s<=a):return s
 mv,cp=G(b,w,k,y);n=len(mv)
 if n==0:return -M+p
 if d<=0 and not cp[0]:return ev(b,w,k,y)
 if not cp[0] and d<=2:
  s0=ev(b,w,k,y)
  if s0+(70 if d==1 else 150)<a:return s0
 ix=od(mv,cp);a0=a;be=-M-1
 for ii,i in enumerate(ix):
  m=mv[i];c=cp[i];f=m&63;t=(m>>6)&63;r=(m>>12)&1
  nb,nw,nk=mk(b,w,k,y,f,t,c,r);nq=0 if c else q+1
  if ii==0:s=-nm(nb,nw,nk,y^1,d-1,-e,-a,p+1,nq,g+1)
  else:
   rd=d-3 if d>=3 and ii>=4 and c==0 and not r else d-1
   s=-nm(nb,nw,nk,y^1,rd,-a-1,-a,p+1,nq,g+1)
   if aa[0]:return 0
   if s>a:s=-nm(nb,nw,nk,y^1,d-1,-e,-a,p+1,nq,g+1)
  if aa[0]:return 0
  if s>be:be=s
  if s>a:a=s
  if a>=e:break
 tk[S]=K;tv[S]=be;td[S]=d;tf[S]=3 if be<=a0 else 2 if be>=e else 1
 return be
def ps(s):
 b=w=k=0
 for i,ch in enumerate(s):
  q=(i>>2)*8+(i&3)*2+((i>>2)&1);z=1<<q
  if ch in 'bB':b|=z
  elif ch in 'wW':w|=z
  if ch in 'BW':k|=z
 return b,w,k
def qf(s):
 return (ord(s[1])-49)*8+ord(s[0])-97
def rt(b,w,k,y,q,g,pa,cp):
 n=len(pa)
 if n==1:return 0
 X2=Q if y==0 else Z;ix=list(range(n));nn[0]=0;ll[0]=B;aa[0]=False;al=-M-1;be=0
 for i in ix:
  p=pa[i];c=cp[i];f=p[0];t=p[-1];r=not((k>>f)&1) and (X2>>t)&1
  nb,nw,nk=mk(b,w,k,y,f,t,c,r)
  s=-nm(nb,nw,nk,y^1,6,-M-1,-al,1,0 if c else q+1,g+1)
  if aa[0]:break
  if s>al:al=s;be=i
 return be
U=os.environ['MAKEFUN_ENV_URL']
def pt(h,x):
 d=j.dumps(x).encode()
 return j.loads(u.urlopen(U+h,d).read())
def ch(g):
 s=g['position'].split();b,w,k=ps(s[0]);y=s[1]=='w';q=int(s[2]);mv=g['legal_moves'];pa=[];cp=[]
 for v in mv:
  p=[qf(v[i:i+2]) for i in range(0,len(v),2)];pa.append(p);c=0
  for a2,b2 in zip(p,p[1:]):
   if abs(a2-b2)>9:c|=1<<((a2+b2)//2)
  cp.append(c)
 return mv[rt(b,w,k,y,q,g['plies'],pa,cp)]
while True:
 g=pt('/game',{})
 if g['status']=='done':break
 while g['status']=='your_move':
  try:g=pt('/move',{'game':g['game'],'move':ch(g)})
  except:g=pt('/move',{'game':g['game'],'move':g['legal_moves'][0]})
