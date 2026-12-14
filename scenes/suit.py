"""A metre-scale articulated suit. Sweep along bones, cut lapels on the chest,
solve legs in the floor plane. The lens interpolates geometry, never the image."""
import numpy as np, math
from math import sin,cos,pi,exp
if __package__:
    from .chair_10 import Actor,pose,r
    from .reels import code
    import moderngl as gl
else:
    # The same geometry is also loaded by Blender's embedded Python.
    from chair_10 import Actor,pose,r
from functools import lru_cache

def v(*x):return np.array(x,float)
def norm(p):return p/np.maximum(1.e-9,np.linalg.norm(p,axis=-1,keepdims=True))
def turn(a):return v([cos(a),-sin(a),0],[sin(a),cos(a),0],[0,0,1])
def delay(u,begin,rate,decay):
    x=max(0.,u-begin)
    return 1.-exp(-decay*x)*(cos(rate*x)+decay/rate*sin(rate*x))
def bump(u,t0,w):return exp(-((u-t0)/w)**2)
wool=(.151,.176,.255)
cuff=(.944,.927,.887)
silk=(.071,.108,.189)
lapel=(.182,.203,.252)
leather=(.088,.059,.046)
skin=(.794,.487,.327)
gold=(.579,.388,.208)
@lru_cache(None)
def grid(n,m):
    ids=np.arange((n-1)*m).reshape(n-1,m)[:,:-1].ravel()
    return (ids[:,None]+[0,m,1,1,m,m+1]).ravel().astype('i')
class Tailor:
    def __init__(self):
        self.data=[];self.fac=[];self.count=0
    def patch(self,pos,col,kind=0,cyclic=False):
        m,n=pos.shape[:2]
        a,b=np.gradient(pos,axis=(0,1))
        if cyclic:b[:,0]=b[:,-1]=.5*(pos[:,1]-pos[:,-2])
        nn=norm(np.cross(b,a))
        u=np.empty((m,n,12),'f')
        u[:,:,:3]=pos;u[:,:,3:6]=nn;u[:,:,6:9]=col;u[:,:,9]=kind
        u[:,:,10]=np.linspace(0,1,m)[:,None]
        u[:,:,11]=np.linspace(0,1,n)
        self.data.append(u.reshape(-1,12))
        self.fac.append(grid(m,n)+self.count);self.count+=m*n
    def sweep(self,points,width,thick,col,kind=0,guide=(0,0,1),fold=0,rings=24,power=1.):
        p=np.array(points)
        along=norm(np.gradient(p,axis=0))
        side=norm(np.cross(along,guide))
        up=np.cross(side,along)
        th=np.linspace(0,pi*2,rings+1)[None,:]
        d=np.linspace(0,1,len(p))[:,None]
        def pw(q):return np.sign(q)*np.abs(q)**power
        w=pw(np.cos(th))*np.asarray(width).reshape(-1,1)
        h=pw(np.sin(th))*np.asarray(thick).reshape(-1,1)
        foldline=1.73*np.cos(2*th+.4)+.78*np.sin(3*th+1.3*d)
        seam=.023*np.exp(-((np.sin(th+.113+.12*d))/.087)**2)
        factor=1.+fold*(.018*np.sin(5*th+11*d)
                         +.065*np.sin(d*45+foldline+.44*np.sin(20*d))*np.exp(-((d-.54)/.157)**2)
                         +.047*np.sin(69*d+3*np.cos(th))*np.exp(-((d-.843)/.138)**2)
                         +.022*np.cos(9*th+.53*np.sin(15*d))-seam)
        xyz=p[:,None]+factor[...,None]*(w[...,None]*side[:,None]+h[...,None]*up[:,None])
        self.patch(xyz,col,kind,True)
    def button(self,point,rad,orientation,col,kind=2):
        q=np.linspace(-pi*.499,pi*.499,9)
        g=norm(np.array(orientation))
        axis=(0,1,0) if abs(g[1])<.84 else (0,0,1)
        self.sweep(point+g*rad*.39*np.sin(q)[:,None],rad*np.cos(q),rad*np.cos(q),col,kind,axis,rings=13)
    def output(self):return np.vstack(self.data),np.concatenate(self.fac)

def key(s):
    u=s-160.339
    release=r(.018,.734,u)
    impact=delay(u,.546,12.4,5.41)-r(.546,.804,u)
    roll=r(.267,1.633,u)
    cx=.392*(1.-roll)
    bend=-.236+.871*release+.104*impact-.027*bump(u,1.31,.31)+.011*sin(6*u)
    slump=.045*r(.25,.73,u)-.012*impact
    seat=v(cx-.026-.055*release,.605-slump-.014*bump(u,.73,.134),0)
    rot=turn(bend)
    def body(x,y,z):return seat+rot@v(x,y,z)
    count=Tailor()
    # Fitted jacket blocks, with waist suppression and rolling shoulder line.
    y=np.linspace(-.042,.481,92)
    profile=[-.042,.0,.065,.158,.29,.367,.412,.444,.471,.481]
    depth=np.interp(y,profile,[.117,.139,.128,.117,.134,.137,.126,.104,.069,.028])
    span=np.interp(y,profile,[.154,.163,.172,.163,.189,.211,.216,.187,.119,.045])
    count.sweep([body(0,a,0) for a in y],depth,span,wool,0,fold=.46,rings=80,power=.825)
    def front(h,z,add):
        dep=np.interp(h,y,depth)
        ratio=np.minimum(1.,np.abs(z)/np.interp(h,y,span))
        x=dep*np.maximum(.03,1.-ratio**2.424)**.4125+add
        return np.stack(np.broadcast_arrays(x,h,z),-1)@rot.T+seat
    mesh=np.linspace(0,1,12)[None,:]
    # White shirt, notch lapels, welt pocket and shirt collar follow the curved block.
    h=np.linspace(.155,.465,24)[:,None]
    count.patch(front(h,(2.*mesh-1.)*(.009+.321*(h-.155)),.014),cuff,1)
    for sign in (-1,1):
        h=np.linspace(.114,.445,30)[:,None]
        inner=.352*(h-.134)
        outer=np.interp(h,[.114,.316,.373,.392,.412,.445],[.009,.133,.163,.128,.154,.102])
        count.patch(front(h,sign*(inner+(outer-inner)*mesh),.013+.008*np.sin(pi*mesh)),lapel)
        count.sweep(front(h[:,0],sign*outer[:,0],.013),.0014,.0018,lapel,guide=(1,0,0),rings=9)
        h=np.linspace(.367,.461,12)[:,None]
        width=(h-.367)*.75
        count.patch(front(h,sign*(.06-.66*width+width*mesh),.035+.009*mesh),cuff,1)
        h=np.linspace(.067,.084,4)[:,None]
        count.patch(front(h,sign*(.076+mesh*.074),.014),lapel)
    for h in [.138,.071]:
        count.button(body(.143,h,.008),.011,rot[:,0],gold)
    for h in [.321,.335]:
        count.sweep([body(.107,h,.087),body(.079,h+.011,.159)],.003,.004,lapel,guide=(0,1,0))
    # Neck and silk tie, free at the tail. The wind impulse travels down it.
    nod=bend+.379*delay(u,.14,5.81,4.96)-.245*delay(u,.824,6.7,4.16)-.033*cos(u*7.35)
    neck=body(.009,.449,0)
    skull=neck+turn(nod)@v(.033+.019*release,.171+.029*release,0.)
    count.sweep([neck-rot[:,1]*.026,neck,neck+rot[:,1]*.035,skull-turn(nod)@v(.031,.076,0)], [.068,.057,.052,.044],[.062,.059,.053,.041],skin,3)
    # Structured band with a folded rim extending under the tie knot.
    angle=np.linspace(-pi,pi,73)[None,:]
    course=np.linspace(0.,1.,10)[:,None]
    ht=.413+(.075-.019*np.cos(angle))*course+.006*np.sin(pi*course)
    reach=.148-.059*course+.006*np.sin(pi*course)
    x0=reach*np.cos(angle)+.018*course
    z0=(.098-.024*course)*np.sin(angle)
    count.patch(np.stack([x0,ht,z0],-1)@rot.T+seat,cuff,1,True)
    for side in (-1,1):
        h=np.linspace(.35,.46,19)[:,None]
        f=(h-.35)/.11
        zz=side*(.068-.064*f+mesh*(.002+.084*f))
        xx=.169-.038*mesh*f-.053*f**3
        count.patch(np.stack(np.broadcast_arrays(xx,h,zz),-1)@rot.T+seat,cuff,1)
    knot=body(.173,.405,0)
    count.sweep([knot+rot[:,1]*h for h in [-.029,-.014,.011,.021]],[.01,.019,.02,.014],[.012,.022,.029,.019],silk,4)
    f=np.linspace(0.,1.,40)[:,None]
    gust=np.exp(-((u-.474-.228*f)/.236)**2)*(.091+.019*sin(7*u))
    edge=(.013+.026*f)*np.minimum(1.,(1.001-f)*10.)
    count.patch(front(.395-.365*f+.55*gust*f,(mesh*2-1)*edge+f**2*.028*sin(8*u)*np.exp(-max(u-.726,0)*3),.033+gust*f+.006*np.cos(mesh*2*pi)),silk,4)
    # Two independently lagged arms. Lengths are invariant as the shoulder falls.
    for sign in (1,-1):
        age=u-(.071 if sign==1 else 0)
        start=body(.008,.384,sign*.18)
        raise1=bump(age,.442,.218)
        sag=delay(age,.437,4.65,3.61)
        a0=-1.303+.476*raise1+.318*release+.117*sign*raise1
        a1=.127+.484*bump(age,.353,.184)-1.329*sag-.048*sign
        elbow=start+norm(v(cos(a0),sin(a0),sign*(.274+.245*raise1+.19*release)))*.306
        wrist=elbow+norm(v(cos(a1),sin(a1),sign*(-.16+.419*raise1+.196*sag)))*.259
        k=np.linspace(0,1,96)
        # A rounded elbow with compression folds on its inside.
        def sleeve(x):
            return start+(elbow-start)*(2*x)+2*(wrist-2*elbow+start)*.5*(x-.5+math.sqrt((x-.5)**2+.0026))
        radii=np.interp(k,[0,.018,.053,.126,.251,.419,.484,.549,.77,.89,1],[.011,.053,.083,.089,.082,.067,.069,.065,.057,.053,.051])
        points=[sleeve(i*1.098-.142) for i in k]
        count.sweep(points,radii,radii*.91,wool,0,fold=.938,rings=64)
        axis=norm(wrist-elbow)
        count.sweep([wrist+axis*q for q in [-.039,-.002,.007,.012]],[.046,.046,.045,.034],[.042,.042,.041,.033],cuff,1)
        count.sweep([wrist+axis*q for q in [.005,.006,.007]],[.045,.046,.045],[.041,.042,.041],cuff,1)
        for j in range(4):
            count.button(wrist-axis*(.047+j*.016)+v(0,0,sign*.052),.0067,v(0,0,sign),(.103,.094,.083))
        # Carpus, thumb opposition and three phalanges per finger.
        flex=delay(age,.687,5.83,3.74)
        palmAngle=a1-.234-.106*flex-.119*sin(8*age)*raise1
        hand=v(cos(palmAngle),sin(palmAngle),0)
        az=.42+1.013*release
        across=v(-hand[1]*sin(az),hand[0]*sin(az),sign*cos(az))
        down=norm(np.cross(hand,across))*sign
        def palm(x,w,h):return wrist+hand*x+across*w+down*h
        count.sweep([palm(x,0,0) for x in [-.015,.012,.044,.081,.093,.101]],[.022,.023,.024,.021,.016,.005],[.028,.033,.043,.042,.039,.03],skin,3,across,rings=32)
        for j in range(4):
            base=(j-1.48)*.020
            pts=[palm(.084,base,0)]
            curl=.35+.44*flex-.157*raise1+.083*(3-j)
            for n,length in enumerate([.035,.023,.017]):
                ang=curl*[.37,1.07,1.51][n]
                size=length*[.798,1.,1.076,.963][j]
                tangent=norm(hand*cos(ang)+down*sin(ang)+across*base*(1.37+1.48*raise1))
                pts.append(pts[-1]+size*tangent)
            nail=pts[-1]-.005*tangent
            pts.extend([pts[-1]+tangent*.004,pts[-1]+tangent*.006])
            rr=np.array([.011,.0095,.0081,.0075,.0054,.001])
            count.sweep(pts,rr,rr*.932,skin,3,across,rings=24)
            count.button(nail-.0075*(down*cos(ang)-hand*sin(ang)),.0054,down*cos(ang)-hand*sin(ang),(.874,.575,.471),3)
        count.sweep([palm(.021,.021,0),palm(.048,.044,.009),palm(.071,.058,.017),palm(.091,.057,.028),palm(.097,.054,.03)],[.018,.017,.014,.011,.002],[.018,.016,.013,.009,.002],skin,3,down,rings=14)
        # Knee solved from the hip and foot. Toes skid, then catch on the floor.
        hip=seat+v(.008,.005,.101*sign)
        foot=v(.845-.298*roll+.052*sign+.035*raise1,.103,sign*(.156+.039*roll))
        axis=foot-hip; half=np.linalg.norm(axis)*.5
        knee=(hip+foot)*.5+norm(v(-axis[1],axis[0],.042*sign))*math.sqrt(max(.002,.445**2-half**2))
        thigh=norm(knee-hip);shin=norm(foot-knee)
        k=np.linspace(0,1,112)
        leg=[hip+2*f*(knee-hip)+(foot-2*knee+hip)*(f-.5+math.sqrt((f-.5)**2+.0033)) for f in k]
        rr=np.interp(k,[0,.17,.41,.495,.538,.69,.868,1],[.097,.101,.083,.082,.078,.072,.062,.067])
        rr+=.0021*np.sin(116*k)*np.exp(-((k-.94)/.061)**2)
        count.sweep(leg,rr,rr*.91,(.119,.144,.199),0,fold=.731,rings=56,power=.879)
        for dy,h,baseCol in [(-.024,1.,leather),(-.079,.188,(.126,.096,.067)),(-.092,.124,(.049,.036,.029))]:
            k=np.array([-.081,-.066,-.019,.036,.088,.149,.18,.191])
            high=h*np.array([.012,.054,.067,.058,.038,.036,.024,.004])
            count.sweep([foot+v(dx,dy-(.024*r(.04,.132,dx) if h==1. else 0),sign*.084*dx) for dx in k],high,[.018,.056,.062,.057,.063,.059,.041,.007],baseCol,2,power=.686)
        for j in range(5):
            count.sweep([foot+v(.023+.012*j,.035-.0057*j-.011*i**2,.048*i) for i in [-1,-.5,0,.5,1]],.0031,.003,leather,2,(0,1,0))
    head=(*skull,.157,.156,.083,*skin,.68*nod-.13,0.,0.,.81,5,0.)
    return count.output(),head
def tailor_shader():
    lens=code('seat.vert')
    return """#version 430
uniform float seconds,subframe;
uniform vec2 offset;
in vec3 p0,p1,n0,n1,dye,surface;
out vec3 normal,view,point,albedo,style;
mat2 rot(float a){return mat2(cos(a),sin(a),-sin(a),cos(a));}
const bool portraitRig=true,newLens=true;
void main(){
    vec3 world=mix(p0,p1,subframe);
    normal=mix(n0,n1,subframe);
    albedo=dye;style=surface;point=world;
""" + lens[lens.index('    float r=smoothstep'):lens.index('    faceUV=vec2')] + lens[lens.index('    vec3 v=world-cam;'):].replace('eyeVec=-v','view=-v')

class Tailored(Actor):
    def __init__(self,a,portrait=True):
        super().__init__(a,portrait)
        c=a.ctx
        self.v.program['newLens']=True
        self.pr=c.program(vertex_shader=tailor_shader(),fragment_shader=code('suit.frag'))
        self.f=None
    def update(self,i):
        m0,h0=self.next if self.f==i-1 else key(i/60.)
        self.next=key((i+1)/60.)
        m1,h1=self.next
        self.h0=np.array(h0);self.h1=np.array(h1)
        c=self.a.ctx
        if self.f is None:
            self.buf0=c.buffer(reserve=m0[0].nbytes,dynamic=True)
            self.buf1=c.buffer(reserve=m0[0].nbytes,dynamic=True)
            self.ib=c.buffer(m0[1].tobytes())
            self.va=c.vertex_array(self.pr,[(self.buf0,'3f 3f 3f 3f','p0','n0','dye','surface'),(self.buf1,'3f 3f 24x','p1','n1')],self.ib)
        self.buf0.write(m0[0]);self.buf1.write(m1[0]);self.f=i
    def draw(self,s,empty=False):
        i=math.floor(s*60.)
        if i!=self.f:self.update(i)
        g=s*60.-i
        c=self.a.ctx
        self.buf.use();self.buf.clear()
        u=s-160.339
        cushion=.102+.529*r(.123,.741,u)+.138*bump(u,.479,.213)+.058*bump(u,.825,.146)-.027*bump(u,1.068,.11)
        shapes=pose(s,True,cushion=cushion)
        shapes.append(self.h0*(1-g)+self.h1*g)
        self.inst.write(np.array(shapes,'f').tobytes())
        self.head.use(12)
        for pr in [self.pr,self.v.program]:
            pr['offset']=self.a.aa;pr['seconds']=s
        self.pr['subframe']=g
        c.enable(gl.DEPTH_TEST)
        self.v.render(vertices=20*14*6,instances=len(shapes))
        self.va.render()
        c.disable(gl.DEPTH_TEST)
        self.a.f0.use()
        self.tex.use(6)
