"""The nib at the end of Passage really writes. All tips and strokes are
sampled in the same 1920 × 1080 film gate, including between shutter samples."""
import numpy as np
import math
from engine.core import vec
from .deliberation import P, N, EM, V, GOLD, ease

pi=math.pi
SEPIA=(.344,.212,.124)
BROWN=(.452,.227,.088)
INK=(.102,.085,.079)

def spline(points):
    p=np.array(points,float)
    z=np.vstack((p[0],p,p[-1]))
    a,b,c,d=[z[j:j+len(p)-1,None,:] for j in range(4)]
    u=np.arange(20)[None,:,None]/20.
    knots=(b+.5*u*(c-a+u*(2*a-5*b+4*c-d+u*(3*(b-c)+d-a)))).reshape(-1,2)
    return np.vstack((knots,p[-1]))

def trail(xy,width,seed):
    arc=np.r_[0,np.linalg.norm(np.diff(xy,axis=0),axis=1).cumsum()]
    h=np.linspace(0.,arc[-1],max(6,int(arc[-1]/3)))
    t=h/h[-1]
    x,y=[np.interp(h,arc,j) for j in xy.T]
    k=np.sin(pi*t)
    angle=np.arctan2(np.gradient(y),np.gradient(x))
    w=width*(.72+.29*np.sin(angle+.53)**2+.085*np.cos(11*t+seed))*(.64+.4*k**.45)
    return vec(x+.51*k*np.sin(.119*h+seed),y+.66*k*np.sin(.082*h+seed)),w

def draw(a,p,w,u,c,alpha=1.):
    # An exact partial last segment prevents stepping/strobing at small speeds.
    f=(len(p)-1)*min(1.,max(0.,u))
    k=min(len(p)-2,int(f))
    head=p[k]+(p[k+1]-p[k])*(f-k)
    if alpha>0. and u>0.:
        if k:
            a.lines(p[:k],p[1:k+1],c,w[:k],alpha)
            a.sparks(p[:k+1],w[:k+1],c,alpha,1)
        if f-k>.005:a.line(*p[k,:2],*head[:2],c,w[k],alpha)
        a.disc(*head[:2],w[k]*.51,c,alpha)
    return head[:2]

# Each digit has its own pressure and order of strokes.
DIGIT={
'1':[[(.05,.25),(.35,.06),(.45,.04),(.38,.72),(.36,1.)]],
'8':[[(.54,.05),(.35,.0),(.09,.11),(.11,.29),(.56,.61),(.62,.81),(.48,.97),(.18,.99),(.03,.85),(.1,.65),(.5,.30),(.58,.13),(.43,.02)]],
'0':[[(.48,.07),(.31,.018),(.1,.2),(.024,.58),(.09,.9),(.26,1.),(.48,.91),(.62,.58),(.62,.23),(.49,.04),(.29,.08)]],
'2':[[(0,.25),(.16,.06),(.39,.004),(.58,.13),(.57,.36),(.31,.7),(.02,.98),(.3,.94),(.66,.96)]],
'4':[[(.4,-.01),(.02,.54),(.017,.637),(.705,.59)],[(.56,.24),(.5,1.015)]],
'+':[[(.0,.46),(.59,.44)],[(.33,.16),(.27,.78)]],
'=':[[(.0,.37),(.55,.34)],[(.0,.58),(.55,.55)]]}

def compile_script():
    strokes=[]
    def stroke(lo,hi,points,width=6.,co=INK):
        p,w=trail(spline(points),width,lo)
        strokes.append((lo,hi,p,w,co))
    def number(txt,x,y,h,lo,hi):
        tick=(hi-lo)/sum(len(DIGIT[ch]) for ch in txt)
        for ch in txt:
            for arr in DIGIT[ch]:
                stroke(lo,lo+.78*tick,[(x+h*(u+.098*(1-v)),y+h*v) for u,v in arr],h*.089)
                lo+=tick
            x+=h*.84
    # First tangent continues the arc from the last gate of the labyrinth.
    stroke(90.38,91.477,[(885,271),(864,259),(852,236),(872,217),(921,226),
        (1025,272),(1114,257),(1163,207),(1154,171),(1115,179),(1128,223),
        (1223,264),(1300,244),(1392,186),(1425,207),(1383,258),(1413,270),(1518,265)],6.9)
    stroke(91.54,91.778,[(1510,254),(1520,264),(1507,278)],6.)
    number('180',1044,375,88,91.96,92.48)
    number('+',1300,380,86,92.63,92.865)
    number('24',1414,375,88,92.91,93.326)
    number('=',946,610,96,93.45,93.635)
    number('204',1124,595,112,93.73,94.51)
    return strokes
RUN=compile_script()
angle=np.linspace(-1.11,2*math.pi-1.01,390)
turn=np.linspace(0.,1.,390)
wave=3*np.cos(3*angle)+2.2*np.sin(5*angle)+6.*turn
width=(6.+2.1*np.cos(2.*angle+.43))*(.45+.55*np.sin(turn*pi)**.29)

def sketch(a,t,f):
    # Route starts at the doorstep and ends at the saucer.
    d=lambda x:ease(x,x+.27,t)*f
    def outline(x,y,pts,b,w=3.,tone=SEPIA):
        q=np.array(pts)
        a.path(vec(x+q[:,0],y+q[:,1]),tone,w,b)
    b=d(90.67)
    outline(793,270,[(-42,-34),(-.5,-70),(44,-34)],b,4.)
    outline(793,270,[(-31,-40),(-31,0),(-7,0),(-7,-26),(9,-26),(9,0),(32,0),(32,-43)],b,4.)
    a.line(746,272,875,272,SEPIA,2.5,b)
    a.disc(885,271,10.,V,d(90.4))
    a.ring(885,271,16.,V,2,d(90.5))
    for j,(x,y,r) in enumerate([(994,224,21),(1022,229,15),(1280,198,15),(1311,187,25),(1342,183,11)]):
        g=d(90.842+.083*j)
        outline(x,y,[(-r*.66,0),(0,-2*r),(r*.66,0),(-r*.66,0)],g,2.6)
        a.line(x,y-.8*r,x,y+.52*r,SEPIA,2.7,g)
        a.line(x-.8*r,y+.58*r,x+.8*r,y+.58*r,SEPIA,1.6,g)
    x,y=1617,212
    g=d(91.361)
    a.ring(x+48,y+16,22,INK,4,g)
    a.path(vec(x+54*np.cos(np.linspace(0,pi,60)),y+52*np.sin(np.linspace(0,pi,60))),INK,4,g)
    for h,r in [(0,54),(58,75)]:
        v=np.linspace(0,2*pi,98)
        a.path(vec(x+r*np.cos(v),y+h+8*np.sin(v)),INK,3.5,g)
    for j in (-1,0,1):
        v=np.linspace(0.,1.,22)
        a.path(vec(x+21*j+5*np.sin(v*6-t*4+j),y-17-(39.-9*abs(j))*v),BROWN,3.5,g*(1.-v[:-1]**3))
    for x,s,h in [(1156,'步行 9 公里  ·  时速 3 公里',90.94),(1618,'停留 24 分钟',91.62)]:
        a.text(s,x,321,32,INK,'grotesk',.5,d(h),1.45)
    for x,h in [(1152,92.224),(1492,93.12),(1511,94.071)]:
        a.text('分钟',x,497 if h<94 else 651,31,SEPIA,'grotesk',.5,d(h),2.7)
    a.line(886,536,886+746*ease(93.081,93.53,t),536,SEPIA,1.65,d(93.09)*.74)
    a.text('2024  AIME  I',811,814,28,SEPIA,'mono',alpha=d(91.5))
    a.line(1067,813,1632,813,BROWN,1.35,.59*d(91.531))
    a.text('第 1 题',1653,812,26,SEPIA,'grotesk',alpha=d(91.71))

def write(a,t):
    f=1.-ease(95.438,95.803,t)
    sketch(a,t,f)
    z=1.-ease(6.79,7.124,7.097+.443*(t-5419/60))
    pen=np.array([885+647*z,271-158*z])
    if t<90.78:
        a.flare(885,271,162.,GOLD,math.exp(-((t-90.393)/.088)**2))
        a.disc(885,271,6.7*ease(90.359,90.51,t),INK,ease(90.355,90.459,t))
    last=90.38
    for lo,hi,p,w,c in RUN:
        if t<lo:
            v=ease(last,lo,t) if lo>last else 0.
            pen+=(p[0,:2]-pen)*v
            pen[1]-=min(27.,.214*np.linalg.norm(pen-p[0,:2]))*math.sin(v*pi)
            break
        h=(t-lo)/(hi-lo)
        pen=draw(a,p,w,.72*h+.28*ease(0.,1.,h),c,f)
        last=hi
    if t>=last and last==RUN[-1][1]:
        # Off-axis handwritten loop progressively takes the exact die diameter.
        k=ease(95.436,96.031,t)
        x=1264.+(184.+110*k+(1-k)*wave)*np.cos(angle)
        y=651.-207*k+(101.+193*k+(1-k)*wave)*np.sin(angle)
        circle=vec(x,y)
        elapsed=ease(94.621,95.125,t)
        tip=draw(a,circle,width*(1-.63*k),elapsed,tuple((1-k)*u+k*v for u,v in zip(INK,BROWN)),1.-ease(95.902,96.23,t))
        pen=pen+(tip-pen)*ease(last,94.621,t)
        off=ease(95.115,95.476,t)
        pen[0]+=728.*off
        pen[1]-=238.*off
        a.ring(1264,444,303,SEPIA,1.5,k*f,arc=math.tau*ease(95.38,95.939,t),start=-1.11)
    if t<95.49:
        a.flush()
        nib=a.journal.pen
        nib.program['aa']=a.aa
        nib.program['pose']=(*pen,-.653-.187*z-.044*math.sin((t-90.38)*24.)*math.exp(-((t-90.473)/.102)**2)*ease(90.315,90.401,t)+.162*math.sin((t-90.38)*2.23)*ease(90.381,90.8,t),1.)
        nib.render(vertices=3)

def results(a,t):
    f=1.-ease(95.447,95.871,t)
    a.words('AIME',90,185,144,90.526,t,N,'en',f,-3.8,.31,.052,22)
    a.words('2024',99,315,60,90.788,t,V,'contrast',f,1.7,.255,.038,13)
    a.words('数学竞赛',295,312,42,90.92,t,N,'headline',f,1.21,.271,.035)
    a.text('平均答对比例',103,408,29,SEPIA,'grotesk',alpha=f*ease(91.04,91.3,t),track=2.8)
    for j,(title,pct,lo) in enumerate([('GPT-4o',12,91.26),('o1  单次作答',74,91.986),('o1  共识投票',83,92.88)]):
        y=482+j*125
        k=ease(lo,lo+.473,t)
        b=f*ease(lo,lo+.232,t)
        if b<=0:continue
        tone=[SEPIA,N,V][j]
        a.text(title,102,y,37,tone,'headline',alpha=b,track=.48)
        a.text(str(pct),489,y-12+12*(1-k),84,tone,'contrast',1,b)
        a.text('%',499,y+2,36,tone,'en',alpha=b)
        a.rect(331,y+50,456,2,SEPIA,b*.31)
        a.rect(103+228*k*pct/100,y+49,456*k*pct/100,6,tone,b)
    a.text('OpenAI 研究版 o1，64 次作答取众数',102,852,24,SEPIA,'grotesk',alpha=f*ease(93.141,93.472,t))
