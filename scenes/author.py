"""Anthropic and Claude get four bars, ending on the original question."""
from .reels import *
from atelier.film import quotes
from math import sin,cos,pi
from functools import lru_cache

@lru_cache(None)
def seeds():
    rng=np.random.default_rng(19500314)
    return rng.random((6,560))

def light(a,t):
    # Suspended flecks from the edges of the leaves orbit in a tilted plane.
    if t>47.098:return
    g=fade(t,44.312,47.098,.297,.767)
    k=ease(44.334,45.491,t)
    r,u,v,w,s,d=seeds()
    theta=u*2*pi+(1.-k)*1.714-.393*(t-44.)
    radius=(261+611*r)*(1.42-.421*k)+26*np.sin(v*6.+t*3.)
    p=vec(np.cos(theta)*radius,np.sin(theta)*radius,(w-.61)*371)
    spin=rx(.594*(1.-k)-.165)@ry(.623*(1.-k)+.091)
    position=p@spin.T+vec(960.,469.)
    f=np.clip((radius-312.)/191.,0.,1.)*g*(.052+.748*s**3)*np.clip((904.-position[:,1])/191.,0.,1.)
    a.sparks(position,9+28*d,EM,f*.63)
    a.sparks(position,1.7+4*d,GOLD,f,1)

def draw(a,t):
    light(a,t)
    pop=ease(44.335,44.82,t)
    divide=ease(44.901,45.648,t)
    move=ease(46.113,47.087,t)
    rate=(1.-divide)
    x=960-382*divide-361*move
    y=469-6*divide-145*move
    width=pop*(406-164*divide-95*move)+56*sin(pop*pi)+17*sin(divide*pi)
    angle=-1.351*(1.-pop)+.571*rate+.167*sin(move*pi)
    # Stacked ochre edges under the embossed vermilion mark.
    if width>.2:
        rotation=rz(angle)@ry(1.226*(1.-pop)+.114*sin(move*pi))@rx(.152*rate)
        a.flare(x,y,width*2.28,EM,.228*pop)
        for i in (13,9,6,3):
            a.image('claude',x+i*.21,y+i*.46,width,width,(.393,.121,.042),pop,z=-i,rot=rotation)
        a.image('claude',x,y,width,width,(1.073,.431,.224),pop,rot=rotation)
    if t>=45.006:
        size=208-77*move
        left=x+width*.655
        a.words('Claude',left,y-7,size,45.006,t,P,'en',1.,-6.7+3.33*move,.338,.049,40)
        glow=fade(t,45.378,46.457,.49,.24)+ease(46.859,47.19,t)
        a.text('ANTHROPIC',958-543*move,672-518*move,28-5*move,GOLD,'uiB',.5,glow,10-3*move)
    if t>=46.728:
        a.words('图灵在文中问了什么？',144,524,46,46.728,t,P,'sc',1,1.74,.268,.027,15)
        alpha=ease(47.33,47.93,t)
        a.line(145,597,145+569*alpha,597,GOLD,1.4,.47*alpha)
        a.disc(145+569*alpha,597,3.93,EM,alpha)
        a.words('“'+quotes[0][4].split('“')[1],107,719,68,48.042,t,(1.08,.712,.411),'sc',1,1.93,.267,.056,15)
