import json,os,sys,urllib.request
U=os.environ["MAKEFUN_ENV_URL"]
R=[i//4 for i in range(32)]
F=[(i%4)*2+R[i]%2 for i in range(32)]
MR=[(7-R[s])*4+F[s]//2 for s in range(32)]
def nb(s,dr,df):
 r=R[s]+dr;f=F[s]+df
 return r*4+f//2 if 0<=r<8 and 0<=f<8 and (f+r)%2==0 else -1
D=[(1,-1),(1,1),(-1,-1),(-1,1)]
ST=[[nb(s,a,b) for a,b in D] for s in range(32)]
JM=[[nb(s,2*a,2*b) for a,b in D] for s in range(32)]
PM=[6*R[s]+(4 if 2<=F[s]<=5 else 0)+(3 if R[s]==0 else 0)+(12 if R[s]==6 else 0) for s in range(32)]
PK=[8-abs(F[s]-3)-abs(R[s]-3) for s in range(32)]
TT={}
ND=[0]
CAP=20000
class Ab(Exception): pass
def post(p,b):
 try:
  with urllib.request.urlopen(U+p,json.dumps(b).encode())as r:return json.load(r)
 except Exception as e:sys.exit(p,e)
def parse(p):
 a=p.split();B=[0,0,0,0]
 for i,c in enumerate(a[0]):
  k="bBwW".find(c)
  if k>=0:B[k]|=1<<i
 return B,0 if a[1]=="b" else 1,int(a[2])
def mv(B,sd,pa,cp):
 B=B[:];o=2*sd;s=pa[0];e=pa[-1];k=B[o+1]>>s&1
 B[o]&=~(1<<s);B[o+1]&=~(1<<s)
 for c in cp:B[2-o]&=~(1<<c);B[3-o]&=~(1<<c)
 if k or (e>27 if sd==0 else e<4):B[o+1]|=1<<e
 else:B[o]|=1<<e
 return B
def gen(B,sd,cap=False):
 o=2*sd;om=B[o];ok=B[o+1]
 own=om|ok;out=[]
 def jp(C,s,pa,cp,kg):
  occ=C[0]|C[1]|C[2]|C[3];op=C[2-o]|C[3-o];f=False
  for d in (range(4) if kg else ((0,1) if sd==0 else (2,3))):
   m=ST[s][d];t=JM[s][d]
   if m<0 or t<0 or not (op>>m)&1 or (occ>>t)&1: continue
   cr=(not kg) and (t>=28 if sd==0 else t<4)
   n=mv(C,sd,(s,t),(m,))
   if cr: out.append((pa+(t,),cp+(m,)));f=True
   elif jp(n,t,pa+(t,),cp+(m,),kg): f=True
   else: out.append((pa+(t,),cp+(m,)));f=True
  return f
 b=own
 while b:
  l=b&-b;s=l.bit_length()-1;b^=l;jp(B,s,(s,),(),bool((ok>>s)&1))
 if out or cap: return out
 occ=B[0]|B[1]|B[2]|B[3]
 b=own
 while b:
  l=b&-b;s=l.bit_length()-1;b^=l;kg=(ok>>s)&1
  for d in (range(4) if kg else ((0,1) if sd==0 else (2,3))):
   t=ST[s][d]
   if t>=0 and not (occ>>t)&1: out.append(((s,t),()))
 return out
def ev(B):
 v=0
 for i in range(4):
  b=B[i];w=(100,175,-100,-175)[i];p=(PM,PK,PM,PK)[i]
  while b:
   l=b&-b;s=l.bit_length()-1;b^=l
   v+=w+(p[s] if w>0 else -p[MR[s]])
 return v
def qs(B,sd,al,be,pl,nc,tp):
 ND[0]+=1
 if ND[0]>CAP: raise Ab
 if nc>=40 or tp>=400: return 0
 st=ev(B) if sd==0 else -ev(B)
 st+=8
 if st>60: st-=nc*2
 elif st<-60: st+=nc*2
 if st>=be: return be
 if st>al: al=st
 ms=gen(B,sd)
 if not ms: return -9000+pl
 for m in ms:
  if not m[1]: continue
  v=-qs(mv(B,sd,m[0],m[1]),1-sd,-be,-al,pl+1,0,tp+1)
  if v>al: al=v
  if al>=be: break
 return al
def sr(B,sd,d,al,be,pl,nc,tp):
 ND[0]+=1
 if ND[0]>CAP: raise Ab
 if nc>=40 or tp>=400: return 0
 ms=gen(B,sd)
 if not ms: return -9000+pl
 if d<=0: return qs(B,sd,al,be,pl,nc,tp)
 k=(*B,sd);e=TT.get(k);tm=None
 if e and e[0]>=d:
  tm=e[3]
  if e[2]==0: return e[1]
  if e[2]==1 and e[1]>al: al=e[1]
  elif e[2]==2 and e[1]<be: be=e[1]
  if al>=be: return e[1]
 def ok(m):
  z=m[0][-1];cr=1 if (sd==0 and z>=28 or sd==1 and z<4) else 0
  return (0 if m==tm else 1,-len(m[1]),-cr)
 best=-99999;bm1=None;a0=al
 for m in sorted(ms,key=ok):
  v=-sr(mv(B,sd,m[0],m[1]),1-sd,d-1,-be,-al,pl+1,0 if m[1] else nc+1,tp+1)
  if v>best: best=v;bm1=m
  if v>al: al=v
  if al>=be: break
 TT[k]=(d,best,0 if a0<best<be else 1 if best>=be else 2,bm1)
 return best
def choose(pos,tp):
 B,sd,nc=parse(pos);ms=gen(B,sd)
 def nm(m): return "".join(chr(97+F[s])+str(R[s]+1) for s in m[0])
 if len(ms)==1: return nm(ms[0])
 ND[0]=0
 if len(TT)>99999: TT.clear()
 best=ms[0]
 for d in range(2,13,2):
  try:
   al=-99999;bb=None
   for m in sorted(ms,key=lambda m:(0 if m==best else 1,-len(m[1]))):
    v=-sr(mv(B,sd,m[0],m[1]),1-sd,d-1,-99999,-al,1,0 if m[1] else nc+1,tp+1)
    if v>al: al=v;bb=m
   best=bb
  except Ab: break
 return nm(best)
while True:
 g=post("/game",{})
 if g["status"]=="done": break
 while g["status"]=="your_move":
  g=post("/move",{"game":g["game"],"move":choose(g["position"],g["plies"])})
 print(g["game"],g["outcome"],g["reason"],file=sys.stderr)
print(g["wins"],g["draws"],g["losses"],file=sys.stderr)
