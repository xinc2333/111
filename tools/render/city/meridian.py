"""A reclined meridian instrument driven from the dome's two trunnions."""
from math import pi, cos, sin, hypot
import numpy as np


CENTRE=np.array([0.,0.,37.7])
AZIMUTH=.33
PITCH=.242
SIZE=.896
ACROSS=np.array([cos(AZIMUTH),sin(AZIMUTH),0.])
POLE=np.array([-sin(AZIMUTH)*sin(PITCH),cos(AZIMUTH)*sin(PITCH),cos(PITCH)])
NORMAL=np.cross(ACROSS,POLE)
AXLE=ACROSS*cos(.273)+NORMAL*sin(.273)
GLASS=np.cross(AXLE,POLE)


def wheel():
    # Radius, axial distance and material. Compact convex smoked glass surrounded
    # by a copper lip and a second, much darker, recessed scale in the casting.
    profiles=[
        [(0.,.92,0), (1.,.895,0), (2.,.812,0), (3.,.668,0), (4.,.451,0),
         (4.66,.244,0), (4.81,.17,0), (4.84,.115,1), (4.89,.092,1),
         (4.98,.15,2), (5.07,.14,2), (5.14,.022,2), (5.1,-.35,2), (0.,-.35,0)],
        [(7.13,-.46,2), (7.13,.33,2), (7.19,.43,2), (7.28,.44,3), (7.34,.31,3),
         (7.62,.31,3), (7.65,.40,2), (7.73,.4,2), (7.82,.31,2),
         (7.82,-.46,2), (7.13,-.46,2)],
        [(8.13,-.16,3), (8.13,.12,3), (8.18,.18,3), (8.24,.116,3),
         (8.24,-.16,3), (8.13,-.16,3)]]
    p=[];tri=[]
    count=256
    for index,section in enumerate(profiles):
        plane,axis=(AXLE,GLASS) if index==0 else (ACROSS,NORMAL)
        for (r,z,m),(s,h,_) in zip(section,section[1:]):
            scale=hypot(s-r,h-z)
            k=len(p)
            for j in range(count+1):
                a=2*pi*j/count
                spoke=plane*cos(a)+POLE*sin(a)
                normal=(axis*(s-r)-spoke*(h-z))/scale
                for radius,depth in ((r,z),(s,h)):
                    pt=radius*spoke+depth*axis
                    p.append([*pt,*normal,radius,j/count,depth,0.,m,0.])
                if j<count:
                    b=k+j*2
                    tri.extend((b,b+1,b+2,b+1,b+3,b+2))
    return np.array(p,'f'),np.array(tri,'u4')


def cradle():
    """Fluted cast cheek, faired into a solid plinth below the pivot seat."""
    p=[];tri=[]
    rings=[]
    for t in np.linspace(0.,1.,65):
        z=11.67*t
        r=7.52+1.59*(1.-t)**2+.89*t**16
        inner=4.18+2.7*(1.-(1.-t)**1.48)-.56*t**12
        breadth=1.07+1.59*(1.-t)**1.92+.22*t**14
        edge=[]
        for d in (1.,-1.):
            for u in np.linspace(.0,1.,57)[::int(d)]:
                x=inner+(r-inner)*u
                curve=.16*np.sin(pi*u)**.36
                flutes=.121*np.sin(pi*7*u)**10
                edge.append([x,d*(breadth+curve-flutes),z,u])
        rings.append(edge)
    for j,(a,b) in enumerate(zip(rings,rings[1:])):
        for i in range(len(a)):
            k=(i+1)%len(a)
            q=np.array([a[i],a[k],b[i],b[k]])
            n=np.cross(q[2,:3]-q[0,:3],q[1,:3]-q[0,:3]);n/=np.linalg.norm(n)
            idx=len(p)
            p.extend([[x,y,z,*n,u,z/11.67,y,0.,0.,0.] for x,y,z,u in q])
            tri.extend([idx,idx+2,idx+1,idx+1,idx+2,idx+3])
    for j in range(56):
        idx=len(p)
        p.extend([[x,y,z,0.,0.,1.,u,1.,y,0.,0.,0.] for x,y,z,u in
                  [rings[-1][k] for k in (j,j+1,-1-j,-2-j)]])
        tri.extend([idx,idx+1,idx+2,idx+1,idx+3,idx+2])
    return np.array(p,'f'),np.array(tri,'u4')


def install(city):
    city.add('meridian',CENTRE,SIZE,seed=0.)
    for j in range(192):
        a=j*pi/96
        spoke=ACROSS*cos(a)+POLE*sin(a)
        def pt(r,d=0.):
            return CENTRE+SIZE*(spoke*r+NORMAL*d)
        if j%8==0:
            city.wire(pt(7.58),pt(8.23),.095,.05)
        if j%3==0:
            city.wire(pt(6.44 if j%12==0 else 6.89,.377),pt(7.27,.377),.066,
                      1.3 if j%12==0 else .64,seed=j/192.)
        if j%48==0:
            inner=CENTRE+SIZE*5.*(AXLE*cos(a)+POLE*sin(a))
            city.wire(inner,pt(7.27),.196,.075)
            city.wire(inner+NORMAL*.094,pt(7.27,.094),.032,1.15)
            city.add('node',pt(7.37,.38),.266,lamp=.83)
    # Taper from two cast abutments into the bearing. Cable arrays are
    # physically suspended between the journal and the curved dome ribs.
    for side in (-1.,1.):
        origin=ACROSS*side
        hub=CENTRE+origin*7.16
        city.add('cradle',(0.,0.,26.),1.,AZIMUTH+(pi if side<0 else 0.),seed=.2)
        # The interior faces are visible as the camera looks out through the
        # southern oculus. Wrap the power feeds tightly around the inner cheek.
        along=np.array([-sin(AZIMUTH),cos(AZIMUTH),0.])
        for j in range(-7,8):
            path=[]
            for t in np.linspace(.0,.85,28):
                inner=4.18+2.7*(1.-(1.-t)**1.48)-.56*t**12
                breadth=1.07+1.59*(1.-t)**1.92+.22*t**14
                path.append(origin*(inner-.038)+along*(j/7*.88*breadth)+[0.,0.,26.+t*11.67])
            city.line(path,.055 if j%3 else .107,.51 if j in (5,-4) else .029,j*.061)
        for r,width,power in ((1.27,2.71,.006),(1.04,2.77,.096),(.82,2.88,.041),(.44,3.02,.31)):
            city.wire(hub-NORMAL*width*.5,hub+NORMAL*width*.5,2.*r,power)
        # An eccentric guide track follows the most exposed rim of the scale.
        path=[]
        for t in np.linspace(-.335,1.43,98):
            path.append(CENTRE+SIZE*8.67*(origin*cos(t)+POLE*sin(t))-NORMAL*.14)
        city.line(path,.086,.77)
        for n in range(14):
            u=(n+.5)/14
            a=.26+.89*u
            top=CENTRE+SIZE*7.21*(origin*cos(a)-POLE*sin(a))
            base=origin*(7.5-5.7*u)+[0.,0.,26.1]
            sag=.51*sin(pi*u)
            controls=[(1-t)*base+t*top-origin*sag*sin(pi*t) for t in np.linspace(0.,1.,10)]
            city.line(controls,.028,.59 if n in (1,10) else .113,seed=.4*u)


def synapses(city):
    # Sweep 6 loose bundles from the rear of the dome onto the optical collar.
    # Adjacent fibres share a bend and carry delayed versions of one impulse.
    for side in (-1.,1.):
        for band in range(3):
            for i in range(16):
                t=i/15.
                a=-.78+.686*band+.37*t
                x=2.56*cos(a)
                z=28.65+2.56*sin(a)
                radius=(8.17**2*(1-((z-26.)/7.57)**2)-x*x)**.5
                port=np.array([x,-radius,z])
                guide=np.array([1.65+t*.64,-3.,26.25+band*2.24+.52*t])
                bow=np.array([5.4-2.3*t,.62,26.55+band*2.7+.27*t])
                terminal=np.array([4.59,4.88-1.34*t,26.18+band*2.26+.77*t])
                def path(u):
                    p=port*(1-u)**3+3*u*(1-u)**2*guide+3*u*u*(1-u)*bow+terminal*u**3
                    p[0]*=side
                    return p
                for j in range(36):
                    A=path(j/36);B=path((j+1)/36)
                    w=.013 if i%7==0 else .006
                    city.wire(A,B,w,1. if i%7==0 else .48,
                              seed=.36*band+t*.17+side*.09,kind='tendon')
                    if i%5==0 and j%6==3:
                        city.add('node',A,.042,lamp=1.72)
