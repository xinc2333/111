"""The sanctuary above the outer reefs, seen from the departing arch."""
from math import pi
import numpy as np
from scenes import coast


class Headland:
    # The three retaining walls share the wind field's random sequence.
    foundations={(-21,23):(-20.,10.1,23.),(28,52):(27.,10.18,51.),(-32,53):(-32.,17.,53.)}

    def blocks(self,center,size,kinds,rot=0):
        first=center[0]
        if len(center) in (3,10) and abs(first[0])>16 and first[1]>9:
            self.rand.random(len(center))
            return
        super().blocks(center,size,kinds,rot)

    def outcrop(self,x,z,h,r,key):
        super().outcrop(x,z,h,r,key)
        if (x,z) not in self.foundations and h>4.9:return
        data=self.buff[-1].reshape(88,181,10)
        p=data[...,:3]
        X,Y,Z=np.moveaxis(p,-1,0)
        if (x,z) in self.foundations:
            tx,bed,tz=self.foundations[x,z]
            # Saw the bed down to the rock ledge before laying the
            # stereobate. The whole wall descends below that level.
            cap=bed-.26+.093*np.cos(2.3*X+Z)+.074*np.cos(5.4*Z-X)
            Y[:]=np.minimum(Y,cap)
        else:
            # Undercut sea stacks. Bedding dips in opposite directions
            # across the channel; split a sliver off each eroded shoulder.
            u=np.linspace(0.,2.*pi,181)
            t=np.linspace(0.,1.,88)[:,None]
            dip=1. if x>0 else -1.
            beds=Y+.46*dip*(X-x)+.22*(Z-z)+.078*np.sin(3.4*X+6.2*Z)
            notch=np.exp(-((beds+1.08)/.275)**2)
            joint=np.exp(-((np.sin(3.5*u+.27*Y+key)*5.61)**2))
            spur=(.18*np.sin(3.*u+key)+.11*np.cos(7.*u-key)+
                  .12*np.sin(1.4*Y+key)-.115*notch-.129*joint-.034*np.tanh(3.*np.sin(7.*beds)))
            radial=np.maximum(.42,1.+spur)
            X[:]=x+(X-x)*radial+.173*dip*t*t
            Z[:]=z+(Z-z)*radial-.087*t
            Y[:]+=t*t*(-.27*dip*(X-x)+.041*np.sin(12.*X+3.1*Z))
        p[:,-1]=p[:,0]
        v,u=np.gradient(p,axis=(0,1))
        data[...,3:6]=coast.normalized(np.cross(u,v))

    def sanctuary(self,x,y,z):
        # The underside is masonry, not an emissive plane. Each course
        # steps back to support a colonnade and a tiled double-pitch roof.
        # A levelled, elliptical rock shelf supports all four corners.
        # Continue below the eroded valleys so no masonry breaks through
        # to the visible lower cliff.
        u=np.linspace(0.,2.*pi,181)
        t=np.linspace(0.,1.,43)[:,None]
        shoulder=np.interp(t,[0.,.12,.18,.49,.92,1.],[0.,.71,.93,1.05,1.16,1.29])
        fold=.048*np.sin(9.*u+.4*z+2*t)+.025*np.sin(17.*u+7.*t)+.014*np.cos(25.*u+3.*t)
        radial=shoulder*(1.+fold)
        cap=y-.33-4.12*t**2+.105*np.cos(12.*u+t)*shoulder
        self.skin(coast.xyz(x+5.53*radial*np.cos(u),cap,z+4.32*radial*np.sin(u)),6,.337)
        self.blocks([(x,y-.418,z)],[6.75,1.068,4.94],4)
        for j in range(3):
            stones=[]
            for i in range(8):
                dx=(i-3.5)*.891+.085*(j%2)
                stones.append((x+dx,y+.011-.356*j,z-2.459+.034*np.cos(j+i)))
            self.blocks(stones,[.882,.344,.288],4)
        for dy,w,b,h in [(.22,7.39,5.51,.18),(.38,7.06,5.23,.168),
                         (.51,6.76,4.97,.13),(3.53,6.44,4.66,.376),
                         (3.76,6.77,4.95,.124),(3.884,7.13,5.29,.135)]:
            self.blocks([(x,y+dy,z)],[w,h,b],4)
        profile=[(.569,.337),(.678,.337),(.732,.29),(.764,.296),
                 (.82,.249),(2.9,.21),(3.003,.235),(3.036,.22),
                 (3.091,.221),(3.149,.292),(3.208,.324),(3.246,.321)]
        for i in range(6):
            for side in (-1.,1.):
                X=x+(i-2.5)*1.11
                Z=z+side*1.915
                coast.World.ring(self,X,Z,[(y+h,r) for h,r in profile],4,44,-.012)
                self.blocks([(X,y+3.292,Z)],[.728,.134,.728],4)
        self.blocks([(x+(i-12)*.275,y+3.699,z-2.39) for i in range(25)],
                    [.125,.191,.276],4)
        # Recessed tympanum, deep eaves and rounded ridge tiles.
        for side in (-1.,1.):
            a=np.linspace(0.,1.,17)
            b=np.array([-1.,1.])[:,None]
            plane=coast.xyz(x+side*3.761*a,y+4.917-a*1.003,z+b*2.82)
            self.skin(plane,4,.33)
            for k in (-1.,1.):
                gable=coast.xyz(x+side*3.46*a,y+3.927+.92*(1.-a)*(.5+.5*b),z+k*2.369)
                self.skin(gable,4,.07)
                rake=coast.xyz(x+side*3.761*a,y+4.851-a*1.003+b*.082,z+k*2.82)
                self.skin(rake,4,.8)
            t=np.linspace(0.,pi,8)[:,None]
            for Z in np.linspace(-2.75,2.75,26):
                self.skin(coast.xyz(x+side*3.76*a,y+4.917-1.003*a+.053*np.sin(t),
                                    z+Z+.049*np.cos(t)),4,.715)
        self.blocks([(x,y+4.946,z)],[.172,.126,5.776],4)

    def build(self):
        # Add the sanctuaries to the coast before packing the vertex stream.
        super().build()
        for p in self.foundations.values():self.sanctuary(*p)
        blank=np.concatenate([self.cage.get(k,b[:,:3]) for k,b in enumerate(self.buff)])
        return np.hstack((np.vstack(self.buff),blank)).astype('f'),np.concatenate(self.ind)
