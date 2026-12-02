import json as J,os,urllib.request as U
E=os.environ['MAKEFUN_ENV_URL']
NM=[chr(97+(s&7))+str(s//8+1) for s in range(64)]
S=[[s+a*8+b if 0<=(s>>3)+a<8 and 0<=(s&7)+b<8 else -1 for a,b in((1,-1),(1,1),(-1,-1),(-1,1))] for s in range(64)]
CR=(0xAA00000000000000,0x55)
BT=[1<<s for s in range(64)]
PM=[int(c,36)-2 for c in '12a262a222222221327272422629292582c2c2922d2g2g2ch2i2i2i222222221']
PK=[int(c,36)-7 for c in '1777a747777d7a7477d7g7a77d7j7g7aa7g7j7d77a7g7d7747a7d777747a7771']
MT=100000;ND=0;LM=0;AB=False;TT={};KL=[0]*260;HI=[0]*8192
def ev(b,w,k,s):
 a=0;p=0
 for m,sg in((b,1),(w,-1)):
  while m:
   l=m&-m;t=l.bit_length()-1
   if sg<0:t=63-t
   if k&l:a+=sg*130;p+=sg*PK[t]
   else:a+=sg*100;p+=sg*PM[t]
   m^=l
 c=(b|w).bit_count();v=a+p+int(a*(24-c)/96)
 return v if s==0 else -v
def jp(a0,sq,kg,fi,la,oc,th,tk,cr,out):
 f=False
 for d in range(fi,la+1):
  m=S[sq][d];l=-1 if m<0 else S[m][d]
  if l<0 or oc>>l&1 or not th>>m&1:continue
  f=True;t=tk|BT[m]
  if not kg and cr>>l&1:out.append((a0,l,t))
  else:jp(a0,l,kg,fi,la,oc&~BT[m],th&~BT[m],t,cr,out)
 if not f and tk:out.append((a0,sq,tk))
def gn(b,w,k,s):
 u=b if s==0 else w;t=w if s==0 else b;o=b|w
 c=CR[s];fi=2*s;out=[];m=u
 while m:
  l=m&-m;q=l.bit_length()-1;kg=bool(k&l)
  jp(q,q,kg,0,3,o&~l,t,0,c,out) if kg else jp(q,q,kg,fi,fi+1,o&~l,t,0,c,out)
  m^=l
 if out:return list(dict.fromkeys(out)),True
 m=u
 while m:
  l=m&-m;q=l.bit_length()-1;kg=bool(k&l)
  for d in range(4) if kg else range(fi,fi+2):
   to=S[q][d]
   if to>=0 and not o>>to&1:out.append((q,to,0))
  m^=l
 return out,False
def mk(b,w,k,s,mv):
 f,t,tk=mv;wk=k&BT[f];cn=CR[s]&BT[t] and not wk
 nb,nw=(b^BT[f]|BT[t],w&~tk) if s==0 else (b&~tk,w^BT[f]|BT[t])
 nk=k&~tk
 if wk:nk^=BT[f]|BT[t]
 elif cn:nk|=BT[t]
 return nb,nw,nk,s^1
def se(b,w,k,s,q,d,a,be,p):
 global ND,AB
 ND+=1
 if LM and ND>=LM:AB=True;return 0
 if q>=40:return 0
 mv,cp=gn(b,w,k,s)
 if not mv:return -MT+p
 if d<=0 and not cp:return ev(b,w,k,s)
 if p>=128:return ev(b,w,k,s)
 if d<0:d=0
 ky=(b,w,k,s,q);e=TT.get(ky);tm=e[3] if e else -1
 if e and e[0]>=d and(e[2]==1 or e[2]==2 and e[1]>=be or e[2]==3 and e[1]<=a):return e[1]
 cr=CR[s];k0=KL[p*2];k1=KL[p*2+1];hb=s*4096;sc=[]
 for f,t,c in mv:
  o=f|t<<6;v=1<<30 if o==tm else 0
  if c:v+=(1<<29)+c.bit_count()*8+(c&k).bit_count()*4
  if cr>>t&1 and not k>>f&1:v+=1<<28
  if o==k0 or o==k1:v+=1<<27
  elif not c:v+=min(HI[hb+o],(1<<27)-1)
  sc.append((v,(f,t,c)))
 sc.sort(key=lambda x:-x[0]);a0=a;bs=-MT-1;bm=mv[0]
 for _,m2 in sc:
  v=-se(*mk(b,w,k,s,m2),0 if m2[2] else q+1,d-1,-be,-a,p+1)
  if AB:return 0
  if v>bs:bs,bm=v,m2
  a=max(a,v)
  if a>=be:
   if not m2[2]:
    o=m2[0]|m2[1]<<6
    if KL[p*2]!=o:KL[p*2+1]=KL[p*2];KL[p*2]=o
    HI[hb+o]+=d*d+1
   break
 TT[ky]=(d,bs,1+(bs>=be)+2*(bs<=a0),bm[0]|bm[1]<<6)
 return bs
def pp(po):
 f=po.split();t=f[0];b=w=k=0
 for i,ch in enumerate(t):
  if ch=='.':continue
  sq=(i//4)*8+(i%4)*2+((i//4)%2)
  if ch in 'bB':b|=BT[sq]
  else:w|=BT[sq]
  if ch.isupper():k|=BT[sq]
 return b,w,k,f[1]!='b',int(f[2])
def post(pa,bo):
 q=U.Request(E+pa,data=J.dumps(bo).encode(),headers={'content-type':'application/json'})
 with U.urlopen(q) as r:return J.load(r)
def rl(lg):
 out=[]
 for ms in lg:
  sq=[]
  for a,b in zip(ms[::2],ms[1::2]):sq.append((int(b)-1)*8+ord(a)-97)
  tk=0
  for a,c in zip(sq,sq[1:]):
   if (a+c)%2==0:tk|=BT[(a+c)//2]
  out.append((sq[0],sq[-1],tk,tuple(sq)))
 return out
while 1:
 g=post('/game',{});TT.clear()
 if g['status']=='done':break
 while g['status']=='your_move':
  b,w,k,s,q=pp(g['position']);rm=rl(g['legal_moves'])
  KL=[0]*260;HI=[0]*8192
  if len(rm)==1:mv=rm[0]
  else:
   od=list(rm)
   for d in range(1,65):
    ND=0;LM=0 if d==1 else 9000;AB=False;al=-MT-1;sd=[]
    for m2 in od:
     v=-se(*mk(b,w,k,s,m2[:3]),0 if m2[2] else q+1,d-1,-MT-1,-al,1)
     if AB:break
     sd.append((v,m2));al=max(al,v)
    if AB:break
    sd.sort(key=lambda x:-x[0]);od=[m for _,m in sd]
    if sd[0][0]>=MT-128:break
   mv=od[0]
  g=post('/move',{'game':g['game'],'move':''.join(NM[x] for x in mv[3])})
