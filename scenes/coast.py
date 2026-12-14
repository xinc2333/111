"""Coastal observatory. Geometry shared by the film and the offline WebGL walk."""
from math import pi,sin,cos,sqrt
from functools import lru_cache
import numpy as np
def normalized(q):return q/np.maximum(1.e-9,np.linalg.norm(q,axis=-1,keepdims=True))
def xyz(*v):return np.stack(np.broadcast_arrays(*v),-1)
@lru_cache(None)
def ids(h,w):
    lo=np.arange(w*(h-1)).reshape(h-1,w)[:,:-1].ravel()[:,None]
    return (lo+[0,w,1,w,w+1,1]).flatten().astype('u4')

class World:
    def __init__(self):
        self.buff=[];self.ind=[];self.n=0
        self.rand=np.random.default_rng(167)
    def skin(self,p,kind=0,key=.5,uv=None,normals=None):
        h,w=p.shape[:2]
        if normals is None:
            b,a=np.gradient(p,axis=(0,1))
            normals=normalized(np.cross(a,b))
        v=np.empty((h,w,10),'f')
        v[...,:3]=p;v[...,3:6]=normals
        v[...,6]=kind;v[...,7]=key
        if uv is None:
            v[...,8]=np.linspace(0,1,w)
            v[...,9]=np.linspace(0,1,h)[:,None]
        else:v[...,8:]=uv
        self.buff.append(v.reshape(-1,10));self.ind.append(ids(h,w)+self.n);self.n+=h*w
    def blocks(self,center,size,kinds,rot=0):
        # Split normals at each edge. The last channels carry distances to adjacent cuts.
        cen=np.array(center).reshape(-1,1,3)
        dim=np.broadcast_to(np.array(size), (len(cen),3)).reshape(-1,1,3)
        a=np.broadcast_to(np.asarray(rot),(len(cen),))[:,None]
        faces=[]
        keys=self.rand.random(len(cen))
        for axis in range(3):
            A=np.eye(3)[axis];B=np.roll(A,1);C=np.roll(A,2)
            for sig in [-1,1]:
                corners=(sig*A+np.array([-1,1,-1,1])[:,None]*B+np.array([-1,-1,1,1])[:,None]*C)
                p=corners[None]*dim*.5
                u=p[...,0]*np.cos(a)-p[...,2]*np.sin(a)
                p[...,2]=p[...,2]*np.cos(a)+p[...,0]*np.sin(a);p[...,0]=u
                v=np.empty((len(cen),4,10),'f')
                v[...,:3]=p+cen
                v[...,3]=sig*(A[0]*np.cos(a)-A[2]*np.sin(a))
                v[...,4]=A[1]*sig
                v[...,5]=sig*(A[2]*np.cos(a)+A[0]*np.sin(a))
                v[...,6]=np.broadcast_to(kinds,(len(cen),))[:,None]
                v[...,7]=keys[:,None]
                v[...,8:]=[[0,0],[1,0],[0,1],[1,1]]
                faces.append(v)
        v=np.concatenate(faces,0).reshape(-1,10)
        self.buff.append(v)
        self.ind.append((np.arange(0,len(v),4,dtype='u4')[:,None]+np.array([0,1,2,1,2,3],'u4')+self.n).ravel());self.n+=len(v)
    def ring(self,x,z,profile,kind,div=48,grooves=0):
        a=np.linspace(0,2*pi,div+1)
        y,r=np.array(profile).T.reshape(2,-1,1)
        radius=r+grooves*(.5+.5*np.cos(22*a))**1.2
        self.skin(xyz(x+radius*np.cos(a),y,z+radius*np.sin(a)),kind,self.rand.random())
    def vault(self,ox,oz,side,width,height,depth,count):
        # Radial wedge stones, raised key, double carved mouldings and bronze fillet.
        basis=np.array([[(1-side),0,side],[0,1,0],[side,0,1-side]],float)
        base=np.array([ox,height,oz])
        for j in range(count):
            key=j==count//2
            a=np.linspace((j+.009)*pi/count,(j+.991)*pi/count,5)
            stations=np.array([[.58,.68],[.58,.97],[.51,.998],[.462,1.002],[.461,1.088],[.397,1.109],[.367,1.12],[.314,1.145],[.29,1.14],[.073,1.145],[0,1.086],[0,.92],[0,-.92],[0,-1.086],[.073,-1.145],[.292,-1.14],[.331,-1.155],[.42,-1.109],[.46,-1.102],[.46,-1.002],[.52,-.998],[.58,-.97],[.58,-.68]]).T
            radius=width+stations[0,:,None]-.121*key
            d=depth*stations[1,:,None]*(1.+.09*key)
            p=xyz(radius*np.cos(a),radius*np.sin(a),d)@basis+base
            self.skin(p,3 if key else 0,self.rand.random())
        for b in (-1,1):
            a=np.linspace(0,pi,79)
            ring=np.linspace(-pi,pi,9)[:,None]
            rad=width+.12+.021*np.cos(ring)
            self.skin(xyz(rad*np.cos(a),rad*np.sin(a),b*depth*1.152+.022*np.sin(ring))@basis+base,3)
    def column(self,x,z):
        # Chamfered stone courses with a recessed bedding seam. The top course
        # is flush with the bronze plate. No coincident faces at the junctions.
        profile=[(-.017,.647),(.008,.664),(.043,.664),(.049,.659),
                 (.056,.637),(.064,.635),(.071,.643),(.176,.643),
                 (.184,.636),(.195,.613),(.207,.611),(.215,.623),
                 (.228,.637),(.24,.634),(.252,.609),(.252,.55)]
        corners=np.array([[-1,-1],[1,-1],[1,1],[-1,1],[-1,-1]],float)
        yy,rr=np.array(profile).T.reshape(2,-1,1)
        for lo,hi in zip(corners,corners[1:]):
            xz=lo+np.array([0.,.012,.988,1.])[:,None]*(hi-lo)
            self.skin(xyz(x+xz[:,0]*rr,yy,z+xz[:,1]*rr),0,.58)
        self.blocks([(x,h,z) for h in [.275,3.511,3.627,3.769]],[(d,h,d) for d,h in [(1.19,.05),(1.045,.111),(1.197,.122),(1.341,.176)]],[3,0,3,0])
        self.ring(x,z,[(.298,.529),(.311,.544),(.319,.544),(.322,.526),(.329,.525),(.335,.556),(.348,.574),(.361,.58),(.379,.579),(.399,.562),(.42,.54),(.444,.472),(.467,.472),(.511,.491),(.53,.445),(.57,.417)],0,128)
        self.ring(x,z,[(.554,.431),(.612,.425),(.705,.415),(1.51,.404),(2.78,.365),(3.011,.366),(3.043,.391)],0,220,-.026)
        self.ring(x,z,[(3.03,.396),(3.06,.422),(3.1,.423),(3.12,.37),(3.16,.378),(3.206,.412),(3.36,.452),(3.38,.507),(3.418,.522),(3.437,.51),(3.46,.51)],0)
        for h,r in [(.573,.446),(.628,.437),(3.091,.431),(3.179,.396),(3.381,.501)]:
            self.ring(x,z,[(h-.014,r-.015),(h-.011,r),(h+.007,r),(h+.015,r-.015)],3)
        a=np.arange(18)*pi/9.
        self.blocks(xyz(x+.438*np.cos(a),3.288,z+.438*np.sin(a)),[.039,.133,.083],3,a)
    def cloth(self,x,z,w,h,bottom,seed):
        u=np.linspace(0.,1.,67);d=np.linspace(0.,1.,93)[:,None]
        p=xyz(x+(u-.5)*w,3.619-h*d+.664*d**12*np.abs(u-.5),z+.049*np.cos(23.*u+1.8*d))
        # Two fabric faces, a thicker folded border, and a closed selvedge.
        # Matched UVs let the wind deform seam and faces together.
        uv=xyz(u,d)
        e=np.minimum(np.minimum(u,1.-u)*w,np.minimum(d,1.-d)*h)
        half=.0036+.0065*np.exp(-((e-.008)/.007)**2)
        front=p-xyz(0,0,half)
        back=p+xyz(0,0,half)
        self.skin(front,5,seed,uv)
        self.skin(back,5,seed,uv)
        for edge in ((slice(None),0),(slice(None),-1),(0,slice(None)),(-1,slice(None))):
            self.skin(np.stack([front[edge],back[edge]]),5,seed,
                      np.stack([uv[edge],uv[edge]]))
    def garland(self,x,y,z,n,seed):
        g=self.rand
        j=np.arange(n)
        u=g.random(n)
        extent=g.uniform(.4,1.6)
        m=xyz(x+.097*np.sin(7*u+seed)+g.uniform(-.105,.105,n),y-u*extent,z+.08*np.sin(11*u)+g.uniform(-.127,.127,n))
        a=g.random(n)*2*pi
        size=g.uniform(.062,.227,n)
        edge=xyz(np.sin(a),0,np.cos(a))*size[:,None]*.423
        lean=xyz(np.cos(a),g.uniform(-1.,.23,n),-np.sin(a))*size[:,None]
        self.leaves(m,edge,lean,7)
    def leaves(self,center,right,along,kind):
        right,along,_=np.broadcast_arrays(right,along,center)
        v=np.empty((len(center),4,10),'f')
        v[:,:,:3]=center[:,None]+np.stack([np.zeros_like(right),right+.438*along,-right+.436*along,along],1)
        v[:,:,3:6]=normalized(np.cross(right,along))[:,None]
        v[:,:,6]=kind;v[:,:,7]=self.rand.random((len(center),1))
        v[:,:,8:]=[[.5,0],[1,.46],[0,.46],[.5,1]]
        self.buff.append(v.reshape(-1,10))
        self.ind.append((np.arange(len(center),dtype='u4')[:,None]*4+np.array([0,1,2,1,2,3],'u4')+self.n).ravel())
        self.n+=4*len(center)
    def outcrop(self,x,z,h,r,key):
        # A denser, coherent displacement field resolves weathered beds and
        # furrows against the sky without vibrating the distant silhouette.
        g=self.rand
        rough=g.uniform(-.047,.047,(30,61))
        u=np.linspace(0,pi*2,181)
        y=np.linspace(0,1,88)[:,None]
        wave=.163*np.sin(u*5+key*11)+.127*np.sin(u*11-key)+.079*np.cos(19*u)
        profile=np.interp(y,[0,.135,.46,.66,.77,.881,.933,.975,1],[1.3,1,.871,.75,.714,.663,.56,.386,0])
        samples=np.stack([np.interp(u,u[::3],row) for row in rough])
        jagged=np.stack([np.interp(y[:,0],y[::3,0],c) for c in samples.T],1)
        fold=2*pi*y*(11+key*.54)+.52*np.sin(7*u+key)+.22*np.cos(13*u-key*.81)
        fault=.011*np.sin(39*u+5*y+key)+.006*np.cos(65*u-3.3*y-key)
        ax=r*(profile*(1.+wave)+jagged*.69+.056*np.cos(22*u+3*y)+fault+.013*np.tanh(4*np.sin(fold)))
        ay=y*h*(1.+.063*np.sin(u*4+key)+.044*np.sin(u*17-4*y))+.052*h*np.sin(u*7+1.25*y)*(1-y)
        p=xyz(x+ax*np.sin(u)+.18*r*y,ay-3.1,z+ax*np.cos(u))
        p[:,-1]=p[:,0];p[-1,:]=[x+r*.18,h-3.,z]
        self.skin(p,6,key)
    def build(self):
        g=self.rand
        # Floating stone path and exterior parapet. Camera advances along positive z.
        self.blocks([[0,-1.61,4.8]],[6.14,2.94,20.2],6)
        xx=[];size=[];kind=[]
        for j in range(21):
            for i in range(-3,4):
                xx.append((i*.875,g.uniform(-.105,-.097),-4.97+j*.972))
                size.append((.868,.2,.963));kind.append(1 if abs(i)<2 else 2)
        for side in (-1,1):
            for j in range(14):
                for dx,w,h,k in [(1.349,.053,.018,3),(1.436,.044,.017,3),(2.993,.24,.161,0)]:
                    xx.append((dx*side,.004,-4.702+j*1.46));size.append((w,h,1.443));kind.append(k)
        self.blocks(xx,size,kind)
        for sign in [-1,1]:
            for j in range(5):
                z=j*4.68-4.
                x=sign*2.34
                self.column(x,z)
                if j<4:
                    self.vault(x,z+2.34,1,1.876,3.795,.398,15)
                    if (sign==1 and j!=2) or (sign<0 and j in (0,2,3)):
                        self.cloth(x-.713*sign,z,.662,2.483+.48*g.random(),.6,g.random())
                    for i in range(8):
                        self.garland(x-.441*sign,3.66+g.random()*.25,z+g.uniform(-.62,.63),27,g.random()*6.)
            self.blocks([[sign*2.34,6.473,5.35],[sign*2.34,6.62,5.35]],[[.73,.63,19.7],[.924,.127,19.7]],[0,3])
        for j in range(5):
            z=j*4.68-4.
            self.vault(0,z,0,1.858,3.796,.412,17)
            self.blocks([[0,6.447,z],[0,6.783,z]],[[5.633,.598,.766],[5.686,.118,.964]],[0,0])
        for i,(x,z,h,k) in enumerate([(-10,7,10,4.7),(13,2,13,6),(-21,23,14,8),(-17,34,11,5.1),(-32,53,21,13),(-11,42,8,5.2),(28,52,14,10),(30,21,11,7.24),(18,33,7.5,3.92),(24,34,8.5,4.26),(-5.51,19,4.9,1.4),(6.92,19.24,4.48,1.13),(-6,-3,8,3.2),(-3,-22,27,12),(16,-9,18,9)]):
            self.outcrop(x,z,h,k,.64*i)
        # Small temple crowning the cliff.
        for x,y,z in [(-20,10.1,23),(27,10.18,51),(-32,17.,53)]:
            poles=[(x+i*1.21,y+1.59,z+j*3.34) for i in range(-2,3) for j in (-.5,.5)]
            self.blocks(poles,[.42,3.7,.42],0)
            self.blocks([(x,y,z),(x,y+3.61,z),(x,y+3.95,z)],[[7,1.3,5],[6.4,.52,4.6],[6.8,.24,5]],0)
        n=1320
        s=g.choice([-1.,1.],n)
        x=s*g.uniform(1.85,3.,n);z=g.uniform(-4.6,14.9,n)
        d=g.uniform(.076,.448,n)
        a=g.uniform(0,pi*2,n)
        # Keep grass from poking through the tops of the plinths.
        free=np.abs((z+4.+2.34)%4.68-2.34)>.94
        self.leaves(xyz(x[free],-.012,z[free]),xyz(np.sin(a),0,np.cos(a))[free]*.038,xyz(.54*np.cos(a),1.,-.54*np.sin(a))[free]*d[free,None],7)
        n=266
        self.leaves(xyz(g.uniform(-3.,3.,n),g.uniform(.13,4.7,n),g.uniform(-4.,16.,n)),xyz(.024,.023,0),xyz(-.036,.043,.015),8)
        return np.vstack(self.buff),np.concatenate(self.ind)
