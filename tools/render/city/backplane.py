"""Ribbed cooling galleries and the parallel paths back to the machine."""
from math import pi,tau,cos,sin
import numpy as np

def loom(c,path,r,finish,n=26):
    pts=np.array(path)
    t=np.linspace(0,1,n+1)[:,None]
    v=(1-t)**3*pts[0]+3*(1-t)**2*t*pts[1]+3*t*t*(1-t)*pts[2]+t**3*pts[3]
    for a,b in zip(v,v[1:]):
        c.lead(a,b,r,finish)
    return v


def connect(c):
    # A loop of coolant sleeves around the socket. Crossbars create a
    # second, near set of vanishing lines in front of the far server banks.
    for d in (-1,1):
        for j in range(7):
            x=d*(57.+j*1.22)
            c.lead((x,-137.,35.),(x,59.,35.),1.04,21 if j%3==0 else 20)
            for y in range(-134,62,9):
                c.lead((x,y,35.),(x,y+.42,35.),1.37,25)
                c.lead((x,y+.41,35.),(x,y+.49,35.),1.38,22 if not j else 20)
        for k in range(11):
            y=56.-18.*k
            for z in (32.1,33.68):
                c.panel(60.6*d,y,z,11.4,1.72,.73,20)
            for x in (55.5,65.8):
                c.panel(x*d,y,0,1.08,1.08,34.,25)
                c.lead((x*d,y-.62,2.),(x*d,y-.62,32.),.18,22)
        # Suspended data paths loop over the inner galleries. Lamps
        # are embedded in every fourth sheath, with bands between them.
        for row in range(4):
            y=37.-23.*row
            for k in range(13):
                u=y+(k-6)*.62
                path=[(d*36.,u,6.2),(d*42.,u,27.+.42*k),(d*43.,u,31.+.62*k),(d*69.,u,12.3)]
                v=loom(c,path,.42,22 if k%6==2 else 23 if k==6 else 20 if k%2 else 25)
                for a,b in [(4,5),(13,14),(20,21)]:
                    c.lead(v[a],v[a]+.21*(v[b]-v[a]),.59,21)
        # The repeated bus curves grow larger toward the wall. Their glowing
        # strands emerge from the top layers rather than the skyline.
        for j in range(5):
            for n in range(10):
                x=d*(8.4+j*8.42+n*.55)
                z=21.5-4.65*j
                y=10.8+j*9.4
                top=63.-7.*j
                start=(x,y,z)
                control=(x,y+7.,top)
                end=(d*(15.2+j*9.74+n*.64),61.42,top-3.6)
                curve=loom(c,[start,control,(end[0],18.,end[2]),end],.369,
                           23 if n==2 else 22 if n==7 else 21 if n in (0,9) else 25,38)
                for i in (4,9,21,29,36):
                    c.lead(curve[i],curve[i+1],.49,20)
                c.panel(end[0],end[1],end[2]-1.2,.52,3.11,2.44,20)
        for j in range(4):
            # Paired risers made from concentric ceramic sleeves.
            x=d*79.
            y=41.-34.*j
            for i in range(3):
                u=y+i*5.3
                h=37.-i*3.
                c.lead((x,u,0.),(x,u,h),3.34,20)
                for k in range(24):
                    z=(k+1)*h/26
                    c.lead((x,u,z),(x,u,z+.48),4.29,21 if k%4 else 25)
                    if k%4==0:c.lead((x,u,z+.49),(x,u,z+.64),4.21,23)
                loom(c,[(x,u,h),(x,u,h+7.),(d*91.,u,42.),(d*98.,u,42.)],2.21,20)
        # Cabinet cooling fans. These are rings and recessed vanes, not a
        # painted window texture. The shafts are aligned with the rack faces.
        for y in (-149.,57.):
            for j in range(3):
                x=d*(22.+26.*j)
                for z in (14.,41.):
                    direction=1 if y>0 else -1
                    c.panel(x,y+2.46*direction,z-10.8,22.2,4.,21.6,25)
                    def polar(t,r,offset=0):
                        return (x+r*cos(t),y+offset*direction,z+r*sin(t))
                    for r,w,m,off in [(9.43,.88,20,0.),(8.52,.46,21,0.),(8.06,.19,22,-.3),
                                      (7.71,.69,25,0.),(2.7,.43,20,-.2),(2.1,.26,21,-.21)]:
                        for i in range(72):
                            c.lead(polar(i*tau/72,r,off),polar((i+1)*tau/72,r,off),w,m)
                    for i in range(36):
                        a=i*tau/36
                        c.lead(polar(a,1.,.04),polar(a+.27,7.54,.15),.68,20)
                        c.lead(polar(a+.14,7.86,-.51),polar(a+.14,9.81,-.51),.257,25)
                    for i in range(5):
                        a=i*tau/5
                        c.lead(polar(a,1.77,-.86),polar(a,9.21,-.86),.24,21)
                    c.lead((x,y-1.45*direction,z),(x,y+1.*direction,z),3.36,25)
        # Thin conductors and busbars guide the eye on the reverse ascent.
        for j in range(4):
            y=-51.+10.*j
            z=5.2*j+.14
            for k in range(4):
                x=d*(6.05+k*.51)
                c.lead((x,y,z),(x,y,z+5.02),.255,23 if k==1 else 21)
                c.lead((x,y,z+5.02),(x,y+9.91,z+5.02),.26,22 if k==1 else 20)
            for k in range(1,6):
                x=d*(8.61+k*2.6)
                if abs(x)>-y-2:continue
                c.panel(x,y,z+.91,2.28,.46,3.69,10)
        # Near ceiling truss seen only during the last vertical pull.
        for n in range(12):
            y=-141.+n*17.
            for u in (76.,92.):
                c.panel(d*u,y,62.,3.87,1.1,2.3,25)
                c.panel(d*u,y-.19,61.94,3.5,.74,.21,24)
                c.lead((d*u,y,62.),(d*u,y,79.),.283,20)
            c.lead((d*76.,y,63.),(d*101.,y,63.),.65,20)
