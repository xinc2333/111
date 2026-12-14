"""From a row of lamps to primes, observed zeros, and a navigable labyrinth."""
from ..reels import *
from math import sin,cos,pi
import random
from collections import deque
HOT=(1.43,.392,.098)
zs=np.loadtxt('assets/zeros.txt',max_rows=820,dtype='f')
rng=np.random.default_rng(1859)
seed=rng.uniform(0.,1.,(len(zs),5)).astype('f')
def constellation(a,t,alpha,motion,twist):
    # Each orbit has a projected distance from the origin given by one
    # successive positive imaginary part in the local table.
    k=seed
    phi=k[:,0]*6.283+motion*.713
    az=phi+(zs*.0054)*(1.2+.8*twist)
    rad=(.36+.64*k[:,1])*np.sqrt(zs/zs[-1])*460.
    x=rad*np.cos(az)
    y=rad*np.sin(az)
    w=(k[:,3]-.5)*412
    v=vec(x,y,w)@(ry(.31+.17*motion)@rx(.35+.27*sin(motion))).T
    b=motion*78.
    height=(zs*817./zs[-1]-b)%817-403
    spin=twist*(.55+rad/157.)
    pitch=rad*(1.-twist)*.58+1.
    theta=phi+spin+motion*2.
    pos=vec(1212,499)+(1.-twist)*v+twist*vec(pitch*np.cos(theta),height,pitch*np.sin(theta))
    lum=(.19+.81*(.5+.5*np.cos(phi*5.19+motion*4.39))**4)*alpha
    lum*=np.clip((412.-np.abs(pos[:,1]-499))/46.,0,1)
    shade=np.where((seed[:,4]>.21)[:,None],P,HOT)
    a.sparks(pos,2.+k[:,1]*4.,shade,lum,1)
    a.sparks(pos,16.+42.*k[:,2],shade,.36*lum)
    for i in range(6):
        s=np.linspace(0,2*pi,200)
        rad=377.-i*37.
        r=rx(1.38-.4*np.sin(i+t*.694))@rz(.44*i)
        v=vec(rad*np.sin(s),rad*np.cos(s),0)@(rz(.72*i+motion*.46)@r).T
        a.path(vec(1212,499)+v,GOLD if i%2 else HOT,1.14,alpha*(1.-twist)*.36)

def prime(a,t):
    f=fade(t,176.56,180.27,.35,.48)
    a.words('素数之间',97,223,81,176.722,t,P,'display',f,3.)
    a.words('隔着多少个数？',99,328,42,177.009,t,EM,'sc',f,2.)
    a.text('2   3   5   7   11',97,584,62,P,'en',alpha=f*ease(176.89,177.42,t))
    dots=np.arange(1,260,dtype='f')
    primes=np.array([v>=2 and all(v%d for d in range(2,int(v**.5)+1)) for v in range(1,260)])
    f0=ease(176.604,177.268,t)*(1-ease(179.26,180.43,t))
    separate=ease(177.516,179.019,t)
    s=ease(178.154,180.315,t)
    reveal=1.-np.clip((dots-1.-(t-176.64)*128)/13.,0.,1.)
    scale=1.+.13*s
    phi=(dots-1)*.335+s*2.8
    r=76.+1.13*dots
    x=((dots-1)%17-8.)*48.*(1.-s)+s*r*np.cos(phi)
    y=(np.floor((dots-1)/17)-7.)*49.*(1.-s)+s*r*np.sin(phi)
    p=vec(1212+x*scale,499+y*scale,np.cos(phi)*258*s)
    lum=f0*reveal*np.where(primes,1.,1.-separate*.97)
    a.sparks(p,np.where(primes,54.,38.),np.where(primes[:,None],HOT,GOLD),lum*.49)
    to_light=ease(178.417,178.844,t)
    a.sparks(p,5.5,HOT,lum*to_light,1)
    for j in range(len(p)):
        if lum[j]<.01:continue
        a.text(str(j+1),p[j,0],p[j,1],(23.+5.*separate*primes[j])*(1.-.52*s),HOT if primes[j] and separate>.24 else P,'en',.5,lum[j]*(1.-to_light),z=p[j,2])
    g=fade(t,179.163,182.822,.65,.46)
    constellation(a,t,g,t-179.,.967*ease(179.388,182.371,t))
    a.label('黎曼猜想','零点的分布',180.096,182.664,t,249,81)
    a.words('它们都在同一条线上吗？',98,587,42,180.345,t,P,'sc',fade(t,180.36,182.666),1.2,.246,.016)

def currents(a,t):
    f=fade(t,182.412,188.029,.537,.336)
    a.words('Astra',90,251,141,182.44,t,P,'en',f,-2.)
    a.words('给水流一次持续的推力',99,387,39,182.726,t,EM,'sc',f,1.34)
    a.words('旋涡会怎样变化？',97,571,48,184.663,t,P,'sc',f,1.41)
    a.text('Navier–Stokes',99,685,32,GOLD,'it',alpha=fade(t,185.204,187.817),track=1.03)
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

def labyrinth(N=15):
    # A spanning tree with an entrance and exit on opposite sides. Search
    # and verification visit only cells actually connected in this graph.
    rd=random.Random(373)
    origin=(N//2,N-1);goal=(N//2,0)
    grid={origin:[]}
    stack=[origin]
    while stack:
        u=stack[-1];x,y=u
        opts=[w for w in ((x-1,y),(x,y-1),(x+1,y),(x,y+1)) if min(w)>=0 and max(w)<N and w not in grid]
        if not opts:stack.pop();continue
        v=rd.choice(opts);stack.append(v)
        grid[u].append(v);grid[v]=[u]
    walls=[]
    for (x,y),near in grid.items():
        if (x-1,y) not in near:walls.append([x-.5,y,.068,1.089])
        if (x,y-1) not in near and (x,y)!=goal:walls.append([x,y-.5,1.089,.068])
        if x==N-1:walls.append([x+.5,y,.068,1.089])
        if y==N-1 and (x,y)!=origin:walls.append([x,y+.5,1.089,.068])
    queue=deque([origin]);history={origin:[origin]};walk=[]
    while queue:
        u=queue.popleft()
        if u==goal:break
        for v in grid[u]:
            if v not in history:
                history[v]=history[u]+[v];queue.append(v);walk.append((u,v))
    return np.array(walls,'f'),np.array(walk,'f'),np.array(history[goal],'f')
walls,walk,route=labyrinth()
def maze(a,t):
    g=fade(t,187.666,193.788,.619,.291)
    tip=ease(192.198,193.801,t)
    tilt=.333*(1.-ease(187.71,189.24,t))+1.34*tip
    r=rx(tilt)@rz(-.176*(1.-ease(187.736,189.362,t)))
    pitch=46.5+9*tip+37*tip**3
    o=vec(1212-251*tip,499+199*tip,-214*tip)
    def world(pos,h=0):
        v=(pos-7.)*pitch
        return o+vec(v[...,0],v[...,1],h)@r.T
    c=world(walls[:,:2])
    phase=np.clip((t-187.58)*1.98-.061*(14.-walls[:,1]),0.,1.)
    height=phase*(5.1+min(59.,136.*tip)+493.*tip**3*(np.abs(walls[:,0]-7)>=6.))
    col=np.array(GOLD)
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
    f=fade(t,188.21,193.214,.33,.37)
    a.words('找到一条路',96,238,78,188.194,t,P,'display',f,2.9)
    a.words('要试多少次？',99,350,39,188.59,t,EM,'sc',f,2.)
    a.words('沿着答案走一遍',97,545,59,190.961,t,P,'sc',f,1.23,.31,.024)
    a.words('却可以很快。',99,639,42,191.412,t,EM,'sc',f,1.15)
    a.text('ETH',99,801,25,GOLD,'en',alpha=f*.81,track=3.)
    a.text('指数时间假说',201,801,24,GOLD,'sc',alpha=f*.81,track=2)
ivory=(1.,.91,.781)
def draw(a,t):
    if t<182.85:prime(a,t)
    if 182.3<t<189.:currents(a,t)
    if t>187.571:maze(a,t)
