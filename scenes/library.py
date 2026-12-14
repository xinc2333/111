"""The duck's eye, the four voices of Gemini and the first five paper helices."""
from .reels import *
from math import sin,cos,pi

class PressPlate:
    def __init__(self,a,base):
        from pathlib import Path
        def src(name):
            return (Path(__file__).resolve().parents[1]/'interlude'/name).read_text('utf-8-sig')
        self.a,self.base,self.program=a,base,base.program
        self.program['sheets']=6
        c=a.ctx
        self.col=c.texture((a.w,a.h),4,dtype='f2')
        self.col.repeat_x=self.col.repeat_y=False
        self.target=c.framebuffer([self.col],c.depth_renderbuffer((a.w,a.h)))
        self.silence=c.texture((1536,1),2,bytes(1536*8),dtype='f4')
        self.room=c.vertex_array(c.program(vertex_shader=vs,fragment_shader=src('laboratory.frag')),[])
        self.room.program['trace']=7
        # The page meshes inherit their final geometry, pitch, speed and texture
        # coordinates from the opening of the following chorus at local t=0.
        start=src('reel.vert').replace('pos=p;',"""
            float open=S(-2.24+.057*f,-.26+.046*f,t);
            float theta=f*1.256637+u*1.873-t*3.71;
            vec3 bud=vec3(1287.+u*53.,439.+v*16.+113.*sin(theta),-165.+117.*cos(theta));
            p=mix(bud,p,open);
            pos=p;""")
        pg=c.program(vertex_shader=start,fragment_shader=src('reel.frag'))
        for k,v in dict(scroll=3,movie=4,adjacent=5,trace=7,nextFrame=8,edgeType=9).items():pg[k]=v
        self.reel=c.vertex_array(pg,[])
        a.pic('codex').anisotropy=8.
    def render(self,vertices):
        a=self.a;c=a.ctx
        u=a.t-a.cuts[-1]/60.
        if u>-2.16:
            self.target.use();self.target.clear()
            self.silence.use(7)
            room=self.room.program
            room['param']=(u,.5,a.w,.52);room['aa']=a.aa
            # Calibration marks stay parked until the coins appear in the next reel.
            room['centerA']=(1264.,444.,0.,294.);room['centerB']=(1264.,444.,-197.,216.)
            self.room.render(vertices=3)
            a.pic('codex').use(3)
            pg=self.reel.program;pg['param']=(u,.67,a.w,.52);pg['aa']=a.aa
            pg['dolly']=(a.aa[0]*9.,a.aa[1]*5.,256.)
            c.enable(gl.DEPTH_TEST)
            self.reel.render(mode=gl.TRIANGLE_STRIP,vertices=3490,instances=5)
            c.disable(gl.DEPTH_TEST)
            a.f0.use()
        self.col.use(6)
        self.base.render(vertices=3)

def titles(a,t):
    f=fade(t,68.118,72.55,.527,.697)
    if f<.001:return
    a.words('Gemini',90,286,161,68.178,t,P,'en',f,-4.32,.342,.041,24)
    for k,s in enumerate(['Ultra','Pro','Nano']):
        g=f*ease(68.56+k*.135,68.962+k*.135,t)
        x=[102,298,463][k]
        a.text(s,x,453+12*(1-g),48,GOLD,'it',alpha=g,track=1.6)
        if k<2:a.disc([253,421][k],452,3.6,EM,g)
    a.line(102,553,102+520*ease(68.831,69.479,t),553,GOLD,1.4,.579*f)
    a.words('原生多模态',97,693,79,69.282,t,P,'sc',f,3.61,.363,.061,29)
    a.words('文字　图像　声音　代码',100,810,35,69.692,t,GOLD,'sc',f,1.68,.352,.042)
    spring=ease(68.284,69.157,t)
    pull=ease(70.423,71.296,t)
    if spring<=.0 or pull>=1.:return
    for j in range(4):
        g=ease(68.344+.122*j,68.828+.122*j,t)*(1.-pull)
        if g<=.006:continue
        h=.51+.543*(t-69.313)+j*pi/2+.814*pull
        r=(212+77*spring+12*sin(3*h+t))*(1.-.871*pull)
        x=1268+r*cos(h);y=444+r*sin(h)
        tint=(.563,.792,1.068) if not j%2 else GOLD
        a.flare(x,y,165,tint,.241*g)
        a.disc(x,y,57,(.046,.042,.039),g)
        a.ring(x,y,57,tint,1.58,g)
        a.ring(x,y,51,tint,1.01,.425*g)
        if j==0:a.text('Aa',x,y,46,P,'en',.5,g)
        if j==1:
            a.rect(x,y,62,47,P,g,3.1)
            a.rect(x,y,55,40,(.105,.117,.151),g,2.2)
            a.disc(x+12,y-8,5.7,GOLD,g)
            a.path(vec(x+np.array([-25,-10,4,14,25]),y+np.array([13,-6,9,2,14])),P,3.7,g)
        if j==2:
            u=np.arange(-5,6)
            h=4+23*np.exp(-.074*u*u)*(.54+.46*np.cos(2.26*u+11*t))
            a.lines(vec(x+u*6,y-h),vec(x+u*6,y+h),P,3.2,g)
        if j==3:a.text('</>',x,y,36,P,'mono',.5,g)
