"""Original stage studies, restaged around the three concrete questions in the solo."""
from .studies.research import *
from .house import reveal
from .refine import border

def prime(a,t):
    # The slit between the two reports becomes the critical line. Dial and
    # numerator refer to the same bound, not a percentage of sampled stars.
    f=fade(t,176.56,182.602,.414,.389)
    a.words('黎曼临界线',88,198,89,176.633,t,P,'display',f,1.2,.32,.043,36)
    a.words('零点下界突破',88,309,88,176.922,t,P,'display',f,1.2,.31,.031,29)
    reveal(a,'研究版 Claude 提高了简单零点的比例下界',95,445,32,177.36,t,GOLD,'sc',f,tracking=.12)
    v=ease(178.97,179.695,t)
    h=f*ease(177.65,178.09,t)
    a.text('41.7%',92,658-96*v,151-107*v,GOLD,'body500',alpha=h,track=-3+3*v)
    v=ease(179.421,179.937,t)
    if v:
        a.line(264,565,264+332*v,565,EM,2.6,v*h)
        a.line(264+332*v,565,248+332*v,553,EM,2.6,v*h)
        a.line(264+332*v,565,248+332*v,577,EM,2.6,v*h)
    a.words('67.25%',82,711,162,179.3,t,EM,'display',f,-5.3,.329,.045,54.)
    # The calibrated sweep passes two thirds. A brass notch stops on 67.25.
    for i in range(101):
        theta=i*.02*pi
        dx,dy=sin(theta),-cos(theta)
        rad=432-12*(i%10==0)
        m=41.7+25.55*ease(179.04,179.78,t)
        a.line(1212+rad*dx,499+rad*dy,1212+441*dx,499+441*dy,EM if i<=m else GOLD,2.4 if i<=m else 1.5,h*(.96 if i<=m else .42))
    ang=np.linspace(0,m*.02*pi,210)
    arc=vec(1212+409*np.sin(ang),499-409*np.cos(ang))
    a.path(arc,EM,4.3,h)
    a.sparks(arc[-1],82.,EM,h*.67)
    a.sparks(arc[-1],10.,P,h,1)
    dots=np.arange(1,256,dtype='f')
    primes=np.array([v>=2 and all(v%d for d in range(2,int(v**.5)+1)) for v in range(1,256)])
    f0=ease(176.604,177.268,t)*(1-ease(179.26,180.43,t))
    separate=ease(177.516,179.019,t)
    s=ease(178.417,180.183,t)
    scan=1.-np.clip((dots-1.-(t-176.64)*183)/13.,0.,1.)
    scale=1.+.13*s
    phi=(dots-1)*.335+s*2.8
    r=76.+1.13*dots
    x=((dots-1)%17-8.)*39.*(1.-s)+s*r*np.cos(phi)
    y=(np.floor((dots-1)/17)-7.)*39.*(1.-s)+s*r*np.sin(phi)
    p=vec(1212+x*scale,499+y*scale,np.cos(phi)*258*s)
    lum=f0*scan*np.clip((390.-np.hypot(x,y))*.041+s*2.,0.,1.)*np.where(primes,1.,1.-separate*.97)
    a.sparks(p,np.where(primes,54.,38.),np.where(primes[:,None],HOT,GOLD),lum*.49)
    to_light=ease(178.463,179.11,t)
    a.sparks(p,5.5,HOT,lum*to_light,1)
    for j in range(len(p)):
        if lum[j]<.01:continue
        a.text(str(j+1),p[j,0],p[j,1],(18.8+2.13*separate*primes[j])*(1.-.52*s),HOT if primes[j] and separate>.24 else P,'en',.5,lum[j]*(1.-to_light),z=p[j,2])
    g=fade(t,179.163,182.822,.65,.46)
    constellation(a,t,g,t-179.,.967*ease(179.753,182.085,t))
    k=fade(t,179.891,182.573,.379,.245)
    reveal(a,'Re(s) = ½',1281,502,36,181.13,t,P,'body500',k)
    z=ease(180.422,181.877,t)
    if z>0:
        for sign in (-1,1):
            xx=1212+sign*(273*(1.-z)+14.)
            a.line(xx,157,xx,841,GOLD,1.71,k*.56)
            for m in range(10):a.line(xx,175+m*72,xx+sign*(13 if m%3 else 25),175+m*72,GOLD,1.8,.74*k)
def currents(a,t):
    f=fade(t,182.357,188.029,.495,.363)
    g=ease(182.353,183.168,t)
    reveal(a,'GPT-6',98,137,46,182.489,t,GOLD,'display',f,tracking=1.9)
    a.words('Astra',81,278,166,182.439,t,P,'en',f,-5.7,.394,.042,37.)
    a.words('持续施加外力时，三维流体',96,471,48,182.969,t,P,'body500',f,1.1,.278,.026)
    a.words('可在有限时间内',94,592,69,183.762,t,EM,'display',f,.45)
    a.words('出现奇点',94,681,69,184.021,t,EM,'display',f,.45)
    reveal(a,'约 1 万个智能体耗时 88 小时完成证明',99,811,32,184.925,t,GOLD,'body500',f)
    a.line(98,394,98+442*g,394,EM,2.3,f)
    b=1-ease(183.083,183.862,t)
    if b:
        x=1212-693*g;y=487-301*g-156*sin(g*pi)
        a.flare(x,y,311,EM,.97*b)
        a.sparks(vec([x],[y]),12,P,b,1)
        for j in range(4):
            u=g*1.571+j*pi*.5
            a.line(x,y,x+cos(u)*51*b,y+sin(u)*51*b,P,2.13,b)
    x=seed[:,0];dt=t-182.
    phase=(dt*.27+x)%1.
    rad=391.*(1.-phase)**.71
    ang=seed[:,1]*pi*2.+dt*1.041+5.*phase**3
    p=vec(1213+rad*np.cos(ang),493+rad*np.sin(ang),123.*np.sin(ang))
    w=f*np.sin(phase*pi)*(.22+seed[:,3]*.58)
    a.sparks(p,1.5+seed[:,2]*2.8,P,w,1)
    a.sparks(p,28.,GOLD,w*.27)
    # One tracer straightens into the entrance to the maze.
    s=ease(187.187,188.33,t)
    v=np.linspace(0,1,167)
    r=296.*(1.-v)**1.4
    aa=dt*1.36+9.*v
    line=vec(1212+r*np.sin(aa),500+r*np.cos(aa))*(1.-s)+s*vec(1212,1025-184*v)
    power=fade(t,186.858,188.962,.395,.34)
    a.path(line,HOT,2.64,power);a.sparks(line[-1],110,HOT,.89*power)

def maze(a,t):
    g=fade(t,187.666,193.756,.619,.397)
    tip=ease(192.198,193.801,t)
    tilt=.741-.596*ease(187.71,191.24,t)+1.214*tip
    r=rx(tilt)@rz(-.37*(1.-ease(187.736,191.102,t)))
    pitch=46.5+5.97*(1.-ease(187.77,190.81,t))+9*tip+37*tip**3
    o=vec(1212-251*tip,499+199*tip,-214*tip)
    def world(pos,h=0):
        v=(pos-7.)*pitch
        return o+vec(v[...,0],v[...,1],h)@r.T
    c=world(walls[:,:2])
    phase=np.clip((t-187.58)*1.98-.061*(14.-walls[:,1]),0.,1.)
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
    reveal(a,'Claude',91,156,86,188.015,t,GOLD,'en',f)
    a.words('指数时间假说',89,314,83,188.23,t,P,'display',f,1.3,.264,.03,30)
    a.words('被反驳',88,437,110,188.682,t,EM,'display',f,2.2,.31,.056,45)
    reveal(a,'3-SAT 有了亚指数时间算法',95,629,44,189.31,t,P,'body500',f,tracking=.4)
    reveal(a,'论文与 Lean 4 形式化证明开源',97,738,34,190.875,t,GOLD,'body500',f)
    a.line(98,550,98+476*check,550,EM,2.4,f)
ivory=(1.,.91,.781)
def draw(a,t):
    if t<182.85:prime(a,t)
    if 182.3<t<189.:currents(a,t)
    if t>187.571:maze(a,t)
