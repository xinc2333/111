"""From the last keystroke to the locked model."""
from .horizon import *
from .stereo import Stereo
from . import post_10

class Camera:
    def __init__(self,a,base):
        self.a,self.base,self.program=a,base,base.program
        self.actor=getattr(a,'actor_type',Actor)(a,portrait=True)
        self.toy=texture10(a.ctx,'toy')
        self.program['puppet']=6
        self.program['collectible']=7
        self.screens={}
        for i,u in enumerate(('workers','chat','slides')):
            self.program[u]=i+8
            tx=a.ctx.texture((a.w,a.h),4,dtype='f2')
            tx.repeat_x=tx.repeat_y=False
            self.screens[u]=(a.ctx.framebuffer([tx]),tx,i+8)
        self.deck=False
    def draw(self,u,f,s):
        a=self.a;c=a.ctx
        fb,tx,n=self.screens[u]
        fb.use();fb.clear()
        c.enable(gl.BLEND)
        c.blend_func=gl.SRC_ALPHA,gl.ONE_MINUS_SRC_ALPHA,gl.ONE,gl.ONE_MINUS_SRC_ALPHA
        a.atlas.use(0);f(a,s);a.flush()
        c.disable(gl.BLEND);c.blend_func=gl.SRC_ALPHA,gl.ONE_MINUS_SRC_ALPHA
        a.f0.use()
    def render(self,vertices):
        a=self.a;s=a.t
        if 9580<=a.frame_no<=9793:self.actor.draw(s)
        if 164.51<s<169.701:
            if not self.deck:
                self.draw('slides',post_10.deck,s)
                self.deck=True
            self.draw('chat',post_10.chat,s)
        if 169.01<s<172.81:self.draw('workers',print10.tiles,s)
        self.actor.tex.use(6);self.toy.use(7)
        for fb,tx,n in self.screens.values():tx.use(n)
        self.base.render(vertices=vertices)

def headliner(a,s):
    if s<159.829:outset(a,s)
    if 159.416<s<162.89:
        pop=ease(159.428,159.863,s)
        dock=ease(159.772,160.276,s)
        k=pop*(1.-ease(162.407,162.761,s))
        x=953.+453.*dock
        y=483.-342.*dock
        z=.854+pop*.146-.494*dock
        a.flare(x-438*z,y,390*z,(.53,.238,.07),.16*k)
        a.image('openai',x-438*z,y,248*z,248*z,P,k)
        a.text('GPT-5',x+172*z,y+3*z,291*z,P,'en',.5,k,-8.1*z)
        a.text('Sam Altman',1405,251,42,post_10.SAND,'en',.5,k*ease(160.241,160.604,s),2.9)
    if 163.053<s<164.812:outset(a,s)

class Relay(Horizon):
    cuts=[9558,9774,9903,9986,10159,10346,10593]
    date_track=[(n,x) for n,x in Horizon.date_track if n!=5120]
    dates=[(9558,4576),(9593,4600),(9751,4629),(9774,4670),(9837,4708),(9850,4740),(9875,4774),(9903,4980),(10131,5010),(10159,5050),(10312,5101),(10346,5190),(10387,5220),(10414,5260),(10483,5290),(10503,5330),(10593,5355)]
    def shot(self,i):return 'relay'
    def material(self,k):
        src=code('vertigo.glsl')
        room=src[:src.index('vec3 cornea')]+src[src.index('float cap10'):]
        return '\n'.join([room,code('archive_light.glsl'),'uniform sampler2D workers,chat,slides;',
                          code('carry_10.glsl'),code('hinge_10.glsl'),code('workshop_10.glsl'),code('relay_10.glsl')])
    def program(self,k):
        if k not in self.nodes:self.nodes[k]=Camera(self,Reel.program(self,k))
        return self.nodes[k]
    def title(self,s):
        if s<164.812:headliner(self,s)
        else:post_10.printing(self,s)
