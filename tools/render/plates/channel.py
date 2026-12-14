"""#乐队排练. The last reaction is registered to the wax in the following shot."""
from math import sin, pi
from scenes import workspace
from scenes.workspace import avatar
from scenes.reels import vec,rx,ry,rz,ease,fade
from .chat import rgb, outline, snap, mix

WHITE = rgb('fefefe')
PURPLE = rgb('3f0e40')
AUBERGINE = rgb('350d36')
SOFT = rgb('ddcedf')
DARK = rgb('1d1c1d')
SUB = rgb('616061')
RULE = rgb('d8d8d8')
LINK = rgb('1264a3')
GREEN = rgb('007a5a')
APRICOT = rgb('d97757')


def slackmark(a,x,y):
    for j,color in enumerate(('36c5f0','2eb67d','ecb22e','e01e5a')):
        axis=rz(j*pi/2.)
        tone=rgb(color)
        def point(u,v):return (vec(u,v)@axis.T+vec(x,y))[:2]
        u,v=point(-6.7,-6.7),point(-19.9,-6.7)
        a.line(*u,*v,tone,11.6)
        for p in (u,v,point(-6.7,-19.9)):a.disc(*p,5.8,tone)


def claude(a,x,y,width,g=1.):
    if g<=0:
        return
    # Land at the moving Apps slot without covering its heading.
    if 46.23<a.t<46.78 and y<752:
        x-=28*snap(46.25,46.55,a.t)
        y+=42*snap(46.25,46.55,a.t)
    a.rect(x,y,width,width,rgb('fff1df'),g,.19*width)
    a.image('claude',x,y,.813*width,.813*width,APRICOT,g)


def title(a,t):
    if t>46.82:return
    workspace.light(a,t)
    pop=ease(44.335,44.82,t)
    spread=ease(44.901,45.648,t)
    dock=ease(46.028,46.717,t)
    x=960-382*spread-401*dock+414*max(0.,1.-ease(46.078,46.79,t))*dock
    y=469-6*spread+259*dock-24*sin(dock*pi)
    width=pop*(406-164*spread-207*dock)+56*sin(pop*pi)+17*sin(spread*pi)
    angle=-1.351*(1.-pop)+.571*(1.-spread)+.28*sin(dock*pi)
    if width>.2:
        rot=rz(angle)@ry(1.226*(1.-pop)+.114*sin(dock*pi))@rx(.152*(1.-spread))
        alpha=pop*(1-ease(46.241,46.49,t))
        # Keep the front face in Claude's terracotta. Only the side cut is
        # in shadow as the emblem turns and docks in the historical app.
        for i in (13,9,6,3):
            a.image('claude',x+i*.21,y+i*.46,width,width,rgb('713727'),alpha,z=-i,rot=rot)
        a.image('claude',x,y,width,width,APRICOT,alpha,rot=rot)
        claude(a,x,y,width,ease(46.232,46.458,t)*(1-ease(46.689,46.776,t)))
    if t>=45.006:
        size=208-182*dock
        f=1.-ease(46.069,46.246,t)
        a.words('Claude',x+width*.655,y-7,size,45.006,t,rgb('eae2d3'),'en',f,-6.7+6.33*dock,.338,.049,40)
        a.text('ANTHROPIC',958,672,18,rgb('c89652'),'mono',.5,fade(t,45.378,46.258,.49,.236),6.5)


def header(a,t):
    a.rect(960,540,1920,1080,WHITE)
    a.rect(199,540,398,1080,PURPLE)
    a.rect(960,133,1920,83,AUBERGINE)
    slackmark(a,65,135)
    a.text('slack',109,131,44,WHITE,'lead',track=-1.3)
    for j in (-1,1):
        x=390+j*32
        a.line(x-14,135,x+14,135,SOFT,2.8)
        outline(a,x,135,[(0,-12),(14*j,0),(0,12)],SOFT,2.7)
    a.ring(485,135,16,SOFT,2.6)
    outline(a,485,135,[(0,-10),(0,0),(6,4)],SOFT,2.5)
    a.rect(1019,135,917,52,rgb('5c3b5d'),1.,10)
    a.ring(878,132,9.8,SOFT,2.3)
    a.line(885,139,894,148,SOFT,2.4)
    a.text('Search Night Shift',921,134,24,SOFT,'ui')
    a.ring(1758,135,16,SOFT,2.)
    a.text('?',1758,134,21,SOFT,'headline',.5)
    avatar(a,1843,134,2,52)
    a.disc(1866,155,10,AUBERGINE)
    a.disc(1866,155,7,rgb('34c48a'))
    a.text('Night Shift',39,224,36,WHITE,'headline',track=-1.)
    outline(a,252,225,[(-7,-3),(0,4),(7,-3)],WHITE,2.8)
    a.disc(343,226,27,WHITE)
    outline(a,343,226,[(-4,-9),(-12,-9),(-12,11),(9,11),(9,4)],PURPLE,2.8)
    a.line(341,228,355,214,PURPLE,4.)
    for y in (272,489,759):
        a.line(0,y,398,y,WHITE,1.4,.17)
    for j,s in enumerate(('Threads','Mentions & reactions','Saved items')):
        a.text(s,86,318+j*63,26,SOFT,'ui',mw=288)
    outline(a,51,318,[(-13,-10),(12,-10),(12,8),(-3,8),(-10,14),(-10,8),(-13,8),(-13,-10)],SOFT,2.6)
    a.text('@',51,378,31,SOFT,'headline',.5)
    outline(a,51,444,[(-9,-12),(9,-12),(9,12),(0,6),(-9,12),(-9,-12)],SOFT,2.5)
    for y,name in ((529,'Channels'),(804,'Apps')):
        outline(a,50,y,[(-6,-3),(0,4),(6,-3)],SOFT,3.2)
        a.text(name,86,y,26,SOFT,'body500')
        a.line(335,y,357,y,SOFT,2.5)
        a.line(346,y-11,346,y+11,SOFT,2.5)
    a.rect(199,591,398,60,rgb('1164a3'))
    for j,channel in enumerate(('乐队排练','general','random')):
        tone=SOFT if j else WHITE
        a.text('#',54,591+j*58,32,tone,'ui',.5)
        a.text(channel,86,591+j*58,28,tone,'body500')
    write=snap(46.56,46.836,t)
    claude(a,57,870,40,write)
    a.text('Claude',95,869,29,WHITE,'body500',alpha=write)
    a.text('#',447,225,45,DARK,'headline')
    a.text('乐队排练',493,225,39,DARK,'headline')
    outline(a,679,225,[(-7,-3),(0,4),(7,-3)],DARK,3.1)
    a.rect(1709,225,204,60,RULE,1.,12)
    a.rect(1709,225,201,57,WHITE,1.,11)
    for j in range(3):
        avatar(a,1658+j*31,225,j,40)
    a.text('3',1766,224,25,SUB,'body500')
    for j in range(-1,2):
        a.disc(1855,225+j*11,3.2,SUB)
    a.line(398,272,1920,272,RULE,1.65)


def member(a,y,index,name,time,g=1.):
    avatar(a,477,y+23,index,75,g)
    a.text(name,543,y,31,DARK,'headline',alpha=g)
    a.text(time,565+len(name)*31,y+2,22,SUB,'mono',alpha=g)


def composer(a,t,sent):
    opacity=1-snap(.0,.32,sent)
    y=817+96*sent
    a.rect(1154,y,1426,219,SUB,opacity,17)
    a.rect(1154,y,1422,215,WHITE,opacity,16)
    a.rect(1154,y-76,1417,57,rgb('f4f4f4'),opacity,13)
    a.text('B      I      U      S',479,y-78,25,SUB,'headline',alpha=opacity)
    a.line(587,y-59,606,y-59,SUB,1.7,opacity)
    a.line(633,y-75,655,y-75,SUB,1.7,opacity)
    a.line(695,y-89,695,y-62,RULE,2.,opacity)
    a.text('</>    { }',727,y-76,24,SUB,'mono',alpha=opacity)
    a.disc(488,y+67,23,rgb('eeeeee'),opacity)
    for angle in (0,pi/2):
        a.rect(488,y+67,23,2.7,SUB,opacity,1.,angle)
    a.text('Aa      @',541,y+64,27,SUB,'body500',alpha=opacity)
    a.ring(716,y+67,15,SUB,2.3,opacity)
    for d in (-1,1):
        a.disc(716+d*5,y+63,1.7,SUB,opacity)
    a.ring(716,y+68,7,SUB,2.,opacity,arc=1.97,start=.586)
    a.rect(1778,y+64,115,57,GREEN,opacity,8)
    outline(a,1756,y+64,[(-14,-13),(15,0),(-14,13),(-8,0),(-14,-13)],WHITE,2.5,opacity)
    a.line(1748,y+64,1769,y+64,WHITE,2.,opacity)
    a.line(1790,y+49,1790,y+79,WHITE,1.2,opacity*.55)
    outline(a,1813,y+64,[(-6,-3),(0,3),(6,-3)],WHITE,2.4,opacity)
    # Move the original text out of the composer into the delivered message.
    x=479+64*sent
    y=813-153*sent
    typed=snap(46.635,46.895,t)
    w=a.layout('@Claude','body500',112)[1]*40
    a.rect(x+w/2,y+2,w+16,55,rgb('d3edff'),typed,6)
    a.text('@Claude',x,y,40,LINK,'body500',alpha=typed)
    count=sum(t>=q for q in (46.857,46.943,47.042,47.098,47.162,47.214,47.269))
    a.text('最后定在几点？',x+w+22,y,40,DARK,'ui',limit=count)
    a.rect(x+w+24+40*count,y,2.7,42,DARK,typed*opacity)


def heart(a,x,y,r,g):
    # Circular lobes tangent to a 90 degree point, like the embossed seal.
    red=mix(rgb('e9f4ff'),rgb('e01e46'),g)
    h=.585786*r
    for j in (-1,1):
        a.disc(x+j*(r-h),y-.205*r,h,red,1.)
    a.rect(x,y+.209*r,r*1.172,r*1.172,red,1.,.063*r,pi/4)


def slack(a,t,reaction=1.):
    if t<46.045:
        return
    header(a,t)
    sent=snap(47.333,47.715,t)
    for j,(name,when,user,body,key) in enumerate((
            ('小满','18:35',1,'周五晚七点排练？','周五晚'),
            ('阿哲','18:37',0,'我需要加班，改到八点可以吗？','八点'),
            ('小满','18:38',1,'好，三号棚见。','三号棚'))):
        y=316+j*(127-28*sent)
        member(a,y,user,name,when)
        start=47.45+j*.175
        span=36*len(key)*snap(start,start+.27,t)
        a.rect(543+36*body.index(key)+span/2,y+48,span,42,rgb('f9da91'),
               .71*(1-snap(48.159,48.688,t)),4)
        a.text(body,543,y+48,36,DARK,'ui')
    member(a,610,2,'我','18:42',snap(.72,1.,sent))
    composer(a,t,sent)
    show=snap(47.68,47.972,t)
    if not show:
        return
    y=735+30*(1-show)
    claude(a,477,y+23,76,show)
    a.text('Claude',543,y,36,DARK,'headline',alpha=show)
    a.rect(711,y+3,62,31,rgb('e7e7e7'),show,6)
    a.text('APP',711,y+2,20,SUB,'headline',.5,show)
    a.text('18:42',760,y+2,23,SUB,'mono',alpha=show)
    if t<48.14:
        for j in range(3):
            a.disc(556+j*25,y+57+5*sin(t*19-1.58*j),6,SUB,show)
    phrase='周五晚八点，三号棚见。'
    # A single layout keeps the response registered through the close-up.
    alpha=[snap(48.097+i*.046,48.229+i*.046,t) for i in range(len(phrase))]
    a.text(phrase,543,y+62,48,DARK,'body500',colors=[tuple(1-k+k*c for c in DARK) for k in alpha])
    active=snap(49.011,49.325,t)
    if active and reaction:
        width=104+15*active+12*sin(pi*active)
        opacity=reaction*active
        a.rect(978,893,width,58,LINK,opacity**2,27)
        a.rect(978,893,max(1,width-4),54,rgb('e9f4ff'),opacity,26)
        heart(a,956,893,21*(active+.42*sin(pi*active)),opacity)
        a.text('1',1000,892,28,LINK,'body500',.5,opacity)
