"""The annotated proof print. All animation is evaluated on the original FLAC clock."""
from .undertow import *
from .credits import Proof,author,CLAUDE
from .montage import Montage
from .baton import Baton
from .refine import border
from .printing_13 import plate
from PIL import Image
from pathlib import Path
from math import sin,cos,pi
from functools import lru_cache
library=Path('assets/edition/library')
BLUE=(.393,.792,1.007)
PAPER=(1.024,.976,.866)
CHAR=(.021,.024,.026)
CIN=(1.22,.376,.094)
@lru_cache(maxsize=1)
def imprints():
    return b''.join(Image.open(library/f'page_{k:02d}.png').tobytes() for k in range(29)) + b''.join(plate(k) for k in range(29,36))

class Sheets:
    def __init__(self,a):
        self.a=a
        self.tex=a.ctx.texture_array((1224,1584,36),1,imprints())
        self.tex.build_mipmaps()
        self.tex.filter=(gl.LINEAR_MIPMAP_LINEAR,gl.LINEAR)
        self.tex.repeat_x=self.tex.repeat_y=False
        pg=a.ctx.program(vertex_shader=code('leaf.vert'),fragment_shader=code('leaf.frag'))
        pg['leaves']=9
        img=Image.open(library/'macro.png')
        self.macro=a.ctx.texture(img.size,1,img.tobytes())
        self.macro.build_mipmaps()
        pg['passage']=10
        pg['clock']=float(a.h)
        self.data=a.ctx.buffer(reserve=48*2*8192,dynamic=True)
        self.vao=a.ctx.vertex_array(pg,[(self.data,'4f 4f 4f /i','place','pose','film')])
    def show(self,leaves,grid=(20,6)):
        a=self.a
        if not len(leaves):return
        a.flush()
        ar=np.repeat(np.asarray(leaves,dtype='f'),2,axis=0)
        self.vao.program['jitter']=a.aa
        self.tex.use(9)
        self.macro.use(10)
        self.vao.program['timeInSong']=a.t
        self.data.orphan()
        self.data.write(ar)
        self.vao.program['grid']=grid
        self.vao.render(vertices=grid[0]*grid[1]*6,instances=len(ar))

def leaf(i,x,y,w,ang=0,yaw=0,curl=.15,lit=1,alpha=1,shade=1,mark=0,foil=0):
    return [x,y,w,i,ang,yaw,curl,lit,alpha,shade,mark,foil]

def wake(a,s):
    tide.water(a,s)
    # Grade the lee side of the wave; leave the exposed wave crest intact.
    shade=fade(s,200.989,205.286,.486,.539)
    if shade:
        if not hasattr(a,'lee'):
            u=np.linspace(0.,1.,512,dtype='f')
            y=np.linspace(-1.,1.,256,dtype='f')[:,None]
            v=np.clip((u-.69+.11*y*y)/.306,0.,1.)
            mask=(1.-v*v*(3.-2.*v))*(1.-.19*y*y)
            a.lee=a.ctx.texture((512,256),1,mask.tobytes(),dtype='f4')
            a.lee.swizzle='111R'
            a.lee.repeat_x=a.lee.repeat_y=False
        w=997.+388*ease(202.619,203.134,s)
        a.image(a.lee,w*.5-18,501,w,1224,(.02,.016,.012),.76*shade)
    k=fade(s,201.016,203.105,.233,.186)
    if k:
        author(a,'OpenAI',99,135,63,k)
        reveal(a,'多项研究手稿公开',96,239,42,201.034,s,GOLD,'body500',k,.2,13,1.6)
        arrivals=[('霍奇猜想','CM 阿贝尔簇情形'),('BSD 猜想','特定情形的精确公式'),('杨–米尔斯理论','存在性证明')]
        for j,(title,status) in enumerate(arrivals):
            h=ease(201.09+.129*j,201.32+.129*j,s)*k
            y=354+j*182+14*(1-h)
            a.text(title,94,y,60,P,'body700',alpha=h)
            a.text(status,97,y+72,38,GOLD,'body500',alpha=h,track=1.)
    leaves=[]
    # The wave equation facsimile P25 belongs to the Kakeya result in §13.
    # The Yang–Mills entry has its own engraved index plate, not that paper.
    for j,idx in enumerate((23,22,32)):
        start=201.017+j*.183
        q=ease(start,start+.566,s)
        leave=ease(202.481+.104*j,202.973+.079*j,s)
        if 0<q and leave<1:
            x=859+343*j+72*(1-q)+152*leave
            y=419+53*j+413*(1-q)-417*leave+21*sin(s*2.37-3.1*j)
            ang=-.131+.123*j+.058*sin(s*2.43-j)+.268*(1-q)+.19*leave
            leaves.append(leaf(idx,x,y,412+43*q,ang,.55*(1-q),.151+.48*(1-q),.95+.036*j,q*(1-leave)))
    a.sheets.show(leaves,(34,12))
    # The preprint has a right-hand desk and a garnet cover. It closes
    # completely before the cut. Nothing on this desk leads into Main.lean.
    q=ease(202.89,203.364,s)
    if q<=0:return
    shut=ease(204.763,205.216,s)
    w=617+35*ease(203.15,204.762,s)
    x=1379+171*(1.-q)
    y=466+266*(1.-q)
    ang=.115*(1.-q)-.023*(1.-shut)
    stack=[leaf(27,x+8,y+6,w,ang+.008,.01,.09,.581,q),
           leaf(27,x,y,w,ang,.13*(1.-q),.086*(1.-shut),1.04-.31*shut,q)]
    if shut:
        stack.append(leaf(29,x-w*.513,y,w*1.03,0.,-1.571*(1.-shut),0.,1.,ease(204.763,204.846,s),1.))
    a.sheets.show(stack,(42,12))
    k=fade(s,203.073,205.292,.213,.19)
    reveal(a,'Alpöge  ×  Buckmaster',95,156,57,203.076,s,P,'en',k,.174)
    reveal(a,'无外力三维 Navier–Stokes 方程',93,316,60,203.102,s,P,'body700',k,.175,width=912)
    reveal(a,'有限时间爆破解',89,477,86,203.184,s,EM,'display',k,.20)
    a.line(96,585,96+633*k,585,GOLD,1.86,k)
    reveal(a,'AI 辅助研究',96,670,44,203.243,s,P,'body500',k,.203)
    reveal(a,'核心数值验证尚待公开复核',96,767,41,203.22,s,GOLD,'body500',k,.187)

def caret(a,x,y,f):
    if f<=0:return
    for c,w in ((P,7.6),(CHAR,4.1)):
        a.line(x,y-19,x,y+19,c,w,f)
        for j in (-19,19):a.line(x-8,y+j,x+8,y+j,c,w,f)

def desktop(a,s):
    # A second book opens from the other side of the frame. The title is
    # already legible before the first glyph of the filename is exposed.
    f=1.-ease(208.942,209.218,s)
    page_alpha=1.-ease(209.277,209.566,s)
    if page_alpha<=0:return
    op=ease(205.976,206.861,s)
    pull=ease(205.292,209.487,s)
    leave=ease(208.831,209.607,s)
    x=491.+36*pull-826*leave
    y=467.
    w=581.+45*pull
    sheets=[leaf(31,x+7,y+8,w,.004,.0,.093,.48,page_alpha),
            leaf(31,x,y,w,.074*leave,-.57*leave,.094+.43*leave,.98,page_alpha)]
    if op<1:
        sheets.append(leaf(30,x-.515*w,y,1.032*w,0.,-1.57*op,.0,1.02,f*(1.-ease(.922,1.,op)),1.))
    a.sheets.show(sheets,(42,12))
    k=(.39+.61*ease(205.29,205.513,s))*f
    a.text('数论',939,144,39,GOLD,'body500',alpha=k,track=4.)
    a.text('广义黎曼猜想 · 形式化证明',932,281,69,P,'body700',alpha=k,mw=903)
    reveal(a,'狄利克雷 L 函数',939,385,46,205.558,s,GOLD,'body500',f,.295)
    a.line(939,478,939+812*k,478,GOLD,1.9,k*.66)
    g=ease(206.318,206.676,s)*f
    a.text('Main.lean',938,579,67,P,'body700',alpha=g,track=.2)
    # The five branches correspond to the five individually named theorems.
    for j in range(5):
        lo=206.683+j*.067
        r=ease(lo,lo+.452,s)
        u=np.linspace(0.,r,55)
        v=u*u*(3.-2.*u)
        t=(s-lo)*1.27%1.
        p=vec(1295+331*u,581+(j-2)*39*v)
        a.path(p,GOLD,1.72,f*r*.61)
        a.sparks(p[-1],6.9,P,r*f,1)
        a.sparks(p[int(t*54)],32,CIN,r*f*.49)
    reveal(a,'5 项定理',1662,580,30,207.34,s,P,'body500',f,.206)
    reveal(a,'初版源码共 175,187 个文件',939,750,43,207.075,s,GOLD,'body500',f,.286)

def reading(a,s):
    k=ease(209.21,209.438,s)
    if k<=0:return
    close=ease(209.083,210.617,s)
    go=ease(218.455,220.221,s)
    macro=ease(219.76,220.845,s)
    # A physical point in the first page, measured in the PDF's own units.
    # Track the short conjunction between the two authors, not a pull quote.
    w0=666+187*close+46*ease(211.1,217.748,s)
    w=w0*np.exp(2.491*go+.091*macro)
    h=ease(210.652,215.817,s)
    m=134+259*h+61.38*ease(218.717,220.243,s)
    x0=447.+156*(1.-close)+105*(1.-k)
    y0=601+73*close-37*ease(211.097,216.253,s)
    X=x0+(424.8-306)*w0/612
    Y=y0+(232.78-396)*w0/612
    pan=ease(218.472,219.826,s)
    X=X+(960-X)*pan-49*macro
    Y=Y+(447-Y)*pan
    x=X-(424.8-306)*w/612
    y=Y-(232.78-396)*w/612
    ang=-.148*(1.-close)
    stock=[leaf(28,x+27,y-12,w,ang+.074,.01,.15,.65,k*(1.-go))] if go<.996 else []
    stock.append(leaf(24,x,y,w,ang,0.,0.,1.,k,1.,m))
    if s<219.146:network(a,s)
    a.sheets.show(stock)
    caretX=X+(m-424.8)*w/612
    caret(a,caretX,Y,k*ease(210.061,210.545,s)*(1.-ease(219.531,220.022,s)))
    # The serif of the original 'I' carries a hairline of light, then the
    # paper opens at that very stem into the next camera move.
    if s>220.174:
        r=ease(220.181,220.854,s)
        phi=fade(s,220.181,221.643,.19,.325)
        xx=X+(451.915-424.8)*w/612
        a.flare(xx,Y,198,EM,(.23+1.26*ease(220.764,221.412,s))*phi)
        half=68+635*r
        a.line(xx,Y-half,xx,Y+half,GOLD,1.62+3.72*ease(220.818,221.382,s),phi)
        for sign in (-1,1):
            a.sparks(vec([xx],[Y+half*sign]),96.,GOLD,phi)
            a.sparks(vec([xx],[Y+half*sign]),7.,P,phi,1)

def network(a,s,register_checks=False):
    f=fade(s,209.417,218.819,.419,.397)
    if not f:return
    fold=ease(214.664,216.57,s)
    author(a,'Claude',1011,113,49,f)
    a.text('×  Levent Alpöge',1255,113,50,P,'en',alpha=f,mw=489)
    a.line(1011,179,1011+757*f,179,GOLD,1.55,f*.74)
    a.text('广义黎曼猜想 · 形式化证明',1006,251,51,P,'body700',alpha=f,mw=803)
    a.text('四套独立形式化内核交叉核验',1009,337,42,GOLD,'body500',alpha=f*ease(210.794,211.247,s),track=1.1)
    g=f*(1.-ease(214.63,215.38,s))
    if g:
        # Do not draw through the labels. One illuminated fibre branches
        # three times in each of four separate, vertically disjoint lanes.
        v=np.linspace(0.,1.,26)
        for j in range(4):
            for col in range(4):
                lo=210.136+.161*col+.056*j
                h=ease(lo,lo+.48,s)
                if not h:continue
                count=2**col
                u=v*h
                ix=np.arange(count)
                xx=978+col*136+u*136+ix[:,None]*0.
                y=436+92*j
                y0=np.full_like(ix,576,dtype=float) if not col else y+71*(np.floor(ix/2)+.5-count/4)*2./count
                y1=y+71*(ix+.5-count/2)/count
                yy=y0[:,None]+(y1-y0)[:,None]*(3.-2.*u)*u*u
                pos=vec(xx,yy)
                power=.66+.28*np.sin(ix*.873+s*2.43)
                a.lines(pos[:,:-1].reshape(-1,3),pos[:,1:].reshape(-1,3),GOLD,1.55,g*np.repeat(power,len(v)-1))
                a.sparks(pos[:,-1],4.6,P,g*power,1)
                pulse=(ix*.123+(s-210.17)*1.13-col*.293)%1.
                lights=pos[ix,np.floor(pulse*(len(v)-1)).astype(int)]
                a.sparks(lights,26.,CIN,g*power)
                a.sparks(lights,4.,P,g*power,1)
        a.text('Main.lean',1009,811,36,P,'body500',alpha=g)
    for j,txt in enumerate(('Lean','nanoda','con-leche','lean4lean')):
        r=ease(211.107+j*.293,211.416+j*.293,s)
        if r<=0:continue
        x=1573-480*fold
        y=436+j*92
        a.text(txt,x,y,35+19*fold,P,'body500',alpha=r*f)
        if fold>.001:
            lo=216.789+j*.35928
            q=ease(lo,lo+.153,s)
            a.line(x,y+43,x+592*fold,y+43,GOLD,1.2,fold*f*.42)
            # In the physical manuscript set the nib occupies the right margin.
            # Develop each inspection ring only once it has reached the writing area.
            ring_alpha=r*f*fold*(ease(.88,.98,fold) if register_checks else 1.)
            a.ring(x+555,y,23,GOLD if q else PAPER,2.25,ring_alpha,arc=pi*1.54 if q<1 else pi*2,start=4.3*(s-lo))
            if q>0:
                a.path(vec([x+544,x+552,x+568],[y,y+8,y-9]),GOLD,4.16,q*f)
                a.flare(x+555,y,123,CIN,f*(1-q))
                a.sparks(vec([x+553],[y+8]),61,EM,q*f*.32)
    a.text('Andrew Sutherland  /  MIT',1091,815,30,GOLD,'body500',alpha=f*fold,track=.81)

class Folio(Bound):
    cuts=[12059,12318,12576,12749,13007,13266,13438,13611,13783,13956,14128,14215]
    # MIT's own kernel accepted the export 22 November. The additional
    # comparator checks continued after these four runs had finished.
    dates=[(12059,5633),(12158,5656),(12194,5690),(12318,5734),(12353,5760),
           (12925,5806),(13007,5830),(13267,5838),(13297,5858),(13343,5864),
           (13380,5890),(13455,5901),(13504,5920),(13556,5952),(13590,5970),
           (13625,6010),(13642,6040),(13723,6091),(13732,6110),(13824,6180),
           (13903,6228),(14215,6241)]
    date_track=[(5610,20261027),(5690,20261120),(5830,20261122),(5858,20261123),
                (5890,20261124),(5920,20261202),(5970,20261204),(6040,20261205),
                (6110,20261208),(6180,20261213)]
    def samples(self,i):
        if 13902<=i<14118:return 20
        return 12 if 12278<=i<12438 or 13090<=i<14215 else 10
    def shot(self,i):return 'wave' if i<12318 else 'library'
    def __init__(self,w):
        super().__init__(w)
        self.sheets=Sheets(self)
        self.script_tex=self.ctx.texture((1024,1536),1,Image.open(library/'proof.png').tobytes())
        self.script_tex.build_mipmaps()
        with Image.open(library.parent/'home/city.png') as image:
            self.window_tex=self.ctx.texture(image.size,3,image.convert('RGB').tobytes())
        self.window_tex.repeat_x=self.window_tex.repeat_y=False
        self.window_tex.build_mipmaps()
    def program(self,k):
        vao=Reel.program(self,k)
        if k=='library':
            vao.program['syntaxPlate']=8
            self.script_tex.use(8)
            vao.program['windows']=11
            self.window_tex.use(11)
        return vao
    def material(self,k):
        if k=='wave':
            sea=code('studies/sea.glsl')
            body=code('depth_12.glsl').split('    if(T>210.39')[0]
            return '\n'.join([code('studies/matrix.glsl'),sea[sea.index('float swell'):sea.index('vec3 filament')],body,'return c*(1.-.799*S(.302,.451,p.y));}'])
        return code('rotunda.glsl')
    def title(self,s):
        if self.frame_no<12318:wake(self,s)
        else:
            if s<209.658:desktop(self,s)
            if 209.08<s<221.82:reading(self,s)
            if s>221.2:harvest(self,s)


# Hand-offs are keyed to the downbeat, while the printed dates are independent.
# No two chapter captions share the text plane during a change of subject.
PAPER_RND=np.random.default_rng(1950).uniform(size=(6144,8)).astype('f')

def labels(a,x,y,key,k,h=56):
    if key in ['Claude','OpenAI']:author(a,key,x,y,h,k)
    elif key in ('both','poincare'):
        author(a,'OpenAI',x,y,h,k)
        a.text('/',x+5.31*h,y,h*.87,GOLD,'body500',alpha=k)
        x+=h*6.06
        if key=='poincare':
            a.text('Alpöge ×',x,y,h*.86,P,'en',alpha=k)
            x+=h*4.18
        author(a,'Claude',x,y,h,k)
    elif key=='labs':
        author(a,'OpenAI',x,y,h,k)
        a.text('×',x+5.36*h,y,h*.81,GOLD,'body500',alpha=k)
        x+=6.51*h
        for u,v in ((0,.34),(.34,.68),(.59,.93)):a.line(x+h*u,y+(.36 if u==0 else -.36)*h,x+h*v,y+(-.36 if u==0 else .36)*h,P,.157*h,k)
        a.line(x+h*.084,y+h*.158,x+h*.58,y+h*.158,P,h*.127,k)
        a.text('Anthropic',x+h*1.15,y,h*.88,P,'body500',alpha=k,track=-.021*h)
    else:
        author(a,'Claude',x,y,h,k)
        a.text('×  Levent Alpöge 等',x+4.64*h,y,h*.736,GOLD,'body500',alpha=k,mw=532)

def archive(a,s):
    # A single pool of light on the reading stand. The sheet underneath
    # leaves downwards before the next is turned into the light.
    # lo, hi, source plate, lens-facing scale, horizontal drift, angle
    events=[
        (221.416,222.878,21,520,-152,-.112),
        (221.564,222.936,14,535,119,.092),
        (222.755,225.056,15,628,-32,-.048),
        (224.839,226.185,19,619,-10,.053),
        (226.024,227.372,12,636,20,-.022),
        (227.169,228.673,33,604,17,.047),
    ]
    group=[]
    for lo,hi,idx,width,dx,r in events:
        begin=ease(lo,lo+.388,s)
        end=ease(hi-.136,hi+.257,s)
        if begin<=0 or end>=1:continue
        t=s-lo
        rise=1.-begin
        x=1415.+dx*(1.-rise)+33*sin(1.51*t+.24*idx)+224*end
        y=463+29*cos(t*1.6+.32*idx)+201*rise+285*end
        w=width*(.314+.686*begin+.046*t-.321*end)
        ang=r+.028*sin(t*1.355+idx)+.14*rise+.16*end
        yaw=.089*sin(t+.82*idx)-1.31*rise+.68*end
        q=ease(.007,.264,begin)*(1.-ease(.43,.982,end))
        if idx==33:
            q=ease(.007,.264,begin)*(1.-ease(.67,.996,end))
        lit=(.987+.064*sin(t*.819+idx))*(1.-.567*end)
        # In the middle portfolio the four works have one fixed baseline.
        # Side leaves are visible at the margins, not a stack of bright titles.
        if idx==15:
            for j,n in enumerate((25,16,17,13)):
                v=(j-1.5)*.31
                group.append(leaf(n,x+103*v,y-11+9*j,w*.957,ang+v*.206,
                                  yaw*.68,.217,.781*lit,q,1.,0.,.21+j*.044))
        elif idx==33:
            group.append(leaf(33,x+7,y+8,w*.992,ang,yaw,.17,.44,q))
        group.append(leaf(idx,x,y,w,ang,yaw,.083+.231*rise+.4*end,lit,q))
    a.sheets.show(group,(46,18))
    # The two sources appear on the same line. A single light arrow used to
    # imply one came from the other, contrary to the publication records.
    f=fade(s,221.585,222.959,.157,.123)
    if f:
        labels(a,102,187,'both',f,66)
        a.text('算术电路复杂性',107,335,44,GOLD,'body500',alpha=f,track=1.4)
        a.text('VP',86,521,169,P,'en',alpha=f)
        a.text('≠',360,521,147,EM,'body700',alpha=f)
        a.text('VNP',496,521,169,P,'en',alpha=f,track=-4.)
        a.line(104,653,104+725*f,653,GOLD,1.77,.57*f)
        a.text('各自给出证明',102,739,56,P,'body500',alpha=f)
    f=fade(s,222.959,225.011,.149,.141)
    if f:
        labels(a,99,162,'OpenAI',f,61)
        a.text('研究手稿',471,162,44,GOLD,'body500',alpha=f,track=2.8)
        a.line(102,255,102+825*f,255,GOLD,1.34,.63*f)
        for j,(item,status) in enumerate((('矩阵乘法','方阵指数为 9/4'),('线性规划','强多项式算法'),
                                           ('向日葵猜想','固定瓣数的指数界'),('挂谷猜想','波动方程研究的推论'))):
            q=ease(222.948+j*.077,223.143+j*.077,s)
            x=99+435*(j%2)
            y=364+251*(j//2)+17*(1.-q)
            a.text(item,x,y,64,P,'body700',alpha=f*q,track=1.)
            a.text(status,x+3,y+94,42,GOLD,'body500',alpha=f*q)
    # The result is common to both pages. The research subject and its
    # authors change independently, without a wipe across the word 反例.
    f=fade(s,225.012,227.313,.146,.125)
    if f:
        a.text('构造出反例',94,657,96,EM,'body700',alpha=f,track=1.7)
        a.line(103,521,103+779*f,521,GOLD,1.9,.59*f)
        g=f*(1.-ease(226.027,226.142,s))
        if g:
            labels(a,103,167,'Claude',g,67)
            a.text('希尔伯特空间',102,303,41,GOLD,'body500',alpha=g)
            a.text('不变子空间问题',97,417,81,P,'body700',alpha=g)
        g=f*ease(226.142,226.283,s)
        if g:
            labels(a,103,167,'poincare',g,53)
            a.text('微分拓扑',102,303,41,GOLD,'body500',alpha=g)
            a.text('四维光滑庞加莱猜想',97,417,78,P,'body700',alpha=g)
    f=fade(s,227.315,228.776,.148,.174)
    if f:
        labels(a,100,176,'labs',f,64)
        a.text('密码学联合声明',95,374,88,P,'body700',alpha=f)
        a.line(102,486,102+799*f,486,GOLD,1.77,.54*f)
        a.text('部分密码算法存在数学弱点',97,592,56,GOLD,'body500',alpha=f)
        a.text('呼吁加快向后量子密码迁移',99,707,45,P,'body500',alpha=f)

def register(a,s):
    # A different desk and grain for the Lean statements. Nothing in this
    # archive is presented as a proof. The independent manuscripts arrive
    # later on the dated release and have their own printed contents page.
    rise=ease(228.756,229.142,s)
    exit=ease(230.061,230.398,s)
    if 0<rise and exit<1:
        x=471-246*(1-rise)-633*exit
        y=463+81*(1-rise)+129*exit
        w=605.+32*ease(228.962,230.361,s)
        r=-.041-.135*(1-rise)-.27*exit
        yaw=.97*(1-rise)-1.14*exit
        a.sheets.show([leaf(34,x,y,w,r,yaw,.153+.34*exit,.99,ease(228.761,228.915,s)*(1.-ease(.48,1.,exit)))],(42,16))
    f=fade(s,228.919,230.368,.137,.142)
    if f:
        labels(a,933,190,'research',f,65)
        a.text('abc 与 Vojta 猜想',927,412,88,P,'body700',alpha=f)
        a.line(936,532,936+769*f,532,GOLD,1.9,.56*f)
        a.text('仅公开形式化陈述',931,669,68,GOLD,'body500',alpha=f)
    f=fade(s,230.369,232.327,.174,.181)
    if f:
        author(a,'OpenAI',933,179,72,f)
        a.text('独立公布',931,343,52,GOLD,'body500',alpha=f)
        a.text('12',918,494,151,EM,'en',alpha=f)
        a.text('份证明手稿',1112,499,89,P,'body700',alpha=f)
        a.line(939,620,939+747*f,620,GOLD,1.93,.61*f)
        a.text('含 abc 与 Vojta 猜想',938,729,56,GOLD,'body500',alpha=f)

def preprints(a,s):
    # Twelve distinct facsimiles with their shared contents page. Pull back
    # on the turned corner of the abc preprint all the way to the caret.
    arrive=ease(230.236,230.679,s)
    if not arrive:return
    pull=ease(231.825,233.687,s)
    pages=[]
    if pull<1:
        for j,stock in enumerate((11,10,9,7,6,5,4,3,2,1,0)):
            t=ease(232.272+.027*j,233.192+.045*j,s)
            if t>=1.:continue
            v=PAPER_RND[stock]
            r=(.127*j+.51)+t*3.22
            d=(905+181*v[0])*sin(t*pi)
            x=(448+6*j)*(1.-t)+960*t+d*cos(r)
            y=(484-3*j)*(1.-t)+445*t+.607*d*sin(r)
            w=(573.+11*v[2]+24*arrive)*(1.-.969*t)
            angle=(j-5)*.025-.035+1.162*t+sin(r)*.39*t
            yaw=1.09*(1.-arrive)+1.35*t*cos(j*1.73)
            k=arrive*(1.-t)
            pages.append(leaf(stock,x,y,w,angle,yaw,.12+.42*t,.652+.173*t,k*ease(.48,.98,arrive),1.,0.,.14+.54*v[1]*t))
    a.sheets.show(pages,(21,8))
    f=1.-ease(234.859,235.271,s)
    if f<=0:return
    u=ease(231.979,234.995,s)
    phi=5.18*u
    d=(1.-u)*488.
    tip=ease(233.98,235.163,s)
    x=960.-d*cos(phi)
    y=458-(101+203*ease(232.658,233.648,s))*(1.-u)*sin(phi)-13.*tip
    w=(604*(1.-.792*ease(232.079,233.962,s))+16*arrive)*(1.-.979*tip)
    ang=-.02-.152*sin(1.3*phi)+.857*u
    yaw=.84*(1.-arrive)+.531*sin(phi)+1.43*tip
    hero=leaf(8,x,y,w,ang,yaw,.097+.27*sin(phi)**2,1.041+.143*pull,ease(231.754,231.873,s)*f,1.,8.,0.)
    a.sheets.show([hero],(54,62))
    # Peel off the printed index towards the left, revealing the original.
    g=ease(231.844,232.432,s)
    if g<1.:
        x=471.-492*g+123*(1.-arrive)
        y=451.+116*(1.-arrive)+43*g
        w=625.+18*arrive
        r=-.018-.034*(1-arrive)-.125*g
        a.sheets.show([leaf(35,x,y,w,r,-1.15*(1-arrive)+1.023*g,.058+.319*g,
                          1.023-.57*g,ease(230.239,230.386,s)*(1.-ease(.698,1.,g)))],(47,17))

def orrery(a,s):
    # Six non-equidistant arms in a tilted disc. Use sheets near the camera,
    # unresolved amber points in the distance, and a soft halo at the rim.
    launch=ease(232.147,232.914,s)
    depart=ease(233.747,235.255,s)
    if launch<=0 or depart>=1:return
    v=PAPER_RND
    age=s-232.34
    arm=np.floor(v[:,1]*6).astype(int)
    rad=(.018+1.77*v[:,0]**.613)*(.724+.276*np.sin(1.764*arm)**2)
    phase=arm*pi/3.+np.sin(arm*3.248)*.455+(v[:,2]-.5)*(.177+.76*v[:,7]**3)
    phase+=2.49*rad+age*.537-.418/np.sqrt(rad)
    tilt=1.115-.433*ease(232.307,234.132,s)
    x=rad*np.cos(phase);y=rad*np.sin(phase)
    z=(v[:,3]-.5)*(.106+.226*v[:,5]**3)+.046*np.sin(phase*3.+age)
    Y=y*cos(tilt)-z*sin(tilt)
    Z=y*sin(tilt)+z*cos(tilt)
    angle=-.371+.136*age
    dz=.653+1.756*ease(232.232,234.064,s)+1.347*depart+Z
    scale=(1342-219*ease(232.21,234.14,s))*(1.-depart**1.29)/dz.clip(.288)
    sx=960+scale*(x*cos(angle)-Y*sin(angle))
    sy=445+scale*(x*sin(angle)+Y*cos(angle))
    k=launch*(1.-depart)*np.clip((dz-.317)*2.31,0.,1.)*np.clip((901.-sy)/133.,0,1)
    k*=np.clip((944.-sx)/236.,0.,1.)*(1.-ease(232.192,232.493,s))+ease(232.192,232.493,s)
    w=scale*(.0031+.064*v[:,5]**11)*(.7+.465*v[:,4])
    visible=(sx>-w)&(sx<1920+w)&(sy>-w)&(sy<946.+w)&(k>.006)
    ids=np.argsort(-Z)
    ids=ids[visible[ids]]
    glow=k*(.24+.71*v[:,6]**.93)
    light=(.85+.595*v[:,3]+.483*v[:,4]**3)
    yaw=1.07*np.sin(phase*1.75+v[:,6]*2.)
    resolve=np.clip((w-9.)/14.,0.,1.)
    ar=np.stack([sx,sy,w,np.floor(v[:,7]*24.),phase+.739*np.sin(v[:,1]*61.),yaw,
                 .127+.23*v[:,2],light,glow*resolve,v[:,0]*0.,v[:,0]*0.,.03+.672*v[:,6]],axis=1)
    points=ids[resolve[ids]<1.]
    pages=ids[resolve[ids]>0.]
    energy=glow[points]*(1.-resolve[points])
    pos=vec(sx[points],sy[points])
    a.sparks(pos,(1.5+v[points,7]**4*4.07)*(1.-.441*depart),P,energy*.984,1)
    a.sparks(pos,7.+v[points,7]**6*42.,GOLD,energy*.748)
    a.sheets.show(ar[pages],(9,6))
    a.sparks(vec(sx[pages],sy[pages]),w[pages].clip(11,47)*2.82,GOLD,glow[pages]*.209*resolve[pages])
    a.flare(960,445,657,CIN,launch*.456*(1.-depart))
    a.flare(960,445,191,GOLD,launch*.763*(1.-depart))

def return_key(a,s):
    # Unresolved leaves turn into depth-of-field circles. They continue over
    # the last shutter, so the next camera starts in the same warm room.
    bokeh=ease(233.648,235.423,s)
    v=PAPER_RND[97:270]
    age=s-234.1
    r=249+v[:,2]*1087
    phi=v[:,0]*2*pi+.079*age
    x=960+r*np.cos(phi)
    y=445+.53*r*np.sin(phi)
    power=bokeh*(.098+.439*v[:,4]**4)*(.83+.17*np.sin(4*v[:,5]+1.39*age))
    power*=1.-.57*ease(235.343,236.9,s)
    power*=np.clip((896-y)/247.,0,1.)
    size=(39.+146*v[:,3]**3)*bokeh
    if bokeh:
        a.sparks(vec(x,y),size*1.69,CIN,power)
        a.sparks(vec(x,y),size*.87,GOLD,power*.226)
        a.sparks(vec(x,y),size*.43,EM,power*.243,1)
    f=ease(234.463,235.18,s)
    if f>0:
        a.flare(960,445,558,CIN,f*(.291+.537*np.exp(-((s-235.132)/.219)**2)))
        a.flare(960,445,113,GOLD,f*.411)
        cursor=ease(234.949,235.319,s)
        # Blink in the reflection, retaining the illuminated cap and stem.
        opacity=1.-.52*fade(s,235.652,235.924,.111,.156)
        a.rect(960,445,8,9+86*cursor,P,opacity*cursor,3)

def harvest(a,s):
    if s<222.146:
        # Keep the light in the serif of the I as the archive comes into view.
        f=fade(s,221.208,222.135,.193,.61)
        a.flare(1441,446,631,CIN,f*.662)
        a.flare(1441,446,121,GOLD,f*.731)
    if s<229.215:archive(a,s)
    if s>231.967:orrery(a,s)
    if 228.735<s<232.481:register(a,s)
    if 230.228<s<235.296:preprints(a,s)
    if s>233.629:return_key(a,s)
