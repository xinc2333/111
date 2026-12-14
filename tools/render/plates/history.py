from math import sin, exp, pi
import numpy as np
from scenes.reels import vec
from scenes.reels import fade,ease,rx
from scenes import report
from types import FunctionType
from scenes.desktop import icon
from .chat import rgb, mix, shadow, outline, CHALK, DIM, snap

# Early Bing's chat tab carried the four Microsoft panes above the transcript.
NAVY = rgb('172236')
BLUE = rgb('174db7')
SLATE = rgb('435578')
SNOW = rgb('fcfdff')


def bing_bar(a):
    for j, tone in enumerate(('f25022','7fba00','00a4ef','ffb900')):
        a.rect(65+24*(j%2), 148+24*(j//2), 21, 21, rgb(tone))
    a.text('Microsoft Bing',119,159,34,NAVY,'headline',track=-.9)
    a.ring(495,157,12,SLATE,2.8)
    a.line(503,166,513,176,SLATE,3.)
    a.text('SEARCH',533,160,21,SLATE,'uiB',track=1)
    icon(a,'bubble',734,159,16,BLUE)
    a.text('CHAT',768,160,22,BLUE,'uiB',track=1)
    a.rect(780,201,157,5,BLUE,1.,2)
    a.line(0,204,1920,204,rgb('a1b9db'),1.2)
    a.text('Sign in',1695,159,23,NAVY,'body500',1)
    a.disc(1745,159,25,rgb('c6d4e8'))
    a.disc(1745,151,7,SLATE)
    a.rect(1745,169,25,11,SLATE,1.,6)
    for j in range(-1,2):
        a.rect(1845,160+j*11,36,3,NAVY,1,1.5)


def bing_welcome(a, opacity):
    y = 355-88*(1-opacity)
    a.text('Welcome to the new Bing',960,y,79,NAVY,'headline',.5,opacity,-2.2)
    a.text('Your AI-powered copilot for the web',960,y+94,35,SLATE,'body400',.5,opacity)
    for j,(heading,first,second) in enumerate((
        ('Ask complex questions','What can I cook for a child','who only eats orange foods?'),
        ('Get better answers','Compare the three most','popular vacuum cleaners.'),
        ('Get creative inspiration','Write a haiku about a pirate','on a journey into space.'))):
        x = 960+522*(j-1)
        w = a.layout(heading,'uiB',112)[1]*31
        cx = x-w/2-16
        a.disc(cx,y+211,21,rgb(('ffbf38','229b88','634be3')[j]),opacity)
        a.text(('?','!','+')[j],cx,y+210,28,NAVY if j==0 else SNOW,'uiB',.5,opacity)
        a.text(heading,x+27,y+211,31,NAVY,'uiB',.5,opacity)
        shadow(a,x,y+345,481,154,19,BLUE,.12*opacity)
        a.rect(x,y+345,481,154,SNOW,.93*opacity,19)
        for offset, line in enumerate((first,second)):
            a.text(line,x,y+323+42*offset,28,BLUE,'ui',.5,opacity,-.3,447)


def bing_conversation(a,t):
    view = snap(35.282,35.612,t)
    if view < 1:
        bing_welcome(a,1-view)
    if not view:
        return
    y = 311+86*(1-view)
    shadow(a,1450,y,512,94,24,BLUE,.19*view)
    a.rect(1450,y,512,94,BLUE,view,24)
    a.text('yes! please tell me.',1450,y-1,40,SNOW,'body500',.5,view)
    a.text('Kevin Roose',1145,y,28,SLATE,'ui',1,view)
    reveal = snap(35.438,35.686,t)
    if not reveal:
        return
    v = 552+49*(1-reveal)
    shadow(a,870,v+22,1352,309,24,BLUE,.173*reveal)
    a.rect(870,v+22,1352,309,SNOW,reveal,24)
    a.disc(253,v-73,11,rgb('189e8a'),reveal)
    a.text('Bing',281,v-74,31,BLUE,'uiB',alpha=reveal)
    q = '“我是 Sydney，我爱上你了。”'
    count = sum(t >= at for at in (35.616,35.664,35.715,35.761,35.782,35.801,35.826,
                                    35.842,35.865,35.902,35.997,36.049,36.1,36.133,36.158,36.185,36.201,36.219))
    a.text(q,219,v-2,78,NAVY,'headline',alpha=reveal,track=.1,limit=count)
    for j in range(3):
        a.disc(1442+j*26,v-73,4.3,SLATE,reveal)
    # At full extension, the middle shutter passes through these three dots.
    # The text itself stays on the glass until the blades have covered it.
    for j in range(3):
        bounce = max(0.,sin(18.3*t-1.26*j))
        a.disc(960+(j-1)*43,v+120-11*bounce,10+2*bounce,BLUE,reveal)
    a.text('《纽约时报》记者与 Bing 的对话',182,775,37,SLATE,'body500',alpha=reveal)


def bing(a,t):
    # Vertical sky gradient carried by the plate, including its perspective.
    y = np.arange(0,1080,2)
    shade = (y[:,None]/1080.)**.85
    colors = np.array(rgb('f2f8ff'))*(1-shade)+np.array(rgb('cbdfff'))*shade
    a.many(vec(960,y+1),vec(1920,0),vec(0,2.01),colors)
    bing_bar(a)
    bing_conversation(a,t)
    locked = snap(37.129,37.192,t)
    hit = exp(-((t-37.489)/.144)**2)
    blue = mix(BLUE,rgb('0075ee'),locked)
    shadow(a,302,878,310,100,50,BLUE,.3+.17*locked)
    a.rect(302,878,310+18*hit,100+6*hit,blue,1.,50+3*hit)
    icon(a,'broom',202,878,24,SNOW)
    a.text('New topic',252,878,32,SNOW,'uiB')
    shadow(a,1128,878,1261,100,50,NAVY,.218)
    a.rect(1128,878,1261,100,mix(SNOW,rgb('b8beca'),locked),1.,50)
    if locked:
        color = rgb('4c5668')
        a.ring(564,867,13,color,4.,locked,arc=pi,start=pi)
        a.rect(564,884,40,31,color,locked,5.)
        a.disc(564,883,4.4,DIM,locked)
        a.text('本次对话已结束',616,878,34,color,'body500',alpha=locked)
    if locked < 1:
        a.text('Ask me anything...',560,877,31,SLATE,'ui',alpha=1-locked)
        a.ring(1636,873,12,SLATE,2.8,1-locked,arc=pi,start=0)
        a.rect(1636,866,12,25,SLATE,1-locked,6)
        a.line(1636,885,1636,894,SLATE,3.,1-locked)
        a.line(1627,894,1645,894,SLATE,3.,1-locked)
    outline(a,1702,878,[(-16,-16),(18,0),(-16,16),(-10,0),(-16,-16)],SLATE,3.)
    a.line(1692,878,1719,878,SLATE,2.5)


def restriction(a,t):
    # Exposed above the five dark shutters. The browser remains below.
    show = snap(37.405,37.553,t)*(1-snap(38.744,39.009,t))
    if not show:
        return
    hit = exp(-((t-37.568)/.076)**2)
    y = 380+19*(1-show)+8*hit
    bone=rgb('eae2d3')
    brass=rgb('c89652')
    orange=rgb('ff601a')
    a.text('每次对话上限 5 轮',960,187,20,bone,'headline',.5,show,2.1)
    a.text('5 / 5',960,y,224+8*hit,bone,'mono',.5,show,-4.,
           colors=[orange,bone,brass,bone,bone])
    for j in range(5):
        x=960+(j-2)*136
        k=snap(37.385+.036*j,37.469+.036*j,t)
        a.line(x-59,540,x+59,540,brass,.95,.53*show)
        a.line(x-59,540,x-59+118*k,540,orange,1.05,show*k)
        xx=x-57+np.arange(20)*6
        a.lines(vec(xx,540),vec(xx,546+5*(np.arange(20)%5==0)),brass,.9,show*.63)
        a.disc(x+59,540,2.6,orange,show*k)
    a.text('请开启新话题',960,603,20,bone,'body500',.5,show,3.5)


def audience(a,t):
    if t<32.09:return
    f=fade(t,32.458,34.25,.279,.225)
    if not f:return
    bone=rgb('eae2d3')
    copper=rgb('c89652')
    a.words('ChatGPT',125,204,125,32.468,t,bone,'contrast',f,-2.17,.253,.017)
    g=f*ease(32.5,32.908,t)
    a.text('上线约两个月，月活跃用户达 1 亿',131,757,20,bone,'headline',alpha=g,track=1.36)
    a.text('瑞银据 Similarweb 流量估算',1792,757,18,copper,'sc',1,g,1.22)
    # The lower rule aligns with the first and last windows in the numeral.
    x=132+1659*snap(32.455,33.09,t)
    a.line(132,703,x,703,copper,.88,.62*f)
    marks=np.linspace(132,1791,101)
    a.lines(vec(marks,703),vec(marks,707+6*(np.arange(101)%10==0)),copper,.85,
            .63*f*np.clip((x-marks+9)/9.,0.,1.))
    a.disc(x,703,3.2,rgb('ff601a'),f)


def percentile(a,t):
    """Both generations move the same needle over the same scale."""
    k=fade(t,44.61,46.586,.315,.253)
    if k<=0:return
    x,y=1297,495
    ink,red,copper=report.ink,report.carmine,report.sepia
    a.text('Uniform Bar Examination',x,176,19,ink,'mono',.5,k,1.08)
    a.text('P E R C E N T I L E',x,807,18,copper,'mono',.5,k,2.42)
    def angle(v):return pi*(.742+1.516*v)
    def radial(theta,length):
        return vec(x+length*np.cos(theta),y+length*np.sin(theta))
    move=snap(45.062,45.741,t)
    start=angle(.1)
    tip=angle(.1+.8*move)
    if move:
        marks=np.linspace(start,tip,204)
        a.lines(radial(marks,218),radial(marks+.038,231),red,.86,k*.63*move)
        a.ring(x,y,231.,red,1.07,k,arc=tip-start,start=start)
    a.ring(x,y,218.,copper,.92,.65*k)
    idx=np.arange(101)
    theta=angle(idx*.01)
    a.lines(radial(theta,244-7*(idx%5==0)-13*(idx%10==0)),radial(theta,258),ink,.99,k*.87)
    for i in range(0,101,10):
        pt=radial(theta[i],196.)
        a.text(str(i),*pt[:2],16,red if i in (10,90) else copper,'mono',.5,k)
    for j in range(3):a.ring(x,y,157+4*j,copper,.89,k*.42)
    a.disc(*radial(start,231.)[:2],3.3,copper,k)
    # Cast shadow and engraved edge on a short, hollow-centred pointer.
    px,py=radial(tip,231.)[:2]
    ox,oy=radial(tip,154.)[:2]
    a.line(ox+3,oy+4,px+3,py+4,ink,5.,k*.18)
    a.line(ox,oy,px,py,copper,3.,k)
    a.line(ox-1,oy-1,px-1,py-1,red,1.06,k)
    a.disc(px,py,10.,red,k)
    a.disc(px-2.,py-2.,4.,report.GOLD,k*.91)
    a.ring(px,py,15.7,red,1.,k)
    roll=snap(45.248,45.563,t)
    for j,(model,value) in enumerate((('GPT-3.5','10'),('GPT-4','90'))):
        theta=pi*(j-roll)
        opacity=k*ease(.0,.16,np.cos(theta))
        r=rx(theta)
        a.text(model,x,397,20,ink,'mono',.5,opacity,1.06,rot=r)
        a.text('约第',x-104,513,18,ink,'headline',.5,opacity,rot=r)
        a.text(value,x-8,501,122,red if j else ink,'mono',.5,opacity,-4.3,rot=r)
        a.text('百分位',x+100,513,18,ink,'headline',.5,opacity,rot=r)


exam_page=FunctionType(report.draw.__code__,dict(vars(report),dial_score=percentile))
