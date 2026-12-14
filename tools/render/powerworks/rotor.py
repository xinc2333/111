"""Vertical alternator, open front quadrant. m.x carries the rotating-shaft flag."""
from math import pi, tau

import numpy as np

from mesh import (X, Y, Z, alloy, amber, bend, black, brass, bronze, copper, dark, evenly,
                  iron, metal, nickel, rubber, steel, titanium, unit, yaw)

start = -pi*.195
span = pi - start*2
step = span/22
lacquer = metal('F08C43', .84, .25)
enamel = metal('B4592C', .78, .29)
laminate = metal('50565A', .73, .48)
case = metal('686F71', .59, .42)
gunmetal = metal('373D41', .78, .37)


def axial_bolts(g, r, z, count, size, height=9, start=0, span=tau, washers=False):
    for t in np.arange(count)*span/count+start:
        with g.at(axes=yaw(t)):
            if washers:
                g.cyl((r, 0, z), (r, 0, z+2.5), size*1.35, iron, 10)
            g.cyl((r, 0, z+1), (r, 0, z+height), size, nickel, 6)


def plinth(g):
    g.lathe((0,0,0), [(907,0), (918,12), (918,32), (960,32), (960,54),
                     (955,59), (889,59), (877,77), (877,126), (898,132), (898,151),
                     (891,156)], case, 96)
    axial_bolts(g, 928, 59, 44, 12, 15, washers=True)
    g.ring((0,0,107), 888, 875, 10, brass, 96)
    g.ring((0,0,156), 876, 633, 13, titanium, 96, 2)
    g.ring((0,0,165), 708, 660, 8, iron, 96)
    g.ring((0,0,172), 686, 668, 6, amber, 96)
    g.ring((0,0,167), 635, 322, 24, dark, 96)
    g.cyl((0,0,155), (0,0,180), 241, steel, 48, 4)
    for t in evenly(44):
        with g.at(axes=yaw(t)):
            g.box((886,0,91), (39,22,63), titanium, 5)
            g.box((777,0,167), (103,23,10), steel, 3)


def stationary(g):
    def arc(outer, inner, z0, z1, mat, bevel=0):
        g.ring((0, 0, (z0+z1)*.5), outer, inner, z1-z0, mat, 66,
               bevel, start=start, span=span)

    # Cast back iron cut through to reveal individual laminations at the two ends.
    arc(878, 774, 158, 803, gunmetal, 5)
    arc(899, 858, 174, 208, steel, 5)
    arc(902, 865, 754, 794, alloy, 6)
    arc(884, 867, 446, 456, brass)
    arc(875, 726, 792, 831, titanium, 5)
    arc(893, 821, 827, 849, steel, 5)
    arc(857, 837, 848, 854, brass)
    arc(817, 805, 831, 836, dark)
    arc(768, 748, 831, 835, nickel)
    for k in range(22):
        with g.at(axes=yaw(start + step*(k+.5))):
            g.box((889,0,478), (44,24,549), case, 4)
            g.box((914,0,478), (12,39,549), titanium, 3)
            for z in (243, 712):
                g.cyl((919,0,z), (931,0,z), 10, nickel, 6)
            # Pole and steel shoe. The four concentric loops arch over the stator.
            g.box((736,0,486), (151,82,516), laminate, 4)
            g.box((648,0,481), (32,113,514), titanium, 3)
            for z in (259, 292, 676, 702):
                g.box((632,0,z), (2,106,6), dark)
            for layer in range(4):
                x, y, h = 670+19*layer, 51+layer*.7, 329+18*layer
                top, bot = 496+h, 202+layer*3
                # Form-wound bars emerge from the radial slots and fold across the top.
                path = [(x,-y,bot), (x,-y,top-40), (x+36,-y*.54,top),
                        (x+36,y*.54,top), (x,y,top-40), (x,y,bot)]
                g.tube(bend(path, 19, 2), 8.2, [copper, lacquer, enamel, lacquer][layer], 7, True)
            for z in (283, 690):
                g.box((705,0,z), (94,122,21), bronze, 2)
            g.box((758,0,842), (61,23,15), iron, 3)
            g.cyl((858,0,852), (858,0,864), 10, nickel, 6)
    for t, s in ((start,-1), (start+span,1)):
        with g.at(axes=yaw(t)):
            g.box((830,0,478), (106,11,531), laminate, 3)
            g.box((876,s*7,478), (5,4,521), steel)
            for z in range(225,750,16):
                g.box((826,s*6,z), (90,3,5), dark)
            for z in (201, 772):
                g.cyl((820,0,z), (820,s*17,z), 15, brass, 8, 1.5)
            # Parallel copper output straps, laced and separated with insulating saddles.
            for i in range(3):
                x, z0, z1 = 781+29*i, 245+i*42, 636+i*42
                g.box((x,s*24,(z0+z1)*.5), (19,13,z1-z0), lacquer, 2.4)
                for z in (z0,z1):
                    g.box((x,s*12,z), (21,31,32), copper, 2)
                    g.cyl((x,s*27,z), (x,s*35,z), 7, nickel, 6)
            for z in (378,550):
                g.box((810,s*22,z), (102,27,22), black, 3)
                for x in (773,849):
                    g.cyl((x,s*35,z), (x,s*43,z), 6, steel, 6)


def impeller(g):
    # Curved, pitched vanes between the hub and balance rim.
    for t in evenly(24):
        with g.at(axes=yaw(t)):
            u = np.linspace(0, 1, 9)
            a = .19*u**1.75
            r = 201 + 329*u
            h = 747 - 57*u
            width = 16-5*u
            lean = 18+20*u
            # The blade has camber in plan, twist from root to tip, and a bevel on top.
            rings = []
            for k in range(len(u)):
                y, s, v = lean[k], width[k], h[k]
                profile = [(0, 629), (s, 629), (y+s, v-5), (y+s-3, v), (y+1, v), (y-3, v-5)]
                rings.append(np.array([[r[k], b, c] for b,c in profile]) @ yaw(a[k]).T)
            rings = np.array(rings)
            for j in range(6):
                p = rings[:, j]
                q = rings[:, (j+1)%6]
                # CCW section in YZ viewed along +X, normals point outwards.
                normal = unit(np.cross(q-p, np.gradient(p+q, axis=0)))
                f = [[k, k+9, k+10] for k in range(8)] + [[k, k+10, k+1] for k in range(8)]
                g.add(np.vstack([p, q]), np.tile(normal,(2,1)), f,
                      [dark, steel, nickel, steel, alloy, titanium][j])


def moving(g):
    # Built-up rotating drum, isolated from the fixed stator by a visible air gap.
    g.cyl((0,0,185), (0,0,625), 406, dark, 72, 12)
    g.ring((0,0,206), 602, 351, 33, titanium, 72, 5)
    g.ring((0,0,229), 564, 371, 14, brass, 72)
    for k, t in enumerate(evenly(14)):
        with g.at(axes=yaw(t)):
            g.box((470,0,420), (180,148,368), bronze, 7)
            for z in (241, 603):
                g.box((479,0,z), (218,196,25), iron, 4)
            # Individually wound, varnished turns around each iron pole.
            path = bend([(393,-86,0), (566,-86,0), (566,86,0), (393,86,0)], 35, 2, True)
            for i in range(15):
                wire = (lacquer,copper,copper,lacquer,enamel)[(i+k)%5]
                g.tube(path + Z*(266+i*22), 10.7, wire, 6, True)
            for y in (-57,57):
                g.box((577,y,421), (8,10,356), bronze, 1.5)
                for z in (256,586):
                    g.box((569,y,z), (27,22,25), brass, 2.5)
                    g.cyl((581,y,z), (591,y,z), 6.8, nickel, 6)
            for y in (-91,91):
                g.box((478,y,420), (32,12,360), rubber, 2)

    g.cyl((0,0,612), (0,0,640), 568, gunmetal, 80, 3)
    g.ring((0,0,647), 606, 526, 69, titanium, 96, 5)
    g.ring((0,0,648), 610, 604, 20, brass, 96)
    g.ring((0,0,685), 604, 531, 16, steel, 96, 3)
    g.ring((0,0,695), 594, 586, 6, copper, 96)
    axial_bolts(g, 558, 693, 48, 9, 10)
    impeller(g)
    g.lathe((0,0,0), [(210,607), (225,635), (225,741), (214,761),
                     (198,772), (157,772), (151,780), (151,891), (139,907)], steel, 72)
    g.ring((0,0,752), 235, 153, 26, gunmetal, 72, 4)
    axial_bolts(g, 198, 769, 16, 10, 13, washers=True)
    for k in range(3):
        g.ring((0,0,809+28*k), 162, 145, 18, copper if k==1 else brass, 64, 3)
    # Stepped machined cap and recessed keyway.
    g.cyl((0,0,900), (0,0,939), 139, titanium, 72, 5)
    g.cyl((0,0,930), (0,0,983), 114, nickel, 64, 6)
    g.ring((0,0,971), 115, 75, 44, alloy, 64, 4)
    g.ring((0,0,986), 74, 57, 8, dark, 64)
    g.cyl((0,0,981), (0,0,990), 48, steel, 48, 2)
    axial_bolts(g, 96, 992, 8, 7, 8, washers=True)
    g.box((0,-29,991), (14,35,4), iron, 1.5)


def draw(g):
    plinth(g)
    stationary(g)
    with g.at(spin=True):
        moving(g)
