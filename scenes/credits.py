"""Original stage studies, restaged around the three concrete questions in the solo."""
from .studies.research import *
from .house import reveal
from .refine import border

from .undertow import Bound,Tracers,pad,tide

CLAUDE=(1.135,.451,.224)
def author(a,name,x,y,h,f):
    if f<.001:return
    is_cl=name=='Claude'
    a.image('claude' if is_cl else 'openai',x+h*.5,y,h,h,CLAUDE if is_cl else P,f)
    a.text(name,x+h*1.26,y-.015*h,h*.94, P,'en' if is_cl else 'body500',alpha=f,track=-h*.03)

def prime(a,t):
    f=fade(t,176.56,182.281,.414,.286)
    author(a,'Claude',96,166,84,f)
    a.words('黎曼 ζ 函数临界线',89,333,77,176.836,t,P,'display',f,1.1,.29,.029,25)
    a.words('简单零点比例下界提升',92,457,54,177.391,t,GOLD,'body500',f,1.,.33,.026,16)
    h=ease(178.09,178.82,t)
    a.line(95,560,95+552*h,560,EM,2.4,h*f)
    # Alpöge and Furman, arXiv 2608.13637, abstract. Both values are bounds.
    reveal(a,'5/12',91,675,92,178.29,t,P,'en',f,.31)
    a.text('→',334,674,66,GOLD,align=.5,alpha=f*ease(178.9,179.29,t))
    reveal(a,'67.25%',389,675,91,179.19,t,EM,'en',f,.4)
    reveal(a,'Re(s) = ½',95,792,44,179.79,t,P,'en',f*.8)
    dots=np.arange(1,256,dtype='f')
    primes=np.array([v>=2 and all(v%d for d in range(2,int(v**.5)+1)) for v in range(1,256)])
    f0=ease(176.562,176.923,t)*(1-ease(179.26,180.43,t))
    separate=ease(177.516,179.019,t)
    s=ease(178.417,180.183,t)
    scan=1.-np.clip((dots-1.-(t-176.64)*183)/13.,0.,1.)
    scan[primes]=1.
    scale=1.+.13*s
    phi=(dots-1)*.335+s*2.8
    r=76.+1.13*dots
    x=((dots-1)%17-8.)*39.*(1.-s)+s*r*np.cos(phi)
    y=(np.floor((dots-1)/17)-7.)*39.*(1.-s)+s*r*np.sin(phi)
    # Start the primes along the actual hinge. Each one settles onto its
    # own cell before the field unrolls into the astronomical instrument.
    if t<177.75:
        start=176.558+.186*np.abs(y/273.)+.141*dots/255.
        seedtime=np.clip((t-start)/(.431+.217*(252.+x)/564.),0.,1.)
        lift=seedtime*seedtime*(3.-2.*seedtime)
        arc=(43.*np.sin(phi*2.21)+.143*y)*np.sin(pi*lift)
        xx=-252.+lift*(252.+x)
        yy=y+arc
        trail=np.minimum(lift,.107*np.sin(pi*lift))
        scan[primes]=np.minimum(seedtime[primes]*5.,1.)
        shine=scan[primes]*np.sin(seedtime[primes]*pi)
        moving=vec(1212+xx[primes],499+yy[primes])
        before=moving-vec((252.+x[primes])*trail[primes],arc[primes]*.26)
        a.lines(before,moving,GOLD,1.45,shine*.773)
        a.sparks(moving,59.,HOT,shine*.588)
        x=np.where(primes,xx,x)
        y=np.where(primes,yy,y)
    p=vec(1212+x*scale,499+y*scale,np.cos(phi)*258*s)
    lum=f0*scan*np.clip((390.-np.hypot(x,y))*.041+s*2.,0.,1.)*np.where(primes,1.,1.-separate*.97)
    a.sparks(p,np.where(primes,54.,38.),np.where(primes[:,None],HOT,GOLD),lum*.49)
    to_light=ease(178.463,179.11,t)
    a.sparks(p,5.5,HOT,lum*to_light,1)
    a.sparks(p,np.where(primes,10.,5.),np.where(primes[:,None],HOT,P),lum*(1.-to_light),1)
    g=fade(t,179.163,182.3,.65,.19)
    constellation(a,t,g,t-179.,.967*ease(179.753,182.085,t))
    k=fade(t,179.891,182.3,.379,.23)
    z=ease(180.422,181.877,t)
    if z>0:
        for sign in (-1,1):
            xx=1212+sign*(273*(1.-z)+14.)
            a.line(xx,157,xx,841,GOLD,1.71,k*.56)
            for m in range(10):a.line(xx,175+m*72,xx+sign*(13 if m%3 else 25),175+m*72,GOLD,1.8,.74*k)
def currents(a,t):
    f=fade(t,182.306,188.026,.301,.274)
    g=ease(182.353,183.168,t)
    author(a,'OpenAI',96,166,78,f)
    reveal(a,'三维 Navier–Stokes 方程',89,339,61,182.457,t,P,'display',f,.284,width=714)
    a.words('持续施加外力时',92,469,54,183.092,t,P,'body500',f,.7)
    a.line(95,560,95+472*g,560,EM,2.6,f)
    a.words('可在有限时间内',94,652,56,183.826,t,GOLD,'body500',f,.45)
    a.words('出现奇点',90,757,79,184.206,t,EM,'display',f,1.45)
    x=seed[:,0];dt=t-182.
    phase=(dt*.27+x)%1.
    rad=391.*(1.-phase)**.71
    ang=seed[:,1]*pi*2.+dt*1.041+5.*phase**3
    p=vec(1213+168*(1.-g)+rad*np.cos(ang),493+rad*np.sin(ang),123.*np.sin(ang))
    w=f*np.sin(phase*pi)*(.22+seed[:,3]*.58)
    a.sparks(p,1.5+seed[:,2]*2.8,P,w,1)
    a.sparks(p,28.,GOLD,w*.27)

def maze(a,t):
    g=fade(t,188.037,193.756,.302,.397)
    tip=ease(192.198,193.801,t)
    tilt=.741-.596*ease(187.71,191.24,t)+1.214*tip
    r=rx(tilt)@rz(-.37*(1.-ease(187.736,191.102,t)))
    pitch=46.5+5.97*(1.-ease(187.77,190.81,t))+9*tip+37*tip**3
    o=vec(1212-251*tip,499+199*tip,-214*tip)
    def world(pos,h=0):
        v=(pos-7.)*pitch
        return o+vec(v[...,0],v[...,1],h)@r.T
    c=world(walls[:,:2])
    phase=np.clip((t-187.965)*2.54-.053*(14.-walls[:,1]),0.,1.)
    height=phase*(11.4+39.*(1.-ease(188.21,191.1,t))+min(59.,136.*tip)+493.*tip**3*(np.abs(walls[:,0]-7)>=6.))
    col=np.array(GOLD)
    # Raking light across the brass cells before the overhead solution.
    bias=vec(.41,.78,-.13)
    for n in (1.,.42):
        a.many(c+bias*height[:,None]*n*.36,r[:,0]*(walls[:,2:3]+.052)*pitch,r[:,1]*(walls[:,3:4]+.055)*pitch,(.006,.004,.003),g*phase*.79)
    lit=g*phase*(1.-ease(.21,.85,tip)*(np.abs(walls[:,0]-7)<6.))
    height*=1.-ease(.29,.84,tip)*(np.abs(walls[:,0]-7)<6.)
    for axis in [0,1]:
        sign=-1 if axis==0 else 1
        pos=c+sign*r[:,axis]*walls[:,2+axis:3+axis]*pitch*.5+r[:,2]*height[:,None]*.5
        light=.9+.26*np.cos(walls[:,1]*.627+walls[:,0]*.471+t*1.65)
        colors=col*(.6 if axis==0 else .21)*light[:,None]
        a.many(pos,r[:,1-axis]*walls[:,3-axis:4-axis]*pitch,r[:,2]*height[:,None],colors,lit*.83)
        a.lines(pos-r[:,2]*height[:,None]*.5,pos+r[:,2]*height[:,None]*.5,GOLD,1.5,lit*.51)
    a.many(c+r[:,2]*height[:,None],r[:,0]*walls[:,2:3]*pitch,r[:,1]*walls[:,3:4]*pitch,col,lit)
    a.lines(c+r[:,2]*height[:,None]-r[:,0]*walls[:,2:3]*pitch*.5,c+r[:,2]*height[:,None]+r[:,0]*walls[:,2:3]*pitch*.5,P,1.32,lit*.77)
    pct=ease(188.421,191.337,t)
    strength=np.clip(pct*len(walk)-np.arange(len(walk)),0,1)
    paths=world(walk,1.)
    # An independent lamp at the actual entrance, lit before the search starts.
    source=paths[0,0]
    flash=g*(1.-ease(188.59,189.01,t))
    a.sparks(source,98,GOLD,.88*flash)
    a.sparks(source,9.,P,flash,1)
    v=paths[:,0]+(paths[:,1]-paths[:,0])*strength[:,None]
    alpha=(1.-ease(191.431,192.241,t))*g
    a.lines(paths[:,0],v,EM,2.47,strength*alpha)
    a.sparks(v,16.,HOT,np.exp(-np.abs(pct*len(walk)-np.arange(len(walk)))/6.)*alpha)
    check=ease(191.206,192.167,t)
    course=world(route,2.)
    frac=np.clip(check*(len(course)-1)-np.arange(len(course)-1),0,1)
    to=course[:-1]+(course[1:]-course[:-1])*frac[:,None]
    a.lines(course[:-1],to,HOT,5.84,frac*g);a.sparks(to,50.,HOT,.47*frac*g)
    a.sparks(to[min(len(to)-1,int(check*len(to)))],126,ivory,g*.79)
    f=fade(t,188.14,193.139,.33,.42)
    author(a,'Claude',96,166,84,f)
    a.words('指数时间假说',89,314,83,188.23,t,P,'display',f,1.3,.264,.03,30)
    a.words('被反驳',88,437,110,188.682,t,EM,'display',f,2.2,.31,.056,45)
    reveal(a,'提出 3-SAT 亚指数时间算法',95,629,44,189.31,t,P,'body500',f,tracking=.4)
    reveal(a,'论文与 Lean 4 形式化证明公开',97,738,34,190.215,t,GOLD,'body500',f)
    a.line(98,550,98+476*check,550,EM,2.4,f)
ivory=(1.,.91,.781)
def draw(a,t):
    if t<182.3:prime(a,t)
    if 182.3<t<188.05:currents(a,t)
    if t>188.03:maze(a,t)

class Proof(Bound):
    def title(self,s):
        if 182.31<s<187.82:
            if not hasattr(self,'tracers'):self.tracers=Tracers(self)
            self.tracers.draw(s)
        if s<193.83:draw(self,s)
        if 193.1<s<199.44:pad(self,s)
        if s>199.973:tide.water(self,s)
