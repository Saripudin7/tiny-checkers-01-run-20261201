import os,json,urllib.request
U=os.environ.get('MAKEFUN_ENV_URL','http://127.0.0.1:8080')
def P(p,d):
 q=urllib.request.Request(U+p,data=json.dumps(d).encode(),headers={'Content-Type':'application/json'})
 with urllib.request.urlopen(q) as r:return json.load(r)
N=[0];T={};C=12000;M=100000;G=[0]
S=['%s%d'%(chr(97+2*(i%4)+(i//4&1)),i//4+1) for i in range(32)]
J=[];W=[]
for i in range(32):
 r=i//4;f=2*(i%4)+(r&1);a=[];b=[]
 for dr,df in((1,1),(1,-1),(-1,1),(-1,-1)):
  x,y=r+dr,f+df
  if 0<=x<8 and 0<=y<8:b.append((x*4+(y-(x&1))//2,dr))
  x,y=r+2*dr,f+2*df
  if 0<=x<8 and 0<=y<8:a.append(((r+dr)*4+((f+df)-((r+dr)&1))//2,x*4+(y-(x&1))//2,dr))
 J.append(a);W.append(b)
def I(f,r):return r*4+(f-(r&1))//2
def D(b,s,i,p,pa,ca,o):
 k=abs(p)==2;w=1 if s>0 else -1;f=0
 for m,l,dr in J[i]:
  if b[m]*s<0 and not b[l] and(k or dr==w):
   f=1;q=b[m];b[m]=0;b[i]=0;b[l]=p
   if p==1 and l>27 or p==-1 and l<4:o.append((pa+(l,),ca+(m,)))
   else:D(b,s,l,p,pa+(l,),ca+(m,),o)
   b[i]=p;b[l]=0;b[m]=q
 if not f and ca:o.append((pa,ca))
def V(b,s):
 c=[];m=[]
 for i,p in enumerate(b):
  if p*s>0:
   o=[];D(b,s,i,p,(i,),(),o);c+=o
   k=abs(p)==2;w=1 if s>0 else -1
   for d,dr in W[i]:
    if not b[d] and(k or dr==w):m.append(((i,d),()))
 return c or m
def A(b,mo):
 pa,ca=mo;p=b[pa[0]];v=[b[c] for c in ca];b[pa[0]]=0
 for c in ca:b[c]=0
 b[pa[-1]]=2 if p==1 and pa[-1]>27 else -2 if p==-1 and pa[-1]<4 else p
 return p,v
def Z(b,mo,p,v):
 pa,ca=mo;b[pa[-1]]=0;b[pa[0]]=p
 for c,x in zip(ca,v):b[c]=x
def E(b,s):
 t=0
 for i,p in enumerate(b):
  if p:
   r=i//4;f=(i%4)*2+(r&1)
   if p==1:v=100+7*r+(4 if 1<f<6 else 0)
   elif p==-1:v=100+7*(7-r)+(4 if 1<f<6 else 0)
   else:v=168+6-abs(2*f-7)-abs(2*r-7)
   t+=v if p>0 else -v
 return t*s
class X(Exception):pass
def Q(b,s,a,be,pl):
 N[0]+=1
 if N[0]>C:raise X
 st=E(b,s)
 if st>=be:return be
 if st>a:a=st
 ms=V(b,s)
 if not ms:return -M+pl
 if not ms[0][1]:return a
 for mo in ms:
  p,v=A(b,mo);sc=-Q(b,-s,-be,-a,pl+1);Z(b,mo,p,v)
  if sc>=be:return be
  if sc>a:a=sc
 return a
def R(b,s,d,a,be,pl):
 N[0]+=1
 if N[0]>C:raise X
 if d<=0:return Q(b,s,a,be,pl)
 k=(bytes([x+2 for x in b]),s);e=T.get(k)
 if e and e[0]>=d:
  if e[2]==0:return e[1]
  if e[2]==1 and e[1]>=be:return e[1]
  if e[2]==2 and e[1]<=a:return e[1]
 ms=V(b,s)
 if not ms:return -M+pl
 ms.sort(key=lambda mo:-(sum(abs(b[c]) for c in mo[1])*10+(20 if(b[mo[0][0]]==1 and mo[0][-1]>27)or(b[mo[0][0]]==-1 and mo[0][-1]<4)else 0)))
 al=a;f=2
 for mo in ms:
  p,v=A(b,mo);sc=-R(b,-s,d-1,-be,-al,pl+1);Z(b,mo,p,v)
  if sc>=be:T[k]=(d,sc,1);return be
  if sc>al:al=sc;f=0
 T[k]=(d,al,f);return al
def H(g):
 if g['game']!=G[0]:G[0]=g['game'];T.clear()
 ps=g['position'].split();b=[0]*32
 for i,ch in enumerate(ps[0]):b[i]={'b':1,'B':2,'w':-1,'W':-2}.get(ch,0)
 s=1 if ps[1]=='b' else -1
 lg=g.get('legal_moves') or []
 if len(lg)<2:return lg[0] if lg else ''
 cs=[]
 for m in lg:
  pa=tuple(I(ord(m[i])-97,int(m[i+1])-1) for i in range(0,len(m),2))
  ca=[]
  for x,y in zip(pa,pa[1:]):
   rx,ry=x//4,y//4;fx=2*(x%4)+(rx&1);fy=2*(y%4)+(ry&1);ca.append(I((fx+fy)//2,(rx+ry)//2))
  cs.append((pa,tuple(ca)))
 N[0]=0;sc={m:0 for m in cs};best=cs[0]
 for d in(2,4,6,8):
  try:
   for mo in sorted(cs,key=lambda m:-sc[m]):
    p,v=A(b,mo);z=-R(b,-s,d-1,-M,M,1);Z(b,mo,p,v);sc[mo]=z
   best=max(cs,key=lambda m:sc[m])
  except X:break
 if int(ps[2])>=28:
  e=E(b,s)
  if e>30 or e<-30:
   for m in cs:
    if m[1]:sc[m]+=25 if e>30 else -25
   best=max(cs,key=lambda m:sc[m])
 return ''.join(S[i] for i in best[0])
def main():
 while 1:
  g=P('/game',{})
  if g.get('status')=='done':return
  while g.get('status')=='your_move':
   mv=H(g)
   try:g=P('/move',{'game':g['game'],'move':mv})
   except Exception:
    g=P('/game',{})
    if g.get('status')=='your_move':
     lm=g.get('legal_moves') or []
     if lm:g=P('/move',{'game':g['game'],'move':lm[0]})
if __name__=='__main__':main()
