"""Shared geometry and camera track for the stepped processor bed."""
from pathlib import Path
from math import sin, cos, atan2, hypot, pi, sqrt
import numpy as np
from scipy.interpolate import PchipInterpolator
from functools import lru_cache
from .city.meridian import wheel, cradle, install, synapses
from .city.basin import Harbour, shore, shops

P=Path(__file__).resolve().parent
ASSETS=Path('assets/edition')
# Frame, x, y, altitude, yaw, tilt, roll and focal length in picture heights.
# The optical centre follows the cables, crosses the die, turns at the turbine
# and rises above the operators before pulling back through the crystal.
RAIL=np.array([
    [15030, 0.0, 7.1, 29.55, 180.0, -2.0, 0.0, 0.675],
    [15077, 0.0, 1.76, 29.18, 180.0, -3.0, 0.0, 0.82],
    [15145, 0.0, -3.15, 28.84, 180.0, -1.0, 0.0, 0.88],
    [15196, 0.0, -6.92, 28.74, 180.0, -1.0, 0.0, 0.87],
    [15218, 0.0, -8.2, 28.53, 180.0, -5.0, 0.0, 0.84],
    [15250, 0.0, -9.35, 27.81, 180.0, -34.0, 0.0, 0.79],
    [15280, 0.0, -10.73, 26.18, 180.0, -39.0, 0.0, 0.76],
    [15335, 0.0, -12.82, 23.43, 180.0, -12.0, 0.0, 0.76],
    [15382, 0.0, -15.23, 22.43, 180.0, -6.0, 0.0, 0.76],
    [15422, 0.0, -18.76, 22.34, 180.0, -12.0, 0.0, 0.76],
    [15464, 0.0, -21.47, 21.31, 180.0, -27.0, 0.0, 0.76],
    [15502, 0.0, -23.56, 18.23, 180.0, -12.0, 0.0, 0.76],
    [15540, 0.0, -26.75, 16.98, 180.0, -12.0, 0.0, 0.76],
    [15582, 0.0, -29.63, 16.89, 180.0, -40.0, 0.0, 0.8],
    [15612, 0.0, -31.87, 15.98, 180.0, -55.0, 0.0, 0.92],
    [15637, 0.0, -33.22, 14.83, 180.0, -63.0, 0.0, 1.16],
    [15660, 0.0, -33.94, 13.74, 180.0, -65.0, 0.0, 1.34],
    [15679, 0.0, -34.81, 13.11, 180.0, -55.0, 0.0, 1.1],
    [15704, 0.0, -37.54, 12.03, 180.0, -29.0, 0.0, 0.81],
    [15732, 0.0, -40.82, 10.94, 180.0, -28.0, 0.0, 0.76],
    [15767, 0.0, -45.82, 7.85, 178.0, -20.0, 0.0, 0.76],
    [15791, -0.09, -49.35, 6.9, 167.0, -19.0, 0.0, 0.75],
    [15812, -0.23, -52.67, 3.5, 141.0, -5.0, 0.0, 0.71],
    [15835, 0.21, -55.04, 1.73, 111.0, 22.0, 0.0, 0.7],
    [15853, 0.43, -56.48, 1.38, 89.0, 32.0, 0.0, 0.69],
    [15874, 0.24, -58.51, 1.35, 55.0, 29.0, 0.0, 0.69],
    [15899, 0.02, -62.94, 1.53, 10.0, 19.0, 0.0, 0.76],
    [15917, 0.0, -65.37, 1.63, 0.0, 17.1, 0.0, 0.84],
    [15940, 0.0, -66.35, 1.76, 0.0, 18.4, 0.0, 0.92],
    [15962, 0.0, -69.6, 3.42, 0.0, 19.1, 0.0, 0.99],
    [15986, 0.9, -77.68, 13.42, -0.66, 12.3, 0.0, 1.025],
    [16012, 7.45, -92.31, 31.44, -4.61, -1.8, 0.0, 1.049],
    [16048, 25.7, -113.85, 53.81, -12.72, -12.4, 0.0, 1.066],
    [16088, 41.3, -126.16, 66.38, -18.13, -15.7, 0.0, 1.06],
    [16121, 44.0, -128.3, 71.0, -18.93, -14.6, 0.0, 1.05],
    [16154, 44.5, -129.78, 71.6, -18.93, -13.88, 0.0, 1.05],
    [16195, 44.5, -129.78, 71.6, -18.93, -13.88, 0.0, 1.05],
    [16290, 44.5, -129.78, 71.6, -18.93, -13.88, 0.0, 1.05],
])
rail=PchipInterpolator(RAIL[:,0],RAIL[:,1:])
# Open the field of view to keep the glass edges filled during the pullback.
_focal=PchipInterpolator([16073,16091,16110,16140],[1.,.881,.713,1.])

def spline(f):
    shot=rail(f)
    shot[...,6]*=_focal(np.clip(f,16073,16140))
    return shot

def lens(f):
    x,y,z,h,b,a,zoom=spline(f)
    h,b,a=np.radians([h,b,a])
    F=np.array([sin(h)*cos(b),cos(h)*cos(b),sin(b)])
    R=np.array([cos(h),-sin(h),0.])
    U=np.cross(R,F)
    return np.array([x,y,z]),np.array((R*cos(a)+U*sin(a),U*cos(a)-R*sin(a),F)),zoom

@lru_cache(None)
def turned(kind):
    """Axial sections. Negative slope in the hyperbola forms the tower throat."""
    n=8
    if kind=='cooler':
        n=80
        rows=[(.48,0),(.49,.031),(.48,.067),(.441,.076),(.436,.135)]
        rows += [(.278+.154*((k/48-.695)/.695)**2,.14+.8*k/48) for k in range(49)]
        rows += [(.316,.94),(.321,.976),(.322,.993),(.318,1.),(.293,1.),(.285,.984),(.27,.833),(.264,.36),(.0,.36)]
    elif kind=='insulator':
        n=12
        rows=[(.46,0.),(.5,.08),(.19,.12)]
        for j in range(10):rows.extend([(.22,.14+j*.085),(.46,.164+j*.085),(.22,.19+j*.085)])
        rows+=[(.31,.972),(.25,1.),(.0,1.)]
    elif kind=='drum':
        n=24;rows=[(.45,0.),(.5,.09),(.5,.84),(.49,.91),(.43,1.),(.0,1.)]
    elif kind=='silo':
        n=32
        rows=[(.49,0.),(.5,.064),(.473,.077),(.473,.867),(.498,.884),(.498,.913),
              (.461,.919),(.39,.96),(.21,.991),(.0,1.)]
    elif kind=='stack':
        n=26
        rows=[(.49,0.),(.42,.22),(.44,.24),(.422,.25),(.328,.73),(.398,.742),
              (.393,.751),(.324,.757),(.305,.96),(.344,.968),(.344,1.),(.263,1.),(.233,.819),(.0,.819)]
    elif kind=='node':
        rows=[(.5*sin(i*pi/6),-.5*cos(i*pi/6)) for i in range(7)]
    else:
        # A circular conduit with a local +X axis.
        n=6;rows=[(.5,-.5),(.5,.5)]
    verts=[];tri=[]
    for j,((r,h),(r1,h1)) in enumerate(zip(rows,rows[1:])):
        d=max(1e-8,hypot(h1-h,r1-r))
        for i in range(n):
            a=2*pi*i/n;u=cos(a);v=sin(a)
            k=len(verts);l=k+2 if i<n-1 else k-2*i
            for radius,z in ((r,h),(r1,h1)):
                pos=[radius*u,radius*v,z];NORMAL=[u*(h1-h)/d,v*(h1-h)/d,(r-r1)/d]
                if kind=='fibre':
                    pos=pos[2:]+pos[:2];NORMAL=NORMAL[2:]+NORMAL[:2]
                verts.append(pos+NORMAL+[0.]*6)
            tri.extend([k,l,k+1,l,l+1,k+1])
    return np.array(verts,'f'),np.array(tri,'u4')

@lru_cache(None)
def die(kind):
    """Chamfered castings, continuous inclined retaining walls, and roof steps."""
    taper={'slope':.966,'station':.9,'spire':.61,'rackbank':.993,'pedestal':.78,'field':1.}[kind]
    c=.045 if kind=='slope' else .077
    ring=[(-.5+c,-.5),(.5-c,-.5),(.5,-.5+c),(.5,.5-c),(.5-c,.5),(-.5+c,.5),(-.5,.5-c),(-.5,-.5+c)]
    profile=[(1,0),(taper,.998),(taper*.998,1)] if kind=='slope' else [(1,0),(taper,.944),(taper*.962,1)]
    vs=[];ix=[]
    for (r,z),(r1,z1) in zip(profile,profile[1:]):
        for (x,y),(u,v) in zip(ring,ring[1:]+ring[:1]):
            points=np.array([[x*r,y*r,z],[u*r,v*r,z],[x*r1,y*r1,z1],[u*r1,v*r1,z1]])
            n=np.cross(points[1]-points[0],points[2]-points[0]);n/=np.linalg.norm(n)
            k=len(vs)
            vs.extend([list(pt)+list(n)+[0.]*6 for pt in points])
            ix.extend([k,k+1,k+2,k+1,k+3,k+2])
    k=len(vs)
    for x,y in ring:vs.append([x*profile[-1][0],y*profile[-1][0],1.,0.,0.,1.]+[0.]*6)
    for j in range(1,7):ix.extend([k,k+j,k+j+1])
    return np.array(vs,'f'),np.array(ix,'u4')

@lru_cache(None)
def geometry(name):
    if name=='meridian':return wheel()
    if name=='cradle':return cradle()
    if name in ('tendon','route','return','bead','cascade'):return turned('fibre')
    if name in ('fin','kiln'):return die('pedestal')
    if name in ('quay','works','convoy','baffle','socket','shuttle'):return die('rackbank')
    if name in ('cooler','insulator','node','fibre','drum','stack','silo'):return turned(name)
    if name in ('slope','station','spire','rackbank','pedestal','field'):return die(name)
    folder='silicon' if name in ('wafer','chip') else 'powerworks'
    with np.load(ASSETS/folder/(name+'.npz')) as data:
        p=np.hstack([data[key] for key in ('p','n','c','m')]).astype('f')
        return p,np.asarray(data['i'],dtype='u4').ravel()

# Material IDs. The emissive filament coordinates are distances in survey units.
SURFACE={'field':1,'slope':2,'station':3,'spire':4,'rackbank':5,'pedestal':6,'cooler':7,
         'drum':8,'insulator':9,'rack':10,'wafer':11,'chip':12,'rotor':13,'tower':14,
         'transformer':15,'fibre':16,'node':17,'meridian':18,'tendon':19,'route':20,
         'return':21,'fin':22,'bead':23,'cradle':24,'cascade':25,
         'quay':26,'works':27,'silo':28,'stack':29,'kiln':30,'convoy':31,'baffle':32,
         'socket':33,'shuttle':34}
CHIMNEYS=[(s*x,y,h) for s in (-1,1) for x,y,h in [(9,-54.1,7.4),(15,-55.,9.),(20,-54.8,8.1),
    (15,-63.4,7.75),(21.8,-64.,8.72),(27,-54.,7.45),(30,-66.,9.2),(38,-57.,7.42)]]
class Assembly:
    def __init__(self):
        self.parts={}
        self.rng=np.random.default_rng(1950)
        self.probe_id=0.
    def add(self,k,at,dim,yaw=0.,tilt=0.,lamp=.0,seed=None):
        if isinstance(dim,(float,int)):dim=(dim,)*3
        seed=self.rng.random() if seed is None else seed
        self.parts.setdefault(k,[]).append([*at,yaw,*dim,tilt,SURFACE[k],lamp,seed,self.probe_id])
    def wire(self,a,b,w,lamp=.0,seed=None,kind='fibre'):
        x,y,z=(b[i]-a[i] for i in range(3));length=hypot(x,y,z)
        self.add(kind,tuple((u+v)*.5 for u,v in zip(a,b)),(length+.17*w,w,w),atan2(y,x),atan2(z,hypot(x,y)),lamp,seed)
    def line(self,points,r,p,seed=None,kind='fibre'):
        for a,b in zip(points,points[1:]):self.wire(a,b,r,p,seed,kind)
    def build(self):
        self.add('field',(0.,0.,-.9),(1600,1600,.9))
        self.terraces()
        self.dome()
        install(self)
        synapses(self)
        self.halls()
        self.dielectric()
        self.power()
        self.plain()
        Harbour(self).build()
        self.probe_station()
        from .city.boroughs import cityscape
        cityscape(self)
        from .city.traffic import traffic
        traffic(self)
        for k,v in self.parts.items():self.parts[k]=np.array(v,'f')
        return self
    def terraces(self):
        for j in range(5):
            r=50.-j*10;z=j*5.2
            self.add('slope',(0.,0.,z-.013),(2*r,2*r,5.213),seed=j/5)
            for side in range(4):
                a=side*pi/2;u,v=cos(a),sin(a)
                def site(x,y,h):return (x*u-y*v,x*v+y*u,z+h)
                for step in range(int(2*r)):
                    x=step-r+.5
                    # Closely packed retaining pylons and thin vertical risers.
                    y=-r+.13
                    if abs(x)>r*.91:continue
                    if step%3==0:
                        self.add('spire',site(x,y,.0),(.77,1.11,4.97),a)
                        for off in [-.132,.132]:
                            self.wire(site(x+off,y-.524,.02),site(x+off,y-.239,4.914),.033,.153)
                    # Splayed buttresses anchor the corners and cast deep breaks
                    # in the long horizontal bands of the retaining walls.
                    if 0.<r*.91-abs(x)<2.42 or abs(x)>3 and step%12==1:
                        self.add('fin',site(x,y-.42,.0),(.82,1.54,5.81),a)
                        self.wire(site(x,y-1.201,.0),site(x,y-1.017,5.73),.047,.69)
                    for h in (.32,1.43,4.78,5.061):
                        depth=-r+r*.034*h/5.2-.092
                        self.wire(site(x-.51,depth,h),site(x+.51,depth,h),.031 if h!=4.78 else .082,
                                  1.21 if h>4.7 else .14,j*.17,'bead')
                for n in range(11):
                    x=(n-5)*.082
                    self.line([site(x,-r-9.96,.023),site(x,-r-.145,.035),site(x,-r+r*.034-.056,5.262),
                               site(x,-r+9.93,5.262)],.046,1.65 if n in (1,5,9) else .128,n*.13,'cascade')
                shops(self,site,a,r,j,side)
    def dome(self):
        def rib(a,b,width,light):
            # Socket ends lying inside the tunnel stop at the collar.
            x,y,z=b
            if y<-4.8 and hypot(x,z-28.65)<2.85:
                theta=atan2(z-28.65,x)
                x=2.79*cos(theta)
                z=28.65+2.79*sin(theta)
                y=-sqrt(max(.01,8.17**2*(1-((z-26.)/7.57)**2)-x*x))
            self.wire(a,(x,y,z),width,light)
        for j in range(14):
            phi=(.025+j*.036)*pi
            r=8.17*cos(phi);z=26+7.57*sin(phi)
            for n in range(96):
                a=n*pi/48;b=(n+1)*pi/48
                pt=(r*cos(a),r*sin(a),z);end=(r*cos(b),r*sin(b),z)
                if pt[1]<-4.8 and hypot(pt[0],z-28.54)<2.92:continue
                rib(pt,end,.017 if j%3 else .049,.1 if j%3 else .36)
                self.add('node',pt,.054,lamp=.84)
                if j<13:
                    p=phi+.036*pi
                    for da in ([0,1] if n%3 else [-1,0,1]):
                        t=a+da*pi/48
                        rib(pt,(8.17*cos(p)*cos(t),8.17*cos(p)*sin(t),26+7.57*sin(p)),.009,.18)
        # Recessed oculus. Every iris edge lies on the ellipsoid, with four
        # stepped outer lips and aperture vanes on the inner wall.
        def point(a,r,d):
            z=28.65+r*sin(a)
            x=r*cos(a)
            y=-sqrt(max(.01,8.17**2*(1-((z-26.)/7.57)**2)-x*x))+d
            return (x,y,z)
        for j in range(144):
            a=j*pi/72;b=(j+1)*pi/72
            for r,d,w,l in [(2.11,-.28,.134,.48),(2.18,.03,.096,.069),
                            (2.22,.126,.037,1.17),(2.31,.14,.082,.087),
                            (2.49,.12,.041,.74),(2.82,-.041,.019,.53)]:
                self.wire(point(a,r,d),point(b,r,d),w,l,j/144)
            self.wire(point(a,2.11,-.29),point(a,2.22,.13),.077,.12 if j%6 else 1.12)
            self.wire(point(a,2.25,.139),point(a+.028,2.81,-.041),.013,.27 if j%4 else .74)
            if j%6==0:self.add('node',point(a,2.46,.13),.059,lamp=1.75)
        # Free-space cross-attention links. The central optical lane stays unobstructed.
        for j in range(9):
            for n in range(24):
                a=n*pi/12+j*.114
                r=2.5+j*.26;z=26.45+j*.65
                p=(r*cos(a),r*sin(a),z)
                if abs(p[0])<1.17 and 27.<z<30.4:continue
                self.add('node',p,self.rng.uniform(.021,.072),lamp=1.2)
                for m in [1,3,6]:
                    t=a+m*pi/12
                    q=(r*cos(t),r*sin(t),z+.54)
                    if abs(q[0])>1.1 and p[0]*q[0]>0:self.wire(p,q,.005,.24)
        for j in range(27):
            a=j*pi/13.5
            if abs(cos(a))>.24:
                self.add('pedestal',(6.92*cos(a),6.92*sin(a),26.),(.85,.7,1.52),a)
    def halls(self):
        for k in [0,1]:
            h=20.8-5.2*k
            for side in range(4):
                a=side*pi/2;u,v=cos(a),sin(a)
                def site(x,y,z):return x*u-y*v,x*v+y*u,h+z
                for d in [-1.,1.]:
                    for j in range(16):
                        y=-10.73-k*10-j*.523
                        for i in range(int(-y)-1):
                            x=d*(1.43+.93*i)
                            if abs(x)>-y:continue
                            height=3.24 if i<2 else self.rng.uniform(1.95,3.13)
                            if i>2 and (i%5==2 or j%7==0):height*=.42
                            if side==0 and not k and i==0:
                                if (d>0 and j in (3,6,7,12)) or (d<0 and j in (2,4,8,11,14)):
                                    x+=d*.253
                            if side==0 and i<3:
                                if not k:height=(4.7 if j%5==1 else 4.18)-.25*i
                                elif d>0.:
                                    # Recesses in the second gallery let the eye
                                    # see both the coolant supply and the city.
                                    height=.48 if 2<=j<6 or 8<=j<12 else 2.78-.09*i
                                else:height=2.66 if j%6<4 else 1.24
                            if side==0 and i==0 and j%4==1 and height>2.:
                                self.add('rack',site(x+.21*d,y,.0),(1.68,1.86,height),a-d*pi/2)
                            else:self.add('rackbank',site(x,y,0.),(.88,.481,height),a)
                            for bar in range(2):
                                self.add('rackbank',site(x+d*(bar-.5)*.38,y,height),(.334,.454,.17),a)
                        if side==0:
                            if not k:
                                self.service_bay(site,d,y,j,a)
                            for b in range(8):
                                x=d*(.944-.058*b)
                                z=.08+.042*(b%3)
                                self.wire(site(x,y-.55,z),site(x,y,z),.037,.82 if b%3==0 else .1,b*.149)
                            if not k and j in (4,10,14):
                                self.add('fin',site(1.43*d,y,3.48),(.6,.56,.84),a)
                                self.wire(site(1.1*d,y,2.76),site(.91*d,y,4.12),.117,.087)
                                self.wire(site(.91*d,y,4.12),site(0.,y,4.12),.133,.014)
                                for b in range(12):
                                    self.wire(site(1.47*d,y-.17+b*.03,4.01),site(0.,y-.17+b*.03,3.85),
                                              .027,.94 if b in (1,6) else .12)
                    if k==1 and side==0:
                        # Parallel jacketed sweeps feeding a gantry and its return.
                        # The highest tangents meet over the centre of the lane.
                        for y in (-23.24,-26.6,-28.67):
                            for b in range(5):
                                r=1.14+.17*b
                                start=site(d*r,y+.103*b,.1)
                                curve=[site(d*r*cos(t),y+.103*b+.69*sin(t),1.83+r*sin(t))
                                       for t in np.linspace(0.,pi/2,31)]
                                self.line([start]+curve,.154 if b%2==0 else .049,
                                          .019 if b%2==0 else 1.27,seed=b*.046,kind='return')
                                if b%2==0:
                                    for j in range(3,30,6):
                                        self.wire(curve[j],curve[j+1],.189,.11,kind='return')
                        for b in range(4):
                            x=d*(1.32+.39*b)
                            self.wire(site(x,-21.,3.42),site(x,-29.24,3.42),.16,.039,kind='return')
                    for b in range(9):
                        if k==1 and side==0:continue
                        x=d*(1.10+b*.092)
                        self.wire(site(x,-10.6-k*10,3.44),site(x,-19.18-k*10,3.44),.063,.74 if b in [1,6] else .04)
                    for b in range(4):
                        x=d*(.919-.076*b)
                        self.wire(site(x,-10.27-k*10,.51+.121*b),site(x,-19.1-k*10,.51+.121*b),.073,.55 if b==3 else .05)
    def service_bay(self,site,d,y,j,a):
        """Recessed cooling manifolds, extraction louvers, hinged inspection
        plates and task lights alternate on opposite sides of the passage."""
        def p(x,v,z):return site(d*x,y+v,z)
        def box(x,v,z,w,b,h,l=.0):
            self.add('baffle',p(x,v,z),(w,b,h),a,lamp=l)
        def tube(u,v,r,l=.0):self.wire(p(*u),p(*v),r,l)
        if j in ((3,7,12) if d>0 else (2,4,11)):
            box(1.17,.0,.17,.085,.483,3.97,.01)
            for i in range(4):
                v=(i-1.5)*.11
                x=.984+.059*(i%2)
                tube((x,v,.28),(x,v,3.88),.083,.083)
                for z in (1.12,1.94,3.06,3.69):
                    tube((x,v,z),(x,v,z+.071),.113,.136)
            for z in (.89,2.49,3.73):
                box(.941,.0,z,.046,.487,.038,.23)
        elif j in ((6,15) if d>0 else (8,14)):
            box(1.081,0.,.11,.21,.454,3.96,.026)
            for z in np.arange(.52,3.71,.076):
                box(.923,0.,z,.154,.429,.019,.098)
            for edge in (-.207,.207):
                box(.859,edge,.45,.05,.048,3.368,.091)
        elif j%4!=1:
            z=1.04+.47*((j+int(d))%4)
            box(.954,0.,z,.073,.426,.51,.015)
            box(.916,0.,z+.064,.032,.361,.398,.145)
            for k in range(3):
                box(.891,.109-k*.116,z+.33,.019,.041,.027,.23 if k else .73)
        if j in ((2,6,10,13) if d>0 else (1,4,9,15)):
            # Recessed work lights illuminate both the scuffed door edge and
            # the lower faces of the overhead fibre bridges.
            box(.916,.0,3.019,.123,.471,.122,.028)
            box(.842,.0,3.028,.036,.302,.041,1.27)
            box(1.31,.0,4.213,.578,.164,.124,.06)
            box(1.31,.0,4.337,.432,.108,.042,1.56)
        if j in (4,10,14):
            box(.631,0.,3.842,.811,.176,.114,.066)
            box(.631,0.,3.822,.694,.098,.032,1.06 if d<0 else .56)
    def dielectric(self):
        self.add('wafer',(0.,-35.,10.5),8.64)
        self.add('chip',(.0,-35.5,10.553),3.69,-.178)
        for d in (-1.,1.):
            for i in range(38):
                x=d*(1.55+i*.048)
                self.line([(x,-33.,10.56),(x,-35.72,10.56),(x+d*.59,-36.31,10.56),
                    (x+d*.59,-37.13,10.56),(x*.55,-38.68,10.56),(x*.55,-40.,10.56),
                    (x*.55,-40.36,5.32),(x*.55,-49.1,5.32)],.023,1.4 if i in (1,7,23,26) else .055)
            for n in range(6):
                self.add('rackbank',(d*4.87,-32.3-n*1.32,10.4),(1.23,1.2,.66))

    def probe_station(self):
        """Rotated package carrier, stacked memory, contact fingers, and
        opposing probe arms over the wafer. Keep the optical lane clear."""
        a=-.178;u,v=cos(a),sin(a)
        def local(x,y,h):
            return x*u-y*v,-35.5+x*v+y*u,10.553+h
        # Thin copper I/O traces leave each of the four edges of the carrier.
        for side in range(4):
            angle=pi*.5*side
            def pos(x,y,h):
                return local(x*cos(angle)-y*sin(angle),x*sin(angle)+y*cos(angle),h)
            for j in range(36):
                y=(j-17.5)*.082
                self.line([pos(1.64,y,.08),pos(1.83,y,.081),
                           pos(1.97,y,.007),pos(2.46,y*1.21,.005)],.024,.62 if j%7==0 else .128)
                self.add('socket',pos(1.651,y,.095),(.21,.044,.023),a+angle,lamp=.53)
            for y in (-1.21,.0,1.21):
                self.add('socket',pos(1.47,y,.079),(.174,.29,.063),a+angle,lamp=.23)
            for j in (-1,0,1):
                y=j*.563
                for k in range(5):
                    self.add('socket',pos(1.11,y,.092+k*.049),(.512,.512,.047),
                             a+angle,lamp=.18 if k%2 else .042)
                self.add('socket',pos(1.11,y,.338),(.447,.447,.052),a+angle,lamp=.36)
            for j in range(15):
                y=(j-7)*.115
                self.add('socket',pos(.781,y,.113),(.109,.051,.104),a+angle,lamp=.45)
            for y in (-1.21,1.21):
                self.add('drum',pos(1.218,y,.161),(.154,.154,.087))
        for d in (-1.,1.):
            for j in (-1,0,1):
                y=-35.+j*2.18
                x=d*(4.62-abs(j)*.62)
                self.add('silo',(x,y,10.426),(.816,.816,1.37))
                self.add('drum',(x,y,11.777),(.591,.591,.18))
                self.probe_id=d*(j+2)
                self.add('socket',(x-d*.56,y,11.697),(1.47,.438,.203),lamp=.12)
                self.add('socket',(x-d*.87,y,11.918),(.89,.321,.104),lamp=.39)
                probe=x-d*1.29
                self.add('drum',(probe,y,11.03),(.376,.376,.756))
                self.add('drum',(probe,y,10.91),(.274,.274,.129))
                self.add('drum',(probe,y,10.726),(.119,.119,.201))
                for s in (-1.,1.):
                    self.line([(x,y+.151*s,11.92),(probe,y+.151*s,11.92),
                               (probe,y+.151*s,11.26)],.034,.461)
                self.add('node',(probe,y,10.704),.088,lamp=1.63)
                self.probe_id=0.
    def power(self):
        for x,y,h in CHIMNEYS:
            self.add('cooler',(x,y,.0),(.69*h,.69*h,h))
            for b in (0,.13,.96):
                r=(.335 if b==0 else .309 if b==.13 else .22)*h
                for m in range(48):
                    a=m*pi/24;q=(m+1)*pi/24
                    self.wire((x+r*cos(a),y+r*sin(a),h*(b+.026)),(x+r*cos(q),y+r*sin(q),h*(b+.026)),.084,.14)
            for j in range(32):
                a=pi*j/16
                self.wire((x+.306*h*cos(a),y+.306*h*sin(a),.11*h),
                          (x+.363*h*cos(a+.14),y+.363*h*sin(a+.14),0.),.091,.115)
        for d in (-1.,1.):
            for j in range(12):
                for k in range(9):
                    x=d*(2.89+2.44*j);y=-41.75-.774*k
                    if j<2 and k%2==0:self.add('transformer',(x,y,5.206),.854)
                    else:self.add('station',(x,y,5.2),(1.79,.65,.93))
                    for offset in (-.49,.0,.49):
                        self.add('insulator',(x+offset,y,6.1),(.22,.22,.55))
                for b in range(3):self.wire((x+b*.49-.49,-41.,6.63),(x+b*.49-.49,-48.92,6.63),.039,.84)
            for j in range(7):
                x=d*(3.8+5.5*j)
                self.wire((x,-49.55,5.34),(x,-53.36,.34),.173,.64)
                self.wire((x,-53.36,.34),(x,-79.36,.34),.168,.38)
            for y in [-54.,-59.43,-64.81]:
                x=3.09*d
                self.add('rotor',(x,y,.035),2.64)
                self.add('transformer',(d*7.,y-2.,.013),1.29)
            for x in [6.6,13.,24.,38.]:
                for y in [-70.,-91.,-112.]:
                    self.add('tower',(d*x,y,0.),4.96)
                    for j in (-1,1):
                        xx=d*x+j*.928
                        for h in [2.33,3.08,3.84]:
                            self.line([(xx,y-21.*t/14,h-.963*sin(pi*t/14)) for t in range(15)],.024,.72)
    def plain(self):
        # Substations in service blocks with staggered densification toward the horizon.
        g=self.rng
        for i in range(138000):
            x,y=g.uniform(-271.,271.,2)
            if shore(x,y)<68. or abs(x)<43. and -102.<y<0.:continue
            if sin(x*.113+y*.092)+cos(y*.138-x*.021)<-1.24:continue
            x,y=round(x*1.6)/1.6,round(y*1.6)/1.6
            h=(.24+g.random()**5*5.3)*(.23 if abs(x)<167. and abs(y)<128. else .67)
            self.add('station' if h<2.4 else 'spire',(x,y,0.),(g.uniform(.53,1.74),g.uniform(.48,1.93),h))
            if i%3==1:self.add('drum',(x,y,h),(.32,.32,.37))
            if i%3==0:self.add('rackbank',(x,y,h),(.39,.47,.33))
        for j in range(20):
            phi=pi*j/10
            u,v=cos(phi),sin(phi)
            def site(r,x,z):return r*u-x*v,r*v+x*u,z
            start=67.2/shore(u,v)
            for branch in (-1,0,1):
                # The main bus follows a long clothoid-like sweep, then splits
                # into spurs. Keep the run up to the turbine arcade straight.
                spread=.101+.15*sin(14.113*j)
                for k in range(6 if branch==0 else 2):
                    offset=(k-2.5)*.224
                    path=[]
                    for i in range(73):
                        t=(i/72.)**1.65
                        r=start+301*t
                        q=max(0.,r-68.)
                        bend=spread*(q-21*sin(q/21.))
                        fork=branch*max(0.,q-23.-11.*sin(j*17.))**1.24*.13
                        if branch and not fork:continue
                        path.append(site(r,bend+fork+offset,.073))
                    self.line(path,.174 if k==2 else .072,
                              (1.28 if k==2 else .41)*(.39 if j%2 else 1.),
                              seed=j*.11+.01*k,kind='route')
            for i in range(27):
                x=start+5.+i*12
                for d in (-1.,1.):
                    self.add('spire',site(x,d*1.45,0.),(.36,.39,2.14),phi)
                    self.wire(site(x,d*1.45,2.14),site(x+12,d*1.45,2.14),.027,.208)
                    for k in range(16):
                        y=d*(1.82+.124*k)
                        self.add('insulator',site(x,y,0.),(.106,.106,.78),phi)
