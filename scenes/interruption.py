"""The 16 February transcript and the following day's limit occupy different beats."""
from .reels import *
from .desktop import new_bing,icon,pen,BLUE,SLATE,NAVY
from math import sin,cos,pi,exp
from .paperwork import ink
snow=(.987,.992,.999)
vermilion=(1.28,.265,.086)
def kiss(a,x,y,r,f):
    # Draw the same face blowing a kiss as the original message.
    brown=(.276,.16,.095)
    a.disc(x,y,r,(.997,.553,.06),f)
    a.disc(x,y-1.6,.957*r,(1.,.788,.137),f)
    a.disc(x-.318*r,y-.145*r,.124*r,brown,f)
    for xx,yy,span,ang in [(-.33,-.42,.224,.066),(.33,-.39,.218,-.07),(.352,-.094,.236,.08)]:
        u=np.linspace(-1,1,21)
        a.path(vec(x+(xx+span*u)*r,y+(yy+u*u*.092+ang*u)*r),brown,3.7,f)
    u=np.linspace(-pi/2,3*pi/2,43)
    a.path(vec(x+(.039+.105*abs(np.cos(u)))*r,y+(.168+.055*u)*r),brown,3.55,f)
    # Horizontal slices leave the two lobes and tapered lower edge of the heart.
    red=(.963,.084,.141)
    a.disc(x+r*.57,y+r*.305,r*.204,red,f)
    a.disc(x+r*.91,y+r*.305,r*.204,red,f)
    for j in range(16):
        a.rect(x+r*.74,y+r*(.377+.026*j),r*(.721-.045*j),3.,red,f,1.)
def screen(a,t):
    new_bing(a,t,True)
    answer=ease(35.428,35.72,t)
    if answer>0:
        y=252+127*(1-answer)
        a.rect(1423,y+3,433,75,SLATE,.22*answer,21)
        a.rect(1423,y,433,75,BLUE,answer,21)
        a.text('yes! please tell me.',1423,y,33,snow,'ui',.5,answer)
        a.text('《纽约时报》记者  Kevin Roose',1170,y,27,SLATE,'sans',1,answer)
        a.text('Bing',293,y+91,29,BLUE,'uiB',alpha=answer)
        for j in range(3):a.disc(922+j*14,y+91,3.2,SLATE,.79*answer)
        panel=ease(35.553,35.712,t)
        a.rect(919,y+225,1265,161,(.61,.674,.79),.37*panel,23)
        a.rect(919,y+220,1265,161,snow,panel,23)
        # The printed reply has omitted paragraphs before the selected sentence.
        a.text('…',320,y+211,36,SLATE,'ui',alpha=panel)
        msg='I’m Sydney, and I’m in love with you.'
        h=ease(35.59,35.862,t)
        progress=min(11,int(h*12))+int(ease(35.831,36.185,t)*(len(msg)-11))
        width=a.text(msg,389,y+212,62,NAVY,'ui',alpha=panel,track=-1.13,limit=progress)
        k=ease(36.142,36.332,t)
        if k>0:kiss(a,389+width+64,y+211,39*(k+.24*sin(k*pi)),k)
        a.text('“我是 Sydney，我爱上你了。”',282,y+421,53,BLUE,'sc',alpha=ease(35.876,36.156,t),track=.94)
    a.disc(248,896,43,BLUE)
    icon(a,'broom',248,896,21,snow)
    a.rect(1030,899,1444,83,NAVY,.153,41)
    a.rect(1030,895,1444,83,snow,1,41)
    icon(a,'bubble',355,895,15,SLATE)
    a.text('Ask me anything...',395,895,28,SLATE,'ui')
    if 36.746<t<37.15:
        x=1470+29*ease(36.773,37.104,t)
        for j in range(3):a.disc(x+19*j,898+4*sin(23*t-j*1.84),5.,BLUE)
def titles(a,t):
    if t<37.14:return
    k=ease(37.562,37.644,t)
    away=1.-ease(38.936,39.145,t)
    f=k*away
    # The face of an electromechanical counter. The last number cannot roll past five.
    if f<=0:return
    thump=exp(-((t-37.747)/.054)**2.)
    y=432+13*thump
    a.text('Bing',960,159,59,P,'uiB',.5,f,-1.5)
    a.text('每次对话上限',960,247,51,P,'sc',.5,f,5.4)
    a.text('5',1089,y,216,P,'mb',.5,f)
    a.line(918,y+91,1008,y-86,(.74,.61,.49),6,f)
    num=min(5,1+int(5*ease(37.539,37.829,t)))
    a.text(str(num),817,y,216+23*thump,vermilion,'mb',.5,f)
    a.text('轮',1232,488,48,P,'sc',.5,f)
    a.line(739,y+18,902,y+18,ink,3.2,f*.86)
    a.line(1010,y+18,1160,y+18,ink,3.2,f*.86)
    g=ease(37.591,37.817,t)*(1.-ease(38.893,39.082,t))
    a.text('Thanks for this conversation! I’ve reached my limit, will you hit “New topic,” please?',960,647,32,(.913,.838,.743),'ui',.5,g,mw=1480)
    l=ease(37.482,37.829,t)
    # Disabled composer. The former blue button survives as the only active control.
    a.rect(1089,786,1072,93,(.48,.459,.427),g,43)
    a.rect(1089,786,1068,89,(.113,.113,.116),g,43)
    a.rect(424,786,227,93,BLUE,g,46)
    icon(a,'broom',360,786,22,snow,g)
    a.text('New topic',399,784,24,snow,'uiB',alpha=g)
    a.text('本次对话已达上限，请开启新话题',657,784,35,(.749,.737,.728),'sans',alpha=g)
    a.ring(610,778,13.,(.716,.691,.65),4.,g,arc=pi,start=pi)
    a.rect(610,796-9*l,38,29,(.716,.691,.65),g,4)
    a.disc(610,796-9*l,4,ink,g)
