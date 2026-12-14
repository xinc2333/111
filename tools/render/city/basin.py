"""Power exchange, dry docks and condenser blocks around the southern apron.

All dimensions are in the same survey units as the central generating plant.
The canal follows the eighth-power curve also used to shade the water.
"""
from math import sin,cos,hypot,pi,atan2
import numpy as np


def shore(x,y):
    return (x**8+(.75*y)**8)**.125


def bank(a,r):
    u,v=cos(a),sin(a)
    k=r/(u**8+v**8)**.125
    return np.array([k*u,k*v/.75,0.])


def turn(x,y,a):
    return x*cos(a)-y*sin(a),x*sin(a)+y*cos(a)


class Harbour:
    def __init__(self,city):
        self.c=city
        self.g=np.random.default_rng(1936)

    def arcades(self):
        c=self.c
        # Both quays have continuous concrete toes. A low double-deck service
        # viaduct on the inner bank catches light through its open bays.
        for r in (55.8,67.2):
            for i in range(160):
                a=bank(2*pi*i/160,r);b=bank(2*pi*(i+1)/160,r)
                dx,dy,_=b-a
                length=hypot(dx,dy)
                yaw=atan2(dy,dx)
                h=1.04 if r<60 else .52
                c.add('quay',(a+b)*.5,(length+.112,.91,h),yaw,lamp=.2)
                c.wire(a+[0.,0.,h],b+[0.,0.,h],.061,.47)
                if r>60:continue
                c.add('quay',a,(.846,1.42,2.89),yaw)
                c.add('quay',(a+b)*.5+[0.,0.,2.85],(length+.21,1.46,.37),yaw)
                c.add('quay',a+[0.,0.,2.36],(1.51,1.44,.54),yaw)
                for w in (-.59,.59):
                    t=np.array([-w*sin(yaw),w*cos(yaw),3.31])
                    c.wire(a+t,b+t,.113,.46)
                    c.wire(a+t+[0.,0.,.221],b+t+[0.,0.,.221],.042,.079)
                if i%4==1:
                    c.add('fin',a+[0.,0.,3.21],(.39,.33,.87),yaw)
                    c.add('node',a+[0.,0.,4.109],.113,lamp=1.52)
        # Electrical corridors crossing independently of the public decks.
        for side in (-1,1):
            for y in (-20.,4.,41.):
                for x in (52.1,69.1,93.6):
                    c.add('tower',(x*side,y,.0),6.22,pi*.5)
                for h in (2.93,3.86,4.81):
                    for d in (-1,1):
                        for x,span in ((52.1,17.),(69.1,24.5)):
                            c.line([((x+t*span)*side,y+d*1.14,h-1.04*sin(pi*t))
                                    for t in np.linspace(0.,1.,26)],.051,.3)

    def bridge(self,start,end,height,wide,stays):
        c=self.c
        x,y=start
        dx,dy=end[0]-x,end[1]-y
        length=hypot(dx,dy)
        d=atan2(dy,dx)
        def at(t,o,z):
            a,b=turn(t*length,o,d)
            return np.array([x+a,y+b,z])
        def pier(t,h,main=False):
            z=h+(.7 if main else 0.)
            w=1.38 if main else .94
            c.add('quay',at(t,0,0),(w*2.,wide+1.,.67),d)
            for side in (-1.,1.):
                c.add('fin',at(t,.33*side*wide,.64),(w,.38*wide,z-.64),d)
                a=at(t,side*wide*.42,.67)
                b=at(t,side*wide*.55,z-.05)
                c.wire(a,b,.148,.26)
            c.add('quay',at(t,0,h-.81),(w*1.81,wide+.38,.74),d)
        # Flared concrete piers step clear of the open channel.
        piers=[.0,.18,.69,.88,1.]
        for i,t in enumerate(piers):pier(t,height,i in (1,2))
        c.add('quay',at(.5,0.,height), (length+.3,wide,.416),d,lamp=.57)
        for i in range(9):
            r=(i-4)*wide*.107
            c.wire(at(0.,r,height+.53),at(1.,r,height+.53),
                   wide*.07,.74 if i in (1,7) else .063,seed=i*.13)
        if start==(47.4,-33.):
            # The rails carry a locomotive and seven enclosed freight wagons.
            # Max. excursion is ten units from the surveyed neutral position.
            for o in (-.54,.54):
                c.add('quay',at(.5,o,height+.624),(length,.083,.137),d)
            for j in range(8):
                midpoint=(j-3.5)*2.94
                seed=(.96,.27,.11,.68,.43,.71,.19,.51)[j]
                def wagon(u,v,z,a,b,h,s):
                    c.add('convoy',at(.5+(midpoint+u)/length,v,height+.754+z),
                          (a,b,h),d,lamp=s,seed=seed)
                for axle in (-.84,.84):
                    wagon(axle,0.,.0,.587,1.21,.265,.0)
                wagon(0.,0.,.23,2.94,1.21,.178,.026)
                if j:
                    wagon(0.,0.,.379,2.64,1.36,.894,.148)
                    for end0 in (-1.207,1.207):
                        wagon(end0,0.,.381,.11,1.432,.942,.32)
                    for v in (-.682,.682):
                        wagon(.0,v,.456,2.61,.065,.054,.79)
                    wagon(.0,0.,1.276,1.32,.79,.062,.21)
                else:
                    wagon(0.,0.,.31,2.73,1.41,.636,.36)
                    wagon(-.46,.0,.91,1.61,1.34,.53,.523)
                    wagon(-.46,.0,1.39,1.79,1.47,.116,.225)
                    wagon(.84,.0,.93,.91,1.23,.22,.127)
                    for v in (-.474,.474):
                        wagon(-1.37,v,.68,.11,.264,.165,3.2)
                        wagon(-.65,v*1.421,1.07,.93,.085,.27,1.47)
                    wagon(-1.3,.0,1.08,.105,1.26,.22,1.17)
        for side in (-1.,1.):
            w=side*.5*wide
            for z,diam,power in ((.72,.068,.51),(.98,.036,.173),(-.71,.158,.123),(-.43,.095,.56)):
                c.wire(at(0.,w,height+z),at(1.,w,height+z),diam,power)
            for i in range(33):
                t=i/32
                c.wire(at(t,w,height+.27),at(t,w,height+1.03),.055,.04)
                if i==32:continue
                c.wire(at(t,w,height-.67),at(t+.015625,w,height),.116,.022)
                c.wire(at(t+.015625,w,height),at(t+.03125,w,height-.67),.116,.022)
                if i%4==0:
                    c.add('node',at(t,w,height+.96),.135,lamp=1.67)
            if not stays:continue
            for t in (.18,.69):
                top=height+wide*2.68
                c.add('fin',at(t,w*.96,height-.21),(1.01,.62,top-height+.58),d)
                c.add('quay',at(t,w*.96,top),(.77,.79,.34),d,lamp=.42)
                c.add('node',at(t,w*.96,top+.46),.176,lamp=2.2)
                c.wire(at(t,w*1.13,height+.86),at(t,w*1.13,top),.092,.61)
                for j in range(-6,7):
                    if not j:continue
                    a=at(t,w*.96,top-1.57+.216*abs(j))
                    t1=t+j*(.028 if j<0 and t<.3 else .041)
                    c.wire(a,at(t1,w,height+.69),.071+.041*(abs(j)==6),.084 if abs(j)!=6 else .291)
                if side>0:
                    for z in (top-.64,top-2.46):
                        c.add('quay',at(t,0,z),(.805,wide+.24,.39),d)
            for q in (.25,.68):
                c.line([at(.18+.51*t,w*q,height+wide*2.41-2.06*sin(pi*t))
                        for t in np.linspace(0.,1.,48)],.071,.46)

    def district(self,x,y,angle,size,count,tall):
        c=self.c;g=self.g
        def pt(u,v,h):
            a,b=turn(u*size,v*size,angle)
            return np.array([x+a,y+b,h*size])
        def slab(k,u,v,h,w,d,z):
            c.add(k,pt(u,v,h),np.array([w,d,z])*size,angle)
        def pipe(a,b,w,lamp=.0):
            c.wire(pt(*a),pt(*b),w*size,lamp)
        # A shared plinth, sawtooth machine halls, overhead bus bars, paired
        # ventilation drums and hoists make a readable district in silhouette.
        slab('quay',0,0,0,20.9,17.8,.45)
        for j in range(count):
            u=-7.78+3.42*j
            h=1.65+g.random()*2.36+(.76 if j%3==0 else 0.)
            slab('works',u,-2.8,.4,3.17,10.76,h)
            for s in (-1,1):
                slab('quay',u+s*1.438,-2.8,h+.39,.126,10.55,.28)
                pipe((u+s*1.59,-8.15,h+.19),(u+s*1.59,2.47,h+.19),.072,.179)
                for e in range(6):
                    slab('quay',u+s*1.58,-7.76+1.88*e,.4,.148,.19,h)
            slab('quay',u,-2.76,h+.4,1.79,9.52,.29)
            for k in range(7):
                slab('works',u,-6.54+1.25*k,h+.67,1.64,.94,.22)
            for d in (-.52,.52):
                pipe((u+d,2.5,h+.22),(u+d,2.8,h+.22),.31)
                pipe((u+d,2.8,h+.22),(u+d,2.8,.67),.29)
            if tall and j==1:
                slab('works',u+.8,-3.,h+.36,5.17,6.41,4.63)
                slab('quay',u+.8,-3.,h+4.91,5.56,6.86,.56)
                slab('works',u+.8,-3.,h+5.41,4.19,3.48,1.58)
                for off in (-1.67,1.67):
                    slab('fin',u+.8+off,-6.,.44,.72,1.18,h+5.32)
        for i in range(5-count//2):
            u=8.27-3.4*i
            for j in range(3):
                v=-6.45+3.52*j
                h=(2.05+1.45*g.random())
                slab('silo',u,v,.45,3.11,3.11,h)
                slab('drum',u,v,h+.44,.93,.93,.23)
                for d in (-.53,.53):
                    pipe((u+d,v,h+.48),(u+d,v+1.68,h+.48),.12)
        for j in range(3):
            u=-7.9+3.85*j
            h=(13.23-1.42*j if tall else 5.32+.62*j)
            slab('silo',u,5.84,.45,3.17,3.17,h*.45)
            slab('stack',u,5.84,h*.45,1.31,1.31,h*.68)
            c.add('node',pt(u,5.84,h*1.13),.183*size,lamp=2.31)
        for i in range(5):
            u=2.94+i*1.56
            slab('works',u,5.84,.45,1.36,4.79,1.87)
            for j in range(3):
                slab('drum',u,4.29+1.56*j,2.32,1.18,1.18,.26)
        for j in range(4):
            pipe((-10.5,3.23+j*.202,1.52),(10.5,3.23+j*.202,1.52),.174,.24 if j==2 else .018)
            pipe((-10.5,-8.47+j*.131,.81),(10.5,-8.47+j*.131,.81),.113,.58 if j==1 else .022)

    def column(self,x,y,h,w,angle,relay):
        """A rectification column on a finned cooling block with a service crown."""
        c=self.c
        def at(u,v,z):
            a,b=turn(u*w,v*w,angle)
            return np.array([x+a,y+b,z*h])
        def add(k,u,v,z,dx,dy,dz):
            c.add(k,at(u,v,z),(w*dx,w*dy,h*dz),angle)
        def cord(A,B,r,l=.023):
            c.wire(at(*A),at(*B),r,l)
        add('kiln',0.,0.,0.,1.58,1.63,.34)
        add('kiln',0.,0.,.32,1.13,1.13,.417)
        add('kiln',0.,0.,.728,.92,.933,.182)
        for z,r in ((.309,1.23),(.652,1.03),(.71,1.13),(.83,1.012),(.889,1.036)):
            add('quay',0.,0.,z,r,r,.021)
        for d in (-1.,1.):
            for sign in (-1.,1.):
                add('kiln',d*.51,sign*.51,.02,.27,.26,.611)
                cord((d*.613,sign*.61,.122),(d*.464,sign*.483,.655),.21)
                cord((d*.403,sign*.405,.627),(d*.403,sign*.405,.926),.152)
                if not relay:continue
                add('quay',d*.469,sign*.49,.87,.13,.127,.119)
                c.add('node',at(d*.469,sign*.49,.994),.157,lamp=1.62)
            for j in range(5):
                u=(j-2)*.141
                cord((u,d*.621,.23),(u,d*.618,.689),.183,.33 if j==1 else .021)
                cord((d*.575,u,.19),(d*.55,u,.694),.117)
            for j in range(12):
                add('quay',d*.569,.0,.334+j*.026,.082,.824,.0064)
            add('kiln',d*.497,.501,.246,.129,.159,.52)
        if relay:
            add('silo',0.,0.,.896,.71,.71,.086)
            add('stack',0.,0.,.972,.237,.237,.099)
            for u in (-.22,.22):
                cord((u,.0,.93),(u,.0,1.14),.132)
                c.add('node',at(u,.0,1.14),.13,lamp=1.1)
        else:
            for u in (-.23,.23):
                add('stack',u,.05,.881,.33,.33,.18+.21*(u+.23))
                c.add('node',at(u,.05,1.06+.21*(u+.23)),.159,lamp=1.55)

    def south(self):
        """The transfer yards seen through the aperture before the dive.
        Chimneys at three depths frame the low valley on the optical axis.
        """
        c=self.c
        for x,y,h,w in [(-102.,-101.,21.,7.),(-87.,-128.,31.,8.),(-67.,-146.,18.,5.),
                        (-54.,-106.,17.,5.6),(-36.,-119.,26.,6.3),(-27.,-114.,17.,4.),
                        (-17.,-143.,12.,3.6),(12.,-136.,15.,4.2),(22.,-144.,27.,5.2),
                        (32.,-152.,18.,5.4),(49.,-137.,12.,3.9),(64.,-113.,27.,7.2),
                        (73.,-109.,18.,4.2),(88.,-139.,35.,6.),(107.,-121.,19.,4.8),
                        (118.,-101.,23.,6.1),(132.,-86.,31.,7.23)]:
            side=-1. if x<0 else 1.
            if x in (-67.,-27.,12.,32.,73.,118.):
                # Twin heat-recovery vessels with narrow service stairs.
                for n in (-1.,1.):
                    foot=x+n*.45*w
                    top=h*(.71+.198*n)
                    c.add('silo',(foot,y,.0),(.81*w,.81*w,top))
                    c.add('stack',(foot,y,top-.58),(.34*w,.34*w,.23*h))
                    for k in range(5):
                        z=top*(.101+.16*k)
                        c.add('drum',(foot,y,z),(.866*w,.866*w,.244))
                        c.wire((foot-.32*w,y+.29*w,z),(foot-.32*w,y+.29*w,z+top*.16),.161,.046)
            elif x in (-87.,-17.,49.,88.):
                c.add('kiln',(x,y,0.),(w*1.32,w*1.91,h*.72))
                for i in range(3):
                    c.add('works',(x,y,h*(.58+.074*i)),(w*1.17,w*1.71,h*.055))
                    c.add('stack',(x+(i-1)*w*.39,y,h*.74),(w*.284,w*.284,h*(.38-.083*i)))
                for j in (-1.,1.):
                    for n in range(5):
                        a0=y+w*(n-2)*.271
                        c.wire((x+j*w*.691,a0,.0),(x+j*w*.536,a0,h*.704),.29,.04)
            else:self.column(x,y,h,w,-.11*side,True)
            for j in range(3):
                u=x+side*(j-1)*w*.86
                v=y+w*1.14
                height=h*(.35+.13*sin(j*3.6+x*.3))
                c.add('works',(u,v,.0),(w*.79,w*.93,height))
                c.add('quay',(u,v,height),(w*.82,w*.99,.41))
                for n in range(2):
                    c.add('silo',(u+w*.18*(2*n-1),v,height+.39),(w*.31,w*.31,.82))
                if j==1:continue
                for n in range(2):
                    pos=(u+.93*(2*n-1),v+w*.21,height+.42)
                    c.add('stack',pos,(1.42,1.42,h*(.39+.09*n)))
            # Lateral copper bus suspended on a truss over the compressor court.
            for n in range(3):
                c.wire((x,y+n*.44,h*.58),(x+w*side*1.31,y+n*.44,h*.58),.294,.11)
                c.wire((x+w*side*1.31,y+n*.44,h*.58),(x+w*side*1.31,y+n*.44,.1),.294,.073)
        # Distinct low ribbon of light threading its way in front of the skyline.
        def route(x):
            return np.array([x,-96.7+6.32*sin(x*.046)+.116*x,5.4+.94*sin(.091*x)])
        for i in range(56):
            a=route(-144.+i*5.5)
            b=route(-144.+(i+1)*5.5)
            dx,dy,dz=b-a
            yaw=atan2(dy,dx)
            c.add('quay',(a[0],a[1],0.),(.92,2.35,a[2]),yaw)
            c.add('quay',(a[0],a[1],a[2]-.92),(2.41,2.36,.773),yaw)
            c.add('quay',(a+b)*.5,(hypot(dx,dy,dz)+.22,2.12,.62),yaw,atan2(dz,hypot(dx,dy)))
            for k in range(5):
                shift=np.array([0.,(k-2)*.41,.79])
                c.wire(a+shift,b+shift,.227,1.06 if k==4 else .083,k*.13)
            if i%3==0:
                c.wire(a,a+[0.,0.,2.21],.136,.072)
                c.wire(a+[0.,0.,2.21],a+[.72,0.,2.21],.159,1.89)
        for x in (-78.,-38.,-14.,20.,68.,99.):
            a=route(x)
            for i in range(10):
                b=a+np.array([-1.57+.09*i,-5.4,.11])
                c.add('quay',(b[0],b[1],.0),(.96,1.28,b[2]))
                for j in (-1.,1.):
                    coord=np.array([j*.62,0.,.072])
                    c.wire(a+coord,b+coord,.205,.64)
                a=b

    def build(self):
        self.arcades()
        for a,b,z,w,big in [
            ((47.4,-33.),(91.,-51.),5.34,3.04,True),
            ((47.61,-6.),(95.,-6.),5.33,2.33,False),
            ((47.,28.),(99.,35.),5.31,2.49,True),
            ((-47.,-32.),(-104.,-56.),5.32,3.25,True),
            ((-47.,11.),(-91.,18.),5.31,2.86,False),
            ((-47.,35.),(-97.,48.),5.34,1.83,False),
            ((-40.,-64.),(-55.,-109.),3.78,2.08,False),
            ((-19.,-67.),(-22.,-104.),4.72,2.96,True),
            ((31.,-66.),(47.,-101.),3.41,2.19,False),
            ((-29.,62.),(-40.,109.),5.3,2.87,True),
            ((18.,62.),(22.,103.),3.1,2.07,False)]:
            self.bridge(a,b,z,w,big)
        # Districts are grouped by scale. The largest landmarks stand clear
        # of the canal. Short halls flank the long approach, down to the edge.
        for side in (-1,1):
            angle=.0 if side==1 else pi
            for row in range(6):
                for col in range(4):
                    x=side*(79.7+col*25.4)
                    y=-61.+row*22.8+(2.31 if col%2 else .0)
                    if col==0 and ((side>0 and row in (1,4)) or (side<0 and row in (0,1,3))):continue
                    self.district(x,y,angle+(pi/2 if col%2 else 0.),self.g.uniform(.76,1.091),
                                  2+(row+col)%3,(row+3*col)%4==1)
            for row in range(2):
                for col in range(7):
                    x=(col-3)*20.7
                    y=side*(102.+row*22.)
                    if side<0 and abs(x)<43 and row==0:continue
                    self.district(x,y,angle,self.g.uniform(.7,.94),2+(row+col)%3,
                                  col in (1,5) and row==0)
        # The tallest columns stand to either side of the descent so neither
        # their stems nor their lift towers ever cross the optical instrument.
        for group in (
                [(-113.,-9.,31.,6.3),(-104.,-2.,21.,5.1),(-106.,3.4,15.,3.2)],
                [(-95.,42.,16.,4.41),(-102.,45.,14.,3.3)],
                [(-132.,22.,20.,5.3),(-141.,17.,16.,4.7),(-139.,23.,12.6,3.8)],
                [(88.,-28.,15.,4.4),(82.,-31.,11.1,3.11)],
                [(112.,38.,21.,6.47),(101.,44.,17.,5.29)],
                [(68.,-69.,17.,4.62),(75.,-71.,11.6,3.6)],
                [(-29.,-93.,13.,4.48),(-36.,-92.,11.,3.82)]):
            first=group[0]
            for j,(x,y,h,w) in enumerate(group):
                self.column(x,y,h,w,.16 if x<0 else -.26,j==0)
                if not j:continue
                for k in range(3):
                    z=h*.65+k*.371
                    self.c.wire((x,y,z),(first[0],first[1],z),.259,.27 if k==2 else .048)
        self.south()
        from .wharf import landscape
        landscape(self.c)


def shops(c,site,angle,r,tier,side):
    """Individual substations, lithography halls, and the rack roof trusses."""
    for direction in (-1.,1.):
        def p(x,y,h):
            return site(direction*x,y-r,h+5.2)
        def add(kind,x,y,h,w,d,z):
            c.add(kind,p(x,y,h),(w,d,z),angle)
        def link(a,b,w,power=.0):
            c.wire(p(*a),p(*b),w,power)
        if tier==0:
            for i in range(10):
                x=3.8+3.83*i
                if side==0 and x<31.:continue
                add('quay',x,5.38,.0,3.49,6.46,.216)
                if i%3==2:
                    # Pairs of large finned heat sinks on staggered plinths.
                    for v in (3.87,6.7):
                        add('silo',x,v,.214,2.74,2.74,2.31)
                        add('drum',x,v,2.52,.742,.742,.44)
                        link((x-1.26,v,2.56),(x+1.26,v,2.56),.112,.27)
                else:
                    for v in (3.26,5.4,7.54):
                        if v==3.26 or i%3==1:
                            c.add('transformer',p(x,v,.218),1.58,angle)
                        else:add('works',x,v,.214,2.82,1.73,1.56)
                    for off in (-1.33,1.33):
                        link((x+off,2.3,.19),(x+off,2.3,2.74),.143,.059)
                        link((x+off,2.3,2.74),(x+off,8.23,2.74),.113,.33)
                        link((x+off,8.23,2.74),(x+off,8.23,.19),.143,.059)
                for off in (.0,.32,.51):
                    link((x-1.93,2.02-off,.41),(x+1.93,2.02-off,.41),.126,.31)
        elif tier==1:
            for i in range(5):
                x=8.53+5.2*i
                if i in (1,3) or (i==4 and direction<0 and side%2):
                    # Open maintenance bays. Cantilever decks are reached from
                    # the rim by a flight of stairs between two guard rails.
                    h=2.03 if i==1 else 3.19
                    add('quay',x,5.94,h-.19,4.54,4.61,.19)
                    add('works',x,6.57,.0,3.68,2.71,h-.17)
                    for d in (-1,1):
                        u=x+1.93*d
                        add('fin',u,3.92,.0,.39,.442,h)
                        link((u,4.03,.21),(u,5.84,h-.187),.134)
                        for j in range(6):
                            v=3.73+.869*j
                            link((u,v,h),(u,v,h+.614),.071)
                        for k in (.29,.612):
                            link((u,3.73,h+k),(u,8.14,h+k),.073,.49 if k>.3 else .024)
                        # Parallel coolant returns with sleeves at each elbow.
                        for j in range(3):
                            u0=x+d*(1.03+.34*j)
                            elbow=h+.34-.205*j
                            link((u0,1.96,.034),(u0,1.96,elbow),.257,.027)
                            link((u0,1.96,elbow),(u0,3.71,elbow),.251,.039)
                            link((u0,1.96,elbow-.226),(u0,1.96,elbow+.072),.32,.115)
                            link((u0,1.885,elbow),(u0,2.31,elbow),.32,.092)
                    for j in range(17):
                        v=.926+.162*j
                        t=h*j/17
                        add('quay',x,v,t,1.44,.212,.122)
                        if j%4==0:
                            for d in (-.666,.666):
                                link((x+d,v,t),(x+d,v,t+.61),.059)
                    for d in (-.666,.666):
                        link((x+d,.88,.61),(x+d,3.79,h+.61),.067,.472)
                        link((x+d,.88,.0),(x+d,3.79,h),.13)
                    for k in range(4):
                        v=5.54+k*.526
                        z=h+.3+(k%2)*.59
                        link((x-2.67,v,z),(x+2.67,v,z),.368,.028)
                        for d in (-1.,1.):
                            u=x+d*2.67
                            link((u,v,z),(u,v,.1),.369,.042)
                    for d in (-1.,1.):
                        add('kiln',x+d*1.13,7.57,h,.86,.76,1.93 if i==1 else .853)
                    continue
                h=1.19+.84*(i%2)+.11*side
                add('works',x,5.19,0.,4.94,6.51,h)
                add('quay',x,5.19,h,4.87,6.43,.11)
                for d in (-1,1):
                    u=x+1.17*d
                    add('works',u,5.17,h+.11,1.96,5.91,.54)
                    for v in (3.27,5.19,7.11):
                        add('silo',u,v,h+.63,1.49,1.49,.35)
                        add('drum',u,v,h+.98,.64,.64,.086)
                    for v in (.0,.24):
                        link((u+v,2.12,h+.23),(u+v,1.74,h+.23),.139,.071)
                        link((u+v,1.74,h+.23),(u+v,1.74,.053),.139,.21)
            if side:
                for x in (1.86,4.27):
                    add('works',x,5.47,.0,2.27,6.15,1.37)
                    for v in (3.74,5.69,7.47):
                        add('drum',x,v,1.37,1.56,1.56,.28)
        elif tier in (2,3):
            rows=4 if tier==2 else 2
            for i in range(rows):
                x=5.15+4.65*i
                for d in (-1.,1.):
                    u=x+1.94*d
                    link((u,1.46,.01),(u,1.46,3.81),.11,.023)
                    link((u,1.46,3.81),(u,8.7,3.81),.11,.19)
                    link((u,8.7,3.81),(u,8.7,.01),.11,.023)
                if (i+tier+side)%3==0:continue
                # Offset louvers leave alternating rows open to the sky.
                for j in range(9):
                    v=1.67+.831*j
                    add('quay',x,v,3.67,4.03,.37,.153)
                for u in (x-.49,x,x+.49):
                    link((u,1.44,3.88),(u,8.73,3.88),.206,.12)
        if tier<4:
            # Radial drums lock the end of each terrace to its diagonal bevel.
            x=r-(4.27 if r>=40 else 3.62)
            y=2.64
            add('silo',x,y,.0,2.14,2.14,2.72)
            add('drum',x,y,2.71,1.25,1.25,.419)
            if side%2:
                add('stack',x,y,3.,.84,.84,1.46)
