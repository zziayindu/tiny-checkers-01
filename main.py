import os,json,urllib.request as u
U=os.environ['MAKEFUN_ENV_URL']
KV=200;BD=20000;MA=100000
S=[];J=[];MP=[0]*32;KP=[0]*32
for i in range(32):
 r=i//4;f=2*(i%4)+(r&1);s=[];j=[]
 for dr,df in((1,1),(1,-1),(-1,1),(-1,-1)):
  a=r+dr;b=f+df;c=r+2*dr;d=f+2*df
  s.append(a*4+b//2 if 0<=a<8 and 0<=b<8 and(a+b)%2==0 else-1)
  j.append(c*4+d//2 if 0<=c<8 and 0<=d<8 and(c+d)%2==0 else-1)
 S.append(tuple(s));J.append(tuple(j))
 a=[0,2,5,9,14,20,27,0][r]
 if 2<=r<=5 and 2<=f<=5:a+=4
 if f==0 or f==7:a-=2
 if r==0:a+=6 if f in(2,6) else 3 if f==4 else 0
 MP[i]=a;e=min(f,7-f)+min(r,7-r);KP[i]=4*e-8
def jn(s,them,K,sd,occ,path,caps,out):
 kg=(K>>s)&1;ds=(0,1,2,3) if kg else((0,1) if sd==0 else(2,3));any=0
 for d in ds:
  mid=S[s][d];land=J[s][d]
  if mid<0 or land<0:continue
  if(them>>mid)&1 and not(occ>>land)&1:
   any=1
   if not kg and land//4==7-7*sd:
    out.append((path+(land,),caps|(1<<mid),True))
   else:jn(land,them&~(1<<mid),K,sd,occ&~(1<<mid),path+(land,),caps|(1<<mid),out)
 if not any and caps:out.append((path,caps,False))
def gen(B,W,K,sd):
 us=B if sd==0 else W;them=W if sd==0 else B;occ=B|W;out=[];m=us
 while m:
  l=m&-m;s=l.bit_length()-1;m^=l
  jn(s,them,K,sd,occ&~(1<<s),(s,),0,out)
 if out:
  seen=set();res=[]
  for mv in out:
   k=(mv[0][-1],mv[1])
   if k not in seen:seen.add(k);res.append(mv)
  return res
 m=us
 while m:
  l=m&-m;s=l.bit_length()-1;m^=l
  kg=(K>>s)&1;ds=(0,1,2,3) if kg else((0,1) if sd==0 else(2,3))
  for d in ds:
   t=S[s][d]
   if t>=0 and not(occ>>t)&1:
    out.append(((s,t),0,not kg and t//4==7-7*sd))
 return out
def app(B,W,K,sd,mv):
 p,c,cr=mv;f=p[0];t=p[-1];x=1<<f|1<<t
 if sd==0:B^=x;W&=~c
 else:W^=x;B&=~c
 K&=~c
 if(K>>f)&1:K^=x
 elif cr:K|=1<<t
 return B,W,K
def ev(B,W,K):
 mat=0;pos=0;b=B
 while b:
  l=b&-b;i=l.bit_length()-1;b^=l
  if(K>>i)&1:mat+=KV;pos+=KP[i]
  else:mat+=100;pos+=MP[i]
 b=W
 while b:
  l=b&-b;i=l.bit_length()-1;b^=l;j=31-i
  if(K>>i)&1:mat-=KV;pos-=KP[j]
  else:mat-=100;pos-=MP[j]
 n=(B|W).bit_count()
 return mat+pos+mat*(24-n)//96
class A(Exception):pass
N=0;TT={};H=[0]*1024
def vl(mv,K):
 c=mv[1];return c.bit_count()*100+(c&K).bit_count()*100+(50 if mv[2] else 0)
def sr(B,W,K,sd,d,al,be,pl,Q):
 global N;N+=1
 if Q>39:return 0
 if N>=BD:raise A
 mv=gen(B,W,K,sd)
 if not mv:return-MA+pl
 q=d<=0
 if q and not mv[0][1]:return ev(B,W,K) if sd==0 else-ev(B,W,K)
 k=B|W<<32|K<<64|sd<<96|Q<<97;e=TT.get(k);tm=None
 if e and e[0]>=d:
  if e[1]==0:return e[2]
  if e[1]==1 and e[2]>=be:return e[2]
  if e[1]==2 and e[2]<=al:return e[2]
  tm=e[3]
 mv.sort(key=lambda m:(0 if tm and m[0]==tm else 1,-vl(m,K),-H[m[0][0]*32+m[0][-1]]))
 a0=al;bs=None
 for m in mv:
  b,w,k2=app(B,W,K,sd,m)
  sc=-sr(b,w,k2,1-sd,d-1,-be,-al,pl+1,(Q+1)*(m[1]==0))
  if sc>=be:
   h=m[0][0]*32+m[0][-1];H[h]+=d*d
   TT[k]=(d,1,be,m[0])
   return be
  if sc>al:al=sc;bs=m[0]
 TT[k]=(d,0 if al>a0 else 2,al,bs)
 return al
def best(B,W,K,sd,Q):
 global N
 mv=gen(B,W,K,sd)
 if len(mv)==1:return mv[0]
 if len(TT)>300000:TT.clear()
 N=0;bm=mv[0];d=1
 try:
  while d<=24:
   mv.sort(key=lambda m:(0 if m==bm else 1,-vl(m,K),-H[m[0][0]*32+m[0][-1]]))
   al=-MA-1;be=MA+1;bb=bm
   for m in mv:
    b,w,k=app(B,W,K,sd,m)
    sc=-sr(b,w,k,1-sd,d-1,-be,-al,1,(Q+1)*(m[1]==0))
    if sc>al:al=sc;bb=m
   bm=bb;d+=1
 except A:pass
 return bm
def parse(p):
 B=0;W=0;K=0
 for i,ch in enumerate(p[:32]):
  if ch=='b':B|=1<<i
  elif ch=='B':B|=1<<i;K|=1<<i
  elif ch=='w':W|=1<<i
  elif ch=='W':W|=1<<i;K|=1<<i
 return B,W,K,0 if p[33]=='b' else 1,int(p[35:])
def post(p,o):
 r=u.Request(U+p,data=json.dumps(o).encode(),headers={'Content-Type':'application/json'})
 with u.urlopen(r) as x:return json.load(x)
while(g:=post('/game',{})).get('status')!='done':
 while g.get('status')=='your_move':
  try:ms=''.join(chr(97+2*(s%4)+((s//4)&1))+str(s//4+1) for s in best(*parse(g['position']))[0])
  except Exception:ms=g['legal_moves'][0]
  try:g=post('/move',{'game':g['game'],'move':ms})
  except Exception:
   try:g=post('/move',{'game':g['game'],'move':g['legal_moves'][0]})
   except Exception:g=post('/resign',{'game':g['game']})
