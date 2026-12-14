"""An exposed filament between subject-space anchors, in score-frame coordinates."""
from math import sin,cos,pi,exp
import numpy as np
from engine.core import vec,ry,rz
# Coordinates on the 1920x1080 negative. Knots are measured at the cut.
KNOTS={
936:((1460,499),(1112,356),(1264,537)),1625:((1422,454),(1169,583),(946,448)),
3005:((1088,653),(1351,610),(1265,553)),4385:((1340,572),(1246,558),(1218,388)),
5419:((1110,211),(896,268),(964,306)),6799:((1582,603),(1134,610),(934,598)),
7316:((1227,513),(1112,417),(680,467)),9558:((1399,527),(962,422),(728,400)),
10593:((1377,461),(1108,486),(1204,468)),12059:((1266,533),(1174,533),(1124,559)),
13007:((1104,538),(1089,537),(1044,535))}
CHORDS=[(61.974,62.90,304,679,-.142),(73.65,74.45,330,705,.103),
        (148.201,149.27,437,276,.108),(159.878,160.517,1402,448,-.117)]
def cubic(q):
    q=min(1,max(0,q))
    return 4*q*q*q if q<.5 else 1-4*(1-q)**3
def active(i):
    return [(k,v) for k,v in KNOTS.items() if abs(i-k)<=24], [x for x in CHORDS if x[0]-.08<=i/60<x[1]+.07]
def expose(a,t,events):
    knots,hooks=events
    for tick,points in knots:
        u=(t*60-tick+21.56)/43.12
        if not 0<u<1:continue
        power=cubic(u*5)*cubic(5*(1-u))
        start,mid,end=map(np.array,points)
        def xy(v):
            v=cubic(v);return (1-v)*((1-2*v)*start+2*v*mid)+v*((2*v-1)*end+2*(1-v)*mid)+np.array([0.,-57*sin(2*pi*v)])
        x,y=xy(u)
        tail=np.array([xy(u-d) for d in np.linspace(.185,0,16)])
        trail=vec(tail[:,0],tail[:,1])
        a.lines(trail[:-1],trail[1:],(1.42,.435,.104),1.12,power*np.linspace(0,.92,15))
        a.flare(x,y,101,(1.55,.394,.047),power*.57)
        a.disc(x,y,3.3,(1.89,.516,.095),power)
        a.disc(x,y,1.1,(1.34,.89,.54),power)
    for lo,hi,x,y,angle in hooks:
        u=(t-lo)/(hi-lo)
        if not 0<u<1:continue
        if lo==159.878:
            hand=cubic((60*t-9602.)/12.)
            x,y=1422.-20*hand,649.-194*hand
        fade=cubic(u*6)*cubic((1-u)*5)
        # The type hinges on the same optical axis as the opening slit.
        unfold=(1-2**(-12*u))*cubic((1-u)*4)
        rot=rz(angle)@ry(.92*(1-unfold)+.14)
        text='Open The Eyes'
        xx=x-15*(1-unfold)
        a.text(text,xx,y,66,(.983,.775,.528),'it',.5,fade,1.1,480,rot=rot)
        p=vec(1,0,0)
        def point(l,h):return (xx+l*cos(angle)-h*sin(angle),y+h*cos(angle)+l*sin(angle))
        d=210*unfold
        a.line(*point(-d,45),*point(d,45),(1.26,.37,.068),1.1,fade)
        a.disc(*point(d,45),3.4,(1.53,.448,.09),fade)
        a.flare(*point(d,45),82,(1.41,.362,.061),fade*.53)
