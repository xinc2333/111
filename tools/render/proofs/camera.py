"""Proofs, press sheets and binding. All event dates are on the FLAC clock."""
from pathlib import Path
from math import sin, cos, pi, exp
from functools import lru_cache
import numpy as np
import moderngl as gl
from scenes.credits import Proof, pad, tide
from scenes.reels import Reel,code
from scenes.opening import GRID
from engine.core import rz, vec
from scenes.folio import Folio
from scenes import coast,voyage
from scenes.studies.research import walls,route,walk

P=Path(__file__).parent
BONE=(.84,.811,.765)
GRAY=(.58,.557,.521)
BRASS=(.84,.608,.358)
AMBER=(1.12,.292,.056)
from tools.render.project import CHAPTERS as ALL_TITLES
CHAPTERS=[row for row in ALL_TITLES if 10593<=row[0]<14215]
def load(fname):return (P/fname).read_text('utf8')
def bfr(k):return (GRID['bar0']+(122*4+k)*GRID['beat'])*60.
def unit(a,b,f):return min(1.,max(0.,(f-a)/(b-a)))
def step(a,b,f):
    h=unit(a,b,f)
    return 4*h**3 if h<.5 else 1-4*(1-h)**3
def attack(a,b,f):return (1-2**(-9*unit(a,b,f)))*(512./511)
def hammer(a,d,f):
    u=unit(a,a+d,f)
    return 1.+exp(-8.*u)*(-cos(13.*u)-.48*sin(13.*u)) if 0<u<1 else u
def choose(i):
    if 10593<=i<12059:return Monuments
    if 12059<=i<14215:
        from .press import Press
        return Press
    raise ValueError(i)

@lru_cache(None)
def landscape():
    """Euler–Maclaurin, N=32, through B_10. Sampling spans the first seven zeros.
    The display plots the depth -log(1+1/|ζ|) on that strip in perspective.
    """
    n,m=157,479
    y,x=np.mgrid[0:m,0:n]
    sigma=(x/(n-1)-.5)*2.6+.5
    tau=10+33*y/(m-1)
    s=sigma+1j*tau
    N=32
    z=sum(np.exp(-s*np.log(j)) for j in range(1,N))
    tail=np.exp(-s*np.log(N))
    z+=tail*(N/(s-1)+.5)
    c=tail*s/N
    for j,r in enumerate((1/12,-1/720,1/30240,-1/1209600,1/47900160)):
        z+=r*c
        c=c*(s+(j*2+1))*(s+(j*2+2))/N**2
    low=np.abs(z)
    mesh=np.stack([sigma,tau,low],axis=-1).astype('f')
    start=(n*y[:-1,:-1]+x[:-1,:-1]).ravel()
    indices=(start[:,None]+[0,n,n+1,0,n+1,1]).astype('u4')
    return mesh.tobytes(),indices.tobytes()

@lru_cache(None)
def maze_floor():
    """The entire graph and the one route through it, parameterized in graph space."""
    import cv2
    N=1536
    p=np.zeros((N,N,2),np.float32)-1.
    for channel,rows in enumerate((walk,zip(route,route[1:]))):
        rows=list(rows)
        for i,(v,w) in enumerate(rows):
            a,b=np.rint((np.stack([v,w])+1)*96).astype(int)
            x0,y0=np.minimum(a,b)-15
            x1,y1=np.maximum(a,b)+15
            yy,xx=np.mgrid[y0:y1,x0:x1]-a[::-1,None,None]
            seg=(b-a)
            h=np.clip((xx*seg[0]+yy*seg[1])/96**2,0,1)
            d=np.hypot(xx-h*seg[0],yy-h*seg[1])
            stamp=(i+h)/len(rows)
            field=p[y0:y1,x0:x1,channel]
            valid=(d<(3 if channel==0 else 6))&((field<0)|(field>stamp))
            field[valid]=stamp[valid]
    return p.astype('f2').tobytes()

from .fabricate import Blocks,evolve
from .headland import Headland
class Courses(Blocks):
    def leaves(self,center,right,along,kind):
        # The climbers and seagrass come within arm's reach. Roll each
        # lamina over a midrib, using the same wind coordinates on both halves.
        if kind!=7:return super().leaves(center,right,along,kind)
        center,right,along=np.broadcast_arrays(center,right,along)
        n=len(center)
        seed=self.rand.random((n,1,1))
        v=np.array([0.,.13,.32,.58,.77,.92,1.])[None,:,None]
        u=np.array([-1.,0.,1.])[None,None,:]
        cross=coast.normalized(np.cross(right,along))
        width=np.linalg.norm(right,axis=1)[:,None,None]
        tangent=v+u*.041*np.sin(np.pi*v)
        lateral=np.sin(np.pi*v)**.75*u*(.55+.29*seed)+(.6*seed-.3)*v*v
        arch=width*(.314*(1.-abs(u))*np.sin(np.pi*v)+(.82+seed)*v*(1.-v))
        pts=center[:,None,None,:]+tangent[...,None]*along[:,None,None,:]
        pts+=lateral[...,None]*right[:,None,None,:]+arch[...,None]*cross[:,None,None,:]
        dv,du=np.gradient(pts,axis=(1,2))
        vertex=np.empty((n,len(v[0]),3,10),'f')
        vertex[...,:3]=pts
        vertex[...,3:6]=coast.normalized(np.cross(du,dv)+.00001*cross[:,None,None,:])
        vertex[...,6]=kind
        vertex[...,7]=seed
        vertex[...,8]=.5+.5*u
        vertex[...,9]=v
        self.buff.append(vertex.reshape(-1,10))
        ix=coast.ids(len(v[0]),3)
        self.ind.append((ix+np.arange(n,dtype='u4')[:,None]*len(v[0])*3+self.n).ravel())
        self.n+=n*len(v[0])*3
    def column(self,x,z):
        super().column(x,z)
        state=self.rand.bit_generator.state
        # The fillets bed into both adjoining surfaces. Their normals face
        # slightly away from the key light to avoid a bright broken seam.
        self.ring(x,z,[(.283,.556),(.292,.570),(.299,.568),(.304,.558),(.312,.55),(.322,.542),(.34,.53)],3,232)
        self.ring(x,z,[(.538,.421),(.546,.439),(.553,.448),(.572,.451),(.59,.439),(.6,.419)],3,232)
        self.rand.bit_generator.state=state
class OuterCoast(Headland,Courses):
    """The outer islands are first revealed beyond the entrance arches."""

def limestone(name):
    src=voyage.shader(name)
    if name=='horizon_11.frag':
        src=src[:src.index('float seaHeight')]+load('breakers.glsl')+src[src.index('void main(){'):]
        src=src.replace('vec3(.205,.414,.629)','vec3(.278,.218,.183)')
        src=src[:src.index('    // A small flock')]+load('gulls.glsl')+src[src.index('    return sky;'):]
    src=evolve(name,src)
    if name!='shore_11.frag':return src
    # The foam and the island waterline use the very same wave height.
    swell=load('breakers.glsl').split('vec3 ocean')[0]
    src=src.replace('void main(){',swell+'void main(){')
    src=src.replace('-.156*sin(.622*site.z-clockS*1.43)-.195*(grit-.439)',
                    '-(abs(site.y+1.46)<.54?seaHeight(site.xz):.0)-.028*(grit-.439)')
    src=src.replace('vec3(.121,.197,.066),vec3(.659,.708,.179)','vec3(.254,.121,.028),vec3(.928,.653,.213)')
    src=src.replace('vec3(.417,.546,.719)','vec3(.475,.434,.395)')
    src=src.replace('vec3(.587,.641,.711)','vec3(.655,.553,.442)')
    src=src.replace('vec3(.149,.201,.096)','vec3(.169,.122,.057)')
    src=src.replace('vec3(.172,.276,.088)','vec3(.237,.153,.062)')
    src=src.replace('vec3(.536,.653,.679)','vec3(.759,.693,.603)')
    src=src.replace('vec2(3.52,2.09)','vec2(5.62,3.48)').replace('*.00231*min(d,13.)','*.00341*min(d,13.)')
    src=src.replace('float bed=site.y*.92+.13*site.z-.078*site.x+.172*fold;', '''
        float dip=.41*sin(2.731*seed);
        float bed=site.y*(.618+.315*fract(seed*.419))+.093*site.z+dip*site.x+.226*fold;
        bed+=.073*sin(site.z*2.32+seed+1.36*site.x)+.064*crack;''')
    src=src.replace('c=aerial(rd,d,c);','''
    // Distant masonry lives well outside the 26 m shadow map. Occlusion
    // follows the steps and cornice. Do not add the nave's sun shafts here.
    if(type==4){
        float altitude=site.x>0.?10.18:(site.x<-26.?17.:10.1);
        float y=site.y-altitude;
        float footing=1.-.61*shine(y-.606,.276)-.44*shine(y-3.353,.324);
        float seam=.53+.47*smoothstep(.01,.08,edge);
        float open=.42+.53*abs(n.x)+.21*max(n.y,0.);
        float top=smoothstep(3.86,4.17,y);
        vec3 roof=mix(vec3(.237,.176,.123),vec3(.22,.088,.033),top);
        c=roof*(.57+.78*crack+.16*grit)*open*footing*seam;
        c+=hot*(.117*up*ndl+.076*shine(y-3.846,.048)+.194*shine(y-4.945,.039));
        vec3 haze=vec3(.854,.527,.287)*(.619+.37*pow(max(0.,dot(rd,sun)),17.));
        c=mix(c,haze,.39*(1.-exp(-.036*d)));
    }else{
        c=aerial(rd,d,c);
    }
    if(type==6){
        vec3 altar=site.x>0.?vec3(27.,10.18,51.):(site.x<-26.?vec3(-32.,17.,53.):vec3(-20.,10.1,23.));
        vec3 r=site-altar;
        vec2 footprint=abs(r.xz-.281*r.y*sun.xz)-vec2(3.76,2.87);
        float skirt=length(max(footprint,vec2(.0)));
        float shadow=exp(-1.161*skirt)*smoothstep(-3.81,-.32,r.y);
        c*=1.-.48*shadow;
    }
    ''')
    return src.replace('marble+=.078*shine(edge-.019,.005);','marble+=.042*shine(edge-.019,.005)*(1.-.92*nearBase);').replace(
        'float outside=smoothstep','''
    if(type==1 || type==2){
        float bed=shine(max(foot,0.),.189+.066*grit);
        marble*=1.-.59*bed-.21*shine(foot,.059);
        spec*=1.-.83*bed;
    }
    if(type==0 || type==3){
        marble*=.88+.12*smoothstep(.017,.19,site.y);
        marble*=1.-.52*shine(site.y,.063)-.27*shine(site.y-.302,.016);
        marble*=.94+.123*noise2(vec2(193.*site.y,65.*(site.z+site.x)));
    }
    if(type==6){
    vec2 f=vec2(site.x+site.z,site.y);
    float dip=.354*cos(6.81*seed)*site.x+.223*sin(7.88*seed)*site.z;
    float stratum=site.y+.08*crack+.037*turbulence(f*vec2(6.,15.))+dip;
    float seam=.5-abs(fract(stratum*(8.17+3.77*cos(seed*8.61)))-.5);
        float ledge=shine(seam-.09,.071)-1.74*shine(seam,.056);
        marble*=.93+ledge*.105+.13*grit;
        n=relief(n,site,.017*ledge+.014*grit);
    }
    if(type==0 && abs(site.x)>12.)marble*=.39;
    float outside=smoothstep''')

class Arch(voyage.Coast):
    """Use the source walk track, shadow map, and higher resolution turned courses."""
    def __init__(self,a):
        self.a=a;c=a.ctx
        p,i=OuterCoast().build()
        self.color=c.texture((a.w,a.h),4,dtype='f2')
        self.color.repeat_x=self.color.repeat_y=False
        self.fb=c.framebuffer([self.color],c.depth_renderbuffer((a.w,a.h)))
        self.depth=c.depth_texture((4096,4096))
        self.depth.repeat_x=self.depth.repeat_y=False
        self.depth.compare_func=''
        self.depth.filter=gl.NEAREST,gl.NEAREST
        self.sm=c.framebuffer(depth_attachment=self.depth)
        self.land=c.program(vertex_shader=limestone('shore_11.vert'),fragment_shader=limestone('shore_11.frag'))
        self.sky=c.program(vertex_shader=limestone('horizon_11.vert'),fragment_shader=limestone('horizon_11.frag'))
        self.bg=c.vertex_array(self.sky,[])
        self.land['shadowTex']=10
        self.geo=c.vertex_array(self.land,[(c.buffer(p),'3f 3f 4f 3f','position','normal','item','cage')],c.buffer(i))
        self.prev=-1

def tide_code():
    ocean=code('studies/sea.glsl')
    return (code('studies/matrix.glsl').split('vec3 copper(')[0]+ocean[ocean.index('float swell'):ocean.index('vec3 filament')]).replace(
        'vec3(.037,.052,.064),vec3(.093,.172,.182)','vec3(.052,.050,.048),vec3(.174,.164,.149)')
def render_trail(a):
    v=code('eddy_12.vert').replace('/320.','/448.').replace('184.24,187.65','184.395,186.235').replace('186.,188.','185.881,187.352')
    v=v.replace('187.1,187.81','188.043,188.412').replace('187.02,187.81','188.104,188.361').replace('182.317,183.97','182.227,182.761')
    v=v.replace('vec2 q=v.xy*persp+vec2(cx,-.039);','''
 float impulse=1.-exp(-9.*clamp((s-182.298)/.752,.0,1.));
 float close=1.-exp(-8.*clamp((s-185.17)/.664,.0,1.));
 float aperture=impulse*(1.-S(184.52,185.17,s));
 vec2 q=v.xy*persp*(.58+.66*impulse+.127*close+.85*aperture)
      +vec2(.325*(1.-aperture),-.013);''')
    v=v.replace('power*=S(-.276,-.014,q.x+shut*.35)*(1.-.912*S(.239,.414,q.y));','')
    v=v.replace('vec3(.47,.827,.94)','vec3(.84,.789,.676)').replace('vec3(.973,.9,.75)','vec3(.84,.804,.736)')
    # The folded stream is copper wire. Only a small family of tracers
    # carries the hot front as the ring narrows into a throat.
    v=v.replace('vec3 base=mix(silver,brass,hot);',
                'vec3 base=mix(silver,vec3(.94,.684,.391),.87*hot);')
    v=v.replace('if(layer==2.||layer==6.)','if(layer==2.)')
    v=v.replace('dye=base*power*on*(1.-off)*density;', '''
    float hero=step(.964,d);
    base=mix(base,vec3(1.48,.311,.051),hero*tracer);
    power*=.82+.53*hero+1.37*hero*tracer;
    dye=base*power*on*(1.-off)*density;''')
    return a.ctx.vertex_array(a.ctx.program(vertex_shader=v,fragment_shader="""#version 430
    in vec3 dye;
    out vec4 frag;
    void main(){frag=vec4(dye,1.);}"""),[])
class Instrument:
    def __init__(self,a,node,kind):
        self.a=a
        self.node=node
        self.program=p=node.program
        self.kind=kind
        c=a.ctx
        if kind=='shore':
            self.world=Arch(a)
            p['arcade']=11
        if kind!='shore':
            self.plate=c.texture((a.w,a.h),4,dtype='f2')
            self.plate.repeat_x=self.plate.repeat_y=False
            self.fb=c.framebuffer([self.plate],c.depth_renderbuffer((a.w,a.h)))
            p['layer11']=6
        if kind=='zeta':
            v,i=landscape()
            self.mesh=c.vertex_array(c.program(vertex_shader=load('height.vert'),fragment_shader=load('relief.frag')),
                                      [(c.buffer(v),'3f','loc')],c.buffer(i))
        if kind=='flow':self.mesh=render_trail(a)
        if kind in ('complex','rise'):
            self.mesh=c.vertex_array(c.program(vertex_shader=load('gate.vert'),fragment_shader=load('gate.frag')),
                                      [(c.buffer(np.concatenate([[[7,7,16,16]],walls]).astype('f')),'4f /i','wall')])
            self.road=c.texture((1536,1536),2,maze_floor(),dtype='f2')
            self.road.filter=gl.LINEAR,gl.LINEAR
            self.road.repeat_x=self.road.repeat_y=False
            self.mesh.program['map_route']=8
            if kind=='rise':
                self.world=Arch(a)
                p['arcade']=11
    def render(self,vertices):
        a=self.a;c=a.ctx;k=self.kind
        if k!='shore':
            self.fb.use(); self.fb.clear(depth=1.)
            prog=self.mesh.program
            prog['seconds']=a.t
            prog['jitter']=a.aa
            if k=='flow':
                prog['density']=1.49*a.w/1920.
                c.enable(gl.BLEND)
                c.blend_func=gl.ONE,gl.ONE
                self.mesh.render(mode=gl.LINE_STRIP,vertices=449,instances=1520)
                c.blend_func=gl.SRC_ALPHA,gl.ONE_MINUS_SRC_ALPHA
                c.disable(gl.BLEND)
            else:
                c.enable(gl.DEPTH_TEST)
                if k=='zeta':self.mesh.render()
                else:
                    self.road.use(8)
                    self.mesh.render(vertices=36,instances=1+len(walls))
                c.disable(gl.DEPTH_TEST)
            self.plate.use(6)
            a.f0.use()
        if k in ('rise','shore') and 192.356<a.t<200.501:self.world.draw(a.t)
        self.node.render(vertices=vertices)
class Monuments(Proof):
    tag='roll_11'
    native=1920
    date_track=[*Proof.date_track[:-1],(5630.46,20261000)]
    def shot(self,i):
        if i<10938:return 'zeta'
        if i<11283:return 'flow'
        if i<11541:return 'complex'
        return 'rise' if i<11628 else 'shore'
    def material(self,k):
        return '#define SHOT '+str(['zeta','flow','complex','rise','shore'].index(k))+'\n'+(tide_code() if k=='shore' else '')+load('walls.glsl')
    def program(self,k):
        if k not in self.nodes:
            self.nodes[k]=Instrument(self,Reel.program(self,k),k)
        return self.nodes[k]
    def samples(self,i):return 96
    def title(self,s):
        if s<192.36:inscription(self,s)
        if 193.1<s<199.44:keys(self,s)
        if s>199.973:tide.water(self,s)
        if s*60>11973:
            from .press import publications
            publications(self,s*60)
    def expose(self,i,n=None):return Reel.expose(self,i,self.samples(i) if n is None else n)

def inscription(a,s):
    # Each new result owns one beat group. The instrument then pulls the
    # number up into its margin to make space for the age of the question.
    j=0 if a.frame_no<10938 else 1 if a.frame_no<11283 else 2
    f=s*60-bfr(j*16)
    fade=attack(0.,21.,f)*(1-step(*((224,257) if j==2 else (310,339)),f))
    if fade<=0:return
    era,house,subject,result,caption,record=[
        (1859,'Claude','黎曼 ζ 函数临界线','67.25%','简单零点比例下界提升','黎曼猜想'),
        (1934,'OpenAI','三维 Navier–Stokes 方程','有限时间奇点','初始静止，持续施加光滑外力','三维流体正则性问题'),
        (1999,'Claude','指数时间假说被反驳','3-SAT','提出 3-SAT 亚指数时间算法','指数时间假说')
    ][j]
    intro=attack(4,39,f)
    rise=attack(34,79,f)
    date=step(135,171,f)
    seal=hammer(161,35,f)
    # Registration marks occupy just the field labelling the instrument.
    x=95.+47.*(1.-intro)
    a.text('0'+str(j+1)+' / 03',x,116,17,BRASS,'term',alpha=fade)
    a.line(x+104,116,x+104+120*intro,116,BRASS,1.,fade*.64)
    a.text(house,x+254,116,20,BONE,'term',alpha=fade)
    if j==1:
        a.text('GPT-6 Astra',x+358,116,18,BRASS,'term',alpha=fade*(1.-step(139,152,f)))
        a.text('Lean 4 形式化证明',x+358,116,18,BRASS,'term',alpha=fade*step(152,165,f))
    # The lifted figure stays legible in the margin as the year advances.
    centred=1.-date if j==1 else 0.
    titleX=x+865.*centred
    y=(513.-140.*date if j==2 else 270.-34.*date+117.*centred)
    a.text(subject,titleX-5,y,95,BONE,'lead',.5*centred,fade*intro,track=-1.2 if j==1 else -3.7,mw=886 if j==1 else 962)
    hot=fade*rise
    y=500.+49.*(1.-rise)-120.*date
    if j==0:
        a.text('原下界  41.67%',x,y-115.+56.*date,17,BRASS,'term',alpha=hot)
        a.text(result,x-9,y,208.-108.*date,AMBER,'figures',alpha=hot,track=-8.+5.*date)
        critical(a,f/60.,fade)
    elif j==1:
        a.text('有外力',titleX,159.+135.*centred,33,AMBER,'headline',.5*centred,fade*intro,track=2.)
        a.text(result,titleX-4,y+61.*centred,154.-57.*date,AMBER,'lead',.5*centred,hot,track=-5.)
    else:
        a.text(result,x-10,288.-66.*date+27.*(1.-rise),218.-86.*date,AMBER,'lead',alpha=hot,track=-7.)
    lineY=655.-188.*date
    met=fade*attack(51,89,f)
    a.text(caption,titleX,lineY+55.*centred,20,BONE,'body500',.5*centred,met,track=1.)
    if j==0:
        a.text('占全部非平凡零点的比例',x+260,lineY,18,GRAY,'body500',alpha=met)
    elif j==2:
        a.text('2',x+358,lineY,20,BONE,'figures',alpha=met)
        a.text('o(n)',x+373,lineY-8,15,BRASS,'figures',alpha=met)
    if seal>0:
        visible=fade*min(1.,seal*1.62)
        year=str(2026-era)
        yr=x+96.
        end=yr+len(year)*110.
        # The graduation is a count of elapsed years. Use a two-year
        # subdivision for the longest span, never fractional dates.
        years=np.arange(era,2027,2 if j==0 else 1)
        t=attack(161,197,f)
        pos=x+645.*t
        years=years[years<=era+(2026-era)*t]
        xx=x+645.*(years-era)/(2026-era)
        y0=np.full_like(xx,560.)
        length=np.where((years-era)%10==0,19.,np.where((years-era)%5==0,12.,6.))
        a.lines(vec(xx,y0),vec(xx,y0-length),BRASS,.91,.81*visible)
        a.line(x,560,pos,560,BRASS,.96,.82*visible)
        a.line(pos,532,pos,568,BONE,.95,visible)
        a.flare(pos,560,55.,AMBER,.56*visible*(1.-step(181,202,f)))
        a.text(record,x,603,18,BONE,'body500',alpha=visible,track=2.)
        a.text(str(era)+' — 2026',x+645,603,18,BRASS,'figures',1.,visible)
        a.text('悬置',x,793,20,BONE,'body500',alpha=visible,track=3.5)
        a.text(year,yr,741,199.+32.*(1.-seal),BONE,'figures',alpha=visible,track=-9.)
        a.text('年',end+26.,793,20,BONE,'body500',alpha=visible)
    if j==2:beacon(a,s)

def critical(a,t,fade):
    """Project the second zero with the same view transform as height.vert."""
    b=t/.35928
    opacity=fade*attack(4.29,5.19,b)*(1.-step(7.23,7.89,b))
    if opacity<=0:return
    # The ordinate is the origin of the local tangent plane. The floor
    # of the logarithmic well is capped in the mesh at h = -2.1.
    v=1.-2**(-9.*unit(-.02,1./.37-.02,b))
    w=step(3.,3.+1./.62,b)
    depth=(-2.1+.39)*.253
    yaw=.892-.09*v-.69*w
    pitch=.51-.26*v-.42*w
    scale=.384+.157*v-.044*w
    d=1080.*scale*1.76/(1.76-scale*depth*cos(yaw)*cos(pitch))
    X=960+1080*(.205+.154*v-.066*w)-d*depth*cos(yaw)*sin(pitch)
    Y=540-1080*.067-d*depth*sin(yaw)
    u=attack(4.32,5.4,b)
    a.ring(X,Y,14+23*(1.-u),BONE,.95,opacity)
    a.line(X-26,Y,X+26,Y,BONE,.95,opacity)
    a.line(X,Y-26,X,Y+26,BONE,.95,opacity)
    a.path(vec([X+12,X+88,X+243],[Y-12,Y-88,Y-88]),BRASS,.94,opacity)
    a.text('Re(s) = 1/2',X+105,Y-111,17,BONE,'term',alpha=opacity*u)
def beacon(a,s):
    b=(s-188.046)/.35928
    if b<7.91:return
    u=attack(7.91,9.51,b)*(1.-step(11.37,11.92,b))
    if u<=0:return
    v,w,t,r=1.-2**(-9.*unit(.1,.1+1./.37,b)),step(3.24,3.24+1./.57,b),1.-2**(-9.*unit(7.96,7.96+1./.41,b)),step(11.01,11.01+1./.24,b)
    phi=-.513+.285*v+.213*w+.288*t-.26*r
    beta=.962-.421*v-.402*w+.64*t+.556*r
    c=unit(4.33,10.76,b)*(len(route)-1)
    j=min(len(route)-2,int(c))
    x,y=route[j]+(route[j+1]-route[j])*(c-j)-7.
    q=x*cos(phi)-y*sin(phi)
    p=y*cos(phi)+x*sin(phi)
    zoom=.036+.021*v+.006*w+.018*t+.08*r
    z=max(.25,1.788-zoom*(p*sin(beta)+.02))
    d=1080*1.788*zoom/z
    X=960+1080*(.46-.088*v+.04*t-.412*r)+d*q
    Y=540+1080*(.053-.08*w+.089*t+.225*r)+d*p*cos(beta)
    signal=step(10.52,10.83,b)
    a.flare(X,Y,104+167*signal,AMBER,u*(.726+signal*.44))
    a.flare(X,Y,38+26*signal,BONE,u*.78)
    if signal:
        radius=9+35*signal
        a.ring(X,Y,radius,BRASS,1.,signal*u*.88)
        for sign in (-1.,1.):
            a.line(X+sign*(radius-6.),Y,X+sign*(radius+8.),Y,BONE,.98,signal*u)
            a.line(X,Y+sign*(radius-6.),X,Y+sign*(radius+8.),BONE,.98,signal*u)


def keys(a,s):
    from scenes.observatory import ease,power,tint,border
    k=ease(193.22,193.636,s)*(1.-ease(198.775,199.282,s))
    if k<=0:return
    for i,name in enumerate(['left','up','down','right']):
        g=power(name,s)
        x=1696.+[-65.,0.,0.,65.][i]
        y=848.+[0.,-65.,0.,0.][i]+g*2+23*(1-k)
        shade=(.054,.046,.032)
        tint0=tint((.079,.068,.049),(.954,.317,.082),g)
        a.rect(x,y+3.-2*g,57,57,shade,.81*k,7)
        if g:a.flare(x,y,96,AMBER,.337*k*g)
        a.rect(x,y,57,57,tint0,(.72+.28*g)*k,7)
        border(a,x,y,57,57,7,BONE,.66*k,1.)
        a.text('AWSD'[i],x,y-1,20,BONE,'term',.5,k)
    aim=ease(193.589,193.966,s)*k
    a.disc(960,540,2.4,(.061,.047,.032),aim*.566)
    a.disc(960,540,1.57,BONE,aim)
    for i in range(4):
        dx,dy=cos(i*pi/2),sin(i*pi/2)
        a.line(960+dx*6,540+dy*6,960+dx*13,540+dy*13,BONE,1.,aim*.82)
    h=ease(193.856,194.273,s)*(1.-ease(196.495,197.099,s))
    if h:
        a.text('Genie 4',89,170,178,BONE,'en',alpha=h,track=-5.1)
        a.text('实时交互世界模型',98,290,19,BONE,'body500',alpha=h,track=1.53)
        a.line(286,291,286+124*h,291,BRASS,1.,h)
