"""Rebuild the launch-period UI with moving type, vector buttons and icons.
Coordinates are screen pixels on the flat sheet before the optical pass."""
from .tide import *

BLACK=(.066,.074,.089)
TEXT=(.145,.154,.177)
MUTED=(.382,.397,.426)
BORDER=(.812,.826,.86)
CLOUD=(.936,.942,.956)
LIGHT=(.985,.989,.996)
INDIGO=(.268,.385,.946)
LINK=(.069,.373,.893)
BLUE=(.128,.341,.802)
ICE=(.885,.921,.992)
PAPER=(.962,.944,.897)
GRAY=(.534,.549,.579)

def tint(a,b,k):return tuple(u+(v-u)*k for u,v in zip(a,b))
def icon(a,n,x,y,w,c,g):a.image(a.journal.icons[n],x,y,w,w,c,g)
def curve(a,x,y,pts,c,w,g):
    p=np.array(pts)
    v=vec(x+p[:,0],y+p[:,1])
    a.path(v,c,w,g)
    a.sparks(v,w,c,g,1)
def atom(a,x,y,r,c,g):
    z=np.arange(40)*math.tau/39
    for e in (-1,1):
        u,v=r*np.cos(z),r*.407*np.sin(z)
        a.path(vec(x+.7071*(u-e*v),y+.7071*(e*u+v)),c,2.85,g)
    a.disc(x,y,r*.143,c,g)
def globe(a,x,y,r,c,g):
    a.ring(x,y,r,c,2.7,g)
    a.ring(x,y,r,c,2.55,g,rot=ry(1.14))
    a.line(x-r,y,x+r,y,c,2.5,g)
def download(a,x,y,k):
    a.line(x,y-16,x,y+6,FOAM,3.3,k)
    curve(a,x,y,[(-9,-1),(0,9),(9,-1)],FOAM,3.3,k)
    curve(a,x,y,[(-15,9),(-15,17),(15,17),(15,9)],FOAM,2.7,k)

def rate_sheet(a,s):
    # Same currency, unit and direction for both prices. One light division
    # per dollar. The filled areas are unrounded prices at the original scale.
    k=1.
    if k<=0:return
    a.text('API 每百万输出词元价格',960,241,46,BLACK,'body700',.5,k,.45)
    for j,(name,model,price,lo) in enumerate([('openai','o1',60.,115.323),('deepseek','DeepSeek-R1',2.19,115.777)]):
        y=372+193*j
        tone=BLACK if not j else BLUE
        b=ease(lo,lo+.289,s)*k
        h=ease(lo,lo+.508,s)
        if not b:continue
        icon(a,name,662,y,63 if not j else 71,tone,b)
        a.text(model,719,y,41,tone,'body500',alpha=b)
        a.text(f'\u0024{price:.2f}',1286,y-4+(1-h)*11,68,tone,'body700',1,b,-1.9)
        width=642*price/60*h
        a.rect(960,y+77,642,15,BORDER,b,1.8)
        a.rect(639+width*.5,y+77,width,15,tone,b,1.8)
        ticks=639+np.arange(1,60)*642/60.
        a.lines(vec(ticks,y+69),vec(ticks,y+85),PAPER,1.55,b*.95)
    hashx=np.arange(633,1283,18)
    for y in (302,701):
        a.lines(vec(hashx,y),vec(hashx+9,y),MUTED,1.5,k*.69)
    f=ease(116.243,116.519,s)*k
    a.text('约为 o1 的',912,770,38,TEXT,'body500',1,f)
    a.text('1/27',957,766,69,BLUE,'body700',alpha=f,track=-.8)

def store_page(a,s):
    f=1.
    if not f:return
    offset=ease(118.106,118.464,s)*28
    y=228-offset
    a.text('App Store',618,y-55,32,LINK,'body500',alpha=f)
    a.text('美国区',1297,y-55,30,MUTED,'body400',1,f)
    a.text('排行榜',616,y+27,66,BLACK,'body700',alpha=f)
    a.rect(960,y+133,693,78,CLOUD,f,22)
    a.rect(789,y+133,338,68,LIGHT,f,18)
    a.text('免费 App',790,y+132,34,BLACK,'body700',.5,f)
    a.text('付费 App',1131,y+132,33,MUTED,'body500',.5,f)
    for j,(mark,title,line,tone) in enumerate([('deepseek','DeepSeek','AI Assistant',INDIGO),('openai','ChatGPT','OpenAI',BLACK)]):
        yy=y+303+190*j
        h=ease(117.432,117.812,s)
        yy+=(-1 if j else 1)*(1-h)*84.
        g=f*(ease(117.546,117.794,s) if j else 1.)
        a.rect(690,yy,140,140,BORDER,g,33.)
        a.rect(690,yy,137,137,LIGHT,g,32.)
        icon(a,mark,690,yy,115 if not j else 97,tone,g)
        a.text(str(j+1),792,yy-25,43,BLACK,'body700',alpha=g)
        a.text(title,851,yy-26,44,BLACK,'body700',alpha=g,mw=291)
        a.text(line,852,yy+32,33,MUTED,'body400',alpha=g)
        a.line(797,yy+95,1301,yy+95,BORDER,1.55,g*.84)
        tap=math.exp(-((s-118.085)/.061)**2) if j==0 else 0.
        a.rect(1239,yy,134-14*tap,64-4*tap,tint(CLOUD,LINK,tap),g,34)
        a.text('获取',1239,yy-1,33,tint(LINK,LIGHT,tap),'body700',.5,g)

def navigation(a,s,f):
    a.line(590,173,631,173,BLACK,4.1,f)
    a.line(590,192,619,192,BLACK,4.1,f)
    a.text('新对话',960,182,37,BLACK,'body500',.5,f)
    a.ring(1302,182,22.,TEXT,3.57,f,arc=5.59,start=2.735)
    curve(a,1302,182,[(-20,9),(-23,21),(-10,19)],TEXT,3.6,f)
    a.line(1292,182,1312,182,TEXT,3.3,f)
    a.line(1302,172,1302,192,TEXT,3.3,f)

def composer(a,s,f):

    sent=ease(119.333,119.54,s)
    # The text itself travels up into the outgoing bubble during send.
    y=622+87*sent
    a.rect(960,y,770,101,CLOUD,f,51)
    msg='如何过好这一生？'
    n=3+sum(s>q for q in (118.503,118.646,118.749,118.917,119.055))
    if sent<=0:
        x=609
        a.text(msg[:n],x,y,43,BLACK,'body500',alpha=f)
        a.rect(x+43*n+4,y,3.,48,LINK,f*(1.-sent))
    a.text('给 DeepSeek 发送消息',609,y,35,MUTED,'body400',alpha=f*sent)
    button=ease(118.355,118.588,s)
    z=tint(TEXT,BLUE,button)
    y+=119
    a.rect(711,y,275,70,tint(CLOUD,ICE,button),f,35.)
    atom(a,614,y,21.,z,f)
    a.text('深度思考 (R1)',647,y-1,31,z,'body500',alpha=f)
    a.rect(965,y,216,70,CLOUD,f,35.)
    globe(a,897,y,17.4,BLACK,f)
    a.text('联网搜索',929,y-1,30,BLACK,'body500',alpha=f)
    a.line(1164,y,1201,y,BLACK,4.,f)
    a.line(1182,y-19,1182,y+19,BLACK,4.,f)
    press=math.exp(-((s-119.344)/.052)**2)
    a.disc(1300,y,36.-4.5*press,tint(LINK,(.631,.744,.953),sent),f)
    a.line(1300,y+17,1300,y-14,LIGHT,4.,f)
    curve(a,1300,y,[(-14,-2),(0,-16),(14,-2)],LIGHT,4.,f)
    if .001<button<.999:a.ring(614,y,26+58*button,LINK,3.,(1-button)*f*.69)

def actions(a,s,f):
    x,y=710,665
    for i in (0,1):
        xx,yy=x-6+11*i,y-6+11*i
        a.rect(xx,yy,31,34,GRAY,f,7)
        a.rect(xx,yy,25,28,LIGHT,f,5)
    tap=ease(121.559,121.839,s)
    x=793
    a.disc(x,y,37,ICE,math.sin(pi*tap)*f)
    a.ring(x,y,30.+27.*tap,BLUE,2.34,.57*f*sin(pi*tap))
    for i in (0,pi):
        ang=i-1.1+tap*3.65
        tone=tint(GRAY,BLUE,sin(pi*tap))
        a.ring(x,y,18,tone,3.3,f,start=ang,arc=2.38)
        v=ang+2.38
        p=vec([11.,18.,23.],[-4.,1.,-6.])@rz(v).T
        a.path(p+vec(x,y),tone,3.4,f)
    for j,k in enumerate([1,-1]):
        g=np.array([(-16,-2),(-16,15),(-9,17),(11,17),(17,3),(16,-4),(6,-5),(6,-15),(3,-20),(-1,-20),(-3,-13),(-11,-4),(-16,-3)])
        g[:,1]*=k
        curve(a,879+j*84,y,g,GRAY,3.05,f)
        a.line(870+j*84,y-2*k,870+j*84,y+15*k,GRAY,3.1,f)

def chat(a,s):
    f=1.
    if f<=0:return
    navigation(a,s,f)
    sent=ease(119.333,119.54,s)
    intro=f*(1-ease(119.22,119.361,s))
    if intro:
        icon(a,'deepseek',960,334,122,INDIGO,intro)
        a.text('你好，我是 DeepSeek。',960,453,43,BLACK,'body700',.5,intro)
    # The sending message lifts out of the field. Keep the composer
    # behind it so that the first frames of motion remain legible.
    if s<119.789:composer(a,s,f*(1.-ease(119.533,119.774,s)))
    if sent>0:
        x=781+306*sent
        y=622-306*sent
        a.rect(x,y+2,411.+57.*sent,99.+6.*sent,ICE,sent,39)
        a.text('如何过好这一生？',x,y,43+2*sent,BLACK,'body500',.5,f)
        a.ring(623,454,42,(.789,.84,.979),2.1,sent)
        icon(a,'deepseek',623,454,56,INDIGO,sent)
        busy=ease(119.763,119.829,s)
        if s<119.783:
            a.disc(711,454,10.+3.*sin((s-119.4)*21.),LINK,sent*(1.-ease(119.746,119.783,s)))
        if busy>0.:
            a.rect(941,454,509,81,CLOUD,busy,19)
            atom(a,733,454,16.,TEXT,busy)
            a.text('已深度思考（用时 0 秒）',769,454,32,TEXT,'body500',alpha=busy,track=.12)
            curve(a,1154,454,[(-9,4),(0,-5),(9,4)],TEXT,3.6,busy)
            a.text('服务器繁忙，请稍后再试。',685,570,44,BLACK,'body500',alpha=busy)
            actions(a,s,busy)

def printed(a,s,index):
    if index==0 and s<117.536:rate_sheet(a,s)
    if index==1 and 117.18<=s<118.459:store_page(a,s)
    if index==0 and s>=118.126:chat(a,s)
