"""Civil works for the industrial study. The centre of the south face stays open."""
from math import cos, sin, pi, tau
import numpy as np


def grid(c):
    # Double-circuit transmission lines. Low shoulders at the intake end
    # keep the crown clear. Each next span begins at the previous insulator.
    for d in (-1,1):
        for side in (-1,1):
            prev={}
            for i in range(6):
                x=d*(43+38*i)
                y=side*(41+2*i+3*sin(i*1.1))
                height=[18.4,24.5,27.,24.,28.,25.][i]
                foot=5.2 if i==0 else .0
                def post(s,t,k):
                    w=[2.38,1.8,1.28,.94,.72,.75,.69,.43][k]
                    return (x+t*w*.63,y+s*w,foot+(height-foot)*k/7)
                for k in range(7):
                    for s in (-1,1):
                        for t in (-1,1):
                            c.pipe(post(s,t,k),post(s,t,k+1),.263)
                            c.pipe(post(s,t,k),post(-s,t,k+1),.121)
                            c.pipe(post(s,t,k),post(s,-t,k+1),.136)
                        c.pipe(post(s,-1,k),post(s,1,k),.154,1)
                        c.pipe(post(-1,s,k),post(1,s,k),.143)
                for k in (4,5,6):
                    z=post(1,1,k)[2]
                    for s in (-1,1):
                        tip=y+s*(5.64 if k==5 else 4.38)
                        for t in (-1,1):
                            out=(x+.29*t,tip,z)
                            c.pipe(post(s,t,k),out,.229)
                            c.pipe(post(s,t,k+1),out,.181,1)
                            c.pipe(post(s,t,k),(x+.29*t,(tip+y)*.5,z+1.),.139)
                            c.pipe((x+.29*t,(tip+y)*.5,z+1.),out,.137)
                        c.pipe((x-.57,tip,z),(x+.57,tip,z),.291)
                        c.add('insulator',(x,tip,z-1.36),(.626,.626,1.36),seed=.37)
                        end=np.array((x,tip,z-1.36))
                        if (k,s) in prev:
                            start=prev[k,s]
                            def arc(t):
                                return start*(1-t)+t*end-[0,0,3.5*4*t*(1-t)]
                            for j in range(20):
                                c.pipe(arc(j/20),arc((j+1)/20),.106,1)
                            for t in (.23,.77):
                                c.add('node',arc(t),.28,lamp=.86,seed=.38)
                        else:
                            c.pipe(end,(x-d*3,tip,7.6),.144,1)
                        prev[k,s]=end
                c.block(x,y,height-.24,1.49,1.18,.33)
                c.block(x,y,height+.09,.28,.46,.33,4)
                if i==0:
                    # Porcelain bushings, connected to a bank of oil-filled transformers.
                    for j in range(-2,3):
                        px=x-d*3
                        c.add('transformer',(px,y+2.14*j,5.2),2.17,seed=.6)
                        c.pipe((px,y+2.14*j,7.68),(x-d*6,y+2.14*j,7.68),.206,2)


def risers(c):
    # The heat rejection headers have different diameters, and share a
    # supporting truss. At every branch they climb one full terrace.
    for side in (-1,1):
        for j in range(4):
            r=50-10*j
            z=j*5.2
            x=side*(r-7.32)
            for k in range(5):
                u=x+side*k*.94
                y=-r-1.67-.44*(k%2)
                w=.78 if k%2==0 else .48
                c.bend([(u,-r-5.,z+.85),(u,y,z+.85),(u,y,z+6.29),
                        (u,-r+5.15,z+6.29),(u-side*10,-r+5.15,z+6.29)],w,1 if k%2 else 0)
                for h in (1.83,3.88,4.14,5.21):
                    c.pipe((u,y,z+h),(u,y,z+h+.16),w*1.25,2 if h==4.14 else 1)
                c.block(u,-r-1,z+.05,.87,3.15,1.1)
            for h in (1.49,4.73):
                c.block(x+side*1.84,-r-2.58,z+h,5.38,.5,.21,1)
                c.block(x+side*1.84,-r-2.87,z+h,4.91,.103,.084,4)
            for k in (-1,5):
                u=x+side*k*.94
                c.block(u,-r-1.52,z,.36,2.89,5.44)
                c.pipe((u,-r-3,z+.13),(u,-r-3,z+5.34),.173,2)
        # Long return main. Each tower branches into it, at a different depth.
        for k in range(3):
            v=-59.24-.69*k
            c.pipe((side*5.4,v,3.64),(side*41.7,v,3.64),.58,1 if k==1 else 0)
            for j in range(12):
                u=side*(6.89+j*3.08)
                c.pipe((u,v,3.64),(u+side*.19,v,3.64),.69,2)
                if k==0:
                    c.block(u,v-.69,0,.35,2.46,3.38)
                    c.block(u,v-.69,3.29,.64,2.63,.17,1)
                    c.block(u,v-2.,3.3,.57,.21,.17,4)
        for x,y,h in [i for i in c.chimneys if i[0]*side>0]:
            c.bend([(x,y,.89),(x,-59.92,.89),(x,-59.92,3.66)],.64,1)


def aisle(c):
    # Paired liquid manifolds. Low bights and quick disconnects leave a clear
    # slot in the centre for the descent to the silicon floor.
    for d in (-1,1):
        for k in (0,1):
            z=20.8-5.2*k
            for j in range(16):
                y=-10.73-k*10-j*.523
                for n in range(2):
                    x=d*(.68+.089*n)
                    h=z+1.24+.12*n
                    c.pipe((x,y-.264,h),(x,y+.264,h),.074,1 if n else 2)
                    c.pipe((x,y-.042,h),(x,y+.042,h),.108)
                    c.pipe((x,y,h),(x+d*.45,y,h),.043,1)
                if j%2:
                    c.block(d*.73,y,z+.74,.194,.068,.72)
                    c.block(d*.72,y,z+1.45,.23,.12,.062,3)
                c.block(d*.54,y,z+.04,.062,.462,.089,5)
            if k==1:
                for y in (-23.24,-26.6,-28.67):
                    for j in range(4):
                        u=d*(.87+.079*j)
                        c.bend([(d*1.26,y-.63,z+.24),(u,y-.63,z+.24),
                                (u,y-.63,z+2.18),(u,y+.15,z+2.18),
                                (d*1.72,y+.15,z+2.18)],.055,2 if j%2 else 1)
                        for h in (.56,1.24,1.89):
                            c.pipe((u,y-.63,z+h),(u,y-.63,z+h+.086),.072)
                    c.block(.949*d,y-.63,z+1.74,.53,.14,.082)
                    c.block(.949*d,y-.65,z+1.76,.49,.15,.032,4)


def aprons(c):
    # Small brazed traces, pads and interlocking side rails on the die table.
    for side in (-1,1):
        for j in range(15):
            y=-32.4-.364*j
            x=side*(3.27-.20*abs(y+35.))
            c.block(x,y,10.65,.72,.293,.14)
            c.block(x,y,10.79,.53,.242,.048,1)
            for i in range(6):
                u=y+(i-2.5)*.041
                c.pipe((x-.34*side,u,10.794),(x-.54*side,u,10.794),.022,2)
                c.pipe((x-.54*side,u,10.794),(x-.61*side,u,10.65),.022,2)
            if j%3==1:c.block(x,y,10.839,.34,.036,.009,5)
        for i in range(3):
            r=4.27+.127*i
            for j in range(48):
                def at(a):
                    return (side*r*cos(a),-35+r*sin(a),10.76+.14*i)
                a=(j-24)*.048
                c.pipe(at(a),at(a+.048),.067,1 if i==1 else 2)
                if j%4==0:
                    x,y,z=at(a)
                    c.block(x,y,10.48,.13,.092,z-10.43)
