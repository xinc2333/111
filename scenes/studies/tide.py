from ..reels import *
import math
random=np.random.default_rng(205292)
air=random.random((178,5)).astype('f')
droplets=random.random((1276,4)).astype('f')
def trans(a,b,t):
    x=np.clip((t-a)/(b-a),0,1)
    return x**3*(10+x*(6*x-15))
def height(x,t):
    # Project the same travelling surface as swell() in sea.glsl.
    age=t-199.44
    return (-.122+.151*trans(199.28,200.92,t)-.172*trans(201.19,203.81,t)
      +(.066*np.sin(6.32*x-2.37*age)+.037*np.cos(11.*x-3.044*age)+.015*np.sin(21.*x+1.14*age))*(1.-trans(204.03,206.02,t)))

def water(a,t):
    age=t-199.44
    f=fade(t,199.98,205.65,.92,.54)
    if f<=0:return
    # The wind is cut at the band's stop, frame 12,318.
    if a.frame_no<F(142):
        xx=2.37*((air[:,0]+age*(.196+.21*air[:,4]))%1.)-1.2
        x=xx[:,None]+(.029+.269*air[:,2:3])*np.linspace(-1,0,16)
        y=-.29-.216*air[:,1:2]+.017*np.sin(x*11.+air[:,0:1]*18.-4.*age)
        curve=vec(960+1080*x,540+1080*y)
        transparency=f*(.19+.56*air[:,3:4])*np.linspace(0,1,15)
        a.lines(curve[:,:-1].reshape(-1,3),curve[:,1:].reshape(-1,3),P,1.35,transparency.ravel())
        a.sparks(curve[:,-1],23,GOLD,.146*f)
    depth=np.linspace(.0,.535,38)[:,None]
    x=np.linspace(-.99,.99,220)[None,:]+.056*np.exp(-depth*5.)*np.cos(6.32*np.linspace(-.99,.99,220)[None,:]-2.37*age)
    y=height(x,t)
    level=-.122+.151*trans(199.28,200.92,t)-.172*trans(201.19,203.81,t)
    y=level+depth+.025+(y-level)*np.exp(-depth*6.2)
    # Wind-driven orbital motion gives way to a single, free eddy.
    ctr=.022+.248*(1.-trans(202.58,205.18,t))
    z=x-ctr;h=y-.023
    r2=z*z+h*h
    angle=trans(201.08,204.41,t)*(.068+.027*(t-203.91))/(r2+.026)
    angle*=trans(.024,.13,depth)
    xx=z*np.cos(angle)-h*np.sin(angle)+ctr
    yy=z*np.sin(angle)+h*np.cos(angle)+.023
    coords=vec(960+1080*xx,540+1080*yy)
    glow=.5+.5*np.cos(48*x-5*age+depth*49.)
    alpha=f*(.16+.6*glow**4)*np.exp(-depth*2.)*(1.-trans(.31,.432,yy))
    alpha*=trans(-.009,.022,yy-height(xx,t))
    color=np.broadcast_to(np.where((np.arange(len(depth))%6==0)[:,None,None],EM,P),(len(depth),219,3)).copy()
    a.lines(coords[:,:-1].reshape(-1,3),coords[:,1:].reshape(-1,3),color.reshape(-1,3),1.34,alpha[:,1:].ravel())
    k=droplets
    x=(k[:,0]-.5)*2.+.021*np.cos(age*3.+k[:,2]*56.)
    y=height(x,t)+((k[:,1]-.071*age)%1.)*.569
    light=f*np.exp(-6.*(y-height(x,t)))*(.21+.69*k[:,3])
    a.sparks(vec(960+1080*x,540+1080*y),1.5+3.6*k[:,2],P,light,1)

def draw(a,t):
    if t<199.4:
        a.label('Genie 4','模拟世界',194.13,197.339,t,215,99,False,'en',-2)
    if 199.98<t<205.65:water(a,t)
