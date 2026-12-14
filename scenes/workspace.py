"""A band settles on a rehearsal time in an early-2023 Slack thread."""
from .reels import *
from .author import light
from .desktop import pen
from math import sin,cos,pi
purple=(.266,.091,.275)
aub=(.187,.053,.192)
ice=(.848,.786,.859)
nav=(.761,.678,.772)
paper=(.987,.987,.981)
graphite=(.104,.104,.109)
gray=(.342,.338,.346)
rule=(.823,.819,.831)
blue=(.034,.338,.571)
teal=(.017,.456,.317)
cream=(.844,.582,.414)
def app(a,x,y,w,g):
    if g<=0:return
    a.rect(x,y,w,w,cream,g,w*.137)
    def pt(dx,dy):return (x+dx*w,y+dy*w)
    for s,e in [((-.329,.248),(-.132,-.268)),((-.076,-.269),(.13,.248)),((.137,-.269),(.337,.248)),((-.25,.065),(.053,.065))]:
        a.line(*pt(*s),*pt(*e),graphite,.116*w,g)
    a.line(*pt(-.174,-.243),*pt(-.031,-.243),graphite,.061*w,g)
def slackmark(a,x,y):
    for j,col in enumerate([(.21,.761,.935),(.194,.767,.481),(.946,.687,.204),(.905,.084,.37)]):
        v=rz(j*pi/2.)
        def dot(q):return (vec(*q)@v.T+vec(x,y))[:2]
        a.disc(*dot((-6.7,-19.9)),5.8,col)
        p,q=dot((-6.7,-6.7)),dot((-19.9,-6.7))
        a.line(*p,*q,col,11.6)
        a.disc(*p,5.8,col);a.disc(*q,5.8,col)
def avatar(a,x,y,j,w=72,g=1.):
    # Tiny portraits, with the same identity in the sidebar, thread and reactions.
    if g<=0:return
    skin=[(.994,.734,.484),(.993,.807,.635),(.917,.618,.398)][j]
    bg=[(.89,.48,.19),(.257,.56,.652),(.421,.324,.676)][j]
    hair=[(.26,.109,.053),(.129,.08,.099),(.176,.136,.105)][j]
    a.rect(x,y,w,w,bg,g,.158*w)
    if j==1:a.rect(x,y-.039*w,.692*w,.735*w,hair,g,.292*w)
    a.rect(x,y+.321*w,.71*w,.303*w,[purple,(.937,.672,.169),(.174,.172,.281)][j],g,w*.131)
    a.rect(x,y+.164*w,.165*w,.204*w,skin,g,.043*w)
    a.disc(x,y-.077*w,.277*w,skin,g)
    for k in [-1,1]:
        a.disc(x+.102*k*w,y-.067*w,.0235*w,graphite,g)
        if j==2:a.ring(x+.109*k*w,y-.057*w,.084*w,graphite,w*.02,g)
    a.ring(x,y+.003*w,.069*w,hair,.023*w,g,arc=1.86,start=.645)
    a.rect(x-.026*w,y-.312*w,.509*w,.172*w,hair,g,.087*w,a=.23 if j==1 else -.226)
    a.disc(x+.215*w,y-.268*w,.103*w,hair,g)
    if j==0:
        a.disc(x-.226*w,y-.255*w,.097*w,hair,g)
        a.disc(x-.026*w,y-.312*w,.132*w,hair,g)
def runner(a,t):
    a.rect(960,540,1920,1080,paper)
    a.rect(184,580,368,990,purple)
    a.rect(960,131,1920,76,aub)
    slackmark(a,57,132)
    a.text('slack',99,130,40,paper,'uiB',track=-.78)
    a.rect(974,132,839,49,(.335,.213,.342),1.,8)
    a.ring(890,130,9.2,ice,2.)
    a.line(897,137,904,144,ice,2)
    a.text('Search',919,130,23,ice,'ui')
    for j in range(-1,2):a.disc(1747+12*j,131,3,paper)
    avatar(a,1849,133,2,49);a.disc(1872,154,8,(.189,.726,.516))
    for y in [263,435,708]:
        a.line(0,y,368,y,(.384,.235,.39),1.6)
    a.text('Night Shift',42,214,36,paper,'uiB')
    pen(a,[(265,212),(272,219),(280,212)],ice,2.7)
    a.disc(327,214,26,paper)
    pen(a,[(316,211),(316,225),(332,225),(332,219)],purple,2.8)
    a.line(325,217,338,204,purple,4)
    for j,(s,c) in enumerate([('Threads',ice),('Mentions & reactions',ice),('Saved items',ice)]):
        y=296+j*53
        a.text(s,77,y,24,c,'ui',mw=273)
    a.text('@',41,350,26,ice,'uiB',.5)
    pen(a,[(32,393),(49,393),(49,413),(41,407),(32,413),(32,393)],ice)
    pen(a,[(30,289),(52,289),(52,303),(39,303),(33,308),(33,303),(30,303),(30,289)],ice)
    a.text('Channels',47,479,27,ice,'uiB')
    a.rect(184,540,368,54,(.079,.37,.586))
    for j,s in enumerate(['乐队排练','general','random']):
        a.text('#',49,540+60*j,32,paper if j==0 else ice,'ui',.5)
        a.text(s,81,540+60*j,27,paper if j==0 else ice,'sans' if j==0 else 'ui')
    a.text('Apps',47,755,27,ice,'uiB')
    v=ease(46.689,46.776,t)
    app(a,63,822,39,v)
    a.text('Claude',103,821,29,paper,'ui',alpha=v)
    for y in [477,755]:
        pen(a,[(301,y-1),(323,y-1)],nav);pen(a,[(312,y-12),(312,y+10)],nav)
    a.text('#',419,216,43,graphite,'uiB')
    a.text('乐队排练',459,218,37,graphite,'bold')
    a.text('Thread',742,217,27,gray,'uiB')
    a.line(685,198,685,235,rule,2)
    a.rect(1753,218,168,54,rule,1.,11)
    a.rect(1753,218,165,51,paper,1.,10)
    for j in range(3):avatar(a,1712+31*j,218,j,37)
    a.text('3',1799,216,25,gray,'uiB')
    a.line(368,265,1920,265,rule,1.74)
    a.line(368,964,1920,964,rule,1.25)
def slack(a,t,reaction=1.):
    # Move the very same @mention from the composition field into the thread.
    if t<46.045:return
    runner(a,t)
    send=ease(47.372,47.714,t)
    reply=ease(47.704,48.041,t)
    collapse=ease(47.327,47.958,t)
    for j,(name,clock,who,msg) in enumerate([('小满','18:35',1,'周五晚七点排练？'),('阿哲','18:37',0,'我需要加班，改到八点可以吗？'),('小满','18:38',1,'好，三号棚见。')]):
        y=328+137*j-j*21*collapse
        avatar(a,470,y+23,who,78-10*collapse)
        a.text(name,535,y,32,graphite,'bold')
        a.text(clock,622,y+1,22,gray,'ui')
        piece=['周五晚','八点','三号棚'][j]
        first,count=msg.index(piece),len(piece)
        marker=fade(t,47.474+.184*j,48.866+.077*j,.217,.419)
        if marker:
            width=37*count*ease(47.474+.184*j,47.742+.184*j,t)
            a.rect(535+37*first+width*.5,y+56,width+5,42,(1.04,.79,.443),marker*.84,4.)
        a.text(msg,535,y+52,37,graphite,'sans')
        if j==0:
            a.text('2 条回复',902,y,23,blue,'sans',alpha=(1-collapse))
            a.line(1024,y,1805,y,rule,1.,1-collapse)
    x=455+80*send
    y=792-64*send
    a.rect(1132,828+136*send,1426,192,gray,1.-send,14)
    a.rect(1132,828+136*send,1422,188,paper,1.-send,12)
    a.text('+     B     I      S     </>     @',449,873,29,gray,'uiB',alpha=1-send)
    a.rect(1762,873,92,54,teal,1-send,8)
    pen(a,[(1748,861),(1778,873),(1748,885),(1753,873),(1748,861)],paper,2.9,1-send)
    a.line(1753,873,1775,873,paper,2.9,1-send)
    avatar(a,470,701,2,68,send)
    a.text('我',535,679,32,graphite,'bold',alpha=send)
    a.text('18:42',592,680,22,gray,'ui',alpha=send)
    mark=ease(46.578,46.907,t)
    a.rect(x+91,y+2,198,54,(.806,.921,.985),mark,7.)
    a.text('@Claude',x,y,42,blue,'uiB',alpha=mark)
    n=int(8*ease(46.814,47.304,t))
    a.text('最后定在几点？',x+211,y+1,40,graphite,'sans',limit=n)
    if t<47.377:
        a.rect(x+212+40*min(7,n),y,2.4,43,graphite,mark)
    if reply:
        y=843+24*(1.-reply)
        app(a,470,y,76,reply)
        a.text('Claude',535,y-22,36,graphite,'uiB',alpha=reply)
        a.rect(699,y-19,59,31,(.901,.901,.916),reply,5.)
        a.text('应用',699,y-19,21,gray,'bold',.5,reply)
        a.text('18:42',749,y-20,22,gray,'ui',alpha=reply)
        if t<48.179:
            for j in range(3):a.disc(550+22*j,y+27+6*sin(t*19-1.58*j),6,gray,reply)
        for i,(label,off) in enumerate([('周五晚',0),('八点，',3),('三号棚见。',6)]):
            onset=48.141+.207*i
            k=ease(onset,onset+.204,t)
            a.text(label,535+49*off,y+36+9*(1-k),49,graphite,'bold',alpha=reply*k)
        # Human reaction, landing after the reply.
        g=ease(49.087,49.489,t)*reaction
        if g>0:
            w=100*g+13*sin(pi*g)
            xx=1178
            a.rect(xx,y+37,w,52,blue,g,26)
            a.rect(xx,y+37,w-2,50,(.913,.962,.998),g,25)
            k=1+.23*sin(pi*g)
            a.text('♥',xx-16,y+34,32*k,(.919,.19,.246),'ui',.5,g)
            a.text('1',xx+22,y+35,23,blue,'uiB',.5,g)
def titles(a,t):
    if t>46.82:return
    light(a,t)
    pop=ease(44.335,44.82,t)
    spread=ease(44.901,45.648,t)
    dock=ease(46.028,46.717,t)
    x=960-382*spread-401*dock+414*max(0.,1.-ease(46.078,46.79,t))*dock
    y=469-6*spread+259*dock-24*sin(dock*pi)
    width=pop*(406-164*spread-207*dock)+56*sin(pop*pi)+17*sin(spread*pi)
    angle=-1.351*(1.-pop)+.571*(1.-spread)+.28*sin(dock*pi)
    if width>.2:
        rot=rz(angle)@ry(1.226*(1.-pop)+.114*sin(dock*pi))@rx(.152*(1.-spread))
        a.flare(x,y,width*2.28,EM,.228*pop)
        alpha=pop*(1-ease(46.241,46.49,t))
        for i in (13,9,6,3):
            a.image('claude',x+i*.21,y+i*.46,width,width,(.393,.121,.042),alpha,z=-i,rot=rot)
        a.image('claude',x,y,width,width,(1.073,.431,.224),alpha,rot=rot)
        app(a,x,y,width,ease(46.232,46.458,t)*(1-ease(46.689,46.776,t)))
    if t>=45.006:
        size=208-182*dock
        f=1.-ease(46.069,46.246,t)
        a.words('Claude',x+width*.655,y-7,size,45.006,t,P,'en',f,-6.7+6.33*dock,.338,.049,40)
        a.text('ANTHROPIC',958,672,28,GOLD,'uiB',.5,fade(t,45.378,46.258,.49,.236),10)
