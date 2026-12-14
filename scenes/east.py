"""08 · The Spring Festival. A single lens for a printed receipt and a phone."""
from .harbour import *
from .spring_ui import printed,download

class Stage08:
    def __init__(self,a,base):
        self.a,self.base,self.program=a,base,base.program
        c=a.ctx
        self.field=sampler(c)
        self.program['whaleField']=14
        self.program['plate']=6
        self.program['shop']=7
        self.paper=[]
        for j in range(2):
            col=c.texture((a.w*2,a.h*2),4,dtype='f2')
            col.repeat_x=col.repeat_y=False
            self.paper.append((c.framebuffer([col]),col))
        self.icons={}
        for name in ('deepseek','openai'):
            data=artwork(name)
            tex=c.texture(data.shape[::-1],1,data.tobytes())
            tex.swizzle='111R'
            tex.repeat_x=tex.repeat_y=False
            tex.build_mipmaps()
            self.icons[name]=tex
    def render(self,vertices):
        a=self.a;c=a.ctx;s=a.t
        if s>115.1:
            c.enable(gl.BLEND)
            c.blend_func=gl.SRC_ALPHA,gl.ONE_MINUS_SRC_ALPHA,gl.ONE,gl.ONE_MINUS_SRC_ALPHA
            a.atlas.use(0)
            a.prog['aa']=(0.,0.)
            a.prog['scale']=self.paper[0][1].size[0]/1920.
            for j,(target,col) in enumerate(self.paper):
                if j and not 117.18<=s<118.459:continue
                if not j and 117.536<=s<118.126:continue
                target.use();target.clear()
                printed(a,s,j)
                a.flush()
            a.prog['aa']=a.aa
            a.prog['scale']=a.w/1920.
            c.disable(gl.BLEND)
            c.blend_func=gl.SRC_ALPHA,gl.ONE_MINUS_SRC_ALPHA
        a.f0.use()
        for j,(_,col) in enumerate(self.paper):col.use(6+j)
        self.field.use(14)
        self.program['crestPose']=posture(s)
        self.base.render(vertices=vertices)

def weights(a,s):
    side=lateral(s)
    x,y,d,angle=posture(s)
    # The paper and the bezel travel in front of the whale. Clear the
    # labels in their path before they would print onto the glass.
    k=1.-ease(117.108,117.369,s)
    if k<=0:return
    yy=706.-92.*side
    reveal(a,'DeepSeek-R1',x,yy,107.-18.*side,113.709,s,P,'headline',k,.328,36.,-2.4,805,.5)
    lo=114.069
    b=ease(lo,lo+.294,s)
    yy+=115-10.*side+14.*(1-b)
    g=k*b
    download(a,x-180,yy-3,g)
    a.text('模型权重开源',x+26,yy,50.-4.*side,FOAM,'body500',.5,g,2.1)
    sub=1.-ease(117.061,117.286,s)
    a.text('蒸馏模型',x-395,yy+93.,27,FOAM,'body500',alpha=sub*ease(115.285,115.526,s))
    for j,name in enumerate(('1.5B','7B','8B','14B','32B','70B')):
        lo=115.328+j*.063
        h=ease(lo,lo+.251,s)
        if h<=0:continue
        u=x+56.+111*(j-2.5);v=yy+93.+12*(1-h)
        a.rect(u,v,94,49,AZURE,.15*sub*h,13)
        a.text(name,u,v,28,FOAM,'body500',.5,sub*h*.94)

class East(House,Typography,Reel):
    native=1920
    cuts=[6799,6928,7058,7316]
    date_track=[(3475,20241125),(3647,20250120),(3690,20250127),(3733,20250203),(3841,20250224)]
    dates=[(6799,3647),(7032,3667),(7058,3690),(7095,3710),(7144,3733),(7316,3817)]
    def samples(self,i):
        return 14 if i<6851 or 6900<=i<=6958 or 7027<i<7188 or i>=7290 else 10
    def shot(self,i):return 'spring'
    def material(self,k):return '\n'.join(code(f+'.glsl') for f in ('tide','hinge_08','newyear'))
    def program(self,k):
        if k not in self.nodes:self.nodes[k]=Stage08(self,Reel.program(self,k))
        return self.nodes[k]
    def title(a,s):
        breakwater(a,s)
        if s<117.56:weights(a,s)
        if s>121.761:
            g=ease(121.761,121.912,s)
            a.flare(758,707,104,AZURE,.57*g)
            a.rect(758,707,19,39,FOAM,g)
