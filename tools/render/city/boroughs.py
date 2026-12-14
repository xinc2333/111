"""High-density river districts. Each district follows its own tangent to the water."""
from math import sin,cos,hypot,atan2,pi
import numpy as np

def cityscape(c):
    gen=np.random.default_rng(92725)
    def block(x,y,h,w,d,a,style):
        def at(x0,y0,z):
            return np.array((x+x0*cos(a)-y0*sin(a),y+x0*sin(a)+y0*cos(a),z))
        def wall(k,u,v,z,dx,dy,dz):
            c.add(k,at(u,v,z),(dx,dy,dz),a)
        # Broken streets of workshops, lift towers, archives, heat exchangers.
        if style==0:
            wall('works',0,0,0,w,d,.8*h)
            wall('quay',0,0,.795*h,w*1.07,d*1.08,.31)
            wall('kiln',.19*w,.0,.8*h,w*.42,d*.81,.2*h)
            wall('works',-.2*w,.0,.8*h,w*.28,d*.64,.097*h)
            for i in (-1,1):
                wall('fin',w*.43*i,-d*.48,0,.113*w,.14*d,h*.84)
        elif style==1:
            wall('works',0,0,0,w,d,.74*h)
            for j in range(3):
                u=(j-1)*.317*w
                wall('works',u,0,.737*h,.292*w,d*.927,h*(.12+.061*j))
                wall('quay',u,0,h*(.851+.061*j),.314*w,d*.94,.17)
        elif style==2:
            wall('kiln',0,0,0,w*.86,d*.98,h*.89)
            wall('quay',0,0,h*.853,w*.772,d*.89,.29)
            wall('silo',0,0,h*.89,min(w,d)*.53,min(w,d)*.53,.144*h)
        else:
            wall('works',0,0,0,w*.98,d*.91,h)
            wall('quay',0,0,h,w,d,.12)
            wall('works',w*.29,d*.24,h,w*.32,d*.36,.44)

    # The tall, narrow pairs are linked by inhabited galleries. Nothing at the
    # centre competes with the iris. Upper storeys are visible above the inversion.
    def arcology(x,y,h,w,theta,profile):
        def at(u,v,z):
            return np.array([x+w*(u*cos(theta)-v*sin(theta)),y+w*(u*sin(theta)+v*cos(theta)),z*h])
        def lump(k,u,v,z,a,b,l):
            c.add(k,at(u,v,z),(w*a,w*b,h*l),theta)
        if profile==1:
            for j in range(3):
                u=(j-1)*.78
                height=(.59,1.,.78)[j]
                lump('silo',u,0.,.0,.75,.75,height*.88)
                lump('drum',u,0.,height*.867,.79,.79,.018)
                lump('silo',u,0.,height*.882,.64,.64,.098*height)
                for k in range(6):
                    a=pi*k/3
                    c.wire(at(u+.37*cos(a),.37*sin(a),.0),at(u+.37*cos(a),.37*sin(a),height*.86),.143,.16)
                c.wire(at(u,0,height*.94),at(u,0,height+.044),.135,.64)
                c.add('node',at(u,0,height+.046),.237,lamp=2.68)
            return
        if profile==2:
            # A slotted cooling facade, wider at the feet, two unequal spires.
            for s in (-1.,1.):
                z=.76+.084*s
                lump('kiln',.426*s,0.,0.,.615,1.03,z)
                lump('quay',.426*s,0.,z,.503,.86,.012)
                lump('works',.426*s,0.,z+.011,.325,.71,.093)
                c.wire(at(.426*s,0.,z+.098),at(.426*s,0.,z+.179),.15,.36)
                for d in (-1.,1.):
                    c.wire(at(s*.93,d*.51,.0),at(s*.611,d*.36,z),.47,.052)
            for z in (.26,.29,.52,.62):
                lump('works',0,0,z,1.17,.57,.037)
        else:
            lump('works',0,0,0.,1.33,.89,.47)
            for j in range(5):
                z=.45+j*.097
                lump('kiln',.058*j,0,z,1.16-.162*j,.87-.072*j,.113)
                lump('quay',.058*j,0,z+.104,1.09-.15*j,.866-.083*j,.013)
            for s in (-1.,1.):
                lump('fin',.48*s,-.416,.05,.122,.21,.53+.11*s)
                c.wire(at(.254,.173*s,.932),at(.254,.173*s,1.05+.05*s),.179,.33)
    for args in [(-132.,-32.,27.,6.,.32,1),(-121.,7.,28.,6.,.31,2),
                 (-107.,25.,40.,6.7,.53,0),(-88.,28.,21.,6.,.27,1),
                 (-81.,61.,34.,6.33,.24,2),(25.,139.,38.,7.3,-.43,0),
                 (52.,133.,48.,7.7,-.32,2),(78.,101.,33.,5.9,-.36,1),
                 (98.,98.,39.,6.2,.13,0),(65.,149.,28.,6.,.28,0),
                 (-71.,-145.,27.,6.,2.61,1),(45.,-170.,34.,6.1,2.85,2)]:
        arcology(*args)
    # Group low roofs in perimeter blocks. Arterial gaps keep a legible street grid.
    for x0,y0,angle,n,m,peak in [(-139.,-27.,.26,15,7,15.),(-111.,31.,.32,15,8,21.),
                (-83.,85.,-.24,12,5,19.),(46.,132.,-.15,19,8,21.),(102.,76.,.13,13,7,16.),
                (-25.,151.,-.19,10,7,19.),(-46.,-164.,-.26,15,6,13.),(36.,-165.,.12,15,7,14.)]:
        for i in range(n):
            for j in range(m):
                if i%5==4 or j%6==5 or gen.random()<.12:continue
                u=(i-.5*n)*4.61
                v=(j-.5*m)*5.78
                x=x0+u*cos(angle)-v*sin(angle)
                y=y0+v*cos(angle)+u*sin(angle)
                h=(.34+.84*gen.random()**2)*peak
                block(x,y,h,gen.uniform(2.8,4.38),gen.uniform(3.78,5.41),angle,gen.integers(0,4))
    # The upper railway sweeps out of the basin through the eastern districts.
    for sign in (-1.,1.):
        def route(i):
            return np.array([sign*(98.-.37*i+6.41*sin(i*.16)),i*5.32-61.,7.78+1.84*sin(i*.14)])
        for i in range(40):
            a,b=route(i),route(i+1)
            dx,dy,dz=b-a
            yaw=atan2(dy,dx)
            c.add('quay',(a[0],a[1],0.),(.87,1.42,a[2]),yaw)
            c.add('quay',(a+b)*.5,(hypot(dx,dy,dz)+.16,1.94,.49),yaw,atan2(dz,hypot(dx,dy)))
            for d in (-1.,1.):
                shift=np.array([d*.88,0.,.58])
                c.wire(a+shift,b+shift,.16,1.25 if d==1 else .52)
            if not i%2:c.add('node',a+[.77,0.,.88],.23,lamp=1.86)
