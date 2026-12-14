"""Freight infrastructure along the canal and compression plants beyond the basin."""
from math import sin,cos,pi
import numpy as np

def dock_crane(c, x, y, angle, size, rake):
    """A braced portal, rotating house, backstay and twin ropes to a suspended hook."""
    def p(a,b,h):
        u,v=cos(angle),sin(angle)
        return np.array((x+size*(u*a-v*b),y+size*(u*b+v*a),size*h))
    def beam(a,b,r,power=.0):
        c.wire(p(*a),p(*b),size*r,power)
    def block(i,x,y,z,w,d,h):
        c.add(i,p(x,y,z),np.array((w,d,h))*size,angle)
    block('quay',0,0,0,4.8,5.2,1.23)
    for s in (-1.,1.):
        for d in (-1.,1.):
            beam((s*1.77,d*2.01,1.12),(s*.98,d*.94,5.9),.47)
            beam((s*1.77,d*2.01,1.28),(-s*1.21,d*1.21,4.34),.135)
    block('drum',0,0,5.82,3.43,3.43,.69)
    block('works',-1.5,0,6.37,6.41,2.63,1.12)
    block('quay',-3.23,0,7.48,2.51,2.4,1.43)
    block('works',1.11,0,7.31,1.59,1.98,1.56)
    # The boom tapers to the sheave. Keep the diagonal lattice open against the sky.
    def spar(t,d,b):
        return (1.+10.24*t,d*(1.04-.76*t),7.36+rake*t+b*(1.12-.66*t))
    for d in (-1.,1.):
        head=(-1.07,d*.54,14.23)
        beam((-3.42,d*.97,7.49),head,.234)
        beam((.42,d*.97,7.49),head,.21)
        beam(head,spar(1.,d,1.),.081)
        beam(head,spar(.56,d,1.),.048)
        for b in (0,1):
            beam(spar(0.,d,b),spar(1.,d,b),.174)
        for i in range(11):
            beam(spar(i/11,d,i%2),spar((i+1)/11,d,1-i%2),.122)
        beam(spar(1.,d,0.),(11.24,d*.13,5.8+rake*.29),.069)
    beam((-1.07,-.64,14.23),(-1.07,.64,14.23),.333,.2)
    beam(spar(1.,-1.,1.),spar(1.,1.,1.),.377,.78)
    block('kiln',11.24,0.,5.38+rake*.29,.49,.51,.59)
    c.add('node',p(-1.07,0.,14.5),.26*size,lamp=3.4)
    beam((1.9,-.9,8.19),(1.9,.9,8.19),.23,1.91)

def accumulator(c,x,y,scale,levels,angle):
    """Staggered, crowned pressure vessels connected by small galleries."""
    def loc(u,v,z):
        return np.array([x+(u*cos(angle)-v*sin(angle))*scale,
                         y+(v*cos(angle)+u*sin(angle))*scale,z*scale])
    def body(k,u,v,z,dim):
        c.add(k,loc(u,v,z),np.array(dim)*scale,angle)
    for j,height in enumerate(levels):
        x0=(j-1)*5.76
        v=1.42*(j%2)
        body('silo',x0,v,.0,(4.91,4.91,height))
        body('drum',x0,v,height-.29,(2.62,2.62,.76))
        body('stack',x0,v,height+.41,(1.41,1.41,2.29))
        for h in (.19,.46,.72,.84):
            body('drum',x0,v,height*h,(5.01,5.01,.36))
        for k in range(10):
            a=pi*k*.2
            u,w=x0+2.38*cos(a),v+2.38*sin(a)
            c.wire(loc(u,w,.0),loc(u,w,height*.866),.19*scale,.068)
            c.wire(loc(u,w,height*.866),loc(x0,v,height+.17),.154*scale)
            c.wire(loc(u,w,height*.798),loc(x0+2.38*cos(a+.2*pi),v+2.38*sin(a+.2*pi),height*.798),
                   .14*scale,1.49 if k%4!=1 else .087)
        if j:
            for z in (.43,.47):
                h=z*min(levels[j-1],height)
                c.wire(loc(x0-5.76,1.42-v,h),loc(x0,v,h),.296*scale,.23)
        c.add('node',loc(x0,v,height+2.86),.23*scale,lamp=2.1)

def landscape(c):
    # Horizontal silhouettes interrupt tall columns, with larger equipment near the water.
    for item in [(-69.,-34.,.08,1.14,5.61),(-70.,-17.,.04,.78,2.31),
                 (69.6,17.,pi+.24,.91,3.6),(70.,28.,pi+.23,.64,5.8),
                 (34.,-92.,1.46,.94,4.8),(42.,-91.,1.44,.69,3.62),
                 (-46.,-88.,1.28,.84,5.04),(-55.,-85.,1.32,.69,2.11)]:
        dock_crane(c,*item)
    for args in [(-84.,-26.,1.06,(13.,18.,11.),.37),
                 (82.,10.,1.07,(14.,19.,18.),1.64),
                 (51.,-128.,1.08,(11.,14.,9.),.22),
                 (-56.,-123.,.9,(9.,17.,11.),-.8),
                 (-64.,79.,1.4,(17.,12.,9.),.12),
                 (57.,101.,1.35,(17.,14.,11.),-.39)]:
        accumulator(c,*args)
    # Mid-distance blocks have occupied service floors and fluted exhausts.
    # Their spacing preserves the opening above the low pass in the mountains.
    for x,y,h,w in [(-113.,-46.,15.,4.7),(-123.,-41.,21.,4.6),(-134.,-41.,11.,3.9),
                    (-138.,-10.,19.,5.2),(-106.,27.,12.,4.2),(-87.,71.,22.,4.5),
                    (-99.,75.,16.,4.1),(84.,67.,27.,5.1),(91.,63.,18.,4.2),(75.,69.,14.,4.1),
                    (39.,120.,21.,6.1),(31.,119.,11.,5.8),(44.,129.,14.,4.3),
                    (-36.,131.,15.,3.4),(-29.,136.,18.,4.3),(-18.,143.,11.,4.)]:
        c.add('works',(x,y,0.),(1.6*w,1.34*w,.53*h))
        for k in range(4):
            z=h*(.51+.087*k)
            ksize=w*(1.43-.196*k)
            c.add('kiln',(x,y,z),(ksize,ksize,.11*h))
            c.add('quay',(x,y,z+.083*h),(1.054*ksize,1.05*ksize,.23))
        for s in (-1.,1.):
            c.add('stack',(x+.218*w*s,y,.846*h),(.338*w,.338*w,(.164+.076*s)*h))
            c.wire((x+.5*w*s,y-.47*w,.0),(x+.341*w*s,y-.358*w,.762*h),.178,.23)
