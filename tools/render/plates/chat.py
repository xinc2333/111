"""The November 2022 preview, typeset at 2x in the y=96..984 glass aperture."""
from math import sin, cos, pi, exp
import numpy as np
from scenes.reels import vec
from scenes.typesetter import send
from scenes.desktop import icon
from .matrix import snap


def rgb(hexcode):
    return tuple(x/255 for x in bytes.fromhex(hexcode))


def mix(left, right, u):
    return tuple(l+(r-l)*u for l,r in zip(left,right))


def outline(a, x, y, path, color, w, alpha=1., scale=1.):
    if alpha <= 0:
        return
    points = np.array(path,'f')*scale
    p = vec(x+points[:,0],y+points[:,1])
    a.path(p,color,w,alpha)
    a.sparks(p,np.full(len(p),w),color,alpha,1)


def shadow(a, x, y, width, height, r, tone, opacity):
    for d, weight in ((17,.08),(10,.12),(6,.19),(3,.23),(1,.21)):
        a.rect(x,y+4+d*.25,width+d,height+d,tone,opacity*weight,r+d*.5)


CHALK = rgb('f7f7f8')
TEXT = rgb('ececf1')
DIM = rgb('c5c5d2')
SIDE = rgb('202123')
CHAT = rgb('343541')
BAND = rgb('444654')
TEAL = rgb('10a37f')
BLACK = rgb('11121b')
LANDING = (
    ('Examples', 'sun', (
        ('“Explain quantum computing', 'in simple terms”'),
        ('“Got any creative ideas for', "a 10 year old's birthday?”"),
        ('“How do I make an HTTP', 'request in Javascript?”'))),
    ('Capabilities', 'bolt', (
        ('Remembers what user said', 'earlier in the conversation'),
        ('Allows user to provide', 'follow-up corrections'),
        ('Trained to decline', 'inappropriate requests'))),
    ('Limitations', 'alert', (
        ('May occasionally generate', 'incorrect information'),
        ('May occasionally produce', 'harmful instructions or', 'biased content'),
        ('Limited knowledge of world', 'and events after 2021')))
)


def start_page(a, opacity):
    y = 212-16*(1-opacity)
    a.text('ChatGPT',1136,y,76,CHALK,'lead',.5,opacity,-2.3)
    for col,(heading,symbol,copy) in enumerate(LANDING):
        x = 1136+(col-1)*428
        icon(a,symbol,x,y+97,22,TEXT,opacity)
        a.text(heading,x,y+153,34,TEXT,'body500',.5,opacity,-.3)
        for j,lines in enumerate(copy):
            yy = y+247+125*j
            a.rect(x,yy,404,109,rgb('3e3f4b'),opacity,11)
            for k,line in enumerate(lines):
                line_y = yy+(k-(len(lines)-1)*.5)*31
                arrow = col == 0 and k == len(lines)-1
                a.text(line,x-16*arrow,line_y,24.5,TEXT,'ui',.5,opacity,-.1,365)
                if arrow:
                    advance = a.layout(line,'ui',112)[1]*24.5-.1*(len(line)-1)
                    ax = x+advance*.5+3
                    a.line(ax-8,line_y,ax+8,line_y,TEXT,2.,opacity)
                    outline(a,ax,line_y,[(2,-6),(9,0),(2,6)],TEXT,2.,opacity)


def chat_rows(a,t,show):
    drift = 65*(1-show)
    a.rect(1136,457+drift,1568,195,BAND,show)
    for y in (360,555):
        a.line(352,y+drift,1920,y+drift,SIDE,1.46,show*.83)
    y = 263+drift
    a.rect(570,y,74,74,rgb('765aaf'),show,5)
    a.disc(570,y-10,12,TEXT,show)
    a.rect(570,y+16,40,17,TEXT,show,8)
    a.text('你好？',656,y,47,CHALK,'grotesk',alpha=show)
    y += 194
    a.rect(570,y,74,74,TEAL,show,5)
    a.image('openai',570,y,56,56,CHALK,show)
    phrase = '你好！很高兴认识你。'
    times = (29.541,29.672,29.743,29.994,30.103,30.226,30.31,30.381,30.491,30.608)
    count = sum(t>=time for time in times)
    a.text(phrase,656,y,49,CHALK,'grotesk',alpha=show,limit=count)
    a.rect(664+49*count,y,10,45,CHALK,show*(1-snap(30.704,30.872,t)))
    thumb = [(-14,-7),(-8,-7),(-8,9),(-14,9),(-14,-7),(-8,-7),
             (-2,-11),(1,-18),(5,-17),(5,-9),(14,-9),(15,-5),(11,9),(-8,9)]
    for direction in (1,-1):
        outline(a,1686-direction*31,y,[(x,v*direction) for x,v in thumb],DIM,2.1,show)
    done = snap(30.66,30.9,t)
    a.rect(1136,755,206,62,rgb('757682'),done,8)
    a.rect(1136,755,203,59,CHAT,done,7)
    icon(a,'reset',1073,755,14,TEXT,done)
    a.text('Try again',1103,755,25,TEXT,'ui',alpha=done)


def launch(a,t):
    if t>=32.25:
        a.rect(960,540,1920,1080,(0,0,0))
        a.text('100,000,000',960,498,333.,CHALK,'lead',.5,1,-7.,mw=1695)
        return
    unfold = snap(27.111,27.992,t)
    ui = snap(27.53,27.88,t)
    a.rect(960,540,1920,1080,mix(rgb('100f0e'),CHAT,ui))
    a.rect(176,540,352,1080,SIDE,ui)
    if unfold<1:
        dim = 1-snap(27.411,27.613,t)
        a.image('openai',748.83,283.51,101.71,101.71,CHALK,dim)
        a.text('ChatGPT',837.28,277,90.66,CHALK,'sans',alpha=dim)
    if ui:
        a.rect(176,168,316,76,rgb('62636d'),ui,10)
        a.rect(176,168,313,73,SIDE,ui,9)
        for label,symbol,y in [('Reset Thread','reset',168),('Light Mode','sun',651),
                               ('OpenAI Discord','discord',737),('Learn More','external',823),
                               ('Log out','out',909)]:
            icon(a,symbol,56,y,15,CHALK,ui)
            a.text(label,94,y,25.5,CHALK,'ui',alpha=ui)
        a.line(21,596,331,596,rgb('555661'),1.3,ui)
        live = snap(29.09,29.416,t)
        if live<1:
            start_page(a,ui*(1-live))
        if live:
            chat_rows(a,t,live)
    # Keep the send control and cursor on the same glass as the last shot.
    x,y = 960+176*unfold,540+318*unfold
    w,h = 1251.52+8.48*unfold,138.2-40*unfold
    r = 42-30*unfold
    shadow(a,x,y,w,h,r,BLACK,.36*ui)
    a.rect(x,y,w,h,mix((.275,.249,.215),rgb('50515f'),unfold),1.,r)
    a.rect(x,y,w-3,h-3,mix((.129,.124,.123),BAND,unfold),1.,r-1.)
    if unfold<1.:
        send(a,1510.58+191*unfold,y,1.106*(1.-unfold),1.-unfold,395+151*unfold)
    if ui:
        n = sum(t>=at for at in (28.109,28.299,28.566)) if t<29.16 else 0
        a.text('你好？',546,y,43,CHALK,'grotesk',alpha=ui,limit=n)
        a.rect(548+43*n,y,3,47,CHALK,ui*(1-snap(29.109,29.161,t)))
        push = exp(-((t-29.119)/.064)**2)
        outline(a,1710+11*push,y,[(-16,-16),(18,0),(-16,16),(-10,0),(-16,-16)],
                CHALK if n else DIM,3.,ui)
        a.line(1700+11*push,y,1727+11*push,y,CHALK if n else DIM,2.5,ui)
        a.text('Free Research Preview.',965,945,20,DIM,'ui',1,ui)
        a.line(752,958,964,958,DIM,1,ui)
        a.text('Your feedback will help us improve the system and make it safer.',
               973,945,20,DIM,'ui',alpha=ui)
