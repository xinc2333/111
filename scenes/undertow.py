"""Sections 11 and 12. The same family of curves is seen twice, with and
without forcing. All times and the simulated date track are in song space."""
from .observatory import *
from .house import reveal
from .studies import tide
from math import pi

class Tracers:
    def __init__(self,a):
        self.a=a
        shader=a.ctx.program(vertex_shader=code('eddy_12.vert'),fragment_shader="""#version 430
        in vec3 dye;
        out vec4 frag;
        void main(){frag=vec4(dye,1.);}""")
        self.sheet=a.ctx.vertex_array(shader,[])
    def draw(self,s):
        a=self.a
        pr=self.sheet.program
        pr['seconds']=s
        pr['density']=(a.w/1920.)*(.64 if s<195 else 1.31)
        pr['jitter']=a.aa
        a.ctx.blend_func=gl.ONE,gl.ONE
        self.sheet.render(mode=gl.LINE_STRIP,vertices=321,instances=1240)
        a.ctx.blend_func=gl.SRC_ALPHA,gl.ONE_MINUS_SRC_ALPHA

class ReturnCut:
    """Use the common roll list. Older editions may restore archived takes."""

class Bound(Observatory):
    def title(self,s):
        if 182.31<s<187.82:
            if not hasattr(self,'tracers'):self.tracers=Tracers(self)
            self.tracers.draw(s)
        super().title(s)

def drift(a,s):
    # No day-of-month hero card. The wind and the residual circulation have
    # different stop times. Keep the pressure term out of the force glyph.
    if s<205.65:tide.water(a,s)
    if s<205.4:
        f=fade(s,201.221,205.2,.42,.6)
        reveal(a,'有外力',96,167,42,201.282,s,GOLD,'body500',f,tracking=3.5)
        a.words('风推着海浪，',90,286,88,201.439,s,P,'display',f,1.3,.3,.049,27)
        a.words('水在浪下打转。',93,414,65,202.51,s,P,'body500',f,1.2,.36,.052,20)
    if 204.04<s<216.79:
        if not hasattr(a,'tracers'):a.tracers=Tracers(a)
        a.tracers.draw(s)
    if 205.51<s<210.9:
        k=fade(s,205.77,210.453,.624,.245)
        lock=ease(209.299,209.566,s)
        reveal(a,'风停了。',98,252,65,205.874,s,P,'body500',k,.5,21)
        a.words('水还在转。',92,384,89,206.689,s,P,'display',k,1.3,.389,.066,36)
        reveal(a,'三维 Navier–Stokes 方程',98,516,38,207.411,s,GOLD,'body500',k,tracking=.56)
        reveal(a,'外力',98,708,45,208.012,s,P,'body500',k,tracking=1.5)
        reveal(a,'f',232,692,153,208.085,s,P,'en',k)
        for i in (-1,1):
            l=ease(208.703,209.27,s)
            a.line(317,702+i*12,317+71*l,702+i*12,EM,6,k*l)
        # First sung zero in L25, 209.548, NOT the raw LRC timestamp.
        a.text('0',487,676,178+57*(1.-lock),EM,'en',.5,k*lock)
        a.flare(487,679,331,GOLD,k*lock*(1.-ease(209.55,209.909,s))*.57)
    if 210.34<s<216.44:
        slide=805.*(1.-ease(210.399,210.905,s)+ease(214.87,215.597,s))
        x=89.-slide
        f=fade(s,210.493,215.597,.306,.103)
        paper=ease(210.399,210.905,s)*(1.-ease(214.87,215.542,s))
        ink=(.089,.066,.044)
        cinnabar=(.738,.166,.035)
        # Moving rule on the preprint leaf. Status stays coupled to the claim.
        y=99.
        # Etched wave on laid paper, thin ruled copper border and watermark.
        V=np.linspace(0.,1.,93)
        for j in range(19):
            y0=36.+3.9*j
            a.path(vec(x-94+738*V,y0+14*np.sin(V*11+j*.192)+6*np.sin(18*V+j*.085)),ink,1.1,f*.29)
        a.line(x+614,0.,x+614,859.,ink,1.2,f*.38)
        a.line(x+624,0.,x+624,859.,ink,1.3,f*.36)
        reveal(a,'Alpöge & Buckmaster',x+3,y+90,51,210.604,s,ink,'en',f,tracking=-.7)
        a.line(x+4,y+151,x+4+574*paper,y+151,ink,2.64,f)
        reveal(a,'借助 AI 发表手稿',x+4,y+206,38,210.719,s,ink,'body500',f,tracking=1.7)
        a.words('无外力三维流体',x,y+335,73,210.817,s,ink,'display',f,.56,.27,.031,28)
        a.words('爆破解',x-2,y+467,121,211.201,s,cinnabar,'display',f,2.,.29,.044,35)
        reveal(a,'关键数值计算证书待公开核验',x+5,y+626,37,211.33,s,ink,'body700',f,tracking=.48)
        a.line(x+5,y+675,x+5+504*ease(211.741,212.312,s),y+675,cinnabar,3.6,f)
    if 212.412<s<216.747:
        k=fade(s,212.505,215.736,.34,.466)
        axis=fade(s,212.505,216.543,.48,.384)
        reveal(a,'有限时间奇点',1796,214,50,212.542,s,P,'display',k,tracking=1.18,align=1.)
        reveal(a,'速度在有限时间内',1796,322,38,213.07,s,GOLD,'body500',k,tracking=1.02,align=1.)
        reveal(a,'趋于无穷大',1796,391,51,213.342,s,EM,'display',k,tracking=1.4,align=1.)
        # Time is horizontal. The needle of the graph and the vortex meet.
        z=ease(212.889,215.994,s)
        X=1795.-835.*ease(215.673,216.519,s)
        Y=775.
        a.line(X-306,Y,X+40,Y,GOLD,1.95,k)
        for j in range(13):
            x=X-300+25*j
            a.line(x,Y,x,Y+8+8*(j%3==0),P,1.31,k*.76)
        a.text('0',X-300,Y+53,31,P,'sc',.5,k)
        a.text('T*',X,Y+53,34,GOLD,'body700',.5,k)
        w=np.linspace(0.,.961*z,177)
        points=vec(X-300+300*w,Y-11.-25.*w/(1.-w))
        a.path(points,EM,3.21,axis)
        a.sparks(points[-1],78.,EM,axis*.95)
        a.sparks(points[-1],8.,P,axis,1)

class Undertow(Observatory):
    cuts=[12059,12318,12576,12749,12921,13007]
    dates=[(12059,5633),(12158,5667),(12318,5690),(13007,5702)]
    def samples(self,i):return 8 if i<12318 else 10
    def shot(self,i):return 'dive'
    def program(self,k):return Reel.program(self,k)
    def material(self,k):
        sea=code('studies/sea.glsl')
        return '\n'.join([code('studies/matrix.glsl'),sea[sea.index('float swell'):sea.index('vec3 filament')],code('depth_12.glsl')])
    def title(self,s):drift(self,s)
