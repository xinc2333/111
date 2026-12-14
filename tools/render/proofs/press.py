"""The hinged volumes, the authorship macro shot, and the final paper avalanche."""
from .camera import (Proof, Folio, Reel, P, tide, load, tide_code, unit, attack,
                    step, hammer, bfr, BONE, AMBER, BRASS, GRAY)
from .plates import ink_array, paper_array, LIB, SIZE, PORT, INK
from scenes.folio import leaf
from engine.core import vec,rz,ry
import moderngl as gl
from math import exp, sin, cos, pi
import numpy as np
from PIL import Image

def bind(a,im):
    with Image.open(im) as image:
        tex=a.ctx.texture(image.size,len(image.getbands()),image.tobytes())
    tex.repeat_x=tex.repeat_y=im.name=='stock.png'
    tex.build_mipmaps()
    tex.filter=(gl.LINEAR_MIPMAP_LINEAR,gl.LINEAR)
    return tex

class Printing:
    def __init__(self,a):
        self.a=a
        self.tex=a.ctx.texture_array((*PORT,33),1,paper_array())
        self.tex.build_mipmaps()
        self.tex.filter=(gl.LINEAR_MIPMAP_LINEAR,gl.LINEAR)
        self.tex.repeat_x=self.tex.repeat_y=False
        self.macro=bind(a,LIB/'macro.png')
        self.rough=bind(a,LIB.parent/'stock.png')
        self.offset=None
        self.data=a.ctx.buffer(reserve=48*2*128,dynamic=True)
        pg=a.ctx.program(vertex_shader=load('paper.vert'),fragment_shader=load('paper.frag'))
        pg['facsimile']=9
        pg['plates']=12
        pg['excerpt']=10
        pg['relief']=13
        self.vao=a.ctx.vertex_array(pg,[(self.data,'4f 4f 4f /i','layout0','camera0','weight0')])
    def pile(self,*batches):
        """Cull covered fragments in the manuscript stack before the ink pass.

        Draw the same tessellated sheets into a private depth plane at each
        shutter sample. Use the frontmost opaque recto as a depth limit while
        still compositing translucent faces and shadows in publication order.
        """
        a=self.a
        a.flush()
        c=a.ctx
        if not hasattr(self,'cover'):
            vertex=load('paper.vert').replace('#version 430','#version 430\n#define COVERAGE 1')
            pg=c.program(vertex_shader=vertex,fragment_shader='#version 430\nvoid main(){}')
            self.cover=c.vertex_array(pg,[(self.data,'4f 4f 4f /i','layout0','camera0','weight0')])
            z=c.depth_renderbuffer((a.w,a.h))
            self.nearest=c.framebuffer(depth_attachment=z)
            self.stack=c.framebuffer([a.surface0],z)
        self.nearest.use()
        self.nearest.clear(depth=1.)
        c.enable(gl.DEPTH_TEST)
        pg=self.cover.program
        pg['jitter']=a.aa
        start=1
        jobs=[]
        for sheets,grid in batches:
            if not sheets:continue
            jobs.append((sheets,grid,start))
            ar=np.repeat(np.asarray(sheets,dtype='f'),2,axis=0)
            self.data.orphan()
            self.data.write(ar)
            pg['grid']=grid
            pg['firstLayer']=start
            self.cover.render(vertices=grid[0]*grid[1]*6,instances=len(ar))
            start+=len(ar)
        self.stack.use()
        c.depth_func='<='
        self.stack.depth_mask=False
        for job in jobs:self.show(*job)
        self.stack.depth_mask=True
        c.depth_func='<'
        c.disable(gl.DEPTH_TEST)
        a.f0.use()
    def show(self,sheets,grid=(34,12),start=0):
        if len(sheets)==0:return
        a=self.a
        a.flush()
        ar=np.repeat(np.asarray(sheets,dtype='f'),2,axis=0)
        p=self.vao.program
        p['jitter']=a.aa
        p['firstLayer']=start
        self.tex.use(9)
        self.macro.use(10)
        self.rough.use(13)
        if self.offset is None and max(row[3] for row in sheets)>=40:
            tex=a.ctx.texture_array((*SIZE,len(INK)),2,ink_array())
            tex.build_mipmaps()
            tex.filter=gl.LINEAR_MIPMAP_LINEAR,gl.LINEAR
            tex.repeat_x=tex.repeat_y=False
            self.offset=tex
        (self.offset if self.offset is not None else self.tex).use(12)
        p['frame']=a.t*60.
        self.data.orphan()
        self.data.write(ar)
        p['grid']=grid
        self.vao.render(vertices=grid[0]*grid[1]*6,instances=len(ar))

class Press(Proof):
    tag='roll_12-13'
    native=1920
    date_track=[Folio.date_track[0],(5630.46,20261000),*Folio.date_track[1:]]
    dates=[(12059,5633),(12153,5656),(12169,5690),(12318,5734),(12353,5760),
           (12484,5806),(12574,5830),(13259,5838),(13280,5858),(13343,5864),
           (13352,5890),(13438,5901),(13525,5920),(13564,5952),(13590,5970),
           (13625,6010),(13647,6040),(13748,6091),(13759,6110),(13857,6180),
           (13956,6228),(14215,6241)]
    def __init__(self,w=1920):
        super().__init__(w)
        self.sheets=Printing(self)
    def shot(self,i):return 'surf' if i<12155 else 'table'
    def material(self,k):
        start='#define SEA 1\n'+tide_code() if k=='surf' else '#define SEA 0\n'
        return start+load('../threshold.glsl')+load('bench.glsl')
    def program(self,k):
        node=Reel.program(self,k)
        node.program['grainMap']=13
        self.sheets.rough.use(13)
        return node
    def title(self,s):
        f=60.*s
        if f<12099:
            tide.water(Trace(self,1.-step(12059,12084,f)),s)
        if f<12209:publications(self,f)
        # The signed manuscript lives beneath the rotating proof. Once the
        # hinge clears it, no two lines of type can show through each other.
        if 12625<f<12692:signature(self,f)
        if 12168<f<12692:volumes(self,f)
        if f>13229:overprint(self,f)
        if 12692<=f<13283:signature(self,f)
    def samples(self,i):return 96
    def expose(self,i,n=None):return Reel.expose(self,i,self.samples(i) if n is None else n)

class Trace:
    def __init__(self,a,k):self.a,self.k,self.frame_no=a,k,a.frame_no
    def lines(self,p,q,c,w,alpha):self.a.lines(p,q,c,w,alpha*self.k)
    def sparks(self,p,w,c,alpha,*args):self.a.sparks(p,w,c,alpha*self.k,*args)
def publications(a,f):
    count=attack(11973,11991,f)*(1.-step(12158,12169,f))
    x=96-42*(1.-count)
    if count>0:
        a.text('OpenAI',x-7,247,192,BONE,'lead',alpha=count,track=-7.)
        a.text('多项研究手稿公开',x-2,444,92,AMBER,'lead',alpha=count,track=-5.,mw=686)
        a.line(x,563,x+660*count,563,BRASS,.95,count*.78)
        a.line(x,556,x,570,BRASS,.95,count)
        a.line(x+660*count,556,x+660*count,570,BRASS,.95,count)
    pages=[]
    for j,(stock,title,brief) in enumerate(((23,'霍奇猜想','CM 阿贝尔簇'),(22,'BSD 猜想','低塞尔默余秩'),(32,'纯杨–米尔斯理论','存在性问题'))):
        m=attack(12064+5*j,12088+5*j,f)
        lift=step(12153+j*8,12185+j*8,f)
        entry=attack(11976+1.5*j,11990+1.5*j,f)
        y=628+77*j+(1.-entry)*31
        # One path from the waterline to each manuscript. The point
        # arrives on the same sample as the first edge of its own sheet.
        travel=step(12032+5*j,12069+5*j,f)
        visible=count*entry
        a.text(f'{j+1:02d}',x,y,17,BRASS,'term',alpha=entry*count)
        a.text(title,x+68,y,20,BONE,'body500',alpha=entry*count,track=1.)
        a.line(x+274,y,x+474,y,BRASS,.92,.54*visible)
        a.text(brief,x+660,y,19,BONE if m else BRASS,'body500',1.,visible,1.)
        signal=visible*(1.-step(12114+j*5,12144+j*5,f))
        xx=x+274+200*travel
        a.line(x+274,y,xx,y,BRASS,.97,signal)
        a.line(xx,y-5,xx,y+5,BONE,.98,signal)
        a.flare(xx,y,47.,AMBER,signal*(.076+.57*sin(pi*travel)))
        if m<=0 or lift>=1:continue
        sign=j-1
        X=1159+j*207+(1.-m)*294+1274.*lift
        Y=477+(j-1)*59.+(1.-m)*317+123*lift
        pages.append(leaf(stock,X,Y,476+49*m,.135*sign+.19*(1.-m)-.231*lift,
                         .77*(1.-m),.144*(1.-lift),.93,m,1.18))
    if pages:a.sheets.show(pages)

def volumes(a,f):
    # Only one platform. Between the two bindings the travelling light
    # crosses the physical distance between their spines. No topic overlap.
    enter=attack(12166,12193,f)
    close=step(12247,12314,f)
    truck=step(12270,12376,f)
    hinge=step(12351,12417,f)
    w=622+8*enter
    dx=1815*truck
    y=494+176*(1.-enter)-19*truck
    x=1392+310*(1-enter)-dx
    if x>-419:
        sheets=[leaf(27,x+7.,y+8.,w,.003,.01,.05,.5,enter,1.42),
                leaf(27,x,y,w,.0,.0,.04,.99,enter,1.1)]
        if close>0 and close<.5:
            # Back of the board remains in the left margin while closing.
            shadow=step(.0,.5,close)
            sheets.append(leaf(27,x-324-w*.5*(1.-shadow),y,w,0.,-1.57*shadow,.014,.46,shadow))
        if close>=.5:
            sheets.append(leaf(29,x-w*.508,y,w*1.022,0.,-pi*(1.-close),.0,1.,1.,1.44))
        a.sheets.show(sheets)
    caption=attack(12168,12178,f)*(1-step(12246,12259,f))
    if caption>0:
        L=96-dx
        a.text('Alpöge  ×  Buckmaster',L,177,18,BONE,'term',alpha=caption)
        a.text('Claude 辅助',L+879,177,18,BRASS,'body500',1.,caption,1.2)
        a.line(L,225,L+879*caption,225,BRASS,.94,caption*.72)
        title='无外力三维 Navier–Stokes 方程'
        a.text(title,L,336,94,BONE,'lead',alpha=caption,track=-2.,mw=942,colors=[BRASS]*3+[BONE]*(len(title)-3))
        lift=attack(12176,12195,f)
        a.text('有限时间爆破解',L-6,518+24*(1.-lift),135,AMBER,'lead',alpha=caption*lift,track=-4.)
        a.text('神经网络奇点搜索与区间算术证明',L,681,20,BONE,'body500',alpha=caption*lift,track=1.8)
        # An engraved neck contracts as in the earlier forced-flow plate.
        # This small family of sections is drawn on the paper bench, away
        # from the original typeset proof and from the captions.
        pinch=step(12182,12230,f)
        t=np.linspace(-1.,1.,91)
        neck=.13+.87*t*t+.61*(1.-pinch)
        for j in range(15):
            yy=neck*(j-7.)*6.6*np.cos(.58*t+.24*pinch)
            a.path(vec(L+632.+t*244.,681+yy),BRASS,.91,caption*lift*.61)
        x0=L+632.
        a.line(x0,658,x0,704,BRASS,.91,caption*lift)
        a.flare(x0,681,49,AMBER,pinch*caption*.57)
        a.disc(x0,681,2.25,AMBER,pinch*caption)
    if f<12288:return
    next_x=495.+1815*(1.-truck)
    w=621.
    x=next_x
    y=474+42*(1.-truck)
    flip=step(12625,12682,f)
    sheets=[]
    if f<12626:
        sheets.append(leaf(31,x+7,y+10,w,.0,.0,.03,.49,1.,1.23))
    if f<12682:
        sheets.append(leaf(31,x-w*flip*.51,y,w,.0,-.5*pi*flip,.06*hinge,.98,
                           1.-step(12672,12682,f),1.,unit(12402,12490,f)))
    if hinge<=.5:
        sheets.append(leaf(30,x-w*.508,y,w*1.021,0.,-pi*hinge,.0,1.,1.,1.))
    elif hinge<1:
        sheets.append(leaf(28,x-w*.508-w*.51*(hinge-.5)*2.,y,w,0.,-pi*(1.-hinge),.008,.68,1.-step(.78,1.,hinge),.7))
    a.sheets.show(sheets)
    k=attack(12359,12394,f)*(1-step(12627,12657,f))
    if k<=0:return
    L=901+37.*(1.-k)
    a.text('Levent Alpöge  ×  Claude',L,172,20,BONE,'term',alpha=k)
    a.text('狄利克雷 L 函数',L+902,172,20,BRASS,'body500',1.,k)
    a.line(L,219,L+902*k,219,BRASS,1.,k*.61)
    a.text('广义黎曼猜想 · 形式化证明',L-3,326,93,BONE,'lead',alpha=k,mw=928,track=-2.6)
    inspect=k*attack(12406,12456,f)
    # Four independent log entries map to one horizontal registration line.
    # The accumulator honours the actual order of the four check stamps.
    seals=[hammer(bfr(88+j*1.5)-4.,21.,f) for j in range(4)]
    n=sum(v>0 for v in seals)
    counter=seals[n-1] if n else 1.
    a.text(f'{n:02d}',L-11,538+15.*(1.-counter),195,AMBER,'figures',alpha=inspect,track=-8.)
    a.text('四套独立形式化内核交叉核验',L+284,518,20,BONE,'body500',alpha=inspect,track=1.)
    a.text('核验人   Andrew Sutherland  /  MIT',L+284,568,17,GRAY,'term',alpha=attack(12494,12518,f)*k)
    for j,name in enumerate(('Lean','nanoda','con-leche','lean4lean')):
        x=L+16.+285.*j
        y=710
        row=attack(12416+9*j,12444+9*j,f)*k
        if row<=0:continue
        seal=seals[j]
        a.text(name,x,y+65,20,BONE,'figures',j/3.,row)
        if j<3:
            a.line(x+41,y,x+41+203*row,y,BRASS,.94,.68*row)
            pulse=step(bfr(88+j*1.5),bfr(89.5+j*1.5),f)
            head=x+41+203*pulse
            hot=row*sin(pi*pulse)
            a.flare(head,y,48,AMBER,hot*.62)
            a.disc(head,y,2.7,AMBER,hot)
            for d in range(9):
                t=x+41+203*d/8.
                a.line(t,y-3.,t,y+3.,BRASS,.89,row*(.39+.43*pulse))
        a.ring(x,y,16,BRASS,1.,row*.72)
        if seal>0:
            scale=1.35-.35*seal
            q=row*min(1,seal*1.72)
            a.ring(x,y,24*scale,AMBER,1.,q)
            a.line(x-9*scale,y-1*scale,x-3*scale,y+5*scale,AMBER,1.65,q)
            a.line(x-3*scale,y+5*scale,x+9*scale,y-7*scale,AMBER,1.65,q)
            a.flare(x,y,94,AMBER,q*.37*exp(-abs(seal-.58)*4.))

def signature(a,f):
    # The camera tracks a measured point of the original document.
    incoming=step(12625,12630,f)
    if incoming<=0:return
    fold=step(12656,12734,f)
    read=attack(12742,12862,f)
    zoom=step(12957,13071,f)
    floor=attack(13136,13194,f)
    w0=621+164*fold+123*read
    width=w0*exp(2.39*zoom+.036*step(12714,12981,f)+.089*step(13070,13241,f)+.067*floor)
    motion=step(12958,13044,f)
    anchor_x=493+w0*(424.8-306)/612
    anchor_y=475+165*fold+30*read+w0*(232.78-396)/612
    X=anchor_x+(949.-anchor_x)*motion-73*floor
    Y=anchor_y+(442.-anchor_y)*motion
    x=X-(424.8-306)*width/612
    y=Y-(232.78-396)*width/612
    register=394.1+60.5*step(12822,12955,f)
    pages=[leaf(24,x,y,width,.0,.0,.0,.998,incoming,.953,register)]
    a.sheets.show(pages,(52,22))
    k=attack(12672,12724,f)*(1.-step(12942,12986,f))
    if k:
        left=1098+81*(1.-k)
        a.text('Levent Alpöge',left-1,182,119,BONE,'roman',alpha=k,track=-3.,mw=689)
        a.line(left,282,left+669*k,282,BRASS,1.,k*.76)
        a.text('作者称同一手稿亦证明了黎曼猜想',left,334,20,BRASS,'body500',alpha=k,track=.83)
        q=attack(12750,12803,f)*k
        # Pull the exact English phrase out of the highlighted third paragraph.
        a.text('Claude and I',left,553+28.*(1.-q),166,BONE,'italic',alpha=q,track=-2.,mw=697)
        # Pull a leader from the paper margin at the precise height of
        # the selected words. It releases before the lens enters the type.
        callout=q*(1.-step(12928,12958,f))
        if callout:
            margin=x+.5*width+10
            tip=left+688*step(12763,12838,f)
            a.line(margin,Y-6,margin,Y+6,BRASS,.94,callout)
            a.path(vec([margin,1036,left,tip],[Y,Y,651,651]),BRASS,.91,callout*.79)
            a.disc(tip,651,2.5,AMBER,callout)
            a.flare(tip,651,55,AMBER,callout*.48)
        a.text('“近几个月，Claude 和我一同探索，乐在其中。”',left,710,20,BRASS,'book',alpha=q)
    if f>13209:
        q=attack(13209,13237,f)*(1.-step(13228,13259,f))
        xx=X+(451.915-424.8)*width/612
        h=75+680*attack(13222,13250,f)
        a.line(xx,Y-h,xx,Y+h,AMBER,2.42+3.7*unit(13225,13238,f),q)
        a.flare(xx,Y,203,AMBER,.42*q)
        a.flare(xx,Y+h,185,AMBER,.61*q)
        a.flare(xx,Y-h,185,AMBER,.61*q)
# The first signed passage falls across the optical axis at the downbeat.
# Each title-bearing sheet has time to stop and read. Independent manuscript
# leaves continue to land between them on beats and then eighth notes.
LAYERS=[
    (124.,0,1426.,-.172,53.,-3.),(127.,1,1486.,.154,-70.,20.),
    (129.5,2,1494.,-.101,106.,7.),(132.,3,1519.,.168,-74.,53.),
    (134.,4,1553.,-.155,68.,15.),(136.,5,1607.,.109,-84.,51.),
    (139.,6,1571.,-.117,77.,12.),(142.,7,1713.,.013,0.,37.),
    (147.,8,1668.,-.127,66.,48.),(151.,9,1692.,.105,-42.,69.),
    (155.,10,1757.,-.095,14.,48.)]
OFFSETS=(407.,593.,752.,304.,-166.,-357.,-593.,-747.,-238.,277.,533.,-654.)
def settles(a,f):
    if f<a:return -1.
    u=unit(a,a+15.,f)
    return attack(0.,1.,u)-.038*sin(12.*u-.55)*sin(pi*u)*exp(-1.42*u)
def rebound(delta):
    if not 0<=delta<21:return 0.
    return 13.*exp(-delta*.196)*sin(delta*.789)*(1.-step(16.,21.,delta))
def hinge(a,f):
    # Fifth refrain on the copper line. The I splits the actual macro
    # excerpt in paper.frag. The opening is filled by the next exposure.
    if 13226.<f<13287.:
        h=attack(13233.,13258.,f)
        q=attack(13240.,13251.,f)*(1.-step(13260.,13270.,f))
        x=960+363*(1.-h)
        a.text('Open The Eyes',x,471,222,BONE,'italic',.5,q,-2.,1422,rot=ry((1.-h)*1.397))
        a.line(x-581*h,640,x+581*h,640,AMBER,2.23,q)
        a.flare(x+581*h,640,179,AMBER,q*.64)
def overprint(a,f):
    hinge(a,f)
    first=bfr(124.)-7.
    if f<first:return
    b=(f-bfr(0.))/(bfr(1.)-bfr(0.))
    collapse=step(14053,14198,f)
    rush=step(14116,14208,f)
    shades=1.-step(14144,14196,f)
    smear=1.-step(14137,14192,f)
    if f<14197.:
        # A frame of stacked proofs around the hero page. The inserts use the
        # twelve individual OpenAI source PDFs, never a tiled body image.
        stack=[]
        thrust=step(13260.,13915.,f)
        guide=(1.-rush)
        jolt=sum(rebound(f-bfr(at)) for at,*_ in LAYERS)
        ticks=np.arange(124.,146.,1.).tolist()+np.arange(146.,161.,.5).tolist()
        if b<159:
            jolt+=.45*rebound(f-bfr(max([t for t in ticks if t<=b],default=0.)))
        for index,at in enumerate(ticks):
            dt=f-bfr(at)
            if dt<0. or dt>235. or 142.<at<146.:continue
            motion=settles(bfr(at),f)
            u=index%12
            # Nearer pages appear above the lens then snap against the pile.
            sgn=1 if index%2 else -1
            d=(1.-motion)
            dy=((index*71)%333-166.)*.73
            r=.08*sin(u*2.462)+sgn*(.301+.092*cos(u*3.18))
            x=960+guide*(OFFSETS[u]+sgn*311*d+sin(index*29)*72.*thrust)
            y=540+guide*(dy-824.*d+4.*cos(index*8.))+jolt
            width=(872.+211.*thrust+114.*sin(index*1.71))*(1.+.43*d)*(1.-.956*rush)
            alpha=attack(0.,6.,dt)*(1.-step(164.,235.,dt))*smear
            brightness=(.63+.144*cos(index*5.65))*(.93+.095*motion)
            yaw=-sgn*(.62*d+1.487*rush)
            stack.append(leaf(u,x,y,width,r*guide+.32*d,yaw,.097+abs(d)*.54,brightness,alpha,.55+1.33*d,0.,.52))
        rectos=[]
        for j,(at,idx,w,angle,dx,dy) in enumerate(LAYERS):
            landing=bfr(at)-7.
            if j==7:landing-=10.
            if j==8:landing-=4.
            tail=bfr(LAYERS[j+1][0])-7. if j<len(LAYERS)-1 else 14009.
            age=f-landing
            if age<0 or f>tail+126:continue
            k=settles(landing,f)
            if j in (7,8):
                # The ink inversion spans a longer descent. Contact remains
                # on the same beat. Keep the rebound smaller than a text line.
                u=unit(landing,landing+(22. if j==7 else 16.),f)
                k=1.-(1.-u)**2.35-.009*sin(11.*u)*sin(pi*u)
            drop=1.-k
            push=attack(tail,tail+48.,f)
            if j==len(LAYERS)-1:push=.41*step(14014.,14062.,f)
            spread=1.-rush
            creep=step(landing+9.,tail+3.,f) if j!=7 else 0.
            multiplier=1.+.743*drop-.054*push+.027*creep
            width=w*(1.-.694*rush)*multiplier
            bend=.058+.074*push+.518*abs(drop)
            side=(-1 if j%2 else 1)
            opacity=attack(landing,landing+5,f)*(1.-step(tail+79,tail+126,f))*shades
            angle=(angle-side*(.312*drop+.139*push+.019*creep))*spread
            x=960+(dx-.69*jolt+403*drop*side+side*(147.*push+28.*creep))*spread
            y=540+(dy-2226*drop-115.*push+jolt+9.*creep)*spread
            tilt=.078*sin(idx*18.47)-.823*drop*side
            yaw=tilt*spread+1.56*rush
            lum=(1.-.263*push)*(.975+.023*abs(drop))*(1.-.289*collapse)
            # The black sheet intercepts the key light before it lands.
            # Once the paper is seated, the outer margin catches light again.
            if j==6:lum*=1.-.37*step(13635.,13649.,f)*(1.-step(13655.,13680.,f))
            if j==7:lum*=.46+.54*step(landing+9.,landing+20.,f)
            if j==8:lum*=.68+.32*step(landing+4.,landing+16.,f)
            if j==0:lum*=.32+.68*step(13259.,13287.,f)
            depth=(.81+j*.055+.325*drop)*spread
            rectos.append(leaf(40+idx,x,y,width,angle,yaw,bend,lum,opacity,.53+1.58*abs(drop),age,depth))
        # The last twelve manuscript first pages arrive at eighth-note
        # intervals. They bevel inward like an iris shutter, keeping the
        # text of the uppermost title visible until the final pair close.
        plates=[]
        for j in range(12):
            at=bfr(154.+j*.5)
            dt=f-at
            if dt<0:break
            fly=1.-settles(at,f)
            sign=-1 if j%2==0 else 1
            k=step(14014.+1.58*j,14072.+3.*j,f)
            r=sign*(.24+.07*cos(j*5.))*guide+.29*fly
            gap=(.75-.057*(j//2))*(1.-k)
            x=960+sign*(1104.+658.*gap+542*fly-662.*k+j*3.)*guide
            y=540+(90*sin(2.73*j)-866.*fly+79*cos(7.*j))*guide
            w=(1011.+38.*j)*(1.+.37*fly)*(1.-.784*rush)
            opacity=attack(0.,5.,dt)*smear
            yaw=-sign*(.56*fly+.042*guide+1.562*rush)
            plates.append(leaf(j,x,y,w,r,yaw,.06+.57*abs(fly),.784+.099*cos(j*2.793),opacity,.42+1.35*abs(fly),0.,(.97+.18*fly)*guide))
        a.sheets.pile((stack,(23,9)),(rectos,(36,14)),(plates,(27,9)))
    closure(a,f)

def closure(a,f):
    if f<14032:return
    mark=attack(14070.,14096.,f)*(1.-step(14118.,14147.,f))
    pinch=step(14104.,14194.,f)
    if mark>0:
        # The final lyric word is set in the split between two paper blades.
        for j,s in enumerate(('收','束')):
            sign=2*j-1
            rot=ry(-sign*(.074+.958*pinch))
            a.text(s,960.+sign*(145.-97.*pinch),502,204,(.124,.067,.039),'book',.5,mark,rot=rot)
    signal=attack(14071.,14122.,f)*(1.-step(14193.,14210.,f))
    if signal<=0:return
    height=36.+(504.-36.)*(1.-step(14119.,14186.,f))
    span=211.*(1.-pinch)**2
    blink=1.-step(14167.,14207.,f)
    if blink>0:
        n=np.arange(1,42,dtype=float)
        spread=n*span/40.
        h=height*(.91+.128*np.cos(n*.5))
        for side in (-1,1):
            x=960.+side*spread
            a.lines(vec(x,540.-h),vec(x,540.+h),BRASS,1.12+1.22*pinch,signal*blink*.237)
    a.line(960.,540.-height,960.,540.+height,AMBER,2.22+1.78*pinch,signal)
    a.flare(960.,540.,119.+149.*blink,AMBER,signal*(.144+.501*blink))
    a.flare(960.,540.-height,81.,AMBER,signal*.39*blink)
    a.flare(960.,540.+height,81.,AMBER,signal*.39*blink)
