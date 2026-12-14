"""Section 07, bars 62–78. Optical continuations use absolute song time."""
from .deliberation import *
from .projector import source,shaders,path_time
from .ports import network
from .workbench import desktop,operator
from .penmanship import write,results,SEPIA,BROWN

# Match both the aperture and angular velocity at the join. Map musical
# downbeats to the phases of the vellum, stamping press and two struck dies.
TIME=np.array([[5419/60,7.097,.443],[91.12,7.415,.28],[94.65,8.23,.34],
    [95.932,8.945,.83],[96.446,9.393,.195],[98.214,9.494,.144],
    [99.516,10.314,.38],[101.824,11.76,.39],[102.3,11.95,.1]])

def medals(t):
    split=ease(9.494,10.314,t)
    cast=ease(9.012,9.441,t)
    drift=ease(10.061,11.831,t)
    one=(1264-283*split-17*drift,444-29*split-9*drift,38*cast-23*split,294-22*split+15*drift)
    two=(1264+282*split+15*drift,444+77*split+13*drift,-197+115*split,216+97*split+6*drift)
    n1=rz(-.249*split+.095*drift)@ry(.33*split-.127*drift)@rx(.217*split+.071*cast)
    n2=rz(.19-.09*drift)@ry(.67*(1-split)-.22*split+.158*drift)@rx(-.22*split+.17*drift)
    return (one,n1),(two,n2)

class Bench:
    def __init__(self,a,base):
        self.a,self.base,self.program=a,base,base.program
        self.program['composite']=6
        c=a.ctx
        self.col=c.texture((a.w,a.h),4,dtype='f2')
        self.col.repeat_x=self.col.repeat_y=False
        self.target=c.framebuffer([self.col],c.depth_renderbuffer((a.w,a.h)))
        # Resolve the spreadsheet type into the glass at twice image
        # resolution before the lens tilt and the tracking shot.
        self.glass=c.texture((a.w*2,a.h*2),4,dtype='f2')
        self.glass.repeat_x=self.glass.repeat_y=False
        self.monitor=c.framebuffer([self.glass])
        self.program['windows']=5
        self.signal=c.texture((1536,1),2,bytes(1536*8),dtype='f4')
        def vao(vert,frag,**slots):
            pg=c.program(vertex_shader=vert,fragment_shader=frag)
            for k,v in slots.items():pg[k]=v
            return c.vertex_array(pg,[])
        room=shaders()[0]
        self.room=vao(vs,room,trace=7)
        self.lines=vao(code('harness.vert'),code('harness.frag'))
        self.pen=vao(vs,source('nib.frag'))
        self.press=vao(source('brass.vert'),source('brass.frag'),die=6)
        self.dies=[]
        for k in range(2):
            field=np.load(f'assets/data/interlude/die_0{k}.npy')
            die=c.texture((2048,2048),4,field.tobytes())
            die.repeat_x=die.repeat_y=False
            die.build_mipmaps();die.anisotropy=8.
            self.dies.append(die)
    def print_room(self,a,c,s):
        u=path_time(s,TIME)
        mount=medals(u)
        self.signal.use(7)
        pg=self.room.program
        pg['param']=(u,.55,a.w,.5);pg['aa']=a.aa;pg['song']=s+3.952
        pg['centerA']=mount[0][0];pg['centerB']=mount[1][0]
        self.room.render(vertices=3)
        if u>=8.945:
            c.enable(gl.DEPTH_TEST|gl.BLEND)
            c.blend_func=gl.SRC_ALPHA,gl.ONE_MINUS_SRC_ALPHA
            pg=self.press.program;pg['aa']=a.aa
            for k,(pos,turn) in enumerate(mount):
                if k and u<9.494:continue
                pg['C']=pos;pg['turn'].write(turn.T.astype('f').tobytes())
                pg['finish']=((u-9.68)*2.14+k*1.273,k,(-1.+ease(8.945,9.172,u)+ease(9.12,9.667,u)) if not k else 1.,ease(9.49,10.19,u))
                self.dies[k].use(6)
                self.press.render(vertices=9*768)
            c.disable(gl.BLEND|gl.DEPTH_TEST)
    def render(self,vertices):
        a=self.a;c=a.ctx;s=a.t
        self.layers(a,c,s,s,s)
    def layers(self,a,c,s,page,screen):
        self.target.use();self.target.clear()
        if page<102.29:self.print_room(a,c,page)
        if 101.3<screen<107.66:
            self.monitor.use();self.monitor.clear()
            c.enable(gl.BLEND)
            c.blend_func=gl.SRC_ALPHA,gl.ONE_MINUS_SRC_ALPHA,gl.ONE,gl.ONE_MINUS_SRC_ALPHA
            a.atlas.use(0)
            a.prog['aa']=(0.,0.)
            a.prog['scale']=self.glass.size[0]/1920.
            desktop(a,screen)
            a.flush()
            a.prog['scale']=a.w/1920.
            a.prog['aa']=a.aa
            c.disable(gl.BLEND)
            c.blend_func=gl.SRC_ALPHA,gl.ONE_MINUS_SRC_ALPHA
        if 106.96<s<112.48:
            self.target.use()
            c.enable(gl.BLEND)
            c.blend_func=gl.SRC_ALPHA,gl.ONE_MINUS_SRC_ALPHA,gl.ONE,gl.ONE_MINUS_SRC_ALPHA
            self.lines.program['seconds']=s
            self.lines.program['aa']=a.aa
            self.lines.render(mode=gl.TRIANGLE_STRIP,vertices=386,instances=30)
            c.disable(gl.BLEND)
            c.blend_func=gl.SRC_ALPHA,gl.ONE_MINUS_SRC_ALPHA
        self.glass.use(5)
        a.f0.use()
        self.col.use(6)
        self.base.render(vertices=3)

def laureates(a,t):
    f=1.-ease(101.128,101.812,t)
    a.words('诺贝尔',94,191,91,95.929,t,N,'headline',f,5.4,.328,.061,26)
    for k,(start,award,study,names) in enumerate([
        (96.034,'物理学奖','人工神经网络与机器学习',['John Hopfield','Geoffrey Hinton']),
        (98.792,'化学奖','蛋白质设计与结构预测',['David Baker','Demis Hassabis','John Jumper'])]):
        h=f if k else 1.-ease(98.45,98.834,t)
        if h<=0 or t<start:continue
        a.words(award,88,335,124,start,t,V,'lead',h,1.,.295,.043,24)
        a.words(study,101,488,41,start+.16,t,N,'headline',h,1.18,.236,.023,9)
        a.line(104,561,104+456*ease(start+.19,start+.689,t),561,SEPIA,1.47,h*.84)
        for j,name in enumerate(names):
            b=ease(start+.299+j*.111,start+.647+j*.111,t)
            a.text(name,99,636+j*76+21*(1-b),56,N,'it',alpha=h*b)
    # Shared physical pin: the two strikes have different subjects.
    q=ease(99.145,99.625,t)*f
    if q:
        for x,y,s in [(959,792,'物理学奖'),(1548,125,'化学奖')]:
            a.text(s,x,y,29,SEPIA,'grotesk',.5,q,3.2)
            a.line(x,y-29 if x<1100 else y+29,x,y-67 if x<1100 else y+67,SEPIA,1.7,q)

class Study(Typography,Reel):
    cuts=[5419,5764,6109,6454,6799]
    date_track=[(3052,20240912),(3174,20241008),(3215,20241009),(3308,20241022),(AT[50],20241125),(AT[52],20250120)]
    dates=[(5419,3080),(5721,3151),(5764,3174),(5904,3192),(5937,3215),(6063,3285),(6109,3308),(6418,AT[50]-23),(6454,AT[50]),(6799,AT[52]-24)]
    def shot(self,i):return 'laboratory'
    def material(self,k):return code('relay.glsl')+code('bench.glsl')
    def program(self,k):
        if k not in self.nodes:self.nodes[k]=Bench(self,Reel.program(self,k))
        return self.nodes[k]
    def samples(self,i):
        if i<5758 or 6063<=i<6180 or 6412<=i<6488 or i>=6713:return 14
        return 10
    def title(a,t):
        if t<96.26:
            results(a,t)
            write(a,t)
        if 95.74<t<101.847:laureates(a,t)
        if 101.72<t<107.462:operator(a,t)
        if t>107.253:network(a,t)
