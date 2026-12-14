"""Abbreviated desktop choreography using the band's existing rehearsal."""
from .deliberation import *
from .workspace import avatar


WHITE=(.992,.978,.948)
DARK=(.129,.114,.104)
STONE=(.36,.342,.328)
HAZE=(.824,.804,.778)
SAGE=(.128,.392,.297)
TERRA=(.823,.273,.112)
CHERRY=(.72,.179,.053)

def shadow(a,x,y,w,h,r,g):
    for i in range(6):
        a.rect(x,y+14,w+9*(i+1),h+9*(i+1),(0.,0.,0.),.126*g,r+4*i)
    a.rect(x,y,w+3,h+3,WHITE,g*.82,r)
    a.rect(x,y,w,h,WHITE,g,r)

def traffic(a,x,y,f):
    for j,c in enumerate([(.987,.379,.323),(.928,.686,.237),(.279,.689,.309)]):
        a.disc(x+29*j,y,9,c,f)

def sheet(a,t):
    g=ease(101.355,101.823,t)
    x=632-139*(1-g)-12*ease(103.78,104.68,t)
    y=106+76*(1-g)
    shadow(a,x+487,y+244,974,488,17,g)
    a.rect(x+487,y+33,974,66,SAGE,g,16)
    a.rect(x+487,y+57,974,22,SAGE,g)
    traffic(a,x+37,y+33,g)
    a.text('乐队排练表',x+487,y+31,33,WHITE,'headline',.5,g,1.)
    for i in range(3):a.disc(x+902+15*i,y+34,3.4,WHITE,g)
    h=ease(103.121,103.285,t)
    a.text('D4' if h>.5 else 'A1',x+66,y+97,28,DARK,'mono',.5,g)
    a.line(x+123,y+78,x+123,y+116,HAZE,1.8,g)
    a.text('fx',x+153,y+95,35,STONE,'it',alpha=g)
    a.text('20:00' if h>.5 else '日期',x+231,y+95,28,DARK,'grotesk',alpha=g)
    a.rect(x+487,y+148,974,42,(.895,.899,.867),g)
    a.rect(x+34,y+310,65,327,(.895,.899,.867),g)
    for j,xx in enumerate([68,292,511,721]):
        a.line(x+xx,y+126,x+xx,y+487,HAZE,1.5,g)
        a.text('ABCD'[j],x+[180,400,614,846][j],y+147,24,STONE,'mono',.5,g)
    for j,row in enumerate([['日期','负责人','地点','开始时间'],['周三','阿哲','一号棚','18:00'],['周四','小满','二号棚','19:00'],['周五','小满','三号棚','20:00'],['周六','阿哲','一号棚','14:00']]):
        yy=y+201+63*j
        a.line(x,yy-32,x+974,yy-32,HAZE,1.45,g)
        a.text(str(j+1),x+34,yy,25,STONE,'mono',.5,g)
        for k,label in enumerate(row):
            xx=x+[180,400,614,846][k]
            if j and k==1:
                avatar(a,xx-56,yy,0 if label=='阿哲' else 1,41,g)
                xx+=20
            a.text(label,xx,yy,31 if not j else 34,DARK if j else STONE,'headline' if not j else 'mono' if k==3 else 'grotesk',.5,g)
    if h>0:
        a.rect(x+520,y+390,902,60,(.36,.789,.557),.19*h)
        a.rect(x+846,y+390,247,61,SAGE,.12*h)
        for u in (-1,1):
            a.line(x+846+u*124,y+358,x+846+u*124,y+422,SAGE,4.,h)
            a.line(x+721,y+390+u*32,x+970,y+390+u*32,SAGE,4.,h)
        a.rect(x+970,y+422,11,11,SAGE,h)
        s=ease(103.326,103.518,t)*(1-ease(104.19,104.501,t))
        a.rect(x+128,y+558,251,61,DARK,.95*s,13)
        a.text('已复制  20:00',x+128,y+556,30,WHITE,'grotesk',.5,s)
    # Brief scan of the same row that the editor's cursor is about to select.
    v=ease(102.341,103.166,t)
    a.rect(x+70+447*v,y+390,894*v,59,(1.,.681,.256),.34*math.sin(pi*v))
    a.line(x+70+894*v,y+359,x+70+894*v,y+420,EM,3.6,math.sin(pi*v))

def appointment(a,t):
    f=ease(103.448,104.104,t)
    if not f:return
    x,y=961+115*(1-f),544+97*(1-f)
    h=ease(104.392,104.516,t)
    done=ease(106.156,106.429,t)
    shadow(a,x+391,y+178,782,356,21,f)
    a.rect(x+391,y+38,782,76,(.919,.903,.876),f,19)
    a.rect(x+391,y+66,782,27,(.919,.903,.876),f)
    traffic(a,x+36,y+38,f)
    a.text('日历',x+389,y+37,30,DARK,'headline',.5,f,3.)
    a.rect(x+80,y+174,94,108,TERRA,f,12)
    a.rect(x+80,y+189,88,72,WHITE,f,8)
    a.text('周五',x+80,y+136,22,WHITE,'headline',.5,f)
    a.text('25',x+80,y+188,49,CHERRY,'headline',.5,f)
    a.text('乐队排练',x+163,y+139,39,DARK,'headline',alpha=f,track=1.1)
    a.text('10 月 25 日   ·   三号棚',x+163,y+206,29,STONE,'grotesk',alpha=f)
    a.line(x+481,y+115,x+481,y+227,HAZE,1.75,f)
    a.text('开始时间',x+522,y+123,26,STONE,'grotesk',alpha=f)
    a.rect(x+631,y+191,221,73,HAZE,f,10)
    a.rect(x+631,y+191,221,73,TERRA,h,10)
    a.rect(x+631,y+191,214,66,WHITE,f,7)
    n=sum(t>at for at in (104.781,104.944,105.052,105.224,105.359))
    a.text('20:00'[:n],x+558,y+190,47,DARK,'mono',alpha=f)
    a.rect(x+558+28.21*n,y+191,2.8,49,CHERRY,h*(1.-ease(105.719,105.823,t)))
    a.line(x+32,y+259,x+751,y+259,HAZE,1.6,f)
    a.image('claude',x+57,y+304,45,45,TERRA,f)
    a.text('Claude',x+95,y+303,32,DARK,'en',alpha=f)
    a.text('取消',x+467,y+306,29,STONE,'grotesk',.5,f*(1-done))
    down=math.exp(-((t-106.13)/.078)**2)
    a.rect(x+635,y+306,219-14*down,64-8*down,CHERRY,f,19)
    a.rect(x+635,y+306,219,64,SAGE,done,19)
    a.text('保存',x+635,y+305,33,WHITE,'headline',.5,f*(1-done),1.8)
    b=done
    a.line(x+556,y+304,x+568,y+317,WHITE,4,b)
    a.line(x+567,y+317,x+589,y+292,WHITE,4,b)
    a.text('已保存',x+661,y+305,31,WHITE,'headline',.5,b)
    if done:

        a.line(x+520,y+244,x+520+219*b,y+244,SAGE,3.,b)

def point(a,t):
    if t<101.366:return
    h=ease(101.382,101.832,t)
    x,y=1738.,305.
    for lo,hi,xt,yt,swing in [(101.774,102.489,1083,345,-69),(102.523,103.124,1388,494,29),
                (103.648,104.391,1543,735,-52),(104.564,104.985,1734,776,-8),
                (105.552,106.091,1581,844,18),(106.247,106.67,1718,901,-15)]:
        k=ease(lo,hi,t)
        y+=(yt-y)*k+math.sin(k*pi)*swing
        x+=(xt-x)*k
    down=0
    for tk in [103.13,104.401,106.13]:
        if abs(t-tk)<.56:
            down=math.exp(-((t-tk)/.071)**2)
            v=ease(tk,tk+.511,t)
            a.ring(x,y,10+76*v,EM,4,(1-v)*.86)
            a.flare(x,y,166.,GOLD,down*.48)
    w=(1+.65*(1-h)-.17*down)*(1.-ease(106.955,107.337,t))
    if w<=.002:return
    # Scan-convert the arrow in a single batch, with a thin ivory keyline.
    pts=np.array([(0,0),(3,59),(19,45),(31,71),(43,65),(31,40),(54,39),(0,0)])*w
    pp=vec(x+pts[:,0],y+pts[:,1])
    a.path(pp+(4.,7.,0.),N,11*w,h*.38)
    a.path(pp,WHITE,7.*w,h)
    a.sparks(pp,7*w,WHITE,h,1)
    for j in range(7):

        p0,p1,p2=vec(x+19*w,y+31*w),pp[j],pp[j+1]

        r=np.linspace(.02,.99,75)[:,None]
        a.lines(np.broadcast_to(p0,(75,3)),p1+r*(p2-p1),DARK,1.5*w,h)
    a.line(x+19*w,y+32*w,x+37*w,y+68*w,DARK,13*w,h)
    a.line(x+4*w,y+7*w,x+21*w,y+40*w,DARK,6*w,h)
    a.path(pp,DARK,1.8*w,h)

def desktop(a,t):
    sheet(a,t)
    appointment(a,t)
    point(a,t)

def operator(a,t):
    g=1-ease(106.64,107.038,t)
    a.image('claude',149,162,89,89,(1.06,.438,.219),g*ease(101.727,102.061,t))
    a.words('Claude',217,160,69,101.821,t,P,'en',g,-1.1,.275,.041)
    a.words('Computer',92,329,100,101.974,t,P,'en',g,-2.29,.31,.035,22)
    a.words('Use',86,467,168,102.16,t,EM,'en',g,-3.41,.36,.059,31)
    a.words('让 AI 操作电脑',103,613,48,102.384,t,P,'headline',g,1.46,.296,.041,16)
    v=ease(102.825,103.354,t)
    a.line(103,690,103+447*v,690,GOLD,1.35,.55*g*v)
    a.text('OSWorld 任务成功率',103,754,29,GOLD,'grotesk',alpha=g*v)
    f=g*ease(103.38,103.835,t)
    a.text('14.9%',101,833,52,P,'contrast',alpha=f)
    a.text('增加步数后',267,841,26,GOLD,'grotesk',alpha=f*ease(103.823,104.316,t))
    a.text('22.0%',419,833,52,EM,'contrast',alpha=f*ease(104.104,104.54,t))
