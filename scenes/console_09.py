"""The first prompt, a checked example and the invitation window."""
from .tide import *
from .faces import mark
from functools import lru_cache
from datetime import datetime
from .spring_ui import tint
from math import exp
CLAY=(.967,.532,.362)
CHALK=(.961,.969,.972)
DIM=(.64,.652,.689)
GOOD=(.39,.913,.671)
BAD=(1.021,.357,.335)
TERMINAL=(.093,.087,.09)
PAPER=(.963,.944,.902)
NAVY=(.057,.102,.177)
MOSS=(.066,.437,.309)
INSTALL='curl -fsSL https://claude.ai/install.sh | bash'
@lru_cache(None)
def example():
    when=datetime(2025,2,28,20,0)
    results=[when.strftime(x) for x in ('%I:%M','%H:%M')]
    assert results==['08:00','20:00']
    return results
def mark9(a,name,x,y,d,c,f):
    a.image(mark(a,name),x,y,d,d,c,f)
def tick(a,x,y,r,c,g,w=6):
    a.path(vec([x-r,x-r*.27,x+r],[y,y+r*.61,y-r*.78]),c,w,g)
def pixel(a,x,y,size,k):
    # A small terminal decoration made of blocks. Crab with raised pincers.
    pattern=['  ##            ##  ','# ##    #  #    ## #','####   ######   ####',' ##  ##########  ## ','  ####  ####  ####  ','    ##  ####  ##    ','    ############    ','   ## ######## ##   ','  #  #        #  #  ','  # #          # #  ']
    for j,row in enumerate(pattern):
        for i,v in enumerate(row):
            if v=='#':a.rect(x+(i-9.5)*size,y+(j-4.5)*size,size+.18,size+.18,CLAY,k)

def shell(a,s,h):
    # Printed string only. No shell or network is invoked by this shot.
    begin=ease(121.945,122.403,s)
    top=ease(122.709,123.028,s)
    x=758-462*begin
    retract=ease(123.323,123.708,s)
    y=707-204*begin-155*top-123*retract
    z=46.
    a.text('$',x-56,y,z,CLAY,'term',alpha=h*begin)
    progress=np.interp(s,[122.086,122.209,122.323,122.546,122.667],[0,4,11,38,len(INSTALL)])
    line=INSTALL[:int(progress)]
    n=a.text(line,x,y,z,P,'term',alpha=h,colors=[(GOOD if j<4 else CLAY if 5<=j<10 or j>=41 else CHALK) for j in range(len(line))])
    ok=ease(123.071,123.269,s)
    run=ease(123.238,123.424,s)
    if ok:
        tick(a,x+11,466-191*retract,14,GOOD,h*ok,5)
        a.text('Claude Code successfully installed!',x+56,465-191*retract,38,GOOD,'term',alpha=h*ok)
    if run:
        gap=1.-ease(123.416,123.615,s)
        a.text('$',x-56,618,46,CLAY,'term',alpha=h*run*gap)
        n=a.text('claude'[:int(run*6.99)],x,618,46,CHALK,'term',alpha=h*gap)
    k=h*(1-ok+run)
    if run:k*=gap
    x+=n+12*begin
    if run:y=618
    col=tint(FOAM,CLAY,begin)
    a.flare(x,y,104,col,k*.53)
    a.rect(x,y,19,39,col,k)

def cc(a,s,g):
    slide=ease(124.478,124.934,s)
    if hasattr(a,'terminal_header'):
        slide=a.terminal_header(s,g)
        if slide<=0:return
    else:
        classic_header(a,s,g,slide)
    operations(a,s,g,slide)

def classic_header(a,s,g,slide):
    y=370-106*slide
    x=960-406*slide
    pixel(a,x-263+63*slide,y,10.8-2.35*slide,g)
    a.text('Claude Code',x-109+12*slide,y-16,94-21*slide,CHALK,'term',alpha=g,track=-3.35)
    a.text('~/studio/rehearsal',x-102+14*slide,y+65-13*slide,32-5*slide,CLAY,'term',alpha=.95*g)
    q=592-169*slide
    a.line(214,q-48,1706,q-48,CLAY,1.8,g*.63)
    a.line(214,q+50,1706,q+50,CLAY,1.8,g*.63)
    a.text('>',239,q,48,CLAY,'term',alpha=g)
    v='修正排练单的时间格式'
    n=a.text(v[:int((len(v)+.999)*ease(123.963,124.452,s))],304,q,47,CHALK,'body500',alpha=g,track=1.8)
    a.rect(316+n,q,20,44,CLAY,g*(1.-slide))
    a.text('? for shortcuts',230,q+98,26,DIM,'term',alpha=g*(1-ease(124.432,124.622,s)))
def operations(a,s,g,slide):
    r=ease(124.854,125.094,s)
    if slide<=0:return
    left=263
    ok=ease(126.647,126.876,s)
    k=slide*g
    a.disc(240,546,9,tint(BAD,GOOD,ok),k*r)
    a.text('Bash',left,546,34,CHALK,'term',alpha=k)
    a.text('pytest -q',411,546,34,DIM,'term',alpha=k)
    retry=ease(126.083,126.171,s)
    a.text('1 failed',656,546,34,BAD,'term',alpha=k*r*(1-ease(0.,.48,retry)))
    a.text('重新测试',656,546,33,CLAY,'body500',alpha=k*ease(.51,1.,retry)*(1-ease(0.,.43,ok)))
    a.text('1 passed',656,546,34,GOOD,'term',alpha=k*ease(.49,1.,ok))
    a.text('Read',left,626,31,CHALK,'term',alpha=k*ease(125.253,125.48,s))
    a.text('schedule.py',412,626,31,DIM,'term',alpha=k*ease(125.253,125.48,s))
    a.disc(240,626,8,GOOD,k*ease(125.453,125.606,s))
    for j,(op,fmt,color) in enumerate([('-','%I:%M',BAD),('+','%H:%M',GOOD)]):
        v=ease(125.532+.37*j,125.762+.37*j,s)*k
        if not v:continue
        u=704+j*65
        a.rect(614,u,767,60,color,.135*v,5)
        a.text(op+'  time.strftime("'+fmt+'")',249,u,38,color,'term',alpha=v)
        a.rect(682,u,43,55,color,.19*v,3)
    v=ease(126.205,126.381,s)*(1.-ease(126.59,126.745,s))*g
    if v:
        a.disc(911,546,7,CLAY,v)
        a.ring(911,546,19,CLAY,3,v,start=s*18.,arc=4.3)
    a.line(1062,522,1062,812,DIM,1.6,k*.41)
    a.text('周五排练　·　三号棚',1129,544,36,P,'body500',alpha=k)
    a.text('日历',1133,635,33,DIM,'body400',alpha=k)
    a.text('20:00',1293,628,74,CHALK,'term',alpha=k)
    a.text('排练单',1133,754,33,DIM,'body400',alpha=k*r)
    old,new=example()
    flip=ease(126.392,126.796,s)
    a.text(old,1293,748-37*flip,74,BAD,'term',alpha=k*r*(1.-ease(.0,.53,flip)))
    a.text(new,1293,748+41*(1-flip),74,GOOD,'term',alpha=k*ease(.47,1.,flip))
    tick(a,1600,748,21,GOOD,k*ok*(1-ease(127.272,127.407,s)),7)
    if ok>0:
        a.flare(1587,748,214,GOOD,k*ok*.34)
        a.text('测试通过',1346,809,28,GOOD,'body500',alpha=k*ok)

def console(a,s):
    g=1.-ease(127.48,127.698,s)
    if g<=0:return
    f=g*ease(122.106,122.498,s)
    for j,c in enumerate([BAD,(1.,.766,.286),GOOD]):
        a.disc(222+39*j,162,11.8,c,f*.93)
    a.text('studio   —   zsh',960,162,26,DIM,'term',.5,f)
    f=ease(123.603,123.837,s)
    if s<123.927:shell(a,s,g*(1.-ease(123.683,123.917,s)))
    if f>0:cc(a,s,g*f)

def badge(a,x,y,z,c,k):
    mark9(a,'manus',x,y,z,c,k)
    a.text('manus',x+.65*z,y-4,z*.95,c,'en',alpha=k,track=-1.9)

def discovery(a,s):
    f=ease(127.608,127.845,s)*(1.-ease(130.692,131.228,s))
    if f<=0:return
    back=ease(129.314,130.056,s)
    x=337+464*back
    y=284+46*back
    badge(a,x,y,109-15*back,N,f)
    if s<129.624:
        g=f*(1.-ease(129.319,129.623,s))
        a.text('简历.zip',300,513,65,N,'body700',alpha=g)
        a.text('候选人.xlsx',300,696,65,MOSS,'body700',alpha=g*ease(128.332,128.664,s))
        a.line(309,585,309,637,MOSS,4,g)
        a.path(vec([293,309,325],[622,638,622]),MOSS,3,g)
        a.text('筛选简历',303,411,36,(.247,.211,.177),'body400',alpha=g)
        for j in range(5):
            p=ease(127.55+j*.137,128.54+j*.132,s)
            if p<=0:continue
            r=1.-ease(128.512+j*.106,128.884+j*.103,s)
            yy=171-122*(1-p)+60*j+152*(1-r)
            xx=1402-518*(1-p)+42*j
            if r>0:
                a.rect(xx+9,yy+203,316,412,N,g*.17*r,9)
                a.rect(xx,yy+193,316,412,CHALK,g*r,9)
                a.disc(xx-82,yy+49,36,GOLD,g*r)
                a.rect(xx+42,yy+45,132,13,N,g*r*.88)
                for k in range(8):a.rect(xx,yy+130+k*30,244 if k%3!=1 else 171,7,N,g*r*.36)
        b=ease(128.011,128.682,s)
        if b>0:
            y=222+140*(1-b)
            a.rect(1272,y+273,846,580,MOSS,b*g*.18,18)
            a.rect(1265,y+259,846,580,CHALK,b*g,18)
            a.rect(1265,y+14,846,91,MOSS,b*g,12)
            for x,v in [(882,'候选人'),(1123,'工作经验'),(1391,'匹配度')]:
                a.text(v,x,y+12,34,CHALK,'body500',alpha=g*b)
            for j,(n,m,h) in enumerate([('林航',6,96),('宋宁',5,92),('叶晨',5,88),('周桐',3,81),('方逸',4,73)]):
                v=ease(128.433+j*.13,128.671+j*.13,s)*g
                u=y+110+j*98
                a.line(852,u+47,1679,u+47,N,1.3,.23*g*b)
                a.text(n,886,u,35,N,'body500',alpha=v)
                a.text(str(m)+' 年',1127,u,35,N,'body400',alpha=v)
                a.rect(1460,u,144,12,MOSS,g*b*.124,5)
                a.rect(1388+72*v*h/100,u,144*v*h/100,12,MOSS,v,5)
                a.text(str(h)+'%',1642,u,31,MOSS,'body500',1,v)
    if s>129.58:
        k=f*ease(129.58,129.926,s)
        a.text('邀请制内测',960,469,56,N,'body500',.5,k)
        a.rect(960,601,835,102,(.586,.555,.493),k,18)
        a.rect(960,601,831,98,CHALK,k,17)
        a.rect(584,601,3,46,N,k*(.5+.5*cos(9.1*s)))
        a.text('加入候补名单',960,727,35,N,'body500',.5,k*.67)
        a.text('邀请码',617,599,33,(.393,.365,.319),'body400',alpha=k)
def newsprint(a,s):
    if 131.032<s<134.989:measure(a,s)
    if 134.61<s<139.4:contact(a,s)

def measure(a,s):
    g=1.-ease(134.017,134.49,s)
    reveal(a,'METR',97,154,126,131.083,s,P,'en',g,.33,19,-3)
    reveal(a,'AI 独立完成任务的时长',101,296,50,131.249,s,P,'body500',g)
    reveal(a,'约每 7 个月翻倍',96,426,77,131.672,s,GOLD,'body700',g,.283,15,1.)
    h=ease(131.483,131.842,s)*g
    a.line(103,510,103+457*h,510,GOLD,1.32,h*.68)
    reveal(a,'软件任务  ·  成功率 50%',104,556,32,131.676,s,P,'body400',g*.84)
    reveal(a,'以人类专家用时衡量',104,609,32,131.807,s,P,'body400',g*.84)
def contact(a,s):
    k=1.-ease(138.694,139.174,s)
    h=ease(134.779,135.149,s)*k
    a.image('openai',157,222,103,103,P,h)
    reveal(a,'ChatGPT',234,219,97,134.771,s,P,'en',k,.32,18,-3)
    reveal(a,'对话生图',105,345,54,134.934,s,GOLD,'body500',k)
    for j,(lo,v) in enumerate([(135.191,'将合照转为手绘风格。'),(136.752,'增添细雨。')]):
        g=ease(lo,lo+.246,s)*k
        if not g:continue
        y=498+j*111
        w=(507,274)[j]
        a.rect(103+w*.5,y,w,86,P,g*.13,42)
        a.text(v,133,y,43,P,'body500',alpha=g)
    h=ease(137.429,137.792,s)*k
    if h>0:
        a.text('首周生成超',107,781,40,P,'body500',alpha=h)
        a.text('7 亿',343,762,93,EM,'body700',alpha=h)
        a.text('张图像',525,781,40,P,'body500',alpha=h)
