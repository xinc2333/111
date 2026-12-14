"""Two-way shift traffic on the four broad road decks in Harbour.build."""
from math import atan2, cos, sin


def traffic(c):
    # Distances along the deck at frame 16055. The fourth field is the
    # lane centre offset, narrowed on the 2.49-wide cable-stayed crossing.
    roads = (
        ((47.61, -6.), (95., -6.), 5.33, .55,
         ((15., .94, 'car'), (20., .89, 'bus'), (28., .98, 'car'),
          (17., -.87, 'truck'), (25., -.96, 'car'))),
        ((47., 28.), (99., 35.), 5.31, .43,
         ((16., .85, 'truck'), (22., .95, 'car'), (26., -.91, 'bus'))),
        ((-47., -32.), (-104., -56.), 5.32, .65,
         ((16., .99, 'car'), (22., .88, 'truck'), (30., .93, 'bus'),
          (18., -.91, 'bus'), (25., -1., 'car'), (34., -.86, 'truck'))),
        ((-47., 11.), (-91., 18.), 5.31, .62,
         ((16., .87, 'bus'), (25., .97, 'car'),
          (19., -.95, 'car'), (24., -.89, 'truck'))),
    )
    for (x, y), (ex, ey), height, lane, fleet in roads:
        yaw = atan2(ey-y, ex-x)
        u, v = cos(yaw), sin(yaw)
        scale = min(1., lane/.51)
        for distance, speed, kind in fleet:
            # Keep the same local X axis for both directions. The signed
            # speed moves every part together, including tyres and lights.
            direction = 1 if speed > 0 else -1

            def part(a, b, z, length, width, h, lamp):
                along = distance + direction*a*scale
                across = direction*(b*scale-lane)
                at = (x + u*along - v*across, y + v*along + u*across,
                      height + .68 + z*scale)
                c.add('shuttle', at, (length*scale, width*scale, h*scale),
                      yaw, lamp=lamp, seed=speed)

            if kind == 'bus':
                nose, axles = 1.77, (-1.14, 1.22)
                # Long bonnet and belt line below six passenger windows.
                part(0., 0., .22, 3.54, .87, .36, .2)
                part(-.22, 0., .55, 3.09, .89, .07, .05)
                part(-.22, 0., .61, 3.04, .85, .37, .1)
                part(-.22, 0., .96, 3.14, .91, .12, .4)
                for side in (-1, 1):
                    for j in range(6):
                        part(-1.44+.45*j, .428*side, .65, .36, .045, .26, 1.5)
                    part(1.24, .41*side, .6, .08, .065, .37, .2)
                for vent in (-.95, .43):
                    part(vent, 0., 1.07, .43, .48, .07, .2)
                part(1.31, 0., .6, .045, .066, .38, .05)
            elif kind == 'truck':
                nose, axles = 1.56, (-1.19, -.73, 1.08)
                # High ribbed cargo box, separated from the lower cab.
                part(-.51, 0., .29, 2.1, .9, .96, .2)
                for rib in (-1.34, -.51, .32):
                    part(rib, 0., .32, .085, .94, .96, .3)
                part(1.09, 0., .23, .94, .87, .4, .3)
                part(1.04, 0., .61, .81, .84, .34, .1)
                part(1.04, 0., .93, .87, .9, .11, .4)
                for side in (-1, 1):
                    part(.99, side*.417, .67, .49, .052, .23, 1.5)
                part(1.56, 0., .32, .06, .37, .23, .05)
            else:
                nose, axles = .99, (-.65, .64)
                part(0., 0., .18, 1.98, .81, .28, .3)
                part(-.08, 0., .45, 1.24, .75, .25, .1)
                part(-.12, 0., .69, .91, .74, .085, .4)
                for side in (-1, 1):
                    part(.15, side*.374, .49, .41, .04, .17, 1.5)

            part(0., 0., .14, 2*nose, .79, .16, .05)
            for side in (-1, 1):
                for axle in axles:
                    part(axle, side*.385, 0., .34, .15, .32, 0.)
                part(nose, side*.29, .31, .16, .21, .16, 3.)
                part(-nose, side*.30, .31, .11, .16, .14, 1.)
