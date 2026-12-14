"""Ocean surface and spray for the harbour and whale scenes."""
from pathlib import Path
import os,sys,subprocess as sp,time,types,math
import numpy as np
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
os.chdir(ROOT)
sys.path.insert(0,str(ROOT))
from scenes.opening import TRACK,graded,FF,Journal
from scenes.edition import First
from scenes.reels import Reel,code
from scenes.harbour import Harbour,TideDesk
from scenes.east import East,Stage08,weights
from scenes.tide import ease,vec,FOAM,AZURE
from PIL import Image,ImageDraw,ImageFont

def posture(s):
    # Pivot the badge out of the water before settling it on the same
    # quarter-beat as the headline. Keep its engraved optical diameter.
    dt=s-113.317
    arrive=ease(112.38,113.841,s)
    rise=ease(112.99,114.338,s)
    finish=ease(114.338,115.069,s)
    aside=ease(114.947,115.894,s)
    slide=ease(117.238,117.869,s)
    x=1130.-170.*arrive-473.*aside-182.*slide
    y=854.-536.*rise+25.*finish-10.*aside+73.*slide
    amp=ease(113.82,114.72,s)
    diameter=870.-174.*rise-17.*finish-98.*aside-91.*slide
    angle=-.218*(1.-rise)+.078*math.sin(4.01*dt-1.14)*(1.-finish)
    drift=(1.-slide)*amp
    return x,y-4.5*math.sin(2.59*dt)*drift,diameter,angle+.0075*math.sin(2.045*dt)*drift

def adapted(fn):
    # Copy this call's function environment. The product modules retain their
    # original bindings even when imported by a later proof in this process.
    return types.FunctionType(fn.__code__,dict(fn.__globals__,posture=posture,breakwater=breakwater),fn.__name__,fn.__defaults__,fn.__closure__)
def droplets():
    # Launch spray from the waterline. The two fans have different
    # velocity distributions because the fin and tail clear at different times.
    rng=np.random.default_rng(1950)
    blocks=[]
    for n,x,y,lo,hand,scale in [(415,1266.,559.,113.065,1,1.),(270,737.,565.,113.257,-1,.79),
                               (329,613.,574.,113.472,-1,.51),(251,1212.,583.,113.501,1,.42)]:
        r=rng.random((n,7))
        size=.92+3.27*r[:,5]**4
        blocks.append([x+135*(r[:,0]-.5),y+28*(r[:,1]-.5),
                       (.62*r[:,0]+.62*r[:,2]-.17)*hand*690*scale,
                       -scale*(147.+984*r[:,3]),lo+.276*r[:,4],size,.64*r[:,6]+.27])
    return np.concatenate(blocks,axis=1)
DROPS=droplets()
def breakwater(a,s):
    if not 113.04<s<114.79:return
    x,y,vx,vy,lo,d,k=DROPS
    u=s-lo
    pos=vec(x+vx*u,y+vy*u+1080.*u*u)
    f=np.clip(16.*u,0,1)*np.clip((1.09-u)*3.9,0,1)*np.clip((613.-pos[:,1])/104.,0,1)
    sel=f>.005
    if not sel.any():return
    f=(f*k)[sel];p=pos[sel];r=d[sel]
    a.sparks(p,r*3.57,AZURE,.51*f,2)
    a.sparks(p,r,FOAM,f,1)
    trail=vec(vx[sel],vy[sel]+2160*u[sel])
    a.lines(p,p-trail*.006,FOAM,r*.55,f*.69)
class Desk(TideDesk):
    render=adapted(TideDesk.render)
class Stage(Stage08):
    render=adapted(Stage08.render)
letterpress=adapted(weights)
def sea():
    return (HERE/'water.glsl').read_text(encoding='utf8')
class A(Harbour):
    title=adapted(Harbour.title)
    def material(self,k):
        return super().material(k).replace(code('tide.glsl'),sea())
    def program(self,k):
        if k not in self.nodes:self.nodes[k]=Desk(self,Reel.program(self,k))
        return self.nodes[k]
class B(East):
    def material(self,k):
        return super().material(k).replace(code('tide.glsl'),sea())
    def program(self,k):
        if k not in self.nodes:self.nodes[k]=Stage(self,Reel.program(self,k))
        return self.nodes[k]
    def title(self,s):
        if s<117.56:
            breakwater(self,s)
            letterpress(self,s)
        else:super().title(s)
