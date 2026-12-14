"""Type on the live 09 / 10 glass planes. No bitmap text or system chrome."""
from math import sin,cos,pi
import numpy as np
from scenes.console_09 import tick,mark9
from scenes.assembly_10 import MODULES
from scenes.post_10 import plane
from engine.core import vec

B=(.842,.802,.735)
ASH=(.546,.499,.426)
D=(.045,.042,.039)
INK=(.087,.066,.048)
ORANGE=(1.09,.257,.057)
BRASS=(.804,.486,.238)
CINNABAR=(.587,.157,.043)
CLAUDE=(217/255,119/255,87/255)

def clamp(u):return min(1,max(0,u))
def cubic(lo,hi,t):
    x=clamp((t-lo)/(hi-lo))
    return 4*x**3 if x<=.5 else 1-4*(1-x)**3
def expo(lo,hi,t):
    x=clamp((t-lo)/(hi-lo))
    return (1-2**(-8*x))*256/255
def field(a,x,y,w,h,c,g):
    a.line(x,y,x+w,y,c,1.2,g)
    a.line(x,y+h,x+w,y+h,c,1.2,g)
    for dx in [0,w]:a.line(x+dx,y,x+dx,y+h,c,1.2,g)
def question(a):
    a.text('?',758,439,539,INK,'en',.5)
    a.line(1001,242,1001,693,INK,1.87,.725)
    a.text('未解',1196,369,126,INK,'display',.5,1.,4.2)
    a.text('之题',1196,540,126,CINNABAR,'display',.5,1.,4.2)
    u=np.linspace(0,2*pi,121)
    for j in range(8):
        a.path(vec(1194+(121-8*j)*np.cos(u),672+19*np.sin(u*4.+j*.23+158)),INK,1.05,.47)
def release(a,s):
    for x,name in ((539,'Fable 5'),(1381,'Mythos 5')):
        a.image('claude',x-85,275,71,71,CLAUDE)
        a.text('Claude',x+18,275,20,INK,'term',.5,1.,1.8)
        a.text(name,x,458,187,INK,'roman',.5,1.,-4.4,mw=718)
        for sign in (-1,1):
            a.line(x+sign*84,815,x+sign*276,815,INK,.9,.68)
            a.line(x+sign*276,810,x+sign*276,820,INK,.9,.86)
        a.text('2026.06.09',x,815,19,INK,'term',.5,.9,1.9)
    a.text('面向公众开放',539,683,91,CINNABAR,'lead',.5,1.,-3.)
def restricted(a,s):
    a.text('仅限指定伙伴',1471,683,91,B,'lead',.5,1.,-4.)

def linked(a,s):
    """The final build readout is printed at full resolution for the dolly."""
    _,*rows=MODULES[-1]
    a.rect(960,540,1920,1080,D)
    a.text('16',144,173,43,BRASS,'term')
    a.text('linux-6.9',312,248,233,B,'lead',track=-8.)
    a.line(144,422,1776,422,BRASS,2.2,.86)
    tick(a,1691,230,38,ORANGE,1.,5.)
    for j,line in enumerate(rows):
        y=533+117*j
        a.text(str(j+1).zfill(2),144,y,39,ASH,'term')
        a.text(line,312,y,46,B,'term')
        a.line(1705,y,1776,y,BRASS,2.1,.71)
        if j==3:
            a.line(288,y+62,1776,y+62,BRASS,2.,.66)
            a.disc(1776,y+62,6.,ORANGE)

def press(a,s):
    # The first title first appears over the binding, then the same ink
    # is captured in the sheet texture as the page begins to roll.
    v=expo(172.292,172.58,s)
    if v<=0:return
    a.image('claude',539,226,75,75,CLAUDE,v)
    a.text('Project Glasswing',539,314,20,BRASS,'term',.5,v,.8)
    a.text('Claude Mythos',539,432,118,B,'en',.5,v,-2.6,mw=730)
    a.text('Preview',539,562,152,B,'en',.5,v,-3.6)
    k=v*expo(172.515,172.77,s)
    a.text('为防范网络攻击风险，暂不向公众开放',539,717,20,B,'body500',.5,k,1.)
    a.text('2026.04.07',539,815,19,BRASS,'term',.5,k,1.9)
    for sign in (-1,1):
        a.line(539+sign*84,815,539+sign*(84+192*k),815,BRASS,.9,k*.79)
        a.line(539+sign*276,810,539+sign*276,820,BRASS,.9,k)
    # Right-hand recto is exposed only through the moving leaf.
    if s<173.2:return
    a.text('Mozilla',1381,255,20,INK,'term',.5,1.,1.)
    a.text('Firefox 150',1381,405,131,INK,'en',.5,1.,-3.2)
    a.text('修复该模型协助发现的',1381,525,20,INK,'body500',.5,1.,1.5)
    a.text('271',1381,648,190,CINNABAR,'figures',.5,1.,-7.)
    a.text('个安全漏洞',1381,757,20,INK,'body500',.5,1.,2.)
    a.text('2026.04.21',1381,815,19,INK,'term',.5,1.,1.9)

def opus(a,s):
    # Reveal the author only once the first compiler pane is unfolding.
    # At F10159 both multipliers are identical to the continuing team shot.
    h=cubic(10151.8,10158.4,s*60.)
    k=h*(1.-cubic(172.09,172.392,s))
    if k<=0:return
    x=106.-31.*(1-h)
    a.image('claude',x+17,182,37,37,CLAUDE,k)
    a.text('Claude Opus 4.6',x+58,181,20,B,'term',alpha=k)
    a.text('Agent Teams',x-4,283,100,B,'lead',alpha=k*expo(168.908,169.359,s),track=-3.8,mw=521)
    g=expo(169.733,170.13,s)
    if g<=0:return
    a.line(x,369,x+498*g,369,BRASS,1.,k*g*.61)
    # Each of the sixteen ruling marks closes on its own job, in the
    # same sub-exposure as the small pen in its source file.
    for j in range(16):
        start=170.456+.026*j
        done=expo(start,start+.132,s)
        xx=x+j*33.2
        wait=k*expo(169.733+.019*j,169.96+.019*j,s)
        a.line(xx,369-5.-10.*done,xx,374,BRASS if not done else B,1.,wait)
        hit=done*(1.-cubic(start+.046,start+.181,s))*k
        if hit:
            a.flare(xx,369,27,ORANGE,hit*.78)
            a.disc(xx,369,1.95,ORANGE,hit)
    a.text('16',x-16,512+23*(1.-g),220,ORANGE,'lead',alpha=k*g,track=-11.)
    a.text('个智能体',x+272,558+23*(1.-g),20,B,'body500',alpha=k*g,track=2.)
    a.text('协同编写 C 编译器',x+1,665,20,B,'body500',alpha=k*expo(169.903,170.219,s),track=1.)
    ok=a.build_report(s)*k
    tick(a,x+11,761,8,ORANGE,ok,1.55)
    a.text('Linux 6.9 构建成功',x+40,761,20,B,'term',alpha=ok)
    a.line(x+281,761,x+281+213*ok,761,BRASS,.96,ok*.77)
    a.disc(x+281+213*ok,761,2.7,ORANGE,ok)
def prompt(a,s):
    if s>=128.:
        a.text('7',695,424,667,B,'body700',.5)
        a.text('亿',1200,426,494,B,'body700',.5)
        return
    q=cubic(122.078,122.436,s)*(1.-cubic(127.322,127.632,s))
    if q<=0:return
    a.line(234,146,234,179,ORANGE,6,q)
    a.text('studio   /   rehearsal',269,162,26,B,'term',alpha=q)
    a.text('zsh',1682,162,26,BRASS,'term',1,q)
    launch=1.-cubic(123.361,123.72,s)
    if launch:
        f=launch*q
        y=512-131*expo(122.81,123.189,s)
        line='curl -fsSL https://claude.ai/install.sh | bash'
        text=line[:int((len(line)+.99)*clamp((s-122.127)/.574))]
        a.text('$',241,y,48,ORANGE,'term',alpha=f)
        w=a.text(text,298,y,45,B,'term',alpha=f)
        ok=cubic(122.89,123.125,s)
        a.rect(311+w,y,11,43,ORANGE,f*(1-ok))
        a.line(236,462,1683,462,ASH,1.1,f*ok*.52)
        tick(a,261,537,15,ORANGE,f*ok,4)
        a.text('Claude Code',300,534,57,B,'term',alpha=f*ok)
        a.text('安装完成',752,533,40,BRASS,'body500',alpha=f*ok)
    f=q*cubic(123.556,123.91,s)
    if f<=0:return
    compact=expo(124.566,125.06,s)
    y=354-63*compact
    a.image('claude',288,y,97-31*compact,97-31*compact,ORANGE,f)
    a.text('Claude Code',369,y-3,81-18*compact,B,'body700',alpha=f,track=-1.3)
    a.text('~/studio/rehearsal',1680,y+4,29,ASH,'term',1,f)
    y=590.-178*compact
    a.line(241,y-63,1682,y-63,BRASS,1.1,f*.7)
    a.line(241,y+61,1682,y+61,BRASS,1.1,f*.7)
    a.text('>',245,y,56,ORANGE,'term',alpha=f)
    question='修正排练单的时间格式'
    n=int((len(question)+.96)*clamp((s-123.891)/.499))
    wd=a.text(question[:n],304,y,55,B,'body500',alpha=f)
    a.rect(318+wd,y,8,48,ORANGE,f*(1-compact))
    show=compact*f
    if not show:return
    a.line(1014,539,1014,802,ASH,1.1,show*.51)
    a.text('schedule.py',244,558,35,B,'term',alpha=show)
    a.text('pytest -q',958,558,28,ASH,'term',1,show)
    for j,(sign,fmt,c) in enumerate((('−','%I:%M',ASH),('+','%H:%M',BRASS))):
        rise=show*expo(125.172+j*.413,125.47+j*.413,s)
        y=662+92*j
        a.text(sign,246,y,44,c,'term',alpha=rise)
        a.text(f'strftime("{fmt}")',308,y,49,c,'term',alpha=rise)
        if not j:a.line(306,y,765,y,c,1.9,rise*cubic(125.476,125.653,s))
    done=expo(125.928,126.372,s)
    a.text('周五排练',1083,556,40,B,'body500',alpha=show)
    a.text('三号棚',1660,556,38,BRASS,'body500',1,show)
    a.text('08:00',1085,683,61,ASH,'term',alpha=show)
    a.line(1084,683,1266,683,ASH,2,show*done)
    a.line(1316,684,1364,684,ORANGE,2,show*done)
    a.path(vec([1353,1365,1353],[672,684,696]),ORANGE,2,show*done)
    a.text('20:00',1405,678,80,ORANGE,'term',alpha=show*done)
    passed=cubic(126.431,126.707,s)
    tick(a,1101,789,12,ORANGE,show*passed,4)
    a.text('测试通过',1138,787,32,BRASS,'body500',alpha=show*passed)
def records(a,s):
    f=cubic(127.682,127.893,s)*(1-cubic(130.592,131.081,s))
    if f<=0:return
    # Establish access before the demo. The rehearsal photograph stays
    # on the desk off-camera and cannot be mistaken for the input file.
    back=1.-cubic(128.794,129.011,s)
    sign=cubic(128.968,129.171,s)
    mark9(a,'manus',325,256,102,INK,f)
    a.text('Manus',411,249,109,INK,'en',alpha=f,track=-1.4)
    a.line(266,340,1650,340,INK,1.4,.84*f)
    if sign>0:
        k=f*sign
        a.text('简历筛选演示',267,444,51,INK,'body700',alpha=k)
        a.text('简历.zip',266,570,51,INK,'body500',alpha=k)
        a.line(283,622,283,680,CINNABAR,2,k)
        a.path(vec([271,283,295],[668,680,668]),CINNABAR,2,k)
        a.text('候选人.xlsx',262,754,58,CINNABAR,'body700',alpha=k*expo(129.392,129.796,s))
        a.line(716,407,716,808,INK,1.2,k*.524)
        for x,title in ((787,'候选人'),(1038,'工作经验'),(1320,'匹配度')):
            a.text(title,x,421,39,INK,'body700',alpha=k)
        for j,(name,years,match) in enumerate([('林航',6,96),('宋宁',5,92),('叶晨',5,88),('周桐',3,81),('方逸',4,73)]):
            y=499+j*72
            t=expo(129.172+j*.079,129.552+j*.079,s)
            a.line(792,y-37,1650,y-37,INK,1.18,k*.493)
            a.text(name,792,y,33,INK,'body500',alpha=k*t)
            a.text(str(years)+' 年',1055,y,32,INK,'body400',alpha=k*t)
            a.line(1323,y,1323+164*t*match/100,y,CINNABAR,7.8,k*t)
            a.text(str(match)+'%',1644,y,34,CINNABAR,'term',1,k*t)
    if back:
        g=f*back
        a.text('邀请制内测',271,473,93,INK,'body700',alpha=g)
        a.text('邀请码',278,670,41,INK,'body500',alpha=g)
        a.line(452,712,1248,712,INK,1.4,g*.797)
        a.rect(463,665,4,47,CINNABAR,g*(.625+.375*cos(s*12)))
        a.text('加入候补名单',1652,668,46,CINNABAR,'body500',1,g)
def meter(a,s):
    g=1.-cubic(133.994,134.477,s)
    if not g:return
    for idx,(label,y,sz,col,font,anchor) in enumerate((
        ('METR',153,128,B,'en',131.266),
        ('AI 独立完成任务的时长',296,53,B,'body500',131.443),
        ('约每 7 个月翻倍',424,78,BRASS,'body700',131.704),
        ('软件任务成功率 50%',552,41,B,'body500',131.911),
        ('以人类专家用时为基准',613,42,B,'body500',132.042))):
        k=expo(anchor,anchor+.349,s)
        a.text(label,97-22*(1.-k),y,sz,col,font,alpha=g*k)
    h=expo(131.813,132.162,s)*g
    a.line(103,493,102+446*h,493,BRASS,1.2,h*.86)
def deck(a,s):
    from .office import deck as monthly
    monthly(a,s)
def chat(a,s):
    from .office import compose
    compose(a,s)
def workers(a,s):
    for j,(name,*rows) in enumerate(MODULES):
        x=480*(j%4)+20;y=270*(j//4)+18
        a.rect(x+220,y+116,478,269,(.038,.034,.031))
        a.text('%02d'%(j+1),x+12,y+28,24,BRASS,'term')
        a.text(name,x+69,y+27,27,B,'term')
        a.line(x+10,y+57,x+432,y+57,BRASS,1.46,.76)
        # Show the object file, complete the module, then acknowledge the build.
        t=expo(170.456+.026*j,170.568+.026*j,s)
        if t>0:tick(a,x+413,y+25,10,ORANGE if j==15 else BRASS,t,2.7)
        progress=2.+2.06*clamp((s-169.608-.026*j)/.852)
        for n,row in enumerate(rows):
            if progress<n:break
            y0=y+84+42*n
            partial=int(min(1.,progress-n)*len(row))
            focus=n==int(progress)
            a.text(str(1+n),x+12,y0,19,ASH,'term')
            color=B if j==15 else (.72,.693,.651)
            width=a.text(row[:partial],x+52,y0,22,BRASS if focus else color,'term',mw=374)
            if focus:a.rect(x+56+width,y0,2,22,ORANGE)
