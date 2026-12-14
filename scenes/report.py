"""A percentile scale turns into a pencil sketch, then a functioning joke page."""
from .reels import *
from .paperwork import dial_score,ink,sepia,carmine,quotes,polyline
from functools import lru_cache
from math import pi,sin,cos

@lru_cache(None)
def draft():
    paths=[
      [(994,244),(1598,244),(1598,744),(994,744),(994,244)],
      [(991,312),(1599,312)],
      [(1174,585),(1415,585),(1415,659),(1174,659),(1174,585)],
      [(1081,433),(1511,433)],
      [(1419,598),(1481,569),(1462,573)],[(1480,569),(1472,587)]]
    for i in range(3):
        paths.append([(1033+i*26+7*cos(u),277+7*sin(u)) for u in np.linspace(0,2*pi,19)])
    for i in range(25):
        x=1173+i*10
        paths.append([(x,664),(x-7,671)])
    rng=np.random.default_rng(314)
    pairs=[]
    for j,points in enumerate(paths):
        s=polyline(points)
        d=s+rng.normal(0,.85,s.shape)+np.sin(s*.063+1.4*j)*1.27
        pairs.append((vec(d[:,0],d[:,1]),vec(s[:,0],s[:,1])))
    return pairs

def sketch(a,t):
    if t<41.426:return
    show=fade(t,41.426,44.043,.237,.177)
    if show<=0:return
    deploy=ease(42.245,42.575,t)
    work=show*deploy
    paper=show*(1-deploy)
    cx=1296
    turn=-.033*(1.-deploy)
    center=vec(cx,495)
    if paper:
        for j,(p,q) in enumerate(draft()):
            delay=.059*min(j,6)+.004*j
            draw=ease(41.431+delay,41.63+delay,t)
            if draw<=0:continue
            points=((1.-deploy)*p+deploy*q-center)@rz(turn).T+center
            marks=points[:max(2,int(len(p)*draw))]
            c=ink if j<3 or 6<=j<=8 else carmine
            a.path(marks,c,3.31,paper*.8)
            a.path(marks+vec(1.1,1.72),c,1.26,paper*.63)
        a.text('笑话网站',cx,388,72,ink,'kai',.5,paper*ease(41.39,41.62,t),8,rot=rz(turn))
        a.text('电脑为什么怕冷？',cx,504,41,sepia,'kai',.5,paper*ease(41.49,41.76,t),1.5,rot=rz(turn))
        a.text('看答案',cx,619,38,carmine,'kai',.5,paper*ease(41.599,41.794,t),4,rot=rz(turn))
        a.text('手绘草图',cx,170,33,sepia,'kai',.5,paper,4)
    if not work:return
    cloud=(.937,.906,.843)
    blue=(.106,.092,.071)
    for j in range(9):
        a.rect(cx+8,509,621+4*j,513+4*j,ink,.056*work*(1.-j*.1),24+2*j)
    a.rect(cx+3,501,618,507,sepia,.371*work,23)
    a.rect(cx+1,497,616,505,GOLD,.818*work,19)
    a.rect(cx,495,612,501,blue,work*deploy**4,19)
    a.rect(cx,495,609,497,cloud,work,18)
    a.line(992,309,1599,309,sepia,1.,work*.47)
    for j,c in enumerate((carmine,sepia,ink)):
        a.disc(1033+j*26,278,6.92,c,work)
    a.rect(1301,278,302,36,(.856,.815,.761),work,11)
    a.text('My Joke Website',1301,277,21,ink,'mono',.5,work)
    a.text('笑话网站',cx,395,61,blue,'display',.5,work,4.4)
    a.text('电脑为什么怕冷？',cx+7,505,42,blue,'sans',.5,work)
    button=1.-ease(42.883,43.057,t)
    press=math.exp(-((t-42.864)/.059)**2)
    if button>0:
        a.rect(cx,618+4*press,235-18*press,81-8*press,carmine,work*button,40)
        a.text('看答案',cx,616+4*press,35,cloud,'sans',.5,work*button,3.)
    if t>=42.856:
        pulse=ease(42.856,43.253,t)
        a.ring(1379,636,11+93*pulse,carmine,3.2,show*(1.-pulse))
        a.words('因为它开了太多窗口。',1080,622,43,42.896,t,carmine,'sc',show,1.54,.147,.012,19)
    a.text('运行网页',cx,170,30,sepia,'sc',.5,work,3.)
    v=ease(42.366,42.819,t)
    mouse=work*(1-ease(42.875,43.011,t))
    x=1531-152*v;y=729-93*v
    line=vec(np.array([0,0,14,25,34,24,44,0]),np.array([0,54,41,63,59,37,37,0]))*.8+vec(x,y)
    a.path(line,cloud,8,mouse)
    a.path(line,blue,4.82,mouse)

def draw(a,t):
    local=44.328+(t-38.5859)*.753
    if t<41.674:dial_score(a,local)
    f=fade(t,38.59,44.238,.185,.237)
    if f:
        quote=quotes[2][4]
        br=[0,quote.index('拥有')+2,quote.index('；')+1,len(quote)]
        faded=f*(1.-ease(43.816,44.13,t))
        for j,(lo,hi) in enumerate(zip(br,br[1:])):
            a.words(quote[lo:hi],101,112+j*35,20,38.585+.021*j,t,ink,'sc',faded,1.1,.132,.004,8)
        credit=faded*ease(38.71,38.96,t)
        a.text('Vernor Vinge',101,232,18,carmine,'it',alpha=credit,track=.66)
        a.text('1993 年的预测',254,232,18,carmine,'sc',alpha=credit)
        entrance=ease(41.22,41.77,t)
        # The earlier result stays readable while the percentile needle turns.
        a.words('GPT-4',92,458-90*entrance,169,40.03,t,ink,'en',f,-2.6,.175,.009)
        a.words('模拟美国律师资格考试',99,603,20,39.111,t,carmine,'sc',fade(t,39.109,41.342),1.54,.243,.014)
        a.text('GPT-3.5  约第 10 百分位',99,661,20,sepia,'body500',alpha=fade(t,39.14,41.348,.15,.147))
        a.words('由手绘草图生成网页',99,523,20,41.329,t,carmine,'sc',fade(t,41.329,44.161),2.,.241,.014)
    sketch(a,t)
