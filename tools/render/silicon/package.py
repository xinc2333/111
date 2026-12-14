"""An exposed accelerator package on a cutaway organic buildup substrate."""
from math import cos, sin, pi
from random import Random
from geometry import Mesh, material, shade, mix, unit_circle


RESIST = material('172928', .21, .39)
GRAPHITE = material('1c2023', .45, .35)
BLACK = material('0e151b', .35, .4)
VIA = material('0a100f', .29, .47)
PALLADIUM = material('e0decc', .85, .22)
SOLDER = material('aaaeb1', .84, .27)
NICKEL = material('6c7679', .76, .31)
COPPER = material('d3874e', .91, .26)
GOLD = material('efbe6d', .89, .21)
BRONZE = material('916141', .78, .3)
MASKED = material('445248', .51, .38)
OXIDE = material('222b35', .55, .18)
SILICON = material('48525f', .72, .17)
BLUE = material('71aab4', .71, .21)
LILAC = material('877e9b', .69, .23)
GLINT = material('ffcf78', .67, .22, .39)
PALE = material('c7cbcd', .71, .21)
SIGNS = (-1,1)


def solder_ball(b,x,y):
    """One reflowed contact with a flattened foot and smooth radial normals."""
    k = len(b.v)
    count = 12
    circle = unit_circle(count)
    for i,(z,r,nz) in enumerate(((0,4.,-.76),(1.7,6.2,-.47),(4.8,7.,0.),(9.,5.2,.69))):
        a = (1.-nz*nz)**.5
        for j,(dx,dy) in enumerate(circle):
            b.v.append((x+r*dx,y+r*dy,z,a*dx,a*dy,nz,*SOLDER))
            if i:
                u,v = k+j, k+(j+1)%count
                b.t.extend(((u-count,v-count,v),(u-count,v,u)))
        k += count
    b.face(((x+4*dx,y+4*dy,0) for dx,dy in circle[::-1]),SOLDER,(0,0,-1))


def substrate(b):
    b.group('solder contacts')
    for i in range(-14,15):
        for j in range(-14,15):
            if max(abs(i),abs(j)) <= 3 or (abs(i)==abs(j)==14):
                continue
            solder_ball(b,i*32,j*32)
    b.group('laminate')
    b.box(0,0,995,995,8.7,12,GRAPHITE,.65,8,5,base=True)
    for j,mat in enumerate((BRONZE,RESIST,GRAPHITE,COPPER,GRAPHITE,RESIST,BRONZE)):
        b.box(0,0,998,998,12+1.4*j,13.4+1.4*j,mat,.1,9,4)
    b.box(0,0,1000,1000,21.8,26,RESIST,1.8,10,6,edge=MASKED)
    b.frame(0,0,989,989,1.2,26.12,BRONZE)
    b.frame(0,0,980,980,2.1,26.12,MASKED)
    # Registration targets. A single triangular marker indexes the pin-one corner.
    for sx in SIGNS:
        for sy in SIGNS:
            x,y = 451*sx,451*sy
            for r,z,m in ((23,26.2,BLACK),(20,26.3,BRONZE),(18.8,26.4,GOLD),
                          (15.9,26.5,BLACK),(11.8,26.6,GOLD),(9.9,26.7,PALLADIUM)):
                b.pad(x,y,r,z,m,48)
            for j in range(4):
                dx,dy = cos(j*pi/2),sin(j*pi/2)
                b.wire(((x+12*dx,y+12*dy),(x+24*dx,y+24*dy)),1.3,26.74,GOLD)
    b.poly([(-483,-483),(-460,-483),(-483,-460)],26.24,GOLD)
    for d in SIGNS:
        for i in range(-52,53):
            x = i*8
            color = GOLD if i%11 in (0,1) else BRONZE
            b.rect(x,481*d,4.6,8.4,26.35,color)
            b.rect(481*d,x,8.4,4.6,26.35,color)
    # A softened contact shadow under the interposer.
    for w,h,z,t in ((783,595,26.24,.74),(773,584,26.37,.47),(762,575,26.46,.25)):
        b.rect(0,0,w,h,z,shade(RESIST,t))


def via(b,x,y,r,z,mat=GOLD):
    c = unit_circle(10)
    def layer(rad,top):
        return [(x+i*r*rad,y+j*r*rad,top) for i,j in c]
    b.bars(layer(1.,26.36),layer(.93,z),shade(mat,.82))
    b.bars(layer(.93,z),layer(.55,z),mat)
    b.bars(layer(.55,z),layer(.44,z-.18),BRONZE)
    b.pad(x,y,r*.44,z-.18,VIA,10)


def routing(b,rng):
    b.group('fan-out, dogbones and vias')
    for sx in SIGNS:
        for sy in SIGNS:
            # Bundled data buses leave each long edge. The short sections
            # nest between the two ranks of MLCCs, with a second copper layer below.
            for group in range(9):
                for j in range(10):
                    x = 6.5+group*39.4+j*3.05
                    a = 290+2.2*(9-j)+group%3*8
                    spread = 5+group*7.1
                    tip = 420 + ((group+1)%3)*17 + (j%3)*4.8
                    u = x+spread
                    path = [(x,278),(x,a),(u, a+spread),(u,tip)]
                    copper = rng.choice((BRONZE,MASKED,MASKED,COPPER,BRONZE,BRONZE))
                    if j in (0,9):
                        copper = GOLD if group%2 else COPPER
                    b.wire([(sx*xx,sy*yy) for xx,yy in path],1.47,26.65,copper,.66)
                    via(b,sx*u,sy*tip,1.91,26.97,copper)
                    if j%2 == 0:
                        y2 = 460+(j//2%2)*6
                        b.wire([(sx*xx,sy*yy) for xx,yy in
                                ((u,tip+1.5),(u,y2-6),(u+6,y2),(u+6,475))],
                               1.2,26.56,MASKED)
                    if j%3 == 0:
                        x2 = x+2
                        y2 = 343+7*(j//3)+group%3*2.5
                        b.wire([(sx*xx,sy*yy) for xx,yy in
                                ((x2,281),(x2,y2-5),(x2-5,y2),(x2-5,398))],
                               .77,26.48,MASKED)
            for group in range(8):
                for j in range(10):
                    y = 6+group*33+j*2.71
                    start = 380+(9-j)*1.42+group%3*5
                    dy = 5+group*3.9
                    tip = 449+6*(j%3)+(group%2)*5
                    color = rng.choice((BRONZE,MASKED,COPPER,MASKED,BRONZE))
                    if j in (0,1): color = GOLD
                    b.wire([(sx*xx,sy*yy) for xx,yy in
                            ((374,y),(start,y),(start+dy,y+dy),(tip,y+dy))],1.3,26.64,color,.65)
                    via(b,sx*tip,sy*(y+dy),1.77,26.96,color)
            # Forty-five degree corner bundles to test points in the keep-out zone.
            for j in range(24):
                u = 347+3.15*j
                v = 288+2.4*j
                x,y = 399+2.6*j,v+52-.55*j
                if j < 8: continue
                c = rng.choice((MASKED,BRONZE,BRONZE,GOLD))
                b.wire([(sx*xx,sy*yy) for xx,yy in ((u,v-18),(u,v),(x,y),(x,417))],
                       1.41,26.52,c)
                via(b,sx*x,sy*417,1.8,26.95,c)


def capacitor(b,x,y,vertical,scale,ceramic):
    """Terminated multilayer ceramic capacitor and its reflow pads."""
    def pin(offset,w,h,z0,z1,mat,bevel=0):
        dx = 0 if vertical else offset*scale
        dy = offset*scale if vertical else 0
        if vertical: w,h = h,w
        b.box(x+dx,y+dy,w*scale,h*scale,27+z0*scale,27+z1*scale,mat,bevel*scale)
    w,h = (14,28) if vertical else (28,14)
    b.rect(x,y,(w+3)*scale,(h+3)*scale,27.22,shade(BLACK,.57))
    pin(0,12,10.3,.72,9.22,ceramic,.82)
    for sign in SIGNS:
        pin(9*sign,9.3,12,-1.5,1.47,BRONZE,.48)
        pin(8.2*sign,5.85,11.35,1.39,9.5,SOLDER,1.15)


def passives(b,rng):
    b.group('decoupling and trim')
    body = (material('9a7855',.21,.39),material('c8b593',.2,.34),
            material('414043',.31,.47),material('544c46',.32,.42))
    for sign in SIGNS:
        for j in range(-4,5):
            for k in range(5):
                capacitor(b,j*86+(k-2)*14.2,sign*315,True,.91,body[j%4])
            for k in range(3):
                capacitor(b,j*83+(k-1)*23,sign*397,False,.71,body[(j+1)%4])
        for j in range(-3,4):
            for k in range(4):
                capacitor(b,sign*415,j*82+(k-1.5)*15,False,1.,body[j%4])
        for d in SIGNS:
            for j in range(5):
                for k in range(2):
                    x,y = sign*(407+31*k),d*(319+j*16)
                    capacitor(b,x,y,False,.91,rng.choice(body))
            for j in range(8):
                via(b,sign*(346+j*9),d*445,3.72,27.18,GOLD)
                b.rect(sign*(346+j*9),d*459,5,6,27.16,SOLDER)


def carrier(b):
    b.group('interposer')
    for w,h,z0,z1,c,edge in ((754,565,26.2,30.4,BLACK,NICKEL),
                              (752,563,30.4,32.8,COPPER,GOLD),
                              (748,559,32.8,38.4,GRAPHITE,SOLDER),
                              (741,551,38.4,40,OXIDE,PALLADIUM)):
        b.box(0,0,w,h,z0,z1,c,1,7,3,edge=edge)
    b.frame(0,0,733,543,1.8,40.05,GOLD)
    b.frame(0,0,725,535,1.1,40.08,NICKEL)
    # Banks of plated microbumps under each exposed escape lane.
    for d in SIGNS:
        for i in range(-67,68):
            b.rect(i*5.3,262*d,3.2,4.95,40.43, GOLD if i%5 else PALLADIUM)
        for i in range(-41,42):
            b.rect(360*d,i*6.16,2.8,3.76,40.46,SOLDER)
        for i in range(-47,48):
            x = i*4.2
            c = COPPER if i%3 else GOLD
            if i:
                b.wire([(x,d*239),(x,d*246),(x*1.04,d*(246+abs(x)*.04)),
                        (x*1.04,d*258)],1.9,40.32,c)
            else:
                b.rect(0,d*248,2,17,40.32,c)
        for k in range(-1,3):
            y = (k-.5)*130
            for i in range(-24,25):
                v = y+2.1*i
                x = 214+.125*abs(i)
                delta = .21*abs(i)+.55
                c = GOLD if i%4 == 0 else COPPER
                b.wire([(208*d,v),(x*d,v),((x+delta)*d,v+delta),(240*d,v+delta)],
                       1.15,40.56,c)
                b.box(228*d,v+delta,3.8,1.7,40,40.74,PALLADIUM,.16)


def hbm(b):
    b.group('eight HBM stacks')
    for sign in SIGNS:
        for row in range(4):
            x,y = 295*sign,(row-1.5)*130
            b.box(x,y,125,116,40.1,44,BLACK,.86,2.7,2,edge=NICKEL)
            b.box(x,y,123,114,44,45.2,GOLD,.25,2.4,2)
            for layer in range(8):
                z = 45.2+layer*3.33
                b.box(x,y,120,111,z,z+.65,BRONZE,0,1.7)
                b.box(x,y,122,113,z+.65,z+3.33,GRAPHITE,.6,1.9,
                      edge=NICKEL if layer%2 else SILICON)
            z = 45.2+8*3.33
            b.box(x,y,123,114,z,76,BLACK,1.27,2.7,2,edge=SOLDER)
            b.frame(x,y,117,108,.68,76.09,BRONZE)
            b.rect(x,y,111,102,76.13,OXIDE)
            # Each memory stack has a darker central TSV channel and two DRAM banks.
            for s in SIGNS:
                for bank in range(4):
                    cy = y+(bank-1.5)*23.2
                    cx = x+s*26.8
                    b.rect(cx,cy,44.8,21.64,76.18,shade(SILICON,.72 if bank%2 else .78))
                    for j in range(11):
                        u = cx+3.94*(j-5)
                        b.rect(u,cy,2.45,19.9,76.25,shade(OXIDE,.92 if j%3 else .76))
                    b.rect(x+s*50.95,cy,1.3,21,76.3,NICKEL)
                    b.rect(x+s*3.6,cy,.81,21.6,76.3,BRONZE)
                for j in range(16):
                    b.box(x+s*1.6,y+(j-7.5)*5.9,1.38,2.6,76.08,76.42,
                          GOLD if j%5==0 else NICKEL,.16)
            b.pad(x-53,y-48,2.15,76.49,GOLD,18)
            for j in range(11):
                b.rect(x+50-j*3.45,y+48,2.25,2.3,76.4,NICKEL)


def logic_bank(b,x,y,sx,sy,mat,memory):
    """Tensor register islands with paired arrays of repeated standard cells."""
    b.rect(x,y,48.8,42.6,75.2,mat)
    for d in SIGNS:
        cx = x+d*11.86
        b.rect(cx,y,22.84,40.11,75.29,shade(mat,.62 if d==sx else .83))
        for k in range(4):
            cy = y+sy*(k*8.78-10.5)
            b.rect(cx,cy,21.4,7.89,75.41,shade(mat,1.19 if k%2 else .93))
            if memory:
                for v in range(12):
                    u = cx+(v-5.5)*1.71
                    b.box(u,cy,1.11,5.97,75.41,75.65,shade(mat,.59 if v%3==0 else .77))
                for s in SIGNS:
                    b.rect(cx,cy+s*1.46,20.18,.38,75.72,shade(mat,1.26))
            else:
                for v in range(6):
                    u = cx+(v-2.5)*3.46
                    b.rect(u,cy,2.56,5.97,75.5,shade(mat,.66 if v%3==0 else .79))
                    for s in SIGNS:
                        b.box(u,cy+s*1.52,1.48,1.19,75.45,75.63,shade(mat,1.48),.08)
            b.rect(cx,cy+sy*3.6,21.25,.39,75.67,BRONZE)
        for t in range(7):
            b.rect(cx+sx*(t-3)*3.08,y-sy*17.79,2.15,2.65,75.42,
                   GOLD if t in (0,4) else shade(mat,1.61))
    b.rect(x,y,.67,40,75.6,GOLD)


def die(b,rng):
    b.group('logic die')
    b.box(0,0,426,484,40.14,45,BLACK,1.,3,2,edge=NICKEL)
    b.box(0,0,424,482,45,47.2,GOLD,.6,2,2)
    b.box(0,0,422,480,47.2,69.4,OXIDE,1.25,2.2,2,edge=PALE)
    for j in range(5):
        b.frame(0,0,421-2*j,479-2*j,.85,69.55,BRONZE if j%2 else GOLD)
    b.box(0,0,413,471,69.41,74.8,BLACK,2.15,3.3,3,edge=SOLDER)
    b.frame(0,0,406,464,1.98,74.88,GOLD)
    b.frame(0,0,400,458,1.14,74.89,NICKEL)
    b.rect(0,0,396,454,74.91,shade(OXIDE,.74))
    for sx in SIGNS:
        for sy in SIGNS:
            # The same floorplan is mirrored in all four quadrants.
            for col in range(3):
                for row in range(4):
                    x,y = sx*(41+col*52.3),sy*(39+row*48)
                    mat = mix(BLUE,LILAC,.33+.25*cos(.023*x+.012*y))
                    mat = shade(mat, .84+.097*sin(.024*x-.014*y)+rng.uniform(-.04,.04))
                    logic_bank(b,x,y,sx,sy,mat,col==1 and row%2==0)
                    # Bit lines between adjacent banks.
                    for lane in range(3):
                        b.rect(x,y+sy*(22.4+1.14*lane),51.46,.61,75.73,
                               COPPER if lane==1 else SOLDER)
                for lane in range(3):
                    b.rect(x+sx*(24.95+.93*lane),sy*111,.48,189,75.78,
                           GOLD if lane==1 else COPPER)
            # I/O PHY and dense L2 strips on the periphery of the exposed die.
            for j in range(16):
                x = sx*(11.5+j*11.45)
                y = sy*216.1
                b.rect(x,y,10.4,16.6,75.13,shade(SILICON,1.21))
                for k in range(4):
                    b.rect(x+sx*(k-1.5)*2.3,y,1.58,14.8,75.3,
                           LILAC if j%3 else NICKEL)
                b.rect(x,y-5.94*sy,9.3,1.1,75.41,GOLD)
            for j in range(17):
                cy = sy*(8.3+j*12.8)
                b.rect(sx*185.2,cy,20.8,11.4,75.1,shade(SILICON,1.4))
                for k in range(5):
                    b.rect(sx*185.2,cy+(k-2)*2.02,19.2,1.29,75.34,
                           NICKEL if j%3 else LILAC)
                    b.rect(sx*193.1,cy+(k-2)*2.02,1.86,1.18,75.43,GOLD)
            # Short doglegs fan out from the two perpendicular power spines.
            for j in range(4):
                for k in range(5):
                    x,y = 7.6+k*1.48,30+46*j+k*3.1
                    b.wire([(x*sx,(y-13)*sy),(x*sx,y*sy),((x+1.4)*sx,(y+1.4)*sy),
                            (16.5*sx,(y+1.4)*sy)],.86,75.96,(GOLD,BRONZE)[k%2])
    b.group('mesh interconnect')
    for d in SIGNS:
        for i in range(9):
            t = 1+i*1.48
            color = (GLINT,GOLD,COPPER,BRONZE,PALE,COPPER,BRONZE,GOLD,SOLDER)[i]
            b.box(0,d*t,347,1 if i%2 else .81,74.9,75.93,color,.12)
            b.box(d*t,0,1 if i%2 else .81,414,75.89,76.18,color,.12)
        for j in range(-13,14):
            for k in range(3):
                b.rect(j*12.3,d*(3.5+k*3.7),5.8,2.41,76.28,OXIDE)
                b.rect(j*12.3,d*(3.5+k*3.7),4.3,1.6,76.38,shade(PALE,.91))
                b.rect(d*(2.6+k*3.4),j*14.6,2.5,8.9,76.41,OXIDE)
                b.rect(d*(2.6+k*3.4),j*14.6,1.8,7.8,76.53,
                       GOLD if k%2 else NICKEL)
    b.rect(0,0,29,29,76.58,BLACK)
    b.frame(0,0,28,28,.83,76.67,GOLD)
    for i in range(-4,5):
        for j in range(-4,5):
            b.rect(i*2.83,j*2.83,2.34,2.34,76.77,BLUE if (i+j)%3 else LILAC)
            b.box(i*2.83,j*2.83,1.49,1.49,76.73,77.,GLINT if i==j or i==-j else SOLDER,.12)


def package(path):
    rng = Random(731)
    b = Mesh()
    substrate(b)
    routing(b,rng)
    passives(b,rng)
    carrier(b)
    hbm(b)
    die(b,rng)
    b.save(path)


if __name__ == '__main__':
    package('chip.npz')
