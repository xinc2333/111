"""Twin-circuit truss pylon. Wire paths are animated separately in the scene."""
from math import pi

import numpy as np

from mesh import X, Y, Z, alloy, amber, brass, dark, iron, jade, metal, nickel, steel, titanium, yaw

PHASES = ((188, 466), (232, 621), (198, 776))
SHIELDS = ((-128, 0, 995), (128, 0, 995))
galvanized = metal('BDC1BE', .69, .43)
foundation = metal('86817A', .08, .82)
glass = metal('91B8A8', .09, .16)


def string(g, x, z):
    with g.at((x, 0, z)):
        # Parallel suspension strings, yoke, grading rings and a conductor shoe.
        for h in (7, 94):
            g.box((0, 0, h), (5, 24, 3.6), titanium, .55)
        g.cyl((0, -12, 0), (0, 12, 0), 3.9, brass, 10, .55)
        g.beam((0, 0, 0), (0, 0, 6), 4, iron)
        g.cyl((0, 0, 93), (0, 0, 106), 2.3, alloy, 8)
        for y in (-8, 8):
            g.cyl((0, y, 7), (0, y, 94), 1.9, iron, 8)
            for i in range(16):
                z0 = 11.4+i*5.1
                g.lathe((0, y, z0), [(2, -1.1), (6.8, -1.6), (6.8, -.3), (2.2, 1.7)],
                        glass if i%4 != 0 else jade, 10, caps=False)
            for zz in (9, 93):
                g.cyl((0, y, zz-1.6), (0, y, zz+1.6), 3.2, nickel, 8)
        for zz in (12, 87):
            g.torus((0, 0, zz), 16, .98, galvanized, 20, 5)
            for s in (-1, 1):
                g.beam((0, s*8, 7 if zz==12 else 94), (0, s*16, zz), 1.2, alloy)


def draw(g):
    # Four bolted bases with individually laced lower legs. The central bay stays open.
    for t in (0, pi/2, pi, 3*pi/2):
        with g.at(axes=yaw(t)):
            g.box((89, 89, 4), (32, 32, 8), foundation, 1.2)
            g.box((89, 89, 11.5), (24, 24, 9), foundation, 1)
            g.box((89, 89, 17), (21, 21, 3), iron, .45)
            for x in (81, 97):
                for y in (81, 97):
                    g.cyl((x, y, 18), (x, y, 20.5), 1.5, steel, 6)
            prev = None
            for z in (18, 64, 111, 159, 204):
                t = (z-18)/186
                u, v = 97-36*t, 82-78*t
                pts = np.array([(u, u, z), (u, v, z), (v, u, z), (v, v, z)])
                for i, j in ((0, 1), (0, 2), (1, 3), (2, 3)):
                    g.beam(pts[i], pts[j], 2.6, alloy)
                    if prev is not None:
                        g.beam(prev[i], pts[j], 2.35, galvanized, 1.6)
                        g.beam(prev[j], pts[i], 2.2, alloy, 1.6)
                if prev is not None:
                    for i, (a, b) in enumerate(zip(prev, pts)):
                        if i == 3 and t > .66:
                            continue
                        g.beam(a, b, 5.2 if i==0 else 3.5, steel, bevel=.65)
                prev = pts
            # A bolted crosshead above the open arch.
            g.beam((-61, 61, 204), (61, 61, 204), 5, titanium, 5, .6)
            g.beam((0, 0, 204), (61, 61, 204), 3.5, galvanized)
            for s in (-1, 1):
                g.beam((0, 61, 204), (s*23, 69.7, 159), 3.1, alloy)

    # Collar widths transition from the four foot trusses into a slender spine.
    nodes = [(204, 61), (283, 51), (355, 43), (419, 36), (476, 30), (526, 26),
             (570, 23), (617, 23), (654, 22), (690, 21), (725, 21), (773, 20),
             (808, 19), (845, 18), (880, 18), (925, 16), (961, 15)]
    for t in (0, pi/2, pi, 3*pi/2):
        with g.at(axes=yaw(t)):
            for k, ((z, w), (h, u)) in enumerate(zip(nodes, nodes[1:])):
                a, b, c, d = (-w, w, z), (w, w, z), (-u, u, h), (u, u, h)
                g.beam(b, d, 5.5 if z < 476 else 4.5, galvanized, bevel=.64)
                g.beam(c, d, 3.3 if z < 526 else 2.5, steel, bevel=.33)
                g.beam(a, d, 2.95 if z < 526 else 2.2, steel, 1.75)
                g.beam(b, c, 2.75 if z < 526 else 2.1, alloy, 1.65)
                if z < 526 or z in (570, 725, 880):
                    mid = (0, (w+u)*.5, (h+z)*.5)
                    g.beam((0, w, z), (0, u, h), 2.2, titanium)
                    g.beam((-mid[1], *mid[1:]), (mid[1], *mid[1:]), 2.05, alloy)
                    g.box(mid, (6.2, 3.3, 7), titanium)
                    g.cyl(mid, mid + 2.1*Y, 1.38, nickel, 6)
                g.box((u, u+2.1, h), (9, 1.6, 10), titanium, .35)
                for off in (-2.6, 2.6):
                    g.cyl((u, u+2.8, h+off), (u, u+3.65, h+off), 1.13, nickel, 6)
            # Narrow climbing rail set against the inside face.
            if t==0:
                for x in (8, 16):
                    for (z, w), (h, u) in zip(nodes, nodes[1:]):
                        g.beam((x, w-5, z), (x, u-5, h), .98, iron)
                for z in range(206, 959, 7):
                    w = np.interp(z, *zip(*nodes))
                    g.beam((8, w-5, z), (16, w-5, z), .93, alloy)

    # Cantilever trusses narrow in plan as well as elevation toward each hanger.
    for sign in (-1, 1):
        with g.at(axes=yaw(0 if sign==1 else pi)):
            for (x, z), w in zip(PHASES, (23, 21, 18)):
                foot = z + 104
                old = None
                for j in range(7):
                    t = j/6
                    u = (x+10)*t + w*(1-t)
                    v = 6*t + w*(1-t)
                    h = foot + (47-39*t)
                    pts = [(u, -v, foot), (u, v, foot), (u, -v, h), (u, v, h)]
                    for i, k in ((0, 1), (2, 3), (0, 2), (1, 3)):
                        g.beam(pts[i], pts[k], 2, alloy)
                        if old is not None:
                            g.beam(old[i], pts[k], 2.35, steel, 1.75)
                            if (i,k) in ((0,2),(1,3)):
                                g.beam(old[k], pts[i], 1.8, titanium)
                    if old is not None:
                        for m in range(4):
                            g.beam(old[m], pts[m], 3.3, galvanized, bevel=.4)
                    if j in (2, 6):
                        g.box((u, 0, foot), (8, 2*v+4, 4), titanium, .65)
                    old = pts
                g.beam((w, 0, foot-43), (x*.54, 0, foot), 3.3, steel)
                g.box((x, 0, foot), (9, 19, 6), steel, .75)
                string(g, x, z)

            # Split peaks carry two thinner shield wires.
            peak = (128, 0, 995)
            for s in (-1, 1):
                b = (15, s*15, 961)
                a = (16, s*16, 925)
                g.beam(a, peak, 3.8, steel, bevel=.45)
                g.beam(b, peak, 3.8, galvanized, bevel=.45)
                for t in (0, .25, .5, .75):
                    q = np.array(peak)*t + np.array(a)*(1-t)
                    top = np.array(peak)*(t+.25) + np.array(b)*(.75-t)
                    g.beam(q, top, 2.35, alloy)
                    g.beam(q, np.array(peak)*t+np.array(b)*(1-t), 2.15, steel)
                    if s == 1 and t:
                        g.beam(q, q*[1,-1,1], 2.2, titanium)
            g.cyl((128, -6, 995), (128, 6, 995), 5, titanium, 12, .8)
            g.cyl((128, -6.5, 995), (128, -6, 995), 2.8, brass, 10)
            g.box((20, 0, 960), (7, 6, 7), iron)
            g.cyl((20, 0, 963), (20, 0, 969), 2.6, amber, 8)
