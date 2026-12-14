from .core import *
rng=np.random.default_rng(1950)
dust=rng.random((18000,4)).astype('f')
def spray(a,x=1130,y=460,r=650,f=1,n=1700,co=G,v=0):
 p=dust[:n];z=(p[:,2]+v)%1;theta=tau*p[:,0]+.04*a.t
 rr=r*np.sqrt(p[:,1])
 a.sparks(vec(x+rr*np.cos(theta),y+rr*np.sin(theta),z*2600-1590),p[:,3]*9+1,co,f*p[:,3]*.7)
def ticks(a,x,y,r,n=240,col=W,alpha=.45,rot=None,ang=0,length=12,z=0):
 j=np.arange(n);b=ang+tau*j/n
 p=vec(np.cos(b),np.sin(b))
 if rot is not None:p=p@rot.T
 org=(x,y,z)
 a.lines(org+p*r,org+p*(r+length*np.where(j%10==0,2.3,np.where(j%5==0,1.4,.62)))[:,None],col,1,alpha)
def reticle(a,x,y,r,f=1,co=G,rot=None,z=0):
 ticks(a,x,y,r,240,co,.55*f,rot,a.t*.067,11,z)
 for i in range(3):
  a.ring(x,y,r-5-i*7,co,1.3,.45*f,rot,z,tau if i==0 else 1.6,i*3.2+a.t*.29)
def frame(a,x,y,w,h,c,al=1,l=1,z=0):
 a.path(vec(np.array([-.5,.5,.5,-.5,-.5])*w+x,np.array([-.5,-.5,.5,.5,-.5])*h+y,z),c,l,al)
def burst(a,x,y,p,c=O,f=1):
 if not 0<=p<1:return
 a.flare(x,y,1020*p+450,c,(1-p)*f);a.ring(x,y,50+700*p,c,2,(1-p)*f)
 a.obj((x,y),(2250,0),(0,12+64*(1-p)),c,(1-p)*f,2)
 a.flash+=.27*(1-p)**4*f
def plane(a,p,w,h,rot,c,alpha=1):
 a.obj(p,w*rot[:,0],h*rot[:,1],c,alpha)
def poly(a,p,w,h,rot,c,alpha=1,th=1):
 q=vec(np.array([-.5,.5,.5,-.5,-.5])*w,np.array([-.5,-.5,.5,.5,-.5])*h)
 a.path(q@rot.T+p,c,th,alpha)
def lock(a):
 s,u,t,d,row=a.s,a.u,a.t,a.d,a.row
 paper=s in (4,28,29,30,31,45,62) or s==61 and t>149.1
 ink,accent,aux=(K,(.74,.227,.038),(.21,.17,.14)) if paper else (W,O,(.88,.864,.804))
 if s in [88,89,90,91,92]:return
 if s not in [13,19,73] and (row['title'] or row['caption']):
  x=96;y=661 if s==20 else 777 if s not in (71,42) else 811
  lines=str(row['caption']).splitlines()
  size=41 if row['quote'] else 48
  if s in [21,22,23,18,25,30,36,47,53,61,62,76,78,80,81]:lines=[]
  if s in [76,80,81]:lines=row['caption'].splitlines()
  if s in (42,72):lines=[]
  if s==23:size=37
  if s in [18,30,36,54,55,76]:size=0
  if s in [77,78,79]:y=233
  if s in [80,81]:x=96;y=747
  if s==71:ink=I;accent=G;aux=I;y=869
  age=max(0,d+.009)
  if s in [11,12,15,16,17]:age=1
  f=ease(-.03,.15,age);y+=14*(1-f)
  if s not in [80,81]:
   mark=row['brand'].lower()
   if mark:a.image(mark,x+17,y-76,35,35,accent,f)
   a.text("" if s==72 else row['date'],x+(50 if mark else 0),y-76,24,accent,'mono',alpha=f,track=2.1)
   if size:
    a.text(row['title'],x,y-15,size,ink,'sc',alpha=f,track=1.2,mw=780)
  for j,line in enumerate(lines):
   a.text(line,x,y+39*j+43,26,aux if j else ink,'sans',alpha=f,mw=811)
  if s in [36]:a.text(row['caption'],x,y+43,27,ink,'sans',alpha=f,mw=800)
 if row['label']:
  a.text(row['label'],1824,1010 if s==42 else 83,19,accent,'mono',1,.73,1)
 for _,_,p,q,quote,_,who,*other in quotes:
  if p<=t<q:
   f=ease(0,.32,t-p)*ease(0,.18,q-t)
   ls=quote.replace('；此后','；\n此后').splitlines()
   for j,line in enumerate(ls):
    a.text(line,96,126+55*j,40,ink,'sc',alpha=f,track=.8,mw=1370)
   a.text(who,97,130+55*len(ls),23,accent,'sc' if ord(who[0])>128 else 'it',alpha=f,track=1.15)
 if s==19 and t<26.899:return
 for _,p,q,jp,l,r,cn,*rest in lyrics:
  if l<=t<r:
   a.text(cn,960,1020,32,ink,'sc',.5,ease(0,.087,t-l)*ease(0,.067,r-t),3)
  if p<=t<q:
   it=iter(rest[-1]);cols=[]
   for ch in jp:
    onset=next(it,p) if not ch.isspace() else p
    z=ease(-.048,.062,t-onset)
    cols.append(tuple(lerp(i,j,z) for i,j in zip(aux,accent)))
   a.text(jp,960,971,26,ink,'jp',.5,ease(0,.063,t-p)*ease(0,.077,q-t),2.2,colors=cols)
