"""One lens and one input track for the interactive world and its film pass."""
from .coast import World
from .reels import code
import numpy as np,math
from math import sin,cos,pi
import moderngl as gl
from functools import lru_cache
from .chair_10 import r
# sample positions are integrated from these accelerated press/release curves
presses={'up':[(193.29,195.873),(196.403,199.018)],'left':[(194.523,194.908),(196.891,197.27)],
         'right':[(195.023,195.542),(196.438,196.574),(197.681,198.086)],'down':[(195.902,196.35)]}
def power(k,s):
    return sum(r(a-.035,a+.064,s)*(1.-r(b,b+.114,s)) for a,b in presses[k])
@lru_cache(None)
def walk():
    track=[]
    x,z,yaw=0.,-3.23,0.
    dt=1./240
    for i in range(240*9):
        s=193.+i*dt
        turn=(power('right',s)-power('left',s))*1.19
        speed=(power('up',s)*4.13-power('down',s)*3.33)
        yaw+=turn*dt
        x=min(1.19,max(-1.19,x+speed*sin(yaw)*dt))
        z+=cos(yaw)*speed*dt
        track.append((s,x,z,yaw,turn,speed))
    return np.array(track).T
def pose(s):
    data=walk()
    x,z,yaw,turn,speed=[np.interp(s,data[0],col) for col in data[1:]]
    dive=r(198.466,200.249,s)
    step=(s-193.795)*pi/.35928
    fall=1-r(193.135,193.991,s)
    scale=(1.-fall)*speed/3.94
    y=1.581+.047*cos(2*step)*scale+fall*2.44-dive*2.61
    x+=.039*sin(step)*scale+2.54*dive
    pitch=.091-.734*fall+.032*sin(3.26*s)+.009*sin(step*2)*scale-.577*dive-.107*r(197.157,198.187,s)
    roll=.029*turn+.009*sin(step)*scale-.102*fall
    return (x,y,z+6.3*dive),(yaw,pitch,roll),1.304-.107*fall-.036*speed+.134*dive

def shader(file):
    return '#version 430\n'+code('shore_11.shared')+'\n'+code(file)
@lru_cache(None)
def build():return World().build()

class Coast:
    def __init__(self,a):
        self.a=a;c=a.ctx
        p,i=build()
        self.color=c.texture((a.w,a.h),4,dtype='f2')
        self.color.repeat_x=self.color.repeat_y=False
        self.fb=c.framebuffer([self.color],c.depth_renderbuffer((a.w,a.h)))
        self.depth=c.depth_texture((4096,4096))
        self.depth.repeat_x=self.depth.repeat_y=False
        self.depth.compare_func=''
        self.depth.filter=gl.NEAREST,gl.NEAREST
        self.sm=c.framebuffer(depth_attachment=self.depth)
        self.land=c.program(vertex_shader=shader('shore_11.vert'),fragment_shader=shader('shore_11.frag'))
        self.sky=c.program(vertex_shader=shader('horizon_11.vert'),fragment_shader=shader('horizon_11.frag'))
        self.bg=c.vertex_array(self.sky,[])
        self.land['shadowTex']=10
        self.geo=c.vertex_array(self.land,[(c.buffer(p),'3f 3f 4f','position','normal','item')],c.buffer(i))
        self.prev=-1
    def draw(self,s):
        a=self.a;c=a.ctx
        loc,ang,lens=pose(s)
        for pr in [self.sky,self.land]:
            pr['clockS']=s-193.
            pr['eye']=loc;pr['angles']=ang
            pr['jitter']=a.aa;pr['lens']=lens
        c.enable(gl.DEPTH_TEST)
        if self.prev!=a.frame_no:
            self.sm.use();self.sm.clear(depth=1.)
            self.land['shadowPass']=1
            self.color.use(10)
            self.geo.render()
            self.prev=a.frame_no
        self.fb.use();self.fb.clear(depth=1.)
        self.depth.use(10)
        self.land['shadowPass']=0
        self.geo.render();self.bg.render(vertices=3)
        c.disable(gl.DEPTH_TEST);a.f0.use()
        self.color.use(11)
