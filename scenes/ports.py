"""The two banks of sockets and their pivot in gate coordinates."""
from .deliberation import *

def icon(a,x,y,key,g):
    c=P
    def path(pts,co=c,w=3.7):
        q=np.array(pts)
        a.path(vec(x+q[:,0],y+q[:,1]),co,w,g)
        a.sparks(vec(x+q[:,0],y+q[:,1]),w,co,g,1)
    def rect(X,Y,w,h,r):
        a.rect(x+X,y+Y,w,h,c,g,r)
        a.rect(x+X,y+Y,w-7.,h-7.,(.122,.086,.065),g,r-2)
    if key<5:
        if key==0:
            rect(0,-3,54,39,8)
            path([(0,16),(0,24)]);path([(-13,24),(13,24)])
        elif key==1:
            rect(0,0,32,53,7);path([(-4,19),(4,19)])
        elif key==2:
            rect(0,-3,53,38,11)
            path([(-9,14),(-14,25),(7,14)])
            for j in (-1,0,1):a.disc(x+11*j,y-4,2.9,P,g)
        elif key==3:
            rect(0,-1,54,43,6)
            path([(-19,-9),(-8,0),(-19,9)])
            path([(-3,10),(14,10)])
        else:
            for j,r in enumerate([10,17,24,13,7]):
                a.rect(x-22+j*11,y,5,r*2,c,g,2.4)
    elif key==5:
        rect(0,0,56,39,6)
        path([(-26,-16),(-1,3),(26,-16)])
    elif key==6:
        a.ring(x,y,25,c,3.6,g)
        a.ring(x,y,25,c,3.15,g,rot=ry(1.11))
        for k in (-1,1):path([(-23,k*9),(23,k*9)],c,2.92)
    elif key==7:
        rect(0,2,49,45,6)
        path([(-21,-5),(21,-5)])
        for k in (-1,1):path([(k*12,-25),(k*12,-15)])
        path([(-10,9),(-3,15),(10,2)],GOLD,4.)
    elif key==8:
        path([(-25,20),(-25,-20),(-6,-20),(1,-12),(25,-12),(25,20),(-25,20)])
        path([(-24,-4),(23,-4)])
    elif key==9:
        for k in (-1,1):path([(k*9,-15),(k*24,0),(k*9,15)])
        path([(5,-23),(-5,23)])
    else:
        for j in (-1,0,1):
            a.ring(x,y+j*16,22,c,3.24,g,rot=rx(1.22),arc=math.tau if j<0 else pi)
        for k in (-1,1):path([(k*22,-16),(k*22,16)])

def bank(a,t):
    for sign in (1,-1):
        count=5 if sign<0 else 6
        for j in range(count):
            n=j if sign<0 else j+5
            x=1240+sign*542
            y=462+(j-.5*(count-1))*(147 if sign<0 else 138)
            delay=.049*abs(j-3.)+(.269 if sign<0 else 0.)
            g=ease(107.286+delay,107.584+delay,t)*(1-ease(111.926,112.314,t))
            if g<=0:continue
            click=ease(110.803+.024*j,111.125+.024*j,t)
            p=math.exp(-((t-111.011-.024*j)/.123)**2)
            r=47.*g
            a.ring(x,y,51+11*p,GOLD,1.45,g*(.46+.5*p))
            a.disc(x,y,r,(.472,.31,.18),g)
            a.disc(x,y,r*.942,(.127,.089,.071),g)
            a.ring(x,y,r*.95,GOLD,1.71,.79*g,arc=1.85,start=-2.58)
            a.ring(x,y,r*.914,EM,3.,click*g)
            a.flare(x,y,179,GOLD,p*.78*g)
            icon(a,x,y,n,ease(.45,.97,g))
            a.disc(x-sign*r,y,5.4,EM,g)
            a.disc(x-sign*r,y,3.7,P,g*click)

def dial_hands(a,t):
    f=ease(111.977,112.804,t)
    if f<=0:return
    x,y=1240,462
    for j in range(12):
        theta=j*pi/6
        a.text(str(j or 12),x+250*sin(theta),y-250*cos(theta),43 if j%3==0 else 32,P if j%3==0 else GOLD,'contrast',.5,f)
    def hand(phi,length,w,alpha):
        v=np.array([cos(phi),sin(phi)])
        n=np.array([-v[1],v[0]])
        def stroke(l,h,co,th,d=0.):
            a.line(*(v*l+n*d+(x,y)),*(v*h+n*d+(x,y)),co,th,alpha)
        stroke(-34,length-7,(.091,.055,.041),w+6.,6.)
        stroke(-34,length,BROWN,w+2.)
        stroke(-33,length,GOLD,w-1.)
        stroke(0,length,P,2.,-.36*w)
        stroke(32,length-15,(.153,.093,.056),.42*w)
        stroke(33,length-22,GOLD,1.2)
    BROWN=(.438,.257,.139)
    h=ease(112.123,112.711,t)
    k=ease(111.836,112.83,t)
    # The axis of the sliding collar becomes the stationary minute hand.
    hand(-pi*k/3.,86.+215*h,14.,h)
    hand(pi+.56723*h,37.+128*h,20.,h)
    seconds=pi*.5+.314+pi/30*ease(113.269,113.324,t)
    v=np.array([cos(seconds),sin(seconds)])
    a.line(*(np.array([x,y])-v*58.),*(np.array([x,y])+v*304.),EM,3.87,f)
    a.ring(*(np.array([x,y])-v*68.),10.,EM,3.1,f)
    for rad,c in [(22,N),(18,GOLD),(13,BROWN),(8,EM),(4,P)]:a.disc(x,y,rad,c,h)
    a.flare(x+150,y-260,80,P,.95*math.exp(-((t-112.785)/.136)**2))

def network(a,t):
    if t<112.35:bank(a,t)
    if t>111.967:dial_hands(a,t)
    f=1-ease(109.052,109.411,t)
    if f>0.:
        a.words('每个应用',98,266,81,107.353,t,P,'headline',f,2.42,.259,.044,18)
        a.words('都得逐一',98,407,87,107.507,t,P,'headline',f,1.75,.267,.049,23)
        a.words('对接工具',94,566,113,107.67,t,EM,'lead',f,-1.27,.29,.054,25)
        a.text('5 个应用  ×  6 种工具',104,721,37,GOLD,'grotesk',alpha=f*ease(107.92,108.186,t))
        h=f*ease(108.021,108.366,t)
        a.text('30',99,804,84,P,'contrast',alpha=h)
        a.text('条连接',236,820,37,P,'grotesk',alpha=h,track=2.3)
    b=1.-ease(111.928,112.934,t)
    if b>0:
        a.words('MCP',83,312,182,109.322,t,P,'en',b,-4.3,.402,.072,33)
        a.words('模型上下文协议',104,481,54,109.598,t,GOLD,'headline',b,1.96,.328,.036,18)
        a.line(107,578,107+452*ease(109.909,110.425,t),578,GOLD,1.6,b*.63)
        a.words('一套协议',101,666,58,110.084,t,P,'headline',b,1.82,.248,.048)
        a.words('连接多种工具',99,781,69,110.413,t,EM,'headline',b,1.89,.29,.042,19)
