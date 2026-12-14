"""42U direct-liquid-cooled compute cabinet. One unit represents two millimetres."""

import numpy as np

from mesh import (alloy, amber, black, blue, brass, cubic, dark, green, iron, metal,
                  nickel, rubber, steel, titanium)

U = 22.225
start = 31.5
powder = metal('292E33', .54, .54)
panel = metal('3C4347', .53, .41)
grille = metal('4B555A', .6, .44)
hose = metal('151D20', .17, .42)
fiber = metal('248D99', .33, .31, .14)
warm_fiber = metal('E2A044', .25, .29, .12)
supply = metal('285167', .56, .27)
returning = metal('8B442F', .58, .27)
off = metal('27302C', .15, .25)


def front(g, x, z, y, length, r, mat, n=10):
    g.cyl((x, y, z), (x, y-length, z), r, mat, n)


def vent(g, x, z, w, h, n=7, y=-250):
    g.box((x, y, z), (w, 2, h), black)
    for v in np.linspace(z-h/2+1, z+h/2-1, n):
        g.box((x, y-1.4, v), (w, 1.6, h/n*.41), grille)
    for v in np.linspace(x-w/2, x+w/2, round(w/14)+1):
        g.box((v, y-1.6, z), (1.12, 2.1, h), dark)


def module(g, x, z, state, occupied=False):
    # Optical cage, shadowed aperture, dual LC connector and bail.
    g.box((x, -251, z), (12.4, 5, 7.8), alloy)
    g.box((x, -253.6, z), (10.9, .7, 6.05), black)
    if occupied:
        g.box((x, -256.5, z), (9.8, 5.7, 5.4), titanium)
        g.box((x, -259.4, z), (8.2, 1.1, 4.2), supply)
        for s in (-1, 1):
            g.box((x+s*1.95, -261, z), (3, 3.6, 3.5), steel)
        g.box((x, -258, z-3.26), (9.6, 1, .9), brass)
    else:
        g.box((x, -254, z-2), (6, .6, .62), bronze_gold)
    g.box((x+4.7, -252.1, z+4.65), (2.3, 3, 1.35), state)


bronze_gold = metal('AF8046', .76, .41)


def coolant(g, x, z, sign, mat):
    front(g, x, z, -249, 5, 7.3, titanium, 6)
    front(g, x, z, -254, 7, 5.9, brass)
    front(g, x, z, -260, 2.7, 6.3, mat)
    front(g, x, z, -262.7, 6, 5.6, steel)
    front(g, x, z, -267, 5, 4.6, rubber)
    for y in (-257, -259):
        front(g, x, z, y, 1, 6.4, nickel)
    a = (x, -270, z)
    d = (sign*136, -268, z+9)
    b = (x, -304, z-8)
    c = (sign*127, -303, z-14)
    path = cubic(a, b, c, d, 16)
    g.tube(path, 3.68, hose, 9)
    # Return and supply plugs have different locking collars.
    g.cyl(path[2], path[3], 4.12, mat, 8)
    front(g, d[0], d[2], -249, 8, 7.2, iron, 6)
    front(g, d[0], d[2], -257, 5.1, 6, brass)
    front(g, d[0], d[2], -262, 7, 5.12, mat)


def compute(g, z, slot):
    # Each drawer consumes two adjacent rack units.
    g.box((0, -238, z), (241, 23, 42.8), panel if slot%4 else titanium, 1.15)
    g.box((0, -249.7, z+19.35), (214, 1.5, 1.35), alloy)
    g.box((0, -250, z-18.7), (218, 1.8, 2.3), black)
    for s, collar in ((-1, supply), (1, returning)):
        g.box((s*112, -251, z), (14, 5.5, 36), dark, 1.1)
        for j in (-13, 13):
            front(g, s*116, z+j, -253, 2.1, 2.3, steel, 7)
        # Die-cast extractor handle, hinge pin and release latch.
        g.box((s*106, -258, z+.3), (4, 6, 29), alloy, .8)
        for k in (-13, 13):
            g.box((s*106, -254, z+k), (5.1, 10, 4.4), titanium)
        g.box((s*106, -261, z+9), (4.2, 2.1, 5), brass)
        vent(g, s*92, z, 15, 29, 9)
        coolant(g, s*71, z-3, s, collar)
    # Front intake, management ports, recessed illuminated power switch.
    vent(g, -17, z, 44, 31, 10)
    g.box((-50, -252, z), (16.6, 6.5, 34), dark, 1)
    front(g, -50, z+9.6, -255, 1, 4.7, steel, 12)
    front(g, -50, z+9.6, -256, .7, 3.6, black, 12)
    front(g, -50, z+9.6, -256.7, .4, 1.72, green if slot%3 else blue, 10)
    for k in range(2):
        g.box((-50, -255.5, z-3-k*7), (10.3, 2, 4.6), alloy)
        g.box((-50, -256.6, z-3-k*7), (8.5, .6, 3.1), black)
        g.box((-50, -257, z-3-k*7), (7.3, .4, 1.1), supply)
    g.box((33, -249.9, z), (48, 1.5, 32.5), iron)
    for k in range(3):
        x = 19+k*14
        for j in (-1, 1):
            state = (green, off, amber, green, blue, off, green)[(k+slot*2+j*3) % 7]
            module(g, x, z+j*6, state, j==1 and k<2)
    for j in range(2):
        x = 19+j*14
        # Twin fibers approach the independent right-hand vertical ladder.
        for strand in (-1, 1):
            dx = strand*1.95
            cable_x = 118.5+slot%3*2 + strand + j*2
            a = (x+dx, -262, z+6)
            b = (x+dx, -293, z+18+j*4)
            c = (cable_x, -296, z+11+slot%3*3)
            d = (cable_x, -294, z+36)
            g.tube(cubic(a, b, c, d, 14), .94,
                   warm_fiber if (slot+j)%5==0 else fiber, 6)
    # Replaceable identification tab and diagnostic LED comb.
    g.box((-71, -251, z+12), (16, 2, 3.6), steel)
    for j in range(4):
        g.box((-33+8*j, -251.8, z-16.8), (4.3, 2.5, 1.8),
              (green, blue, green, off, amber, off, off)[(slot*3+j)%7])


def network(g, z, row):
    g.box((0, -230, z), (241, 39.5, 20.8), titanium, 1)
    for i in range(14):
        x = (i-6.5)*14
        active = (i+row)%3==0
        module(g, x, z-1, (green, off, blue, green, amber)[(row+i)%5], active)
        if active:
            for s in (-1, 1):
                a = (x+1.95*s, -262, z-1)
                b = (x+1.95*s, -291-i%3, z-13)
                c = (-126, -296, z-18+(i%4))
                d = (-121-i%3*2+s, -294, z-34)
                g.tube(cubic(a, b, c, d, 18), .91, fiber if i%3 else warm_fiber, 6)
    for s in (-1, 1):
        vent(g, s*107, z, 15, 14, 5)
        front(g, s*117, z+.8, -249, 3, 2, nickel, 6)


def rectifiers(g, z):
    for i in range(6):
        x = (i-2.5)*40
        g.box((x, -231, z), (39, 39, 42), titanium, 1)
        vent(g, x+3, z, 24, 33, 10, -251)
        g.box((x-13, -252, z), (6.6, 5, 34), dark, 1)
        g.box((x-13, -255, z+10), (2.8, 1.3, 5), green if i%4 else amber)
        g.box((x-13, -255, z-5), (3.5, 3, 12), alloy)
        g.box((x+3, -255, z-14), (25, 5, 3), steel)


def draw(g):
    # Recess the 19-inch equipment behind the projecting cabinet corners.
    g.box((0, 45, 500), (277, 504, 970), black, 5)
    g.box((0, -218, 500), (265, 40, 950), black, 3)
    for z in (17, 983):
        g.box((0, 0, z), (300, 600, 27), powder, 3)
        g.box((0, -299, z), (280, 2, 11), iron, .8)
        for x in (-102, 102):
            g.box((x, -300+.5, z), (39, 1, 5), black)
    # The backing of the 42U bay ends immediately behind the drawers.
    for s in (-1, 1):
        x = s*145
        for y in (-291, 291):
            g.box((x, y, 500), (10, 18, 955), iron, 1.6)
            g.box((x, y+(-8 if y<0 else 8), 500), (3, 2, 940), titanium)
            if y == -291:
                for z in (65, 300, 500, 700, 935):
                    front(g, x, z, -298, 2, 1.9, nickel, 6)
        for z in (266, 734):
            g.box((s*145, 0, z), (8, 557, 465), powder, 2.6)
            g.box((s*149, 0, z+201), (2, 66, 12), black)
            g.box((s*149, 0, z+198), (2, 56, 3), titanium)
            for y in (-258, 258):
                g.box((s*149, y, z), (1.5, 3, 438), panel)
                for dz in (-211, 211):
                    g.cyl((s*149, y, z+dz), (s*150, y, z+dz), 2.5, steel, 6)
        for y in (-268, 268):
            g.box((s*129, y, 6), (33, 40, 12), rubber, 3)
        g.box((s*124, -235, 500), (9, 26, 952), titanium, .92)
        for k in range(42):
            z = start+(k+.5)*U
            for dv in (-6.4, 0, 6.4):
                g.box((s*124, -248, z+dv), (4.6, .95, 4.4), black)
        g.cyl((s*136, -246, 26), (s*136, -246, 973), 7.55, steel, 14, 1)
        for z in np.arange(46, 965, U*4):
            g.box((s*136, -246, z), (17, 19, 5), dark, .65)
            front(g, s*136, z, -255, 2, 1.9, nickel, 6)
        for col in range(5):
            x = s*(118+col*2.32)
            g.cyl((x, -294, 28), (x, -294, 973), 1.22,
                  (fiber, hose, supply, warm_fiber, hose)[col], 6)
        for z in np.arange(78, 960, U*4):
            g.box((s*124, -295, z), (15, 6.3, 4), iron, .75)
            g.box((s*135, -294, z), (14, 5, 3), dark)

    rectifiers(g, start+U)
    slot = 0
    for group in range(2):
        u0 = 2+group*20
        network(g, start+(u0+.5)*U, 2*group)
        for row in range(8):
            u = u0 + 2 + row*2 + (2 if row>=4 else 0)
            compute(g, start+u*U, slot)
            slot += 1
        rectifiers(g, start+(u0+10)*U)
        network(g, start+(u0+19.5)*U, 2*group+1)

    # Roof extraction cassette, rear exhaust and cable trough.
    for y in (-113, 113):
        g.box((0, y, 997), (208, 204, 3.5), black, 1)
        for x in range(-98, 99, 6):
            g.box((x, y, 999), (2.3, 198, 2), iron)
        for x in (-103, 103):
            for d in (-97, 97):
                g.cyl((x, y+d, 997), (x, y+d, 1000), 2.8, steel, 6)
    for y in (-249, 249):
        g.box((0, y, 997), (163, 31, 3), black, .9)
        for x in range(-76, 77, 4):
            g.box((x, y, 998.5), (2.9, 28, 1.7), dark)
    for z in np.linspace(59, 941, 108):
        g.box((0, 298, z), (250, 3, 3.5), iron)
    for x in (-133, 0, 133):
        g.box((x, 298, 500), (9, 4, 933), panel, .75)
