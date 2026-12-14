"""The fourth refrain spans 48 beats."""
from .refine import *
from .chair_10 import Actor
from .rush import Rush
from .faces import mark
from . import assembly_10 as print10
class Lens10:
    def __init__(self,a,base,kind):
        self.a,self.base,self.program,self.kind=a,base,base.program,kind
        self.actor=Actor(a)
        self.program['puppet']=6
        self.first=kind=='vertigo'
        if self.first:
            self.program['collectible']=7
            self.toy=texture10(a.ctx,'toy10')
        else:
            self.crowd=texture10(a.ctx,'queue10')
            self.program['crowd']=8
            self.program['workers']=9
            self.terminal=a.ctx.texture((a.w,a.h),4,dtype='f2')
            self.terminal.repeat_x=self.terminal.repeat_y=False
            self.fb=a.ctx.framebuffer([self.terminal])
    def render(self,vertices):
        a=self.a;s=a.t
        if 160.28<s<163.04 or 164.67<s<166.56:self.actor.draw(s,s>164.67)
        else:self.actor.tex.use(6)
        if self.first:self.toy.use(7)
        else:
            if 168.<s<171.1:
                c=a.ctx
                self.fb.use();self.fb.clear()
                c.enable(gl.BLEND)
                c.blend_func=gl.SRC_ALPHA,gl.ONE_MINUS_SRC_ALPHA,gl.ONE,gl.ONE_MINUS_SRC_ALPHA
                a.atlas.use(0);print10.tiles(a,s);a.flush()
                c.disable(gl.BLEND);c.blend_func=gl.SRC_ALPHA,gl.ONE_MINUS_SRC_ALPHA
                a.f0.use()
            self.crowd.use(8);self.terminal.use(9)
        self.base.render(vertices=vertices)

def outset(a,s):
    if s<159.801:
        u=ease(159.33,159.855,s)
        k=1.-ease(159.397,159.668,s)
        x,y=758+25*u,707-214*u
        a.flare(x,y,110,EM,.54*k)
        a.rect(x,y,19,39,P,k)
    if 159.824<s<162.597:
        z=ease(159.849,160.087,s)
        k=z*(1.-ease(161.033,161.483,s))
        x=1508.+54.*(1.-z)-125.*ease(160.553,160.898,s)
        y=451-261*ease(160.13,160.56,s)
        a.flare(x,y,615,(.31,.158,.07),.318*k)
        a.text('GPT-5',x+3,y+7,206,N,'en',.5,k*.49,-7)
        a.text('GPT-5',x,y,206,P,'en',.5,k,-7)
    if 163.049<s<165.029:
        k=ease(163.382,163.708,s)*(1-ease(164.481,164.671,s))
        logo(a,'gemini',58,207,282,k*ease(163.232,163.676,s))
        reveal(a,'Nano',57,371,138,163.158,s,P,'en',k,.305,41,-4.1)
        reveal(a,'Banana',57,513,126,163.242,s,(1.,.787,.278),'en',k,.28,37,-4.1)
        reveal(a,'生成桌面手办模型',64,686,42,163.344,s,P,'body500',k)
    if s>164.812:print10.send(a,s)

class Horizon(House,Typography,Reel):
    native=1920
    cuts=[9558,9774,9903,9986,10094,10248,10346,10593]
    date_track=[(4460,20250721),(4600,20250807),(4670,20250826),(4740,20250900),(4980,20260129),(5050,20260205),(5120,20260306),(5190,20260407),(5260,20260421),(5330,20260609),(5400,20260800)]
    dates=[(9558,4576),(9593,4600),(9751,4629),(9774,4670),(9837,4708),(9850,4740),(9875,4774),(9903,4980),(10071,5014),(10094,5050),(10226,5083),(10248,5120),(10325,5150),(10346,5190),(10426,5220),(10449,5260),(10483,5290),(10503,5330),(10593,5355)]

    def layout(self,txt,f,res):
        if f=='term':return self.compose(str(txt),'figures',res)
        return super().layout(txt,f,res)
    def shot(self,i):return 'vertigo' if i<9914 else 'wings'
    def material(self,k):return code('vertigo.glsl')+'\n'+code('desk_10.glsl' if k=='vertigo' else 'wings_10.glsl')
    def program(self,k):
        if k not in self.nodes:self.nodes[k]=Lens10(self,Reel.program(self,k),k)
        return self.nodes[k]
    def title(self,s):
        if s<166.48:outset(self,s)
        if 166.32<s<168.33:print10.brand(self,s)
        if 168.18<s<170.82:print10.team(self,s)
        if 170.69<s<172.61:print10.plaza(self,s)
        if 172.27<s<175.2:print10.announcement(self,s)
        if s>174.89:print10.split(self,s)
    def samples(self,i):return 14 if i<9661 or 9752<i<9860 or 9880<i<10009 or 10084<i<10274 or i>10560 else 10
