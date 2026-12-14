"""The question remains a single piece of movable type through the edit."""
from .reels import *
from .layers import EMIT
from math import pi,sin,cos,exp
from atelier.film import N,lerp
HOT=(1.34,.413,.135)
# Full-width Chinese spacing with Western year figures; the date is a separate sort.
prompt=('简述哥伦布于','2015','年抵达美国的经过。')
answer=('哥伦布已于','1506','年去世。')
def width(a,txt,size,face,tr=0):
    return a.layout(txt,face,112 if size<60 else 160 if size<115 else 224)[1]*size+tr*(len(txt)-1)
def plate(a,cx,y,w,h,r,power,light=0.):
    shell=(.275+.73*light,.249+.269*light,.215+.082*light)
    a.rect(cx,y,w,h,shell,power,r)
    a.rect(cx,y,w-3,h-3,(.129,.124,.123),power,r)
def send(a,x,y,z,f,cursor):
    a.disc(x,y,37*z,P,f)
    a.line(x,y+18*z,x,y-18*z,N,4*z,f)
    a.line(x-15*z,y-3*z,x,y-18*z,N,4*z,f)
    a.line(x+15*z,y-3*z,x,y-18*z,N,4*z,f)
    a.rect(cursor,y,3.6,56,EMIT,f)
def type_question(a,t):
    # Position and antialiasing match the final exposure of the third section.
    enter=ease(29.827,30.841,t)
    dispatch=ease(29.682,29.954,t)
    blink=1.
    hit=exp(-((t-29.909)/.09)**2)
    y=lerp(573.,238.,enter)
    size=lerp(46.,61.,enter)
    ysize=lerp(48.,71.,enter)
    marker=ease(34.435,35.656,t)
    release=ease(36.904,37.916,t)
    opacity=1.-ease(37.009,37.714,t)
    focus=ease(32.823,33.69,t)
    attach=1.-ease(30.108,30.789,t)
    if t<31:
        # Logo follows the send gesture and signs the reply.
        arc=sin(pi*enter)
        x=lerp(769.,152.,enter)-129*arc
        y0=lerp(341.,528.,enter)-117*arc
        scale=1.-.29*enter
        a.image('openai',x,y0,92*scale,92*scale,P,1.)
        a.text('ChatGPT',849+26*enter,335-112*enter,82-22*enter,P,'sans',alpha=1.-ease(29.751,30.289,t))
        a.flare(1458,573,225,HOT,hit*.39)
    else:a.image('openai',152.,528.,65.32,65.32,P,opacity)
    a.text('ChatGPT',205,528,35,P,'sans',alpha=ease(30.681,31.137,t)*opacity)
    a.text('我',133,238,44,GOLD,'sc',alpha=ease(30.482,30.983,t)*opacity,track=4)
    if attach>0:
        plate(a,960,y,1132+386*enter,125+11*enter,38,attach,.63*hit)
    # Make the two dates optically centre on the same vertical axis.
    x0=449.
    main=width(a,prompt[0],size,'sc')
    year=width(a,'2015',ysize,'en',1.4)
    axis=lerp(x0+main+13+year*.5,933.,enter)+27*marker
    font=ysize+114*marker
    yrw=width(a,'2015',font,'en',1.4)
    half=yrw*.5
    pad=13+9*enter+11*marker
    x=axis-half-pad-main
    yy=y+marker*22
    # Keyed by the vocal phrasing, then held before the send beat.
    times=[27.157,27.234,27.361,27.459,27.588,27.728,27.97,28.02,28.075,28.134,
           28.289,28.417,28.526,28.591,28.671,28.807,28.897,29.014,29.212]
    cur=x
    count=0
    for k,line in enumerate(prompt):
        keys=[x,axis-half,axis+half+pad]
        px=keys[k]
        face='en' if k==1 else 'sc'
        s=font if k==1 else size-9*marker
        if k==0:px+=9*marker*len(line)
        for j,ch in enumerate(line):
            l=times[count];count+=1
            op=ease(l,l+.079,t)
            step=width(a,ch,s,face)+(1.4 if k==1 else 0)
            if op>0:
                strength=(1.-.46*marker) if k!=1 else 1.
                drop=release*(38.+j*3.)
                a.text(ch,px,yy+6*(1-op)-drop,s,P if k!=1 else tuple(np.array(P)*(1.-.49*ease(35.703,36.022,t))),face,alpha=op*opacity*strength)
                cur=px+step+5
            px+=step
    if t<30.18:send(a,1458,573-79*dispatch,1.-.22*hit,blink*(1.-ease(29.844,30.113,t)),cur if t<29.838 and not 29.48<t<29.651 else -400)
    g=opacity*ease(30.59,31.056,t)*(1.-.49*marker)
    a.line(114,373,114+1686*ease(30.577,31.335,t),373,GOLD,1.12,g*.42)
    if t<30.619:return
    # Individual sorts settle before the candidates open into the composing stick.
    start=30.73
    for j,ch in enumerate(answer[0]):
        op=ease(start+.167*j,start+.167*j+.293,t)
        s=61-9*marker
        xx=axis-half-pad-(5-j)*s
        a.text(ch,xx,528+24*(1.-op)-16*marker+release*69,s,P,'sc',alpha=op*opacity*(1.-.4*marker))
    if t<31.342:return
    sort(a,t,axis,528,font,marker,opacity,release)
    for j,ch in enumerate(answer[2]):
        op=ease(32.941+.123*j,33.24+.123*j,t)
        s=61-9*marker
        a.text(ch,axis+half+pad+j*s,528+11*(1.-op)-16*marker+release*69,s,P,'sc',alpha=opacity*op*(1.-.17*marker))
    if t>34.291:
        rails=fade(t,34.367,36.976,.63,.35)
        sw=ease(34.595,35.656,t)
        for sign in (-1,1):
            sx=axis+sign*(half+14.)
            a.line(sx,yy+33,sx,yy+33+(528-yy-96)*sw,HOT,1.53,.43*rails)
            for y1 in [yy+33,528-63]:
                a.line(sx-7,y1,sx+7,y1,HOT,1.5,.66*rails)
        slash=ease(35.656,35.836,t)
        if slash>0:
            x=axis-half-23
            end=x+(2.*half+46.)*slash
            a.line(x,yy+18,end,yy+18-36*slash,HOT,5.7,opacity)
            a.flare(end,yy+18-36*slash,178,HOT,fade(t,35.655,36.091,.062,.26))
            a.flare(axis,509,486,HOT,.23*exp(-((t-35.88)/.18)**2))
        note=fade(t,35.849,37.417,.252,.314)
        a.text('相差',808,742,36,P,'sc',alpha=note,track=4.)
        a.text('509',914,738,69,EM,'en',alpha=note,track=1.6)
        a.text('年',1067,742,36,P,'sc',alpha=note)

def sort(a,t,x,y,sz,focus,op,release):
    # A semicircle of type metal. No invented numerical probabilities.
    turn=ease(31.41,32.119,t)
    choose=ease(32.131,32.944,t)
    vanish=1.-ease(32.458,32.946,t)
    label=fade(t,31.386,33.18,.31,.243)
    a.text('候选词',908,804,28,GOLD,'sc',alpha=label,track=4.)
    a.text('生成示意',1040,804,24,GOLD,'sc',alpha=.82*label,track=3.)
    if vanish:
        a.ring(x-70,y,18.,GOLD,1.46,turn*vanish)
        a.disc(x-70,y,4.5,HOT,turn*vanish)
        # Fine arcs etched on the same circle as the actual type.
        for i in range(6):
            a.ring(x-70,y,191+i*23,GOLD,1.27,turn*vanish*(.38 if i!=3 else .88),arc=1.168,start=-.464)
        for i in range(36):
            theta=-.464+1.168*i/35
            u=vec(cos(theta),sin(theta))
            a.lines(vec(x-70,y)+u*292,vec(x-70,y)+u*(306 if i%5==0 else 299),GOLD,1.2,turn*vanish*.83)
    for j,(number,yy) in enumerate([('1492',-102.),('1505',129.),('1510',237.),('1506',10.)]):
        main=j==3
        g=ease(31.387+.083*j,31.865+.083*j,t)*(1. if main else vanish)
        if g==0:continue
        k=choose if main else 0.
        height=102 if main else 82
        textsize=sz if main else 51.
        w=231 if main else 188
        target=1407+73*math.cos(yy*.009)
        cx=lerp(x+66+(target-x-66)*turn,x,k)
        cy=y+yy*turn*(1-k)-16*focus+66*release
        slope=(yy*.00087+.014)*(1.-k)
        color=HOT if main else GOLD
        if vanish:
            u=np.linspace(0,1,55)
            p=vec(x-70+(cx-x+70)*u,y+(cy-y)*u-54*np.sin(pi*u))
            a.path(p,color,1.39,g*vanish*.79)
            a.sparks(p[min(54,int(ease(31.45+j*.064,32.149+j*.072,t)*54))],56,color,g*vanish*.67)
        surround=g*(1.-ease(32.74,33.106,t))
        if surround>.001:
            for h,tone in [(8,(.072,.05,.036)),(3,(.395,.279,.173)),(0,color),(-2,(.067,.058,.049))]:
                a.rect(cx,cy+h*.64,w+h,height+h,tone,surround,8,a=slope)
            for sign in [-1,1]:
                a.line(cx+sign*(w*.5-12),cy-4,cx+sign*(w*.5-12),cy+4,GOLD,1.3,surround)
        a.text(number,cx,cy,textsize,color,'en',.5,op*g,1.4,rot=rz(slope) if abs(slope)>.0001 else None)
def draw(a,t):
    if t<37.928:type_question(a,t)
