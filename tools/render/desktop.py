"""The contiguous workstation negative, February–March 2025."""
from datetime import date
from math import sin,cos,pi,log,exp
from scenes.reels import Reel
from tools.render.workshop.camera import Studio
from pathlib import Path
import numpy as np

def choose(i):return Workbench if i<8092 else Print
def step(a,b,x):
    u=min(1.,max(0.,(x-a)/(b-a)))
    return u*u*(3-2*u)
def rule(a,x,y,c,alpha,w=3.5,d=1):
    a.line(x-10*d,y,x-3*d,y+7*d,c,w,alpha)
    a.line(x-3*d,y+7*d,x+11*d,y-10*d,c,w,alpha)
def outer(a,x,y,w,h,c,bg,r=15,b=2,v=1):
    a.rect(x,y,w,h,c,v,r)
    a.rect(x,y,w-2*b,h-2*b,bg,v,r-b)
WHITE=(.925,.929,.944)
INK=(.116,.119,.135)
SECOND=(.351,.365,.396)
EDGE=(.784,.795,.814)
PANEL=(.956,.961,.965)

# The same terminal art as the user's six-row orange prompt. The last
# row now has articulated paired feet; row 1 has two independently cut eyes.
SHELL=(.043,.039,.035)
BONE=(.916,.886,.828)
GOLD=(.786,.591,.333)
EMBER=(1.08,.345,.087)
CLAY=(.905,.477,.327)
MUTE=(.659,.604,.543)
LEAF=(.556,.82,.562)
INSTALL='curl -fsSL https://claude.ai/install.sh | bash'
TASK='筛选简历并生成候选人评估表'

def expo(a,b,f):
    u=max(0.,min(1.,(f-a)/(b-a)))
    return (1.-2**(-10.*u))/(1.-2**-10)
def mix(a,b,u):return a+(b-a)*u
def tint(a,b,u):return tuple(mix(l,r,u) for l,r in zip(a,b))

def crab(a,f,y,v):
    # Eight alternating feet walk a little past the final mark and back.
    # The body stays pixel-aligned while its optical centre follows the arc.
    walk=step(7419,7464,f)
    run=1.-step(7451,7468,f)
    stride=(f-7420)*pi/4.6
    launch=max(0.,min(1.,(f-7575)/30))
    jump=4*launch*(1-launch)
    crouch=exp(-((f-7572)/3)**2)+.74*exp(-((f-7606)/2.6)**2)
    x=483-305*(1-walk)+13*sin(walk*pi)+7*exp(-((f-7460)/5)**2)
    y+=4*run*cos(2*stride)+2.4*sin((f-7420)*.17)-53*jump+8*crouch
    p=18.
    sy=(1-.12*crouch+.052*jump)*p
    def block(xx,yy,w,h,c=CLAY):
        a.rect(x+xx*p,y+yy*sy,w*p+.45,h*sy+.66,c,v)
    # Far legs have a soft shadow on the near pair.
    for side in [-1,1]:
        for i in range(4):
            phase=stride+pi*(i+(side<0))+.24*i
            # Keep an open half-cell between the feet, even at full stride.
            # Most of the lateral travel belongs to the body, not each toe.
            foot=side*(.60+1.04*i+.17*jump)+run*.044*sin(phase)
            dy=.79*run*max(0.,cos(phase))+.28*jump
            color=CLAY if i%2==0 else (.718,.322,.207)
            block(foot,2.95-dy*.5,.43,1.42-dy,color)
            block(foot+side*(.081+.03*jump),3.63-dy,.55,.43,color)
    # Open, curl and raise the claws. Keep the outside silhouette stepped.
    happy=step(7571,7582,f)*(1-step(7603,7618,f))
    for side in [-1,1]:
        rest=step(7472,7487,f)*(1-step(7554,7571,f))
        attention=exp(-((f-(7517 if side>0 else 7531))/7.)**2)
        wave=(.5+.5*cos((f-7448)*.22+side*1.5))*(1.-rest)+rest*(.16+.47*attention)
        lift=1.26*wave+.55*run+1.22*happy
        opening=max(happy,(.5+.5*sin(f*.32+side))*(1.-rest)+.74*attention)
        block(5.77*side,-.25-lift*.5,.97,1.44+lift)
        block(6.26*side,-.84-lift,1.95,1.02)
        block((6.80+.46*opening)*side,-1.73-lift,.79,1.31)
        block((5.96-.29*opening)*side,-1.60-lift,.75,.86)
    for j,width in enumerate((8,8,12,10,8)):
        block(0,j-2,width,1)
    blink=max(exp(-((f-t)/2.55)**2) for t in (7465,7527,7560,7616))
    gaze=.21*step(7475,7492,f)-.21*step(7564,7578,f)
    for side in [-1,1]:
        eye=side*1.5+gaze
        block(eye,-.87+.18*blink,1.,(1.-.8*blink)*(1.-.72*happy),SHELL)
        if happy>.08:
            block(eye-.39,-.80+.22*happy,.24,.4*happy,SHELL)
            block(eye+.39,-.80+.22*happy,.24,.4*happy,SHELL)
    # A little pair of pixel twinkles follows the tips on the upbeat.
    for k,(dx,dy,t) in enumerate([(-145,-76,7457),(126,-85,7513),
                                    (160,-79,7575),(-153,-62,7579),(71,-101,7587)]):
        age=(f-t)/22
        if 0<age<1:
            w=sin(pi*age)*v
            cx=x+dx;cy=y+dy-28*age+31*jump
            a.rect(cx,cy,4,21,GOLD,w)
            a.rect(cx,cy,16,4,BONE,w)
            a.flare(cx,cy,58,EMBER,.3*w)

def install(a,f):
    # The last cursor in Spring is at (758,707); follow its upstroke.
    dock=step(7316,7335,f)
    x=mix(758,202,dock)
    y=mix(707,466,dock)-86*step(7381,7416,f)-317*step(7407,7427,f)
    show=1-step(7407,7420,f)
    a.text('zsh',x-50,y-66,19,MUTE,'term',alpha=dock*show)
    a.text('%',x-50,y,51,CLAY,'term',alpha=dock*show)
    n=max(0,min(len(INSTALL),int((f-7326)*len(INSTALL)/41.)))
    w=a.text(INSTALL[:n],x,y,53,BONE,'term',alpha=show)
    if f<7381:
        a.rect(x+w+10,y,19,39+10*dock,BONE,show*(1-step(7375,7381,f)))
    # Leave the output row empty for a full shutter before printing success.
    progress=step(7379,7392,f)
    load=step(7378,7382,f)*(1-step(7392,7395,f))
    if load:
        a.line(x,y+91,x+600,y+91,MUTE,1,load*.52)
        if f<7392:a.line(x,y+91,x+600*progress,y+91,CLAY,2,load)
        a.text(f'{int(100*progress):3}%',x+630,y+90,20,BONE,'term',alpha=load)
    ok=step(7396,7399,f)*(1-step(7416,7423,f))
    rule(a,x+8,y+90,LEAF,ok,3.2,1.16)
    a.text('Claude Code installed',x+44,y+89,34,BONE,'term',alpha=ok)

def field(a,f):
    # One continuous contour from the output line to the task capsule.
    push=step(7634,7652,f)
    land=expo(0,1,step(7651,7684,f))
    invert=step(7650,7656,f)
    text=step(7654,7658,f)
    ok=step(7573,7579,f)*(1-step(7630,7639,f))
    active=step(7573,7587,f)*(1-step(7631,7642,f))
    x=mix(mix(978,960,push),465,land)
    y=mix(mix(780,464,push),371,land)
    w=mix(mix(1352,967,push),558,land)
    h=mix(mix(97,151,push),89,land)
    r=mix(2,49,push)-19*land
    alpha=step(7573,7587,f)
    if not alpha:return
    # Interior shadow and rim blend independently to keep contrast at mid-grey.
    color=tint((.112,.099,.083),(.848,.86,.884),invert)
    rim=tint(tint((.31,.25,.187),(.96,.662,.365),push),(.848,.86,.884),invert)
    a.rect(x,y,w,h,rim,alpha,r)
    a.rect(x,y,w-2.2,h-2.2,color,alpha,max(0.,r-1))
    left=x-.5*w+45
    if ok:
        a.text('1 passed',left+42,y,27,LEAF,'term',alpha=ok)
        a.line(left+224,y-19,left+224,y+19,GOLD,1.,ok*.73)
        report=step(7575,7584,f)*ok
        a.text('128 笔 · ¥ 36,820',left+269,y,58,BONE,'term',alpha=report,track=-.65)
    if active:
        a.text('>',x+w*.5-99,y,35,MUTE,'term',alpha=active)
        a.rect(x+w*.5-63,y,13,32,BONE,active*(.62+.38*cos((f-7589)*.16)))
    flash=step(7573,7579,f)*(1.-step(7653,7656,f))
    if flash:
        cx=mix(mix(left,x,step(7638,7651,f)),x-w*.47,step(7651,7655,f))
        size=(1.22+1.56*push)*(1.-.62*step(7651,7655,f))
        rule(a,cx,y,tint(tint(LEAF,GOLD,push),(.457,.179,.041),invert),flash,3.3*size,size)
        a.flare(cx,y,182,tint(LEAF,EMBER,push),flash*(.12+.35*push))
    a.text(TASK,x,y-3,38*(1+.72*(1-land)),INK,'body500',.5,text)

def rack(a,start,anchor,z,blur,alpha):
    # True projected planes. Halton aperture samples defocus everything
    # outside the task field; do not defocus the separate lyric negative.
    buf=a.arr[start:a.n]
    if not len(buf):return
    line=buf[:,17]==3
    dx,dy=a.aa
    shift=np.array((dx*a.w,dy*a.h))*blur+(np.array(anchor)-(960,540))*(z/1500)
    buf[:,:2]+=shift
    buf[:,2]=z
    buf[line,3:5]+=shift
    buf[line,5]=z
    buf[:,12]*=alpha

def shell(a,f):
    if f<7427:install(a,f)
    if f<7392:return
    # After 100%, the last row feeds forward one line. Continue the stroke
    # from its right edge until it splits into the frame's two rails.
    feed=step(7392,7398,f)
    extend=step(7395,7415,f)
    left=mix(202,302,extend)
    right=mix(802,1654,extend)
    if f<7409:
        y=mix(557-86*step(7381,7416,f),566,feed)
        a.line(left,y,right,y,CLAY,2-feed,1)
        return
    start=a.n
    spring=step(7409,7436,f)
    y=mix(566,251,spring)
    cx=.5*(left+right)
    width=right-left
    height=mix(.08,288,spring)
    frame=(.7+.3*step(7409,7411,f))*(1.-.68*step(7476,7506,f))
    # A stroke stays a stroke through the rack focus. Fading a filled
    # inset and its border separately would create a second, solid plate.
    radius=min(17,height*.49)
    rx=width*.5-radius;ry=height*.5-radius
    for side in (-1,1):
        a.line(cx-rx,y+side*height*.5,cx+rx,y+side*height*.5,CLAY,1,frame)
        # Swing the near side open as the claws walk through the frame.
        gate=1. if side>0 else 1.-step(7419,7428,f)+step(7457,7466,f)
        a.line(cx+side*width*.5,y-ry,cx+side*width*.5,y+ry,CLAY,1,frame*gate)
        for top in (-1,1):
            angle=(0 if top>0 else -pi*.5) if side>0 else (pi*.5 if top>0 else pi)
            a.ring(cx+side*rx,y+top*ry,radius,CLAY,1,frame,arc=pi*.5,start=angle)
    welcome=step(7422,7434,f)*(1.-.54*step(7473,7503,f))
    a.text('Claude Code',722,y-15,94,BONE,'term',alpha=welcome,track=-4)
    a.text('~/work/orders',728,y+64,20,MUTE,'term',alpha=welcome)
    if f>7418:crab(a,f,y+12,step(7418,7428,f))
    msg='> 帮我写个脚本，汇总本月订单'
    n=int(len(msg)*min(1.,max(0.,(f-7445)/40)))
    cmd=step(7443,7451,f)*(1-step(7630,7640,f))
    w=a.text(msg[:n],308,483,48,BONE,'term',alpha=cmd)
    if f<7489:a.rect(317+w,482,17,44,CLAY,cmd)
    clear=1-step(7625,7634,f)
    diff=step(7488,7500,f)*clear
    a.text('orders.csv',311,565,20,MUTE,'term',alpha=diff)
    a.line(454,565,506,565,GOLD,.95,diff)
    a.line(498,558,506,565,GOLD,.95,diff)
    a.line(498,572,506,565,GOLD,.95,diff)
    a.text('orders.py',532,565,20,BONE,'term',alpha=diff)
    # This is the body of summarize() in the tested example.
    for j,line in enumerate(('paid = [r for r in orders if r.paid and r.month == month]',
                             'return len(paid), sum(r.amount for r in paid)')):
        k=step(7496+22*j,7509+22*j,f)*clear
        yy=611+j*62+9*(1-k)
        a.text('+',310,yy,34,LEAF,'term',alpha=k)
        a.text(line,355,yy,36,BONE,'term',alpha=k,mw=1285,
               colors=[LEAF if n<(4 if not j else 6) else BONE for n in range(len(line))])
    if 7531<f<7575:
        busy=step(7531,7541,f)*(1-step(7568,7575,f))
        a.ring(351,780,12,CLAY,2.,busy,arc=4.2,start=(f-7531)*.24)
        a.text('pytest -q && python orders.py',394,780,32,BONE,'term',alpha=busy)
    if f>7630:
        push=step(7630,7655,f)
        rack(a,start,(978,780),523*push,9*push,1-step(7636,7652,f))

def filetype(a,x,y,s,cl,label,g):
    a.rect(x,y,44*s,52*s,cl,g,5*s)
    a.text(label,x,y,25*s,WHITE,'body700',.5,g,mw=37*s)
def manus(a,f):
    # Work pane and VM have separate clocks. A status changes only when
    # its corresponding output is already visible in the virtual machine.
    start=a.n
    enter=step(7656,7671,f)
    x=93
    a.text('manus',x,101,66,INK,'contrast',alpha=enter,track=-1.)
    a.text('邀请制内测',x+194,106,26,SECOND,'body500',alpha=enter)
    a.text('数据分析师招聘',x+651,108,27,INK,'body500',1,enter)
    a.line(x,168,x+656,168,EDGE,1.45,enter)
    g=enter
    outer(a,x+430,255,430,91,EDGE,PANEL,16,1.6,g)
    filetype(a,x+263,255,1,(.345,.378,.434),'ZIP',g)
    a.text('候选人简历.zip',x+311,254,32,INK,'body500',alpha=g)
    a.text('Manus',x,487,43,INK,'headline',alpha=g)
    for j,(k,msg) in enumerate([(7725,'解压简历压缩包'),(7779,'提取工作年限与技能匹配度'),(7817,'导出结构化表格')]):
        travel=enter if j==0 else step(7680+j*12,7697+j*12,f)
        active=(enter if j==0 else step(k-38,k-27,f))*(1-step(k,k+7,f))
        ready=step(k-2,k+9,f)
        y=567+j*92
        if j<2:a.line(x+19,y+19,x+19,y+70,EDGE,1.75,travel)
        a.disc(x+19,y,18,EDGE,travel)
        a.disc(x+19,y,16,PANEL,travel)
        a.disc(x+19,y,10,(.22,.44,.89),active*(.78+.2*sin(f*.31)))
        a.disc(x+19,y,18,(.084,.533,.376),ready)
        rule(a,x+19,y,WHITE,ready,3,.82)
        a.text(msg,x+60,y-1,37,INK if ready+active>.12 else SECOND,'body500',alpha=travel)
    # Clear the export receipt before the ledger rule reaches this row.
    k=step(7813,7830,f)*(1-step(7855,7864,f))
    filetype(a,x+21,867,1,(.077,.47,.295),'X',k)
    a.text('候选人评估表.xlsx',x+77,865,34,INK,'body500',alpha=k)
    a.text('已导出',x+471,866,26,(.08,.452,.303),'body500',alpha=k)
    if enter<1:rack(a,start,(465,371),-400*(1-enter),8*(1-enter),enter)
    # The VM is on a second plane behind the capsule and springs into focus.
    enter=expo(0,1,step(7660,7685,f))
    if enter<=0:return
    start=a.n
    cx=1322
    outer(a,cx,487,1023,861,EDGE,PANEL,26,1.6,enter)
    L=cx-464
    a.text("Manus's Computer",L,116,40,INK,'headline',alpha=enter)
    a.disc(cx+342,120,7,(.048,.642,.415),enter)
    a.text('实时',cx+365,118,24,SECOND,'body500',alpha=enter)
    for dx in [445,458,471]:a.disc(cx+dx,118,3,SECOND,enter)
    a.line(cx-511,173,cx+511,173,EDGE,1.35,enter)
    a.rect(cx,542,960,683,(.896,.91,.924),enter,10)
    a.rect(cx,540,891,603,(.72,.764,.767),enter,11)
    a.rect(cx,535,891,603,WHITE,enter,11)
    a.rect(cx,270,891,77,(.094,.39,.287),enter,10)
    a.rect(cx,296,891,28,(.094,.39,.287),enter)
    filetype(a,L+65,270,.73,(.14,.551,.341),'X',enter)
    a.text('候选人评估表.xlsx',L+102,269,30,WHITE,'body500',alpha=enter)
    a.text('↓',cx+399,267,30,WHITE,'body700',alpha=enter)
    a.rect(cx,347,889,75,(.823,.886,.854),enter)
    for i,X in enumerate((81,236,453,622,804)):
        a.text(('序号','候选人','工作年限','匹配度','建议')[i],L+X,347,28,INK,'body700',.5,enter)
    for X in [130,351,541,704]:a.line(L+X,310,L+X,835,EDGE,1.15,enter)
    for i in range(7):a.line(L+19,384+i*72,L+909,384+i*72,EDGE,1.18,enter)
    for j,(name,years,score) in enumerate([('林知远',6,96),('陈雨晴',5,91),('许之南',6,86),('刘嘉',4,79),('吴子安',3,73),('方悦',2,65)]):
        y=420+72*j
        v=step(7701+j*10,7714+j*10,f)
        scorev=step(7739+j*10,7751+j*10,f)
        a.text(str(j+1),L+81,y,30,SECOND,'term',.5,v)
        a.text(name,L+236,y,31,INK,'body500',.5,v)
        a.text(str(years)+' 年',L+453,y,30,INK,'term',.5,v)
        a.text(str(score)+'%',L+622,y,32,(.03,.404,.28),'term',.5,scorev)
        if j<3:a.rect(L+804,y,135,43,(.777,.9,.847),scorev,18)
        a.text('面试' if j<3 else '备选',L+804,y,26,(.076,.36,.283) if j<3 else SECOND,'body500',.5,scorev)
    if 7699<f<7819:
        y=420+72*min(5,max(0,int((f-7737)/10)))
        X=L+(453 if f<7739 else 622)
        for d in (-1,1):
            a.line(X-78,y+35*d,X+78,y+35*d,(.07,.53,.36),2.7,1)
            a.line(X+d*78,y-35,X+d*78,y+35,(.07,.53,.36),2.7,1)
    if enter<1:rack(a,start,(1198,412),-2222*(1-enter),14*(1-enter),step(7662,7672,f))

# March 2025 vintage of METR TH1.1, p50 durations and their bounds in
# human-expert minutes. Source https://metr.org/assets/benchmark_results_1_1.yaml
# The fourth and fifth milestones are two months apart. Their dates are
# untouched; separate leader directions keep them individually readable.
POINTS=(
    ('GPT-2',     '2019-02-14', .053778, .009994,  .141825, 7898.4,  61,-117),
    ('GPT-3',     '2020-05-28', .144057, .093319,  .221209, 7919.9,  57,-86),
    ('GPT-4',     '2023-03-14',3.987428,1.932920, 7.995283, 7941.5,  89,-132),
    ('o1',        '2024-12-05',38.831588,21.164512,64.952490,7963.0,-80,-76),
    ('Claude 3.7','2025-02-24',60.388937,33.006168,104.226017,7984.6,-32,-87),
)
L=111.
YEAR=264.
BASE=848.
def xdate(s):
    return L+YEAR*(date.fromisoformat(s)-date(2019,1,1)).days/365.2425
def ordinate(minutes):
    return BASE-76.5*log(60*minutes)

def ledger_to_axis(a,f):
    # The bottom rule of the last spreadsheet row is the time axis. Its
    # left endpoint travels along the rule and lifts to the first datum.
    fade=step(7855,7877,f)
    lens=1500/(1500+178*fade)
    extension=step(7856,7882,f)
    lift=step(7878,7898.4,f)
    first=xdate(POINTS[0][1])
    x=mix(960+(877-960)*lens,first,extension)
    y=mix(480+(835-480)*lens,BASE,fade)
    cx=mix(x,L-12,lift)
    right=mix(960+(1767-960)*lens,1804,fade)
    glow=step(7856,7867,f)
    fadeout=1-step(7876,7896,f)
    a.line(cx,y,right,y,tint((.47,.42,.36),GOLD,fade),.86,glow*fadeout*.83)
    spark_y=mix(y,ordinate(POINTS[0][2]),lift)
    power=glow*(1-step(7893,7899,f))
    a.line(x,y,x,spark_y,GOLD,.82,power)
    a.flare(x,spark_y,112,EMBER,.76*power)
    a.disc(x,spark_y,3.6,EMBER,power)
    a.disc(x,spark_y,1.65,BONE,power)

def curves():
    # Shape-preserving cubic interpolation in (release date, log time).
    # The shaded bounds are also interpolated only between measured nodes.
    data=np.array([[xdate(s),ordinate(v),ordinate(lo),ordinate(hi)] for _,s,v,lo,hi,*_ in POINTS])
    slopes=np.diff(data[:,1:],axis=0)/np.diff(data[:,:1],axis=0)
    tangents=np.vstack([slopes[0],2/(1/slopes[:-1]+1/slopes[1:]),slopes[-1]])
    def triple(t):return 'vec3('+','.join(f'{q:.6f}' for q in t)+')'
    segments=[]
    trace=[]
    for j,(x0,x1) in enumerate(zip(data[:-1,0],data[1:,0])):
        d=x1-x0
        p,q=data[j,1:],data[j+1,1:]
        g,h=d*tangents[j],d*tangents[j+1]
        segments.append(f'''if(x<={x1:.6f}){{
            float u=sat((x-{x0:.6f})/{d:.6f});
            return {triple(p)}+u*({triple(g)}+u*({triple(3*(q-p)-2*g-h)}+u*{triple(2*(p-q)+g+h)}));
        }}''')
        t0,t1=POINTS[j][5],POINTS[j+1][5]
        trace.append(f'''if(f<{t1:.1f}){{
            float u=sat((f-{t0:.1f})/{t1-t0:.1f});
            return {x0:.6f}+{d:.6f}*mix(u,u*u*(3.-2.*u),.67);
        }}''')
    return ('vec3 horizon(float x){\n'+'\n'.join(segments)+'\nreturn '+triple(data[-1,1:])+';}\n'
            +'float head(float f){\n'+'\n'.join(trace)+f'\nreturn {data[-1,0]:.6f};}}\n'
            +f'const float firstNode={data[0,0]:.6f};\n')

def graph(a,f):
    # Reserve the upper-left field for the headline, including in motion.
    fold=step(8064,8092,f)
    fade=1-step(8061,8082,f)
    graduations=1-step(8058,8071,f)
    title=step(7876,7893,f)*fade
    law=step(7887,7907,f)*fade
    a.text('METR',99,127+14*(1-expo(7876,7897,f)),134,BONE,'heavy',alpha=title,track=-7)
    a.text('约每 7 个月翻倍',95,291+26*(1-expo(7887,7912,f)),166,EMBER,'lead',alpha=law,track=-9)
    caption=step(7882,7901,f)*fade
    a.text('AI 独立完成的任务时长',108,421,33,BONE,'headline',alpha=caption,track=.14)
    a.line(463,408,463,435,GOLD,.94,caption)
    a.text('50% 成功率 · 按人类专家用时计',488,423,19,BONE,'term',alpha=caption,track=.32)
    pane=step(7876,7896,f)*(1.-fold)
    pos=lambda x:mix(x,1292.,fold)
    rows=((240,'4h'),(60,'1h'),(10,'10m'),(1,'1m'),(1/6,'10s'))
    for j in range(7):
        x=L+YEAR*j
        a.text(str(2019+j),pos(x),885,19,BONE,'term',.5,pane*graduations)
        for k in range(12 if j<6 else 5):
            X=pos(x+YEAR*k/12)
            r=9 if not k else 6 if not k%3 else 3
            a.line(X,BASE-r,X,BASE+r,GOLD,.8,pane)
        for v,_ in rows:
            y=ordinate(v)
            if x<1200 and y<470:continue
            X=pos(x)
            a.line(X-4,y,X+4,y,GOLD,.85,pane*.79)
            a.line(X,y-4,X,y+4,GOLD,.85,pane*.79)
    right=1804
    a.line(pos(L-12),BASE,pos(right),BASE,GOLD,.85,pane*.83)
    for val,label in rows:
        y=ordinate(val)
        a.line(pos(98 if y>470 else 1238),y,pos(right),y,GOLD,.8,pane*.19)
        a.line(pos(right-13),y,pos(right+3),y,BONE,.8,pane)
        a.text(label,pos(right)+21,y,20,BONE,'term',alpha=pane*graduations)
    for m in (1/6,1,10,60):
        for k in range(2,int(6 if m in (1/6,10) else 10 if m==1 else 4)):
            y=ordinate(m*k)
            a.line(pos(right-6),y,pos(right+3),y,GOLD,.8,pane*.86)
    for name,ds,val,lo,hi,t,dx,dy in POINTS:
        x=xdate(ds)
        y=ordinate(val)
        X=pos(x)
        g=step(t-3,t+4,f)*pane
        if g<=0:continue
        lead=expo(t,t+21,f)
        side=1 if dx>0 else -1
        a.line(X+side*5,y-5,pos(x+dx*lead),y+dy*lead,GOLD,.9,g*graduations)
        a.line(pos(x+dx),y+dy,pos(x+dx)+side*19,y+dy,GOLD,.9,g*graduations*lead)
        a.text(name,pos(x+dx)+side*29,y+dy,20,BONE,'term',float(side<0),g*graduations*step(t,t+8,f),track=.6)
        beat=exp(-((f-t)/7.5)**2)
        a.ring(X,y,10.1+5*beat,EMBER,.9,g*(.76+.24*beat))
        a.flare(X,y,60,EMBER,g*(.22+.18*beat))
        a.disc(X,y,4.4+1.4*beat,EMBER,g)
        a.disc(X,y,2.1,BONE,g)
    if fold:
        a.line(1292,482-406*fold,1292,482+406*fold,(.876,.796,.673),2.2,fold**3)
        a.disc(1292,482,4.6,EMBER,sin(fold*pi)*step(.55,.76,fold))

class Workbench(Reel):
    # Advance the dial at the end of the tick, before the new task is legible.
    dates=[(7653 if f==7661 else f,mark) for f,mark in Studio.dates]
    date_track=Studio.date_track
    def __init__(self,w):
        from atelier.film import src,vs
        super().__init__(w)
        # The two polarity changes cross middle grey fast. Flip the ink of
        # each line as a unit, without grey-on-grey intermediate glyphs.
        stock=src('print.frag')
        pigment='c=c*(1.-cov.a)+bone*cov.r'
        assert pigment in stock
        stock=stock.replace('uniform vec4 expo;', 'uniform vec4 expo; uniform float warm;')
        stock=stock.replace(pigment,'''
   if((frame>=7650 && frame<7669)||(frame>=7855 && frame<7877)){
      float level=dot(lum,mix(local,near,.37));
      float mid=1.-smoothstep(.08,.31,abs(level-.47));
      bool lightPaper=(frame>=(p.x<.32 ? 7660 : 7659) && frame<=7866);
      bone=lightPaper ? vec3(.048,.036,.026) : vec3(.976,.935,.863);
      orange=lightPaper
          ? mix(vec3(.65,.093,.026),vec3(.154,.037,.012),mid)
          : mix(vec3(1.,.386,.159),vec3(1.,.866,.642),mid);
      orange=mix(orange,bone,warm);
   }
   '''+pigment)
        self.dev=self.ctx.vertex_array(self.ctx.program(vertex_shader=vs,fragment_shader=stock),[])
        self.dev.program['verse']=1
    def shot(self,i):return 'work'
    def material(self,k):
        return curves()+Path(__file__).with_name('workstation.glsl').read_text('utf8')
    def title(self,s):
        f=s*60.
        if f<7654:shell(self,f)
        start=self.n
        if 7655<f<7877:manus(self,f)
        if 7573<f<7877:field(self,f)
        if 7855<f<7877:
            fade=step(7855,7877,f)
            rack(self,start,(960,480),-178*fade,7*fade,1.)
            # Dim the fully composited machine glass in one exposure.
            self.rect(960,540,1924,1084,(10/255,9/255,8/255),fade)
        if 7855<f<7899:ledger_to_axis(self,f)
        if f>7876:graph(self,f)

class Print(Studio):
    def material(self,k):
        base=super().material(k)
        old='vec2 q=rot(yaw)*(xy-pivot);'
        assert old in base
        return base.replace(old,'''float hinge=smoothstep(8091.,8117.,T*60.);
    vec2 q=rot(yaw*hinge)*(xy-pivot);
    q.x/=mix(.003,1.,sin(1.570796*hinge));
    q.y*=1.+.00029*q.x*(1.-hinge)*smoothstep(.01,.16,hinge);''')
