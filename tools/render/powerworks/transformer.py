"""Three-phase oil-immersed substation transformer, facing negative Y."""
from math import pi, tau

import numpy as np

from mesh import (X, Y, Z, alloy, amber, bend, black, brass, bronze, copper, dark, evenly,
                  green, iron, metal, nickel, paint, porcelain, rubber, steel, titanium, yaw)

HV = (-420, 0, 420)
LV = (-280, 0, 280)
porcelain_brown = metal('654132', .11, .19)
varnish = metal('8F9895', .45, .39)
grey = metal('6E7977', .59, .42)
edges = metal('CED0C6', .7, .31)
fan_blade = metal('595F5D', .47, .46)


def bushing(g, x, hv):
    with g.at((x, -40 if hv else -194, 539)):
        end = 451 if hv else 229
        r = 73 if hv else 51
        g.cyl((0,0,0), (0,0,16), r, iron, 24, 2)
        g.cyl((0,0,15), (0,0,25), r-1, steel, 24, 1.5)
        g.cyl((0,0,25), (0,0,48), r*.73, titanium, 24)
        for t in evenly(8):
            with g.at(axes=yaw(t)):
                g.cyl((r*.86,0,25), (r*.86,0,32), 4.4, nickel, 6)
        if hv:
            g.cyl((0,0,43), (0,0,93), 44, paint, 24, 2)
            for z in (50,84):
                g.cyl((0,0,z), (0,0,z+8), 49, alloy, 24)
        floor = 98 if hv else 54
        count = 18 if hv else 10
        h = (end-33-floor)/count
        profile = []
        for j in range(count):
            base = floor+j*h
            w = (35 if hv else 24) * (1-j/count*.25)
            r = w + (22 if hv else 13) * (1 if j%2==0 else .8)
            profile.extend([(w,base), (r,base-h*.04), (r,base+h*.17),
                            (w,base+h*.58)])
        profile.append((profile[-1][0], end-30))
        ceramic = porcelain if hv else porcelain_brown
        g.lathe((0,0,0), profile, ceramic, 26 if hv else 20)
        g.cyl((0,0,floor-12), (0,0,floor+3), profile[0][0]+6, ceramic, 20)
        g.cyl((0,0,end-35), (0,0,end-23), 32 if hv else 21, nickel, 18, 2)
        g.cyl((0,0,end-24), (0,0,end-4), 23 if hv else 16, brass, 12)
        g.box((0,0,end), (55,28,20), copper, 2)
        for s in (-1,1):
            g.cyl((s*17,-14,end), (s*17,-20,end), 5, nickel, 6)
        if hv:
            g.torus((0,0,end-53), 76, 4.8, nickel, 32, 7)
            for t in evenly(3):
                with g.at(axes=yaw(t)):
                    g.beam((21,0,end-19), (76,0,end-53), 5.3, alloy)
        else:
            # Double flat copper take-offs land over the front radiator headers.
            for s in (-1,1):
                g.box((s*13,-106,end-5), (18,205,10), copper, 2)
                g.beam((s*13,-204,end-5), (s*13,-210,70), 18, copper, 10, 1.5, Y)
                g.box((s*13,-210,62), (20,16,33), brass, 2)
                g.cyl((s*13,-218,62), (s*13,-221,62), 5.1, nickel, 6)
            g.box((0,-208,117), (56,21,14), rubber, 1.5)
            g.box((0,-62,211), (55,24,12), porcelain, 2)
            g.cyl((0,-62,-11), (0,-62,210), 10, iron, 12)
            g.cyl((0,-62,-16), (0,-62,6), 17, steel, 12)
            for z in range(20,200,17):
                g.lathe((0,-62,z), [(12,0),(19,1),(19,4),(12,9)], porcelain_brown, 12, caps=False)


def propeller(g):
    # Shroud, pitched blades and wire finger guard.
    g.ring((0,0,0), 89, 83, 35, titanium, 32, 2, -Y)
    g.cyl((0,5,0), (0,-18,0), 20, iron, 16, 2)
    g.cyl((0,-17,0), (0,-21,0), 14, nickel, 12)
    for t in evenly(7):
        with g.at(axes=np.array([[np.cos(t),0,np.sin(t)], [0,1,0], [-np.sin(t),0,np.cos(t)]])):
            g.beam((16,0,0), (74,0,13), 24, fan_blade, 4, 1.3, [0,.96,.3])
    for radius in (23,38,53,68,83):
        g.torus((0,-20,0), radius, 1.55, steel, 26, 5, -Y)
    for t in evenly(6):
        g.beam((0,-19,0), (88*np.cos(t),-19,88*np.sin(t)), 3.1, steel)
    for s in (-1,1):
        g.box((s*62,17,0), (9,15,185), titanium, 1.5)
        for z in (-83,83):
            g.cyl((s*62,10,z), (s*62,5,z), 4.6, nickel, 6)


def radiator(g, x, front):
    with g.at((x,0,0)):
        # Pressed sheet fins are closed up around the inlet and return headers.
        for z in (145, 461):
            g.cyl((0,-226,z), (0,-380,z), 22, grey, 14, 1.5)
            g.cyl((0,-378,z), (0,-386,z), 18, steel, 14, 1)
            g.cyl((0,-386,z), (0,-391,z), 9, iron, 6)
            g.cyl((0,-251,z), (0,-264,z), 36, titanium, 14, 1.5)
            g.cyl((0,-265,z), (0,-270,z), 33, steel, 14)
            g.cyl((-92,-321,z), (92,-321,z), 18, titanium, 12)
            g.box((0,-375,z), (189,8,12), alloy, 1)
            for k in (-1,1):
                g.cyl((81*k,-379,z), (81*k,-383,z), 5, iron, 6)
        for k in range(13):
            xx = (k-6)*14.4
            g.box((xx,-320,304), (6,112,318), varnish, 2.2)
            g.box((xx,-377,304), (5,4,294), edges, 1)
        for z in (228,377):
            g.box((0,-378,z), (184,5,7), titanium)
        if front:
            with g.at((0,-393,297)):
                propeller(g)


def gauge(g, x, y, z, r):
    with g.at((x,y,z)):
        g.cyl((0,0,0), (0,-10,0), r, dark, 20, 1.5)
        g.cyl((0,-9,0), (0,-13,0), r*.86, porcelain, 20)
        for t in np.linspace(-2.2,2.2,10):
            v = [np.sin(t),0,np.cos(t)]
            g.beam(r*.53*np.array(v)-13.5*Y, r*.76*np.array(v)-13.5*Y, r*.088, dark)
        g.beam((0,-14,0), (r*.39*(1 if x>=0 else -1),-14,r*.52), r*.11, bronze)
        g.cyl((0,-13,0), (0,-16,0), .16*r, brass, 8)


def service(g):
    # Tap changer enclosure, dial faces, latch and conduit tails.
    g.box((0,-290,280), (188,101,299), grey, 5)
    g.box((0,-343,280), (183,12,292), dark, 2)
    g.box((0,-350,280), (172,12,278), paint, 3)
    for z in (185,372):
        g.cyl((-85,-351,z-20), (-85,-351,z+20), 7, alloy, 10, 1.5)
    g.box((0,-356,344), (143,9,80), iron, 2)
    gauge(g, -33,-360,343,26)
    gauge(g, 33,-360,343,26)
    g.box((61,-360,270), (13,10,47), titanium, 2)
    g.box((61,-369,278), (9,12,29), steel, 1)
    for x, mat in ((-52,green), (-32,amber), (-12,rubber)):
        g.cyl((x,-355,285), (x,-362,285), 7, dark, 10)
        g.cyl((x,-361,285), (x,-365,285), 4, mat, 10)
    for z in range(169,235,9):
        g.box((0,-358,z), (113,6,3.8), titanium, 1.3)
    for x in (-54,-27,0,27,54):
        g.cyl((x,-305,115), (x,-305,135), 9, brass, 6)
        g.tube(bend([(x,-305,120),(x,-305,80),(x,-218,80)],24,4), 6, rubber)
    # Right service ladder and grab rails.
    for y in (-58,58):
        g.box((540,y,534), (74,36,14), grey, 2)
        g.cyl((555,y,538), (555,y,549), 12, titanium, 12)
        g.tube(bend([(617,y,80),(709,y,80),(709,y,622),(555,y,622),(555,y,539)],
                    30,4),6, steel)
        for z in (113,306,475):
            g.beam((635,y,z), (709,y,z), 7.5, titanium)
    for z in range(105,610,41):
        g.cyl((709,-58,z), (709,58,z), 4.6, alloy, 8)


def conservator(g):
    # Oil expansion vessel with split flanges, end gauge and a pipe to the Buchholz relay.
    with g.at((0,295,727)):
        g.lathe((0,0,0), [(42,-509),(81,-502),(102,-491),(111,-476),(111,476),
                           (102,491),(81,502),(42,509)], varnish, 36, X)
        for x in (-455,-329,0,329,455):
            g.cyl((x-7,0,0), (x+7,0,0), 120, titanium, 32, 2)
            if x in (-329,329):
                g.box((x,-40,-139), (28,196,90), grey, 4)
                g.box((x,-63,-182), (64,195,18), iron, 2)
                g.beam((x,-45,-139), (x,-174,-184), 22, titanium, bevel=2)
        for s in (-1,1):
            g.cyl((505*s,0,0), (519*s,0,0), 49, dark, 24, 2)
            with g.at((519*s,0,0), yaw(s*pi/2)):
                gauge(g,0,0,0,40)
            for t in evenly(16):
                y, z = 115*np.cos(t), 115*np.sin(t)
                g.cyl((461*s,y,z), (468*s,y,z), 4.5, nickel, 6)
        g.cyl((-221,0,106), (-221,0,136), 21, alloy, 12)
        g.cyl((-221,0,135), (-221,0,143), 30, iron, 16, 1.5)
        g.tube(bend([(455,0,-45),(601,0,-45),(601,0,-254),(435,0,-254),(435,-78,-254)],
                    34),13, grey, 12)
        for z in (-92,-116,-156):
            g.cyl((601,0,z), (601,0,z+9), 21, steel, 12)
        g.cyl((601,0,-176), (601,0,-94), 17, brass, 14)
        g.tube(bend([(-429,0,-50),(-596,0,-50),(-596,0,-125),(-596,-208,-125),
                     (-340,-208,-125),(-340,-208,-202)],30), 15, varnish, 14)
        for x in (-531,-449,-384):
            g.cyl((x,-208,-125), (x+12,-208,-125), 27, steel, 12)
        g.box((-487,-208,-125), (73,51,62), titanium, 4)
        gauge(g,-487,-233,-125,20)


def draw(g):
    # Rail skids, vibration pads, cross-members and tie-downs.
    for y in (-198,198):
        g.box((0,y,8), (1392,87,16), dark, 2)
        g.box((0,y,40), (1367,31,51), iron, 2)
        g.box((0,y,66), (1407,85,13), titanium, 2)
        for x in (-661,-550,-360,-123,123,360,550,661):
            g.box((x,y,42), (13,78,49), titanium, 2)
            g.cyl((x,y,72), (x,y,84), 10, nickel, 6)
        for x in (-640,640):
            g.box((x,y+np.sign(y)*48,11), (107,62,17), alloy, 2)
            for dx in (-32,32):
                g.cyl((x+dx,y+np.sign(y)*62,18), (x+dx,y+np.sign(y)*62,30), 9, iron, 6)
    for x in (-612,-300,0,300,612):
        g.box((x,0,80), (48,619,21), iron, 2)
    g.box((0,0,302), (989,486,430), varnish, 11)
    for z,w,d in ((101,1041,533), (503,1050,531), (529,1062,542)):
        g.box((0,0,z), (w,d,24), grey if z!=529 else paint, 4)
    g.box((0,0,516), (1045,529,6), rubber)
    for s in (-1,1):
        for x in np.arange(-500,501,50):
            if s == 1 or all(abs(x-x0)>24 for x0 in LV):
                g.cyl((x,s*252,541), (x,s*252,548), 6, steel, 6)
        for y in np.arange(-210,211,52.5):
            g.cyl((s*508,y,541), (s*508,y,548), 6, steel, 6)
        for x in (-478,-318,-104,104,318,478):
            g.box((x,s*251,303), (16,37,386), grey, 2)
            g.box((x,s*269,303), (36,9,386), steel, 1)
        with g.at(axes=yaw(pi if s==-1 else 0)):
            for x in (-416,-213,213,416):
                radiator(g, x, s==1)
        # End radiator packs are wider to clear the service platform.
        for y in range(-205,206,18):
            g.box((s*589,y,302), (167,7.6,300), varnish, 3)
            g.box((s*673,y,302), (5,6.3,271), steel, 1.5)
        for z in (153,452):
            g.cyl((s*592,-223,z), (s*592,223,z), 22, titanium, 14, 1)
            for y in (-180,180):
                g.cyl((s*489,y,z), (s*603,y,z), 23, grey, 12)
                g.cyl((s*508,y,z), (s*519,y,z), 35, alloy, 12)
        for z in (226,378):
            g.box((s*677,0,z), (11,434,12), steel, 2)
        for y in (-182,182):
            g.box((s*689,y,515), (62,31,23), dark, 2)
            g.box((s*602,y,531), (236,36,15), titanium, 2)
            g.beam((s*486,y,388), (s*690,y,526), 21, grey, bevel=2)
            g.ring((s*501,y,564), 33, 17, 24, iron, 20, 3, Y)
    conservator(g)
    service(g)
    for x in HV:
        bushing(g, x, True)
    for x in LV:
        bushing(g, x, False)
