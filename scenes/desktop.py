"""The two early interfaces are typeset in real time, independent of the lens."""
import numpy as np
from math import pi,sin,cos
from .reels import P,EM,GOLD,fade,vec,ease
from .typesetter import plate,send
from .layers import EMIT
WHITE=(.974,.971,.983); TEXT=(.912,.916,.951); DIM=(.723,.734,.781)
GREEN=(.058,.647,.503)
BG=(.208,.211,.263)
ALT=(.27,.276,.327)
SIDE=(.129,.13,.145)
BLUE=(.132,.275,.773)
NAVY=(.135,.149,.199)
SLATE=(.309,.335,.398)
def pen(a,points,c,w=2.,alpha=1):
    a.path(np.array([(x,y,0) for x,y in points],'f'),c,w,alpha)
def icon(a,name,x,y,r,c,op=1.):
    def line(v,w=2.):pen(a,[(x+dx*r,y+dy*r) for dx,dy in v],c,w,op)
    if name=='sun':
        a.ring(x,y,.468*r,c,2.2,op)
        for j in range(8):
            angle=j*pi/4.
            line([(.68*cos(angle),.68*sin(angle)),(cos(angle),sin(angle))])
    if name=='bolt':line([(.1,-1),(-.8,.1),(-.1,.1),(-.2,1),(.81,-.18),(.074,-.18),(.1,-1)],2.37)
    if name=='alert':
        line([(0,-.922),(-.963,.739),(.955,.739),(0,-.922)],2.32)
        line([(0,-.338),(0,.14)],2.5)
        a.disc(x,y+.43*r,1.48,c,op)
    if name=='reset':
        for j in (-1,1):
            a.ring(x,y,r*.81,c,2.33,op,arc=2.51,start=.183+(j<0)*pi)
            line([(-.36*j,.68*j),(-.83*j,.526*j),(-.83*j,1.01*j)])
    if name=='discord':
        line([(-1,.38),(-.8,-.51),(-.34,-.71),(.34,-.71),(.8,-.51),(1,.38),(.46,.65),(.31,.35),(-.31,.35),(-.46,.65),(-1,.38)],2.7)
        for dx in (-.31,.31):a.disc(x+dx*r,y,1.9,c,op)
    if name=='out':
        line([(.14,-.8),(-.76,-.8),(-.76,.8),(.14,.8)])
        line([(-.16,0),(1,0),(.54,-.493)]);line([(1,0),(.54,.493)])
    if name=='external':
        line([(.01,-.65),(-.8,-.65),(-.8,.83),(.715,.83),(.715,.11)])
        line([(-.13,.19),(.9,-.871),(.9,-.26)]);line([(.9,-.871),(.33,-.871)])
    if name=='bubble':
        a.ring(x,y,.911*r,c,1.99,op,arc=5.761,start=2.42)
        line([(-.63,.54),(-.86,1.),(-.251,.881)])
        for j in [-.16,.18]:line([(-.414,j),(.43,j)],1.55)
    if name=='broom':
        line([(.861,-.95),(-.09,.08)],3.68)
        line([(-.31,-.13),(.18,.31),(-.24,.95),(-1,.275),(-.31,-.13)],2.65)
        for j in range(4):line([(-.91+j*.19,.368+j*.176),(-.376+j*.132,-.029+j*.117)],3.6)
        line([(-.984,-.31),(-.54,-.31)]);line([(-.771,-.539),(-.771,-.097)])
def launch(a,t,unfold=False):
    grow=ease(27.111,27.992,t) if unfold else 1.
    ui=ease(27.541,27.994,t) if unfold else 1.
    def blend(c,b,k=grow):return tuple(u+(v-u)*k for u,v in zip(c,b))
    a.rect(960,540,1920,1080,BG)
    a.rect(130,540,260,1080,SIDE,ui)
    for j,(label,ico) in enumerate([('Reset Thread','reset'),('Light Mode','sun'),('OpenAI Discord','discord'),('Learn More','external'),('Log out','out')]):
        y=133+62*j
        icon(a,ico,35,y,11,TEXT,ui)
        a.text(label,64,y,19,WHITE,'ui',alpha=ui)
    welcome=1.-ease(29.102,29.385,t)
    if welcome:
        y=225-24*(1-welcome)
        if unfold:
            if grow<1:
                z=101.71*(1.-grow)
                a.image('openai',748.83+190*grow,283.51-59*grow,z,z,P,1-grow)
            a.text('ChatGPT',837.28+151.2*grow,y+52*(1-grow),90.66-36.66*grow,blend(P,WHITE),'sans',0,welcome,-.92*grow)
            welcome*=ui
        else:a.text('ChatGPT',1090,y,54,WHITE,'uiB',.5,welcome,-.92)
        cards=[
          ('Examples','sun',[['“Explain quantum computing','in simple terms”'],['“Any fun ideas for a','ten-year-old’s birthday?”'],['“How can I make an HTTP','request in Javascript?”']]),
          ('Capabilities','bolt',[['Remembers what user said','earlier in the conversation'],['Lets the user give further','corrections in the chat'],['Trained to decline','inappropriate requests']]),
          ('Limitations','alert',[['Can occasionally give','inaccurate answers'],['May sometimes generate','unsafe or biased content'],['Limited knowledge of','events after 2021']])]
        for j,(title,ico,rows) in enumerate(cards):
            x=1090+(j-1)*332
            icon(a,ico,x,y+100,15,TEXT,welcome)
            a.text(title,x,y+154,25,WHITE,'ui',.5,welcome)
            for k,lines in enumerate(rows):
                top=y+225+k*102
                a.rect(x,top,312,87,(.252,.254,.302),welcome,9.)
                for h,s in enumerate(lines):
                    a.text(s,x,top-12+24*h,20,TEXT,'ui',.5,welcome,mw=299)
    g=ease(29.127,29.381,t)
    if g:
        # Launch-era full-width grey reply bands and green square assistant mark.
        shift=36*(1.-g)
        a.rect(1090,350+shift,1660,206,ALT,g)
        for y in [247,453]:a.line(260,y+shift,1920,y+shift,SIDE,1.3,g)
        a.rect(638,177+shift,59,59,(.402,.316,.602),g,3)
        a.disc(638,168+shift,9,WHITE,g)
        a.rect(638,190+shift,30,13,WHITE,g,6)
        a.text('你好？',703,177+shift,39,WHITE,'sans',alpha=g)
        a.rect(638,335+shift,59,59,GREEN,g,3)
        a.image('openai',638,335+shift,45,45,WHITE,g)
        s='你好！很高兴认识你。'
        times=[29.541,29.672,29.743,29.994,30.103,30.226,30.31,30.381,30.491,30.608]
        n=sum(v<=t for v in times)
        a.text(s,703,334+shift,42,WHITE,'sans',alpha=g,limit=n)
        if t<30.711:a.rect(705+42*n,335+shift,6,39,TEXT,g)
        for m in (-1,1):
            x=1563+23*m; y=334+shift
            path=[(-9,-6),(-3,-7),(2,-14),(4,-14),(4,-6),(11,-6),(9,6),(6,9),(-4,9),(-4,-5),(-9,-5),(-9,8),(-5,8)]
            pen(a,[(x+dx,y+m*dy) for dx,dy in path],DIM,1.64,g)
        done=ease(31.347,31.519,t)
        a.rect(1090,777,164,53,(.553,.561,.594),done,7)
        a.rect(1090,777,161,50,BG,done,6)
        icon(a,'reset',1042,777,11,TEXT,done)
        a.text('Try again',1067,776,19,TEXT,'ui',alpha=done)
    x=960+130*grow;y0=540+327*grow
    w=1251.52-233.52*grow;h=138.2-63.2*grow
    a.rect(x,y0+4*grow,w+6*grow,h+6*grow,blend((.275,.249,.215),SIDE),1-.68*grow,42-32*grow)
    a.rect(x,y0,w-3.32*(1-grow),h-3.32*(1-grow),blend((.129,.124,.123),ALT),1.,42-33*grow)
    if grow<1:
        send(a,1510.58+49.42*grow,y0,1.106*(1.-grow),1.-grow,395+214*grow)
        a.rect(395+214*grow,y0,3.98-1.58*grow,61.91-25.91*grow,blend(EMIT,WHITE))
        if ui==0:return
    a.text('Free Research Preview.',769,944,16,DIM,'ui',1)
    a.text('ChatGPT is a research preview. Your feedback helps us improve this system.',777,944,16,DIM,'ui')
    n=sum(t>=u for u in (28.109,28.299,28.566)) if t<29.16 else 0
    a.text('你好？',608,866,32,WHITE,'sans',limit=n)
    if grow==1 and t<29.13 and not 27.85<t<28.04:a.rect(609+32*n,867,2.4,36,WHITE)
    x=1560+13*ease(29.,29.2,t)
    pen(a,[(x-10,y0-11),(x+11,y0),(x-10,y0+11),(x-6,y0),(x-10,y0-11)],WHITE if n else DIM,2.3,ui)
    a.line(x-6,y0,x+10,y0,WHITE,1.6,ui)
def new_bing(a,t,edition=False):
    snow=(.986,.988,.999)
    # Re-create the very early Chat tab, before the conversation-style picker.
    a.rect(960,540,1920,1080,(.877,.904,.993))
    for j,c in enumerate([(.959,.313,.117),(.45,.72,.037),(.01,.611,.886),(1.,.718,.05)]):
        a.rect(53+17*(j%2),140+17*(j//2),15.2,15.2,c)
    a.text('Microsoft Bing',91,148,25,NAVY,'ui',track=-.38)
    a.ring(329,145,8.7,BLUE,2.23,1)
    a.line(335,151,342,158,BLUE,2.45)
    a.text('SEARCH',354,148,17,SLATE,'uiB')
    icon(a,'bubble',500,147,12,BLUE)
    a.text('CHAT',525,148,18,NAVY,'uiB')
    a.rect(531,183,117,4.4,BLUE)
    for j in range(-1,2):a.rect(1848,148+9*j,31,2.2,SLATE)
    a.disc(1762,148,20,(.825,.84,.905))
    a.disc(1762,142,6,SLATE)
    a.rect(1762,155,20,9,SLATE,1.,4.)
    enter=ease(35.358,35.788,t)
    end=ease(37.036,37.412,t)
    if enter<1:
        f=1.-ease(35.358,35.579,t);y=302-145*enter
        a.text('Welcome to the new Bing',960,y,62,NAVY,'uiB',.5,f,-1.33)
        a.text('Your AI-powered answer engine',960,y+73,29,NAVY,'ui',.5,f)
        for j,(label,row1,row2) in enumerate([
          ('Ask complex questions','What can I cook for a child','who only eats orange foods?'),
          ('Get better answers','Compare the three most','popular vacuum cleaners.'),
          ('Get creative inspiration','Write a haiku about a pirate','on a journey into space.')]):
            x=960+(j-1)*505
            a.text(label,x+15,y+195,28,NAVY,'ui',.5,f)
            u=x-[156,131,154][j]
            a.disc(u,y+195,13,(.996,.718,.132),f)
            a.text(['?','!','★'][j],u,y+194,18,NAVY,'uiB' if j<2 else 'sans',.5,f)
            a.rect(x,y+319,469,143,snow,f*.87,9)
            for k,s in enumerate((row1,row2)):
                a.text(s,x-205,y+296+k*36,24,NAVY,'ui',alpha=f)
        a.text('Bing uses AI to answer your questions. Check the facts and share your feedback.',960,y+453,23,SLATE,'ui',.5,f)
        a.text('Terms of Use    |    Privacy Statement',960,y+506,17,BLUE,'ui',.5,f)
    if edition:return
    if enter:
        # A cut within the conversation, not a reply to the opening greeting.
        top=310+182*(1.-enter)-119*end
        o=ease(35.527,35.729,t)*(1.-ease(37.011,37.218,t))
        a.rect(1413,top,421,72,BLUE,o,20)
        a.text('What’s your secret?',1413,top-2,31,snow,'ui',.5,o)
        for j in range(3):a.disc(956+16*j,top+67,3.9,SLATE,o*.77)
        x=787;y=top+202
        a.rect(x,y+5,933,182,(.48,.58,.67),o*.19,25)
        a.rect(x,y,933,182,snow,o,25)
        a.text('Sydney',360,y-49,28,BLUE,'uiB',alpha=o)
        q="I’m in love with you."
        a.text(q,356,y+26,72,NAVY,'ui',alpha=o,track=-1.6,limit=int(len(q)*ease(35.635,36.112,t)))
        a.text('「我爱上你了。」',343,y+170,43,BLUE,'sc',alpha=o*ease(35.84,36.16,t),track=.31)
        a.text('《纽约时报》记者与 Bing 的对话',729,y+172,28,NAVY,'sc',alpha=o*ease(35.9,36.271,t))
    if end:
        end=ease(37.154,37.412,t)
        y=439+72*(1-end)
        a.text('Bing',960,y-154,45,BLUE,'uiB',.5,end)
        a.text('每次对话最多',960,y-53,52,NAVY,'sc',.5,end,3.6)
        a.text('5',931,y+96,161,BLUE,'uiB',.5,end)
        a.text('轮',1026,y+123,54,NAVY,'sc',.5,end)
        for j in range(5):
            x=668+146*j
            v=ease(37.138+j*.099,37.314+j*.099,t)
            a.rect(x,y+262,126,10,(.768,.791,.924),end,5)
            a.rect(x-63+63*v,y+262,126*v,10,BLUE,v,5)
        a.text('请开始新话题',960,y+341,32,SLATE,'sans',.5,end,1.36)
    new=ease(37.423,37.872,t)
    width=1440-145*new; x=1750-width*.5
    a.rect(x,903,width,89,SLATE,.148,43)
    a.rect(x,899,width,89,snow,1.,43)
    icon(a,'bubble',366+145*new,898,15,SLATE)
    a.text('Ask me anything...',405+145*new,898,28,SLATE,'ui')
    a.rect(240+72.5*new,899,89+145*new,89,BLUE,1.,44)
    icon(a,'broom',240,899,22,snow)
    a.text('New topic',283,898,24,snow,'uiB',alpha=ease(37.698,37.903,t))
def page(a,t):
    if t<34.26:launch(a,t)
    else:new_bing(a,t)
def overlay(a,t):
    if t<27.674:
        k=1.-ease(27.102,27.337,t)
        plate(a,960,573,1132,125,38,k)
        a.image('openai',769,341,92,92,P,k)
        a.text('ChatGPT',849,335,82,P,'sans',alpha=k)
        send(a,1458,573,1,k,449)
    if 32.19<t<34.57:
        k=fade(t,32.279,34.517,.246,.262)
        a.words('ChatGPT',91,211,90,32.28,t,P,'en',k,-2,.286,.014)
        a.words('上线约两个月',99,326,41,32.461,t,GOLD,'sc',k,2.1,.261,.023)
        a.words('1',88,512,218,32.725,t,P,'en',k,0,.302)
        a.words('亿',226,540,134,32.801,t,EM,'display',k,0,.273)
        a.words('月活跃用户',101,687,43,32.85,t,P,'sc',k,3.2,.261,.027)
        a.text('瑞银据 Similarweb 流量估算',101,793,23,GOLD,'sc',alpha=k*ease(33.07,33.37,t),track=.77)
