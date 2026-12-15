"""Parametric machinery, galleries and power distribution for the final shot."""
from math import cos, sin, pi, tau

import numpy as np

from .. import forge
from . import infrastructure, meridian


class Engine(forge.Assembly):
    """The industrial chamber seen through one element of the input field."""
    chimneys=forge.CHIMNEYS

    def build(self):
        # Build the computing equipment alone. No harbour, housing, roads,
        # traffic, or skyline is instantiated in this version.
        self.add('field',(0.,0.,-.9),(1600,1600,.9))
        self.terraces()
        self.dome()
        forge.install(self)
        forge.synapses(self)
        self.halls()
        self.dielectric()
        self.power()
        self.probe_station()
        from .filigree import weave
        weave(self)
        self.aisles()
        self.enclosure()
        self.substrate()
        from .backplane import connect
        connect(self)
        for k,v in self.parts.items():
            self.parts[k]=np.asarray(v,'f')
        return self

    def panel(self,x,y,z,w,l,h,m,angle=0.):
        self.add('baffle',(x,y,z),(w,l,h),angle,lamp=m,seed=5.)

    def lead(self,a,b,w,m=1):
        self.wire(a,b,w,m,seed=5.,kind='return')

    def aisles(self):
        # Repeated removable compute drawers and paired high-speed links.
        for d in (-1,1):
            for k in (0,1):
                floor=20.8-5.2*k
                for i in range(16):
                    y=-10.73-10*k-.523*i
                    if not k or d<0 or i in (1,7,13,15):
                        self.panel(d*.83,y,floor+1.4,.079,.461,1.57 if not k else 1.09,10)
                        for j in range(5):
                            z=floor+1.51+j*(.294 if not k else .192)
                            self.block(d*.777,y,z,.046,.453,.026,1)
                            self.lead((d*.75,y-.184,z+.037),(d*.75,y-.084,z+.037),.019,1)
                for j in range(5):
                    x=d*(.56+j*.078)
                    self.lead((x,-10.71-k*10,floor+.188),(x,-19.24-k*10,floor+.188),.046,j%2+1)
            # The die table is the source for the same repeated packages on
            # each bank. It stays legible even when seen through the coolant loop.
            for j in range(6):
                for i in range(3):
                    x=d*(6.55+2.64*j)
                    self.panel(x,-31.84-i*2.78,10.65,2.46,2.46,.35,14)
            for j in range(5):
                x=d*(9.57+j*3.7)
                for y in (-24.,-29.,-35.,-41.):
                    self.panel(x,y,15.72 if y>-30 else 10.49,3.32,1.13,3.74,10)
        # Via fences and alternating copper and ceramic traces around the core.
        for j in range(4):
            angle=pi*.5*j-.178
            def tap(x,y,z):
                return (x*cos(angle)-y*sin(angle),-35.5+x*sin(angle)+y*cos(angle),z)
            for k in range(32):
                y=(k-15.5)*.032
                self.lead(tap(.426,y,10.834),tap(.66,y,10.834),.012,1 if k%4 else 2)

    def cabinet(self,x,y,angle,w,h,z=0.):
        u,v=cos(angle),sin(angle)
        self.panel(x,y,z,w,3.1,h,10,angle)
        for d in (-1,1):
            self.panel(x+u*w*.49*d,y+v*w*.49*d,z,.35,3.43,h+.17,0,angle)
        for top in (z,z+h-.38):
            self.panel(x,y,top,w+.18,3.65,.38,3,angle)

    def enclosure(self):
        # A continuous gallery under a single roof. Side frames, consoles and
        # pipe bridges pass in front of the more distant rows of modules.
        for d,y in ((-1,-154.),(1,69.)):
            self.panel(0,y+d*2.,0,222.,3.1,112.,0)
            for j in range(-10,11):
                x=j*9.74
                for k in range(6):
                    self.cabinet(x,y-d*.59,0.,9.44,10.,10.86*k)
                for u in (-2.96,-1.48,0.,1.48,2.96):
                    self.pipe((x+u,y-d*2.,65.),(x+u,y-d*2.,99.),1.188,1)
                for k in range(7):
                    z=k*10.86
                    self.panel(x,y-d*3.12,z,9.99,2.11,.54,0)
                    self.lead((x-4.91,y-d*4.05,z+.91),(x+4.91,y-d*4.05,z+.91),.123,3)
                    for n in range(7):
                        self.pipe((x-4.79+n*1.48,y-d*4.,z),(x-4.79+n*1.48,y-d*4.,z+1.37),.084)
            for j in range(-5,6):
                x=19.48*j+4.87
                self.panel(x,y-d*4.6,0,2.01,5.6,96.,0)
                for s in (-1,1):
                    self.pipe((x+s*.71,y-d*7.48,0),(x+s*.71,y-d*7.48,92.),.336,1)
                for z in range(3,85,7):
                    self.panel(x,y-d*7.42,z,1.64,.47,.34,1)
        for d in (-1,1):
            self.panel(d*104,-39.,0,4.,236.,112.,0)
            for j in range(20):
                y=55.-10.44*j
                self.panel(d*98.,y,0,6.,1.,90.,0)
                for z in range(0,72,12):
                    self.cabinet(d*96.,y,pi/2,9.98,11.,z)
                for k in range(4):
                    self.pipe((d*(85+k*1.35),y,41.3),(d*(85+k*1.35),y-10.44,41.3),1.24,1)
                # Lower power shelves around the processor bed.
                if j<13:
                    for k in range(3):
                        self.cabinet(d*69.,y,pi/2,9.48,6.4,6.9*k)
            for u in (54.,74.,93.):
                self.panel(d*u,-42.,80.,1.21,218.,2.4,0)
                self.lead((d*u,-149.,79.72),(d*u,65.,79.72),.417,3)
        self.panel(0,-39.,101.,219.,235.,4.,0)
        for j in range(14):
            y=-146.+j*15.69
            for z in (78.,84.):
                self.panel(0,y,z,206.,1.62,.93,0)
            for n in range(-16,16):
                self.pipe((n*6.25,y,78.58+5.68*(n%2)),((n+1)*6.25,y,84.26-5.68*(n%2)),.72,1)

    def substrate(self):
        # The last view resolves into a circuit board: banks of processor
        # packages replace the districts that used to surround the stepped die.
        for d in (-1,1):
            for y in range(-68,53,12):
                for j in range(3):
                    x=d*(55.+j*12.75)
                    self.panel(x,y,0,9.27,9.27,1.11,14)
                    for n in range(-3,4):
                        self.lead((x,y+n*.33,1.16),(x-10.*d,y+n*.33,1.16),.149,2 if n%2 else 1)
        # Incoming fan of the vertical interconnects on the two long edges.
        for d in (-1,1):
            for j in range(9):
                a=d*(6.92+j*4.74)
                for k in range(7):
                    x=a+d*k*.354
                    self.lead((x,-51.,4.92),(x,-51.,.36),.177,1 if k%3 else 2)
                    self.lead((x,-51.,.36),(x,-104.,.36),.157,1 if k%3 else 2)
                    self.lead((x,51.,.36),(x,65.,.36),.17,1)

    def power(self):
        super().power()
        # Keep the original stream of random seeds for the other equipment.
        self.parts['rotor'].clear()
        for side in (-1,1):
            self.gallery(side)
            for bay,y in enumerate((-56.4,-63.6)):
                self.alternator(side,y,bay)
        for x,y,h in forge.CHIMNEYS:
            self.tower_rail(x,y,h)
        self.bridges()
        infrastructure.aisle(self)
        infrastructure.aprons(self)
        infrastructure.grid(self)
        infrastructure.risers(self)
        # Remove just the long-distance power pylons and their spans. All new
        # elements use fixed seeds, so the other hardware stays in place.
        for k,group in self.parts.items():
            group[:]=[v for v in group if not (
                abs(v[0])>=36.5 and abs(v[1])>32. and
                (v[10]==2. and v[2]>7. or k=='node' and v[10]==.38
                 or k=='insulator' and v[10]==.37 or k=='transformer' and v[10]==.6))]
        self.halo()
        rng=np.random.default_rng(317)
        for x,y,z,r in rng.uniform([-3.14,-61.,.67,.002],[3.14,-44.,9.,.014],(1050,4)):
            self.add('node',(x,y,z),r,seed=4.)
        for d in (-1,1):
            self.piers(d)
            self.balcony(d,-60.63+.38*d)
            self.balcony(d,-54.29-.34*d)



    def block(self,x,y,z,l,w,h,finish=0):
        self.add('baffle',(x,y,z),(l,w,h),lamp=finish,seed=2.)

    def pipe(self,a,b,w,finish=0):
        self.wire(a,b,w,finish,seed=2.,kind='return')

    def bend(self,pts,w,finish=0):
        # Round bends in the large process lines with short tangent arcs.
        q=np.asarray(pts)
        path=[q[0]]
        for a,b,c in zip(q,q[1:],q[2:]):
            r=min(w*1.65,.45*np.linalg.norm(b-a),.45*np.linalg.norm(c-b))
            u=(a-b)/np.linalg.norm(a-b);v=(c-b)/np.linalg.norm(c-b)
            for t in np.linspace(0,pi/2,9):
                path.append(b+r*((1-sin(t))*u+(1-cos(t))*v))
        path.append(q[-1])
        for a,b in zip(path,path[1:]):
            self.pipe(a,b,w,finish)

    def rail(self,x,y0,y1,z):
        for dz in (.14,.29):
            self.pipe((x,y0,z+dz),(x,y1,z+dz),.022,1)
        for y in np.linspace(y0,y1,1+int((y1-y0)/.46)):
            self.block(x,y,z,.025,.025,.298,1)

    def gallery(self,d):
        # Cantilevered inspection deck, kerb, handrails, stair flights.
        self.block(d*2.85,-60,.99,1.44,14.7,.134)
        self.block(d*2.16,-60,1.12,.066,14.7,.068,3)
        self.rail(d*2.16,-67.34,-52.66,1.17)
        for y in np.arange(-67.,-52.6,.91):
            self.block(d*2.86,y,.87,1.54,.096,.12)
            self.pipe((d*2.24,y,.88),(d*3.77,y,.13),.09)
            self.block(d*2.15,y,.954,.043,.29,.048,4)
        for j in range(17):
            self.block(d*2.55,-67.4-j*.094,1.06-j*.065,.71,.102,.057,1)
        for x in (2.2,2.91):
            self.pipe((d*x,-67.34,1.456),(d*x,-69,.32),.033,1)
            for j in (0,5,10,16):
                self.pipe((d*x,-67.4-j*.094,1.08-j*.065),(d*x,-67.4-j*.094,1.41-j*.065),.028)
        # Twin supply and return lines disappear into the exchanger housings.
        for j in range(2):
            x=d*(1.23+j*.46)
            z=.46+j*.155
            self.bend([(x,-41.4,5.59),(x,-49.55,5.59),(x,-52.95,z),(x,-66.9,z),(d*5.2,-66.9,z)],.342,j)
            for y in np.arange(-66.,-53.,1.28):
                self.pipe((x,y,z),(x,y+.097,z),.419,1)
                self.pipe((x,y+.12,z),(x,y+.168,z),.38,0)
            for y in (-56.4,-63.6):
                self.bend([(x,y,z),(d*3.42,y,z),(d*3.42,y,1.44)],.28,j)
        for y in (-52.8,-60,-67.2):
            # Deep built-up column with bolted base and strip work light.
            self.block(d*4.44,y,.0,1.68,.57,7.87)
            for offset in (-.263,.263):
                self.block(d*4.22,y+offset,.0,1.92,.105,7.93,1)
            for z in (.32,1.21,3.02,5.72,7.14,7.84):
                self.block(d*4.21,y,z,1.99,.695,.085,1)
            self.block(d*3.22,y,2.7,.095,.057,1.53,4)
            for z in (1.43,5.47,7.28):
                self.block(d*3.17,y,z,.21,.57,.192,3)
            # Vertical maintenance ladder.
            for dy in (-.124,.124):
                self.block(d*3.47,y+dy,1.13,.045,.035,6.5,1)
            for z in np.arange(1.19,7.63,.112):
                self.pipe((d*3.463,y-.124,z),(d*3.463,y+.124,z),.022,1)
        # The pipe rack rides above the machine floor on real stanchions.
        for x in (3.44,5.34):
            self.block(d*x,-60,7.61,.264,15.57,.36)
            self.block(d*x,-60,7.96,.41,15.57,.074,1)
        for j in range(4):
            x=d*(3.57+j*.53)
            self.bend([(x,-51.7,.04),(x,-51.7,8.29),(x,-68.05,8.29),(x,-68.05,.03)],.387,1 if j%2 else 0)
            for y in np.arange(-67.,-52.,1.7):
                self.pipe((x,y,8.29),(x,y+.091,8.29),.475,1)

    def alternator(self,d,y,bay):
        self.add('rotor',(5.90*d,y,3.8),(3.48,3.48,2.86),tilt=d*pi/2,seed=.16+.31*bay)
        self.block(4.53*d,y,.01,3.14,6.24,.47)
        for s in (-1,1):
            self.block(d*4.71,y+s*2.07,.47,2.11,.68,1.29)
            self.block(d*4.71,y+s*2.07,1.71,2.29,.8,.115,1)
            # Heavy taps leading down from the stator.
            for j in range(3):
                x=d*(3.74+.31*j)
                self.bend([(x,y+s*2.73,3.16),(x,y+s*3.27,3.16),(x,y+s*3.27,.05)],.21,1)
        # Bearings and stator shoes on the front face, above the catwalk.
        def polar(x,r,t):return (d*x,y+r*cos(t),3.8+r*sin(t))
        for radius,thickness,x,m in [(2.26,.053,3.29,1),(2.34,.082,3.26,2),
                                     (2.85,.14,3.22,0),(3.05,.106,3.32,1),
                                     (3.2,.09,3.45,2)]:
            for j in range(96):
                self.pipe(polar(x,radius,j*tau/96),polar(x,radius,(j+1)*tau/96),thickness,m)
        for j in range(36):
            angle=tau*(j+.5)/36
            for k in range(5):
                t=angle+(k-2)*.025
                self.pipe(polar(3.31,2.43,t),polar(3.27,2.8,t),.061,2)
                self.pipe(polar(3.31,2.43,t),polar(3.49,2.33,t),.063,2)
            t=angle+.0873
            self.pipe(polar(3.22,2.39,t),polar(3.22,3.07,t),.128)
            for r in (2.47,2.92):
                self.pipe(polar(3.13,r,t),polar(3.29,r,t),.084,1)
        # Shaft, flanged bearing cap, and its static three-arm spider.
        for x,x2,w,m in [(2.78,3.44,1.04,0),(2.81,2.97,1.26,1),
                          (2.75,2.82,.95,2),(2.68,2.79,.81,0),(2.62,2.7,.57,1)]:
            self.add('drum',(d*x2,y,3.8),(w,w,x2-x),tilt=d*pi/2,lamp=m,seed=2.)
        for j in range(16):
            t=j*tau/16
            self.add('drum',polar(2.85,.55,t),(.083,.083,.13),tilt=d*pi/2,lamp=1,seed=2.)
            self.add('drum',polar(2.75,.55,t),(.046,.046,.044),tilt=d*pi/2,lamp=0,seed=2.)
        for j in range(3):
            t=pi/2+j*tau/3
            for offset in (-1,1):
                self.pipe(polar(2.94,.47,t+.17*offset),polar(3.23,2.36,t+.038*offset),.103,1)
                self.pipe(polar(2.9,.48,t+.11*offset),polar(3.16,2.36,t+.021*offset),.063,2)
            self.pipe(polar(2.96,.46,t),polar(3.28,2.81,t),.16)
            self.pipe(polar(3.12,2.25,t),polar(3.48,2.25,t),.34)
        # Small rim lights at the inspection stations.
        for i in range(20):
            a=i*tau/20
            u,v=cos(a),sin(a)
            def pt(r):return (3.32*d,y+r*u,3.8+r*v)
            self.pipe(pt(2.96),pt(3.11),.047,4 if i%5==0 else 1)

    def bridges(self):
        # Leave the high sightline to the crown open at the reversal.
        for y in (-52.8,-60.,-67.2):
            for d in (-1,1):
                for z in (7.84,8.41):
                    self.block(d*3.09,y,z,3.12,.31,.148)
                    self.block(d*3.09,y,z+.14,3.19,.36,.041,1)
                for i in range(6):
                    x=1.54+i*.516
                    self.pipe((d*x,y,7.96+.45*(i%2)),(d*(x+.516),y,8.41-.45*(i%2)),.103)
                self.block(d*2.21,y,7.73,.79,.24,.14,3)
                self.block(d*2.21,y,7.68,.64,.144,.057,4)
                self.pipe((d*1.73,y,7.86),(d*3.66,y,6.39),.14)

    def tower_rail(self,x,y,h):
        for rz in (.27,.81,.985):
            r=h*(.25 if rz<.5 else .207 if rz<.94 else .227)
            for j in range(48):
                a=j*tau/48
                b=(j+1)*tau/48
                def at(t,z):return (x+r*cos(t),y+r*sin(t),rz*h+z)
                self.pipe(at(a,0),at(b,0),.079)
                self.pipe(at(a,.174),at(b,.174),.019,1)
                self.pipe(at(a,0),at(a,.175),.023)
                if j%8==0:self.add('node',at(a,.19),.073,lamp=1.2,seed=0.)

    def balcony(self,d,y):
        self.block(1.69*d,y,1.152,1.48,1.43,.147,1)
        self.block(1.69*d,y,1.17,1.5,1.46,.019,2)
        for n in range(15):
            self.block((1.01+n*.096)*d,y,1.297,.078,1.43,.013)
            for t in (-.656,.656):
                self.block((1.01+n*.096)*d,y+t,1.189,.047,.12,.097,1)
        for n in range(3):
            u=(1.09+n*.537)*d
            self.block(u,y-.728,1.18,.27,.031,.021,7)
            self.block(u,y-.726,1.091,.35,.032,.069)
            self.pipe((u,y-.547,1.073),(u,y+.49,1.073),.072,1)
        for j in (-1,1):
            self.pipe((d*1.05,y+j*.59,1.14),(d*2.72,y+j*.59,.32),.106)
            self.pipe((.96*d,y+j*.689,1.26),(.96*d,y+j*.689,1.59),.028,1)
        for z in (1.43,1.563):
            self.pipe((.96*d,y+.689,z),(2.21*d,y+.689,z),.019,1)
            self.pipe((.96*d,y+.689,z),(.96*d,y-.694,z),.019,1)
        for x in (.96,1.49,2.02):
            self.pipe((x*d,y+.689,1.26),(x*d,y+.689,1.59),.028,1)
        self.attendant(d*1.30,y+.09,1.31,d)
        if d<0:self.attendant(d*1.71,y-.17,1.31,d)

    def halo(self):
        # Nested arcs and a graduated brass corona, cast around the instrument.
        for j in range(192):
            a=j*tau/192
            def pt(r,t=a):
                m=meridian
                return m.CENTRE+m.SIZE*(r*(cos(t)*m.ACROSS+sin(t)*m.POLE)-m.NORMAL*.62)
            self.pipe(pt(8.57),pt(8.57,a+tau/192),.049,6)
            if sin(a)<-.49:continue
            r=9.07+(.69 if j%3==0 else 0.)+(1.06 if j%12==0 else 0.)
            self.pipe(pt(8.18),pt(r),.116 if j%12==0 else .053,6)
            if j%12==0:self.pipe(pt(r+.22),pt(r+.45),.098,6)

    def piers(self,d):
        # Heavy fluted columns stand in pairs. Their tapered ribs point inwards,
        # keeping the silhouette of the lens free on the symmetry axis.
        for j in range(5):
            z=5.2*j
            y=-50.92+10*j
            for b in range(2):
                x=d*(6.24+1.12*j+b*2.33)
                h=7.04+1.22*j-1.23*b
                self.block(x,y,z,1.48,1.52,1.83)
                for k in range(5):
                    u=x+d*.246*(k-2)
                    t=h-.39*abs(k-2)
                    self.pipe((u,y-.38,z+1.37),(u,y-.38,z+t),.251,1)
                    self.pipe((u,y-.517,z+1.57),(u,y-.517,z+t-.1),.046,7 if k%2==0 else 2)
                    self.pipe((u,y-.38,z+t),(u-.39*d,y+.06,z+t+1.87),.179,2)
                for h0 in (1.42,h-1.36,h-.93):
                    self.block(x,y,z+h0,1.53,1.37,.16,1)
                self.pipe((x,y-.37,z+h),(x-.64*d,y+.19,z+h+2.39),.119,7)
        for j in range(6):
            y=-52.87-j*2.855
            for k in range(3):
                x=d*(3.48+.29*k)
                def cusp(t,offset):
                    return (d*(abs(x)-t*t*2.13),y+offset,7.41+3.8*t-.32*k)
                for j in range(16):
                    self.pipe(cusp(j/16,0),cusp((j+1)/16,0),.114,1)
                    self.pipe(cusp(j/16,-.055),cusp((j+1)/16,-.055),.033,7)
                self.pipe(cusp(1.,0),cusp(1.,.11),.181,2)

    def attendant(self,x,y,z,d):
        # Small figures seen mainly from behind at the guard rail. Their heads
        # turn toward the upper lens, following the line of the centre aisle.
        turn=.26 if abs(x)>1.5 else .11
        scale=(.93 if d>0 else .89 if abs(x)>1.5 else 1.)*(.99 if y>-56 else 1.)
        def at(u,v,w):
            return (x+scale*d*(u*cos(turn)-v*sin(turn)),y+scale*(v*cos(turn)+u*sin(turn)),z+scale*w)
        def part(p,size):
            self.add('node',at(*p),np.array(size)*scale,seed=3.)
        def limb(a,b,w):
            self.pipe(at(*a),at(*b),w*scale,8)
        for side in (-1,1):
            u=side*(.047 if d<0 else .038)
            stance=.036*side if abs(x)>1.5 else -.018*side
            limb((u*.62,0,.26),(u,.011+stance*.65,.141),.061)
            limb((u,.011+stance*.65,.141),(u,-.01+stance,.029),.049)
            part((u,.009+stance,.021),(.056,.108,.048))
            part((u,.008+stance*.65,.139),(.064,.072,.076))
            elbow=(side*.089,.029 if d<0 else .002,.33)
            wrist=(side*.069,.094,.269) if d<0 else (side*.032,-.065,.30)
            limb((side*.068,0,.404),elbow,.049)
            limb(elbow,wrist,.042)
            part(elbow,(.052,.055,.052))
            part(wrist,(.038,.047,.056))
            part((side*.066,.002,.405),(.063,.082,.069))
        part((.007,0.,.276),(.139,.101,.092))
        part((.0,0.,.342),(.15,.111,.217))
        part((-.005,.003,.409),(.174,.103,.077))
        part((-.01,.0,.445),(.107,.106,.053))
        part((-.011,.008,.487),(.09,.098,.11))
        part((-.014,-.003,.507),(.105,.118,.087))
        part((-.014,.011,.493),(.118,.155,.023))
        limb((0.,0.,.42),(-.012,.012,.49),.061)
        self.pipe(at(-.059,-.046,.394),at(.059,-.046,.394),.009,7)
        self.pipe(at(-.068,-.047,.30),at(.068,-.047,.30),.021,8)
        self.block(*at(.056,-.055,.261),.038,.035,.054)
