"""An examination dial, a graphite drawing and a line of real movable type."""
from .reels import *
from atelier.film import quotes
from math import pi,sin,cos
from functools import lru_cache
ink=(.127,.091,.062)
sepia=(.376,.232,.13)
carmine=(.775,.183,.046)
def dial_score(a,t):
    op=fade(t,44.61,46.586,.315,.253)
    if op<=0:return
    cx,cy=1297,495
    a.text('Uniform Bar Examination',cx,176,33,ink,'it',.5,op,1.12)
    a.text('P E R C E N T I L E',cx,807,18,sepia,'mono',.5,op,2.64)
    # Ten and ninety are percentiles on a common 0–100 scale, not test scores.
    turn=ease(45.062,45.741,t)
    phi=pi*(.742+1.516*(.1+.8*turn))
    start=pi*(.742+.1516)
    a.ring(cx,cy,229.,carmine,4.43,op,arc=(phi-start),start=start)
    a.ring(cx,cy,189.,sepia,1.33,op*.59)
    for i in range(101):
        theta=pi*(.742+1.516*i/100.)
        dx=cos(theta);dy=sin(theta)
        r=218 if i%10==0 else 241 if i%5==0 else 246
        a.line(cx+dx*r,cy+dy*r,cx+dx*258,cy+dy*258,carmine if i in (10,90) else ink,2.64 if i%10==0 else 1.39,op*.89)
        if i%10==0:
            a.text(str(i),cx+dx*199,cy+dy*199,23,carmine if i in (10,90) else sepia,'en',.5,op)
    a.disc(cx+cos(start)*229,cy+sin(start)*229,6.,sepia,op)
    px=cx+cos(phi)*229
    py=cy+sin(phi)*229
    # The polished head and the needle sit just above the printed scale.
    for width,alpha in ((31,.08),(25,.12),(19,.21)):
        a.disc(px+5,py+7,width*.5,ink,op*alpha)
    a.disc(px,py,12.5,sepia,op)
    a.disc(px-.5,py-1.1,11.3,carmine,op)
    a.disc(px-2.8,py-4.3,5.,GOLD,op*.81)
    a.disc(px-3.7,py-5.1,2.,P,op*.95)
    a.ring(cx+cos(phi)*229,cy+sin(phi)*229,18.,carmine,1.5,op)
    for j in range(3):
        a.ring(cx,cy,166+j*3,sepia,1.0,op*.46)
    # Revolving pointer with a hollow centre for the typeset legends.
    v=np.linspace(158.,219.,11)
    needle=vec(cx+v*cos(phi),cy+v*sin(phi))
    a.path(needle+vec(5.,6.),ink,6.8,op*.13)
    a.path(needle+vec(4.,5.),ink,3.4,op*.27)
    a.path(needle,sepia,6.31,op)
    a.path(needle+vec(-.74,-.91),carmine,3.67,op)
    a.path(needle+vec(-1.22,-1.73),GOLD,1.15,op)
    roll=ease(45.248,45.563,t)
    for j,(model,value) in enumerate([('GPT-3.5','10'),('GPT-4','90')]):
        angle=pi*(j-roll)
        g=op*ease(.0,.16,cos(angle))
        a.text(model,cx,425,48,ink,'en',.5,g,1.,rot=rx(angle))
        a.line(cx-78,472,cx+78,472,sepia,1.43,.71*g)
        a.text('约第',cx-102,533,30,ink,'headline',.5,g,rot=rx(angle))
        a.text(value,cx-18,528,68,carmine if j else ink,'mono',.5,g,-2.6,rot=rx(angle))
        a.text('百分位',cx+79,533,32,ink,'headline',.5,g,rot=rx(angle))

# Pencil strokes are redrawn from paths. Their coordinates also determine the
# roof and light positions in the closing pullback.
def polyline(coords):
    r=[]
    for (x,y),(x1,y1) in zip(coords,coords[1:]):
        n=max(3,int(math.hypot(x1-x,y1-y)/5.))
        f=np.linspace(0.,1.,n)
        r.extend(zip(x+(x1-x)*f,y+(y1-y)*f))
    return np.array(r,'f')
@lru_cache(None)
def cafe():
    outlines=[
      [(-278,146),(252,146),(272,143)],
      [(-173,146),(-173,-37),(153,-37),(153,148)],
      [(-212,-37),(-93,-162),(99,-162),(195,-38),(-210,-37)],
      [(-32,146),(-32,49),(35,49),(35,146)],
      [(-154,99),(-154,34),(-69,34),(-69,99),(-154,99)],
      [(70,99),(70,34),(139,34),(139,99),(70,99)],
      [(-112,34),(-112,99)],[(105,35),(105,98)],
      [(-154,67),(-69,67)],[(70,67),(139,67)],
      [(78,-163),(78,-212),(113,-211),(113,-148)],
      [(-175,-37),(-186,6),(165,6),(153,-37)],
      [(-193,147),(-223,146),(-223,41)],
      [(-218,68),(-259,92),(-251,27),(-229,-5),(-204,6),(-192,43),(-190,78),(-223,67)],
      [(205,146),(206,81)],[(171,70),(205,-13),(245,72),(171,71)],
      [(178,93),(206,33),(236,92),(177,92)]
    ]
    p=np.linspace(0,2*pi,64)
    outlines.append(list(zip(-201+43*np.cos(p),-171+43*np.sin(p))))
    for j in range(10):
        angle=j*pi/5.
        outlines.append([(-201+53*cos(angle),-171+53*sin(angle)),(-201+70*cos(angle),-171+70*sin(angle))])
    for j in range(15):
        x=-158+j*21
        outlines.append([(x,-36),(x-6,6)])
    for j in range(18):
        x=-82+j*9
        outlines.append([(x,-158),(x*1.98,-44)])
    random=np.random.default_rng(1950)
    shapes=[]
    for j,q in enumerate(outlines):
        v=polyline(q)
        delta=random.uniform(-1.13,1.13,v.shape)+np.sin(v*.094+2*j)*.861
        v+=delta
        shapes.append(vec(v[:,0],v[:,1]))
    return shapes
def pencil(a,t):
    f=fade(t,46.412,48.16,.22,.302)
    if f<=0:return
    sweep=ease(47.622,48.183,t)
    view=rz(-.038+.038*sweep)@ry(-.13*sweep)
    o=vec(1302+18*sweep,498+252*sweep)
    for j,p in enumerate(cafe()):
        u=ease(46.426+.012*j,46.686+.012*j,t)
        if u<=0:break
        r=p[:max(2,int(u*len(p)))]@view.T*(1.13-.87*sweep)+o
        color=carmine if 17<=j<=27 or 28<=j<43 and j%2 else ink
        a.path(r,color,3.45 if j<=10 else 1.93,f*.89)
        a.path(r+vec(.71,1.47),color,1.24,f*.47)
    g=fade(t,46.62,47.823,.287,.193)
    a.rect(1294,389,156,56,sepia,g,3.,a=-.038)
    a.rect(1294,389,152,52,P,g,3.,a=-.038)
    a.text('CAFÉ',1294,389,37,ink,'en',.5,g,3.6,rot=rz(-.038))
    a.text('手绘草图',1296,175,30,sepia,'kai',.5,g,4)
    a.text('“这是一家咖啡馆。”',1303,785,43,carmine,'kai',.5,g,2.)
    # A reading slit crosses the awning and catches both panes of glass.
    pos=235+517*ease(46.57,47.395,t)
    a.line(976,pos,1614,pos,carmine,1.57,g*.7)
    for x in [1175,1421]:
        a.rect(x,575,73,57,(.976,.485,.148),.37*g*ease(46.89,47.269,t),1)
paragraphs=[
'山坡上有一家小小的咖啡馆，门前长着一棵树。',
'每天清晨，第一班车驶过的时候，店主准时点亮窗边的灯。',
'有人带来报纸，有人把没有写完的信折好，放进书里。',
'午后，街角的面包店开始散发出黄油和小麦的香气。',
'她推开窗，想起上周还没有说完的那件事。',
'于是她在一张纸上写下几行字，托人把消息带去。',
'街道很长，送信的人却走得比想象中快。',
'他们约好在咖啡馆见面。',
'有人从公园出发，也有人放下手上的书，从图书馆出来。',
'傍晚的钟声传到街尾，路上行人的影子越来越长。',
'店主又往窗边添了一把椅子，还准备了一壶热咖啡。',
'灯光落在木桌上，远远看去，像一颗小小的星。']
def leaf(a,t):
    show=fade(t,48.087,49.442,.219,.142)
    if show<=0:return
    arrive=ease(48.005,48.342,t)
    target=ease(48.337,48.829,t)
    o=vec(1297,496+31*(1.-arrive))
    a.text('小镇来信',1294,170,37,ink,'sc',.5,show,8)
    for j in [0,1,2,3,4,5,6,8,9,10,11,7]:
        row=paragraphs[j]
        y=o[1]+(j-5.5)*46
        active=j==7
        if active:
            take=ease(48.452,48.869,t)
            x=970.-77*take
            y=y+22*take
            if take:
                a.rect(1271,y+5,793,53+33*take,sepia,show*.21*take,1)
                a.rect(1272,y,795,57+32*take,P,show*take,1)
            mark=557*target+165*take
            a.rect(x+mark*.5,y+3,mark,29+28*take,(1.02,.637,.299),show*.76,1.)
            a.text(row,x+76*take,y,24+23*take,ink,'sc',alpha=show,track=2.4*take)
        else:
            a.text(row,970,y,22,ink,'sc',alpha=show*(.87-.56*target),track=.74,mw=647)
    h=248+320*ease(48.101,48.522,t)
    a.line(953,h,1642,h,carmine,2.,show*(1-ease(48.448,48.556,t)))
    a.text('7',1594,808,24,sepia,'en',.5,show)
def village(a,t):
    f=ease(49.245,49.989,t)
    if f<=0:return
    j=np.arange(25,dtype='f')
    xt=j%5-2;yt=j//5-2
    rng=np.random.default_rng(25)
    k=rng.random((3,25))
    position=vec(xt*204.+19.*np.sin(yt*3.9),yt*196.+9*np.cos(xt*4.5),0.)
    pose=rx(1.03-.018*(t-50.))@rz(-.64+.092*(t-50.))
    c=vec(987,477,-92+94*(t-50.))
    g=np.clip((t-49.277-.183*k[0])/.458,0.,1.)
    g=g*g*(3.-2.*g)
    p=vec(1248,596)+g[:,None]*(position@pose.T+c-vec(1248,596))
    p[:,1]-=np.sin(g*pi)*(117+155*k[2])
    # The windows stay in place as the roofs around them become visible.
    # Isometric town coordinates are shared with the following section.
    build=np.clip((t-49.63-.162*k[1])/.33,0.,1.)
    build=build*build*(3.-2.*build)
    ax,ay,az=pose.T
    ww=66.+24*k[1];hh=34.+22*k[0];dd=50.+21*k[2]
    house=p-ay*dd[:,None]*.5
    def face(loc,u,v,color,weight=1.):
        a.many(loc,u,v,color,weight*build)
    face(house-az*hh[:,None]*.5,ax*ww[:,None]*1.42,ay*dd[:,None]*1.45,(.031,.029,.028))
    face(p,ax*ww[:,None],az*hh[:,None],(.285,.179,.098))
    face(house-ax*.5*ww[:,None],ay*dd[:,None],az*hh[:,None],(.123,.09,.069))
    face(p-az*hh[:,None]*.192,ax*15.,az*hh[:,None]*.621,(.108,.066,.031))
    face(p-az*hh[:,None]*.079,ax*6.,az*9.,GOLD)
    face(house-ax*.501*ww[:,None],ay*10.,az*11.,GOLD,.62)
    for side in (-1,1):
        v=ay*side*dd[:,None]*.57-az*dd[:,None]*.356
        roof=house+az*(hh[:,None]*.5+dd[:,None]*.347)+v*.5
        material=np.array((.514,.227,.078) if side==1 else (.185,.106,.074))
        face(roof,ax*ww[:,None]*1.2,v,material*(.67+.521*k[0,:,None]))
        for m in [-.3,-.1,.1,.3]:
            face(roof+v*m,ax*ww[:,None]*1.2,v*.023,(.22,.088,.023),.64)
        face(roof+v*.5,ax*ww[:,None]*1.19,az*2.3,(.881,.475,.193),.82)
    chimney=house+ax*ww[:,None]*.31+az*(hh[:,None]*.5+dd[:,None]*.417)
    face(chimney,ax*9.,az*22.,(.246,.159,.094))
    face(chimney+az*11.,ax*12.,ay*10.,(.61,.333,.131))
    for step in (-.31,.31):
        frame=p+ax*step*ww[:,None]
        face(frame,ax*11.,az*15.,(.074,.047,.033))
        face(frame,ax*8.,az*12.,GOLD,.9)
        face(frame,ax*1.4,az*12.,ink)
    a.sparks(p,147.+k[0]*52,EM,f*(.68-.39*build))
    a.sparks(p,50.+k[0]*21,GOLD,f*.81)
    a.sparks(p,7.+5.*k[1],P,f,1)
    a.sparks(p,4.6,EM,f,1)
def upper(a,t):
    if t<=44.408:return
    f=fade(t,44.516,48.228,.253,.315)
    if f>0:
        quote=quotes[2][4]
        # The line breaks follow the pauses in Vinge's quotation.
        br=[0,quote.index('拥有')+2,quote.index('；')+1,len(quote)]
        for j,(lo,hi) in enumerate(zip(br,br[1:])):
            a.words(quote[lo:hi],96,109+j*59,37,44.467+.083*j,t,ink,'sc',f,1.1,.234,.008,8)
        a.text(quotes[2][6],99,298,27,carmine,'it',alpha=f*ease(44.81,45.203,t),track=.66)
    f=fade(t,44.527,47.884,.324,.22)
    if f>0:
        a.words('GPT-4',92,523,116,44.544,t,ink,'en',f,-2.6)
        a.words('模拟美国律师资格考试',99,655,39,44.778,t,carmine,'sc',fade(t,44.754,46.518),1.54,.243,.014)
        a.words('读懂手绘草图',99,655,44,46.475,t,carmine,'sc',fade(t,46.45,47.86),2.)
    g=fade(t,47.806,49.644,.298,.29)
    if g>0:
        a.image('claude',159,500,119,119,(.813,.296,.138),g,rot=rz(.38*(1.-g)))
        a.words('Claude',244,498,107,47.794,t,ink,'en',g,-2.4,.208,.023)
        a.words('从长文里找出一句话',97,643,43,47.949,t,carmine,'sc',g,1.44,.267,.013)
        a.words('他们约在哪里见面？',98,259,51,48.114,t,ink,'sc',g,1.65,.277,.016)

def draw(a,t):
    if t<44.344:return
    upper(a,t)
    if t<46.624:dial_score(a,t)
    if 46.401<t<48.31:pencil(a,t)
    if t>47.79:leaf(a,t)
    if t>49.24:village(a,t)
