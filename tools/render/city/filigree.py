"""An optical loom. All curves live in the survey; the lens moves under them."""
from math import pi, tau, sin, cos
import numpy as np

CENTER=np.array([0.,-22.75,29.15])

def weave(c):
    def strand(pts,width,level,bank):
        for j,(a,b) in enumerate(zip(pts,pts[1:])):
            c.wire(a,b,width,level,seed=bank,kind='return')
    rng=np.random.default_rng(1871)

    # Curves of a spirograph on a convex shell. The lobes of the preceding
    # mathematical rosette become the three dimensional innards of the lens.
    def rose(phase,radius,loops,layer):
        a=np.linspace(0,tau,loops*16+1)
        b=loops*a+phase
        r=radius*(.725+.256*np.cos(b))
        angle=a+.104*np.sin(b+.18*layer)
        y=1.51*np.sin(b)+.48*np.cos(4*a+phase)+.48*layer
        return CENTER+np.column_stack((r*np.cos(angle),y,r*np.sin(angle)))
    for layer in range(2):
        for j in range(27):
            u=j/26.
            pts=rose(u*3.3+layer*2.79,5.44-.62*u-1.1*layer,21-layer*6,layer)
            strand(pts,.015 if j%6 else .029,.19+u+.5*layer,7+layer)
            for p in pts[(j*3)%17::17]:
                c.add('node',p,rng.uniform(.029,.068),lamp=u,seed=7+layer)
    # A darker central pupil, floating brass circles, and a fine astrolabe.
    for j,r in enumerate([.61,.72,.79,1.12,1.79,1.83,2.0,5.53,5.58,5.86,6.38]):
        a=np.linspace(0,tau,225)
        pts=CENTER+np.column_stack((r*np.cos(a),np.full_like(a,.11*j),r*np.sin(a)))
        strand(pts,.017 if j%3 else .039,.3+.11*j,9.)
    for i in range(252):
        t=tau*i/252
        def at(r,y):return CENTER+[r*cos(t),y,r*sin(t)]
        strand([at(5.89,.98),at(6.27 if i%7==0 else 6.01,.98)],.021,.55,9.)
        if i%7==0:
            strand([at(1.21,.36),at(1.71,.38)],.022,1.18,9.)
            c.add('node',at(6.38,.98),.066,lamp=.99,seed=9.)
    for i in range(45):
        t=i*tau/45
        a=np.linspace(0,tau,72)
        y=1.45*np.sin(a)
        x=1.47*np.cos(a)
        r=.63*np.sin(a)
        pts=CENTER+np.column_stack((x*cos(t)-r*sin(t),y,x*sin(t)+r*cos(t)))
        strand(pts,.012,i/45.,8.)
    # A double cascade of long threads passes through the hands of the
    # machine and winds into the individual sockets on the two banks.
    for d in (-1,1):
        for k in range(4):
            for j in range(40):
                u=j/39.
                a=(k-1.5)*.43+.89*(u-.5)
                r=4.6+.31*sin(7.*u)
                p0=CENTER+[d*r*cos(a),.22*k,r*sin(a)]
                p1=(d*(8.3+5.1*u),-21.7+u*5.,30.+(k-1.48)*4.95)
                p2=(d*(10.4+2.27*u),-17.+.78*k,37.-k*2.91+1.39*cos(4.*u))
                p3=(d*(15.03+1.24*sin(4.*u)),-15.32+.86*k,25.7+u*11.)
                t=np.linspace(0,1,49)[:,None]
                points=(1-t)**3*p0+t*3*(1-t)**2*p1+3*t*t*(1-t)*p2+t**3*p3
                strand(points,.014+.009*(j%6==0),u+.36*k,10.)
                for pt in points[j%11::13]:
                    c.add('node',pt,rng.uniform(.023,.057),lamp=u,seed=10.)
        for j in range(144):
            u=j/143.
            a=.49+u*.82
            r=4.65+.47*sin(u*13.)
            p0=CENTER+[d*r*cos(a),1.35,-r*sin(a)]
            p1=(d*(6.1-.21*u),-17.3,23.9+2.27*cos(5.*u))
            p2=(d*(1.18+3.44*u),-12.12,28.1+1.51*sin(9.*u))
            p3=(d*(1.23+3.77*u),-10.68-3.74*u,23.1)
            t=np.linspace(0,1,53)[:,None]
            pts=(1-t)**3*p0+t*3*(1-t)**2*p1+3*t*t*(1-t)*p2+t**3*p3
            strand(pts,.013+.009*(j%7==0),u,11.)
            for pt in pts[j%7::9]:
                c.add('node',pt,rng.uniform(.018,.057),lamp=u,seed=11.)
        for k in range(3):
            # Bronze laminations of the transformer housing flank the strands.
            for i in range(14):
                x=d*(8.25+.428*i+1.33*k)
                y=-18.67-3.24*k
                z=20.82 if k==0 else 15.65
                h=12.72+.63*i+sin(i*.49)*.58+2.86*k
                c.lead((x,y,z),(x,y,z+h),.38,21 if i%3 else 20)
                for offset in (.21,.75,1.43,2.57):
                    c.lead((x,y,z+h-offset),(x,y,z+h-offset+.068),.51,23 if offset==.75 else 20)
                c.lead((x,y+.21,z+1.),(x,y+.21,z+h-.84),.043,23 if i%5==0 else 20)
        for i in range(8):
            x=d*(14.92+.34*i)
            c.panel(x,-14.17,12.7,.31,6.47,24.,10)
    for i in range(1800):
        x,y,z=rng.uniform([-15.,-29.,22.],[15.,-11.4,39.])
        if abs(x)<1.37 and z<26.:continue
        c.add('node',(x,y,z),rng.uniform(.012,.052),lamp=rng.random(),seed=12.)

    # The same fine material returns from the banks as the camera lifts.
    # Each cable bridges two points in the factory, including the far wings.
    for d in (-1,1):
        for row in range(4):
            x=d*(54.+9.*row)
            y=52.-25.*row
            for i in range(44):
                u=i/43.
                theta=(u-.49)*1.35+.147*row
                p0=(x+u*d*3.,y+5.*u,11.+row+u*6.)
                p1=(d*(52.+row*3.),y+12.,68.-27.*row+u*17.)
                p2=(d*(14.+11.*u),-1.+row*5.,40.+13.*row-7.*u)
                p3=(d*8.1*cos(theta),d*2.64*cos(theta)+1.86*sin(theta),37.7+8.46*sin(theta))
                t=np.linspace(0,1,63)[:,None]
                curve=(1-t)**3*p0+t*3*(1-t)**2*p1+t*t*3*(1-t)*p2+t**3*p3
                strand(curve,.046+.027*(i%7==0),u+row*1.6,13.)
                for j in range(i%7,61,9):
                    c.add('node',curve[j],rng.uniform(.109,.247),lamp=u+row*1.6,seed=13.)
