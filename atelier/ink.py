from director import *
import engine.core as ec
P=(.955,.913,.828);N=(.061,.053,.049);A=(1.17,.286,.061);V=(.821,.188,.038)
ash=(.681,.65,.603);brass=(.83,.6,.34)
def paint(c,m):
 return tuple(x*m for x in c)
def punch(u):
 v=sat(u)
 return 1-(1-v)**4
def pin(a,x,y,txt,dy=0,co=A,alpha=1,scale=1):
 a.text(txt,x,y+dy,25*scale,co,'mono',alpha=alpha,track=2.2)
def setting(a):
 a.light=a.s in (4,7,9,25,28,29,30,31,41,45,48,51,54,58,62,66,70,82,84,85,87) or a.s==61 and a.t>=149.12
 a.ink,a.acc,a.aux=(N,V,(.285,.233,.183)) if a.light else (P,A,(.84,.811,.761))
 a.ly=(960,1013,.5)
 a.step=(a.t*60-cuts[a.s-1])/60
 a.rem=(cuts[a.s]-a.t*60)/60
 a.xp=(1.,.5,.5,0.)
def kinetic(a,txt,x,y,h,c=None,face='display',align=0,delay=0,duration=.27,interval=.035,track=0,mw=1700,mode=1,clock=None,alpha=1):
 if not txt:return
 txt=str(txt);c=a.ink if c is None else c
 tm=(a.step if clock is None else clock)-delay
 res=112 if h<60 else 160 if h<115 else 224
 glyphs,w=a.layout(txt,face,res)
 h=min(h,(mw-track*(len(txt)-1))/w)
 pen=x-align*(h*w+track*(len(txt)-1))
 for i,(ch,g) in enumerate(zip(txt,glyphs)):
  advance=g[0]*h;v=(tm-i*interval)/duration
  if v>=0 and not ch.isspace():
   e=1-punch(v);yy=y+e*h*(.39 if mode==1 else -.22);xx=pen+advance*.5
   scale=1.-(.17 if mode==1 else -.18)*e
   a.text(ch,xx+e*(i-len(txt)*.5)*h*.072,yy,h*scale,c,face,.5,alpha*ease(0,.52,v))
  pen+=advance+track
def idline(a,x,y,age=None,scale=1,logo=True,date=None):
 row=a.row
 if age is None:age=a.step
 f=punch((age+.04)/.23)
 brand=row['brand'].lower()
 if brand and logo:
  a.image(brand,x+17*scale,y,36*scale,36*scale,a.acc,f)
  x+=52*scale
 pin(a,x,y,date or row['date'],0,a.acc,f,scale)
def words(a,x,y,title=None,info=None,h=75,w=735,tm=None,spacing=41,date=True):
 if tm is None:tm=a.step
 if date:idline(a,x,y-h*.59-51,tm)
 title=a.row['title'] if title==None else title
 info=a.row['caption'] if info==None else info
 kinetic(a,title,x-3,y,h,mw=w,clock=tm,interval=min(.029,.16/max(1,len(title))))
 for i,txt in enumerate(info.splitlines()):
  f=punch((tm-.114-i*.071)/.24)
  a.text(txt,x,y+h*.56+40+i*spacing+13*(1-f),29,a.aux,'sc',alpha=f,track=.72,mw=w)
def details(a,lines,x,y,w=710,sz=30):
 for i,txt in enumerate(lines.splitlines()):
  f=punch((a.step-.102-i*.06)/.26)
  a.text(txt,x,y+i*(sz+12)+16*(1-f),sz,a.ink,'sc',alpha=f,track=1,mw=w)
def inscription(a):
 s=a.s;t=a.t
 if a.row['label'] and s!=91 and (s!=42 or a.t>=90.51):
  a.text(a.row['label'],1825,956 if s==42 else 81,21,a.acc,'mono',1,.93,.81)
 for _,_,start,end,txt,_,who,*_ in quotes:
  if start<=t<end:
   f=ease(0,.251,t-start)*ease(0,.169,end-t)
   lines=txt.replace('；此后','；\n此后').splitlines()
   for j,v in enumerate(lines):
    a.text(v,96,126+j*56,40,a.ink,'sc',alpha=f,mw=1420,track=.84)
   a.text(who,98,135+56*len(lines),23,a.acc,'it' if ord(who[0])<128 else 'sc',alpha=f,track=1.16)
 if not a.caption_pass:verse_flow(a,*a.ly)
def verse_flow(a,x,y,align):
 # Same origins for both languages. Numeric onsets come directly from sheet 5.
 t=a.t
 for _,b,e,ja,l,r,cn,*rest in lyrics:
  if l<=t<r:
   f=ease(0,.102,t-l)*ease(0,.078,r-t)
   a.text(cn,x,y+6*(1-f),33,a.ink,'sc',align,f,3.2)
  if b<=t<e:
   it=iter(rest[-1]);gl,w=a.layout(ja,'jp',112);sz=26;tr=2.4
   pen=x-(w*sz+(len(ja)-1)*tr)*align
   f=ease(0,.075,t-b)*ease(0,.069,e-t)
   for j,(ch,g) in enumerate(zip(ja,gl)):
    wd=g[0]*sz
    if not ch.isspace():
     dt=t-next(it,b)
     active=ease(-.038,.041,dt)
     flick=math.exp(-(dt/.079)**2)
     co=tuple(lerp(aa,bb,active) for aa,bb in zip(a.aux,a.acc))
     a.text(ch,pen+wd*.5,y-47-4.3*flick,sz+2.19*flick,co,'jp',.5,f)
    pen+=wd+tr
def mark(a,p,r,co=None,v=1,ang=0):
 if co is None:co=a.acc
 x,y=p
 a.ring(x,y,r,co,1.32,v)
 for k in range(4):
  b=k*pi*.5+ang
  a.line(x+(r-8)*cos(b),y+(r-8)*sin(b),x+(r+12)*cos(b),y+(r+12)*sin(b),co,1.42,v)
def typein(a,txt,x,y,sz,age,speed,col,face='sans',cursor=True):
 count=max(0,min(len(txt),int(age*speed)))
 a.text(txt,x,y,sz,col,face,limit=count)
 if cursor and age>=0 and (count<len(txt) or age%.6<.32):
  ww=a.layout(txt[:count],face,112 if sz<60 else 160)[1]*sz if count else 0
  a.rect(x+ww+6,y,3,sz*1.12,a.acc)
def sheet(a,x,y,w,h,rot=0,col=None,edge=True):
 r=rz(rot)
 for i in range(8,0,-1):
  a.rect(x+i*2.36,y+i*3.95,w+i*2.3,h+i*2.1,N,.043,6,rot)
 plane(a,(x,y,0),w,h,r,col or (.989,.958,.876))
 if edge:poly(a,(x,y,0),w-39,h-39,r,(.309,.254,.192),.72,1)
def hair(a,x,y,w,c=None,alpha=.67):
 a.line(x,y,x+w,y,c or a.ink,1.5,alpha)
def labelcurve(a,txt,cx,cy,rad,start,end,size,col,tm=2):
 for i,ch in enumerate(txt):
  b=lerp(start,end,i/max(1,len(txt)-1));f=punch((tm-i*.03)/.19)
  a.text(ch,cx+rad*cos(b),cy+rad*sin(b),size,col,'display',.5,f,rot=rz(b+pi/2))


from contextlib import contextmanager
@contextmanager
def compose(a,origin=(960,540,0),orient=None,target=None,alpha=1):
 # This transform includes batches separated by a change of paper or type atlas.
 a.flush()
 fn=a.flush
 def placed():
  if a.n:
   group=a.arr[:a.n]
   if orient is not None:
    pos=group[:,0:3];ends=group[:,3:6];side=group[:,6:9]
    isline=group[:,17]==3
    pos[:]=(pos-origin)@orient.T+target
    ends[isline]=(ends[isline]-origin)@orient.T+target
    ends[~isline]=ends[~isline]@orient.T
    side[~isline]=side[~isline]@orient.T
   group[:,12]*=alpha
  fn()
 a.flush=placed
 try:yield
 finally:
  placed()
  a.flush=fn


def instant(a):
 # A number changes once per delivered video frame. Optical geometry still integrates over the shutter.
 start=cuts[a.s-1];end=cuts[a.s];i=min(end-1,max(a.index,start))
 return (i-start)/(end-start),max(0,i/60-a.row['start'])
def counter(a,txt,x,y,size,co,align=0,track=0,alpha=1,reference=None):
 # Use measured advances at the resting value so commas and decimal points stay still while counting.
 if reference is None:reference=txt
 if len(txt)>len(reference):reference=txt
 txt=txt.rjust(len(reference))
 glyphs,width=a.layout(reference,'en',112 if size<60 else 160 if size<115 else 224)
 pen=x-(width*size+track*(len(reference)-1))*align
 for ch,g in zip(txt,glyphs):
  if not ch.isspace():a.text(ch,pen+size*g[0]*.5,y,size,co,'en',.5,alpha)
  pen+=g[0]*size+track
