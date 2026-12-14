"""Polished silicon wafer with an alignment notch and stepped reticle exposures."""
from math import atan2, ceil, cos, floor, hypot, pi, sin, tau

import numpy as np
from geometry import Mesh, material


FIELD = 488.
PITCH_X, PITCH_Y = 51.,45.
GROOVE = material('292932',.79,.22)
CHROME = material('c6c5be',.87,.17)
GLASS = material('8a8893',.83,.16)
OXIDE = material('363e48',.71,.23)
INLAY = material('af875b',.87,.22)


def blank(b):
    # A shallow V ground into the front edge of the boule locates the crystal axis.
    b.group('polished edge')
    angles = np.linspace(0,tau,769)[:-1]
    notch = np.maximum(0,1-np.abs(angles-1.5*pi)/.0164)
    notch = 5.7*(notch**1.3)
    xy = np.stack((np.cos(angles),np.sin(angles)),axis=1)
    def ring(r,z):
        return [(x,y,z) for x,y in xy*(r-notch[:,None]*min(1.,(r-488.)/8))]

    profile = ((497.,0.,GLASS),(498.55,.2,GLASS),(499.58,.86,CHROME),
               (500.,1.74,OXIDE),(500.,2.64,OXIDE),(499.57,3.59,GLASS),
               (498.55,4.26,CHROME),(497.,4.53,GLASS),(495.5,4.62,OXIDE),
               (494.7,4.62,CHROME),(491.,4.62,GROOVE),(490.47,4.62,INLAY))
    previous = None
    for r,z,mat in profile:
        loop = ring(r,z)
        if previous is None:
            # Back surface also follows the locating notch.
            for j,p in enumerate(loop):
                b.face([(0,0,0),p,loop[j-1]],GLASS,(0,0,-1))
        else:
            b.bars(previous,loop,mat)
        previous = loop
    # The exposure field ends before the outer edge exclusion region.
    for j,p in enumerate(loop):
        b.face([(0,0,z),loop[j-1],p],GROOVE)


def headers():
    """One reticle, in die-local coordinates, including scribe-line process controls."""
    parts = []
    def tile(x,y,w,h,level,gain,metal=.79,rough=.21,tint=0.):
        parts.append((x,y,w,h,4.63+level*.032,gain,metal,rough,tint))

    # Metal seal ring, isolation and power mesh. Test pads lie in the streets.
    tile(0,0,49.45,43.45,1,1.08,.89,.19,.42)
    tile(0,0,48.95,42.95,2,.31,.7,.23)
    tile(0,0,48.1,42.1,3,.81,.83,.22)
    tile(0,0,47.73,41.73,4,.46,.79,.19)
    tile(0,22.39,50.8,.14,1,1.07,.86,.25,.5)
    tile(25.35,0,.14,44.7,1,1.07,.86,.25,.5)
    for s in (-1,1):
        for j in range(9):
            tile(s*(3.0+j*2.42),21.99,1.15,.29,2,.99,.91,.2,.72)
        for j in range(7):
            tile(24.99,s*(4+j*2.1),.28,1.1,2,1.1,.86,.2,.58)
        tile(s*22.44,0,1.88,40.01,5,.67,.84,.25)
        for j in range(14):
            tile(s*22.44,(j-6.5)*2.83,1.43,2.36,6,.92,.86,.19,.14)
        tile(s*20.88,0,.45,40.12,5,1.34,.83,.25,.36)
    # Clock distribution and memory controllers across the north side.
    tile(0,17.98,40.3,4.83,5,.98,.81,.18,.24)
    for j in range(12):
        u = (j-5.5)*3.29
        tile(u,17.96,2.94,4.27,6,.53,.79,.24)
        for k in range(3):
            tile(u+(k-1)*.83,17.93,.51,3.79,7,1.17,.86,.19,.06)
    for k in range(3):
        tile(0,14.08+.38*k,40.3,.18,6,1.21,.9,.17,.5)

    # Four mirrored compute engines with register files and a common crossbar.
    for sx in (-1,1):
        for sy in (-1,1):
            x,y = sx*10.91, sy*6.6+.52
            tile(x,y,18.2,11.96,5,1.11 if sx==sy else .85,.79,.205)
            for j in range(4):
                u = x+sx*(j-1.5)*4.37
                tile(u,y,4.07,11.3,6,.67,.87,.16,.09)
                for k in range(3):
                    v = y+sy*(k-1)*3.67
                    tile(u,v,3.6,3.22,7,1.29 if j%2 else .91,.72,.22)
                    tile(u,v,2.8,.99,8,.91 if j%2 else .62,.77,.25)
                tile(u+sx*1.8,y,.22,10.99,8,1.14,.91,.21,.43)
        tile(sx*1.28,.52,.26,25.4,6,1.15,.89,.18,.39)
        for j in range(14):
            tile(.53*sx,(j-6.5)*1.79+.52,.75,1.33,7,.86,.86,.2,.15)
    for j in range(3):
        tile(0,-12.78-j*.39,40.2,.18,6,.84,.87,.21,.62)

    # Paired SRAM macros leave an asymmetric, recognisable dark strip at the base.
    for j in range(5):
        u = (j-2)*8.11
        tile(u,-17.12,7.73,6.25,5,.55,.74,.25,.14)
        tile(u,-19.56,7.31,.68,6,1.21,.83,.21,.29)
        for k in range(8):
            tile(u+(k-3.5)*.91,-16.67,.54,4.29,6,.89,.72,.23,-.35)
    return np.array(parts)


def diffraction(x,y,gain,metal,rough,tint):
    """Sample the reflected colour band continuously across adjacent reticles."""
    phase = .008*x+.0041*y+.000003*x*y+.22*np.sin(.005*y)
    k = np.stack([np.cos(phase+u) for u in (0,2.13,4.1)],axis=-1)
    bands = (.85+.12*np.cos(phase*1.9+.7))[...,None]
    reflected = (np.array([.591,.624,.667])+np.array([.173,.126,.15])*k)*bands
    # Soften the green lobe and preserve the gold line on the red end of the band.
    reflected[...,1] += .052*np.maximum(0,k[...,0])-.041*np.maximum(0,k[...,1])
    # The photomask combines tinted logic fields and neutral or copper wiring.
    t = tint[...,None]
    metallic = np.array([.92,.788,.61])
    color = (reflected*(1-abs(t))+abs(t)*np.where(t>0,metallic,[.31,.42,.56]))
    rgb = np.minimum(.99,color*gain[...,None])
    return np.concatenate([rgb,metal[...,None],rough[...,None],np.zeros_like(t)],axis=-1)


def clip(rect, planes):
    """Clip incomplete edge exposures against the polished circular exclusion zone."""
    points = list(rect)
    for dx,dy,limit in planes:
        if not points: return []
        out = []
        x,y = points[-1]
        f = dx*x+dy*y-limit
        for u,v in points:
            g = dx*u+dy*v-limit
            if (g<0)!=(f<0):
                t = f/(f-g)
                out.append((x+t*(u-x),y+t*(v-y)))
            if g<0:
                out.append((u,v))
            x,y,f = u,v,g
        points = out
    return points


def expose(b):
    b.group('repeated reticle')
    pattern = headers()
    count = 0
    for ix in range(-10,11):
        for iy in range(-11,12):
            x,y = ix*PITCH_X,iy*PITCH_Y
            r = hypot(x,y)
            if r > FIELD+35: continue
            # The reticle is stepped without rotating it between fields.
            theta = atan2(y,x)
            freq = 768/tau
            planes = [(cos((j+.5)/freq),sin((j+.5)/freq),FIELD*cos(.5/freq))
                      for j in range(floor((theta-.09)*freq),ceil((theta+.09)*freq))]
            changed = False
            for ox,oy,w,h,z,gain,metal,rough,tint in pattern:
                u,v = x+ox,y+oy
                a,c = u-w*.5,v-h*.5
                d,e = u+w*.5,v+h*.5
                mat = (gain,metal,rough,tint,0,0)
                if (abs(u)+w*.5)**2+(abs(v)+h*.5)**2 < (FIELD-.01)**2:
                    b.rect(u,v,w,h,z,mat)
                elif max(abs(u)-w*.5,0)**2+max(abs(v)-h*.5,0)**2 >= FIELD**2:
                    continue
                else:
                    points = clip(((a,c),(d,c),(d,e),(a,e)),planes)
                    if len(points)<3: continue
                    b.poly(points,z,mat)
                changed = True
            count += changed
    print(count,'reticle stations with',len(pattern),'mask features each')


def wafer(path):
    b = Mesh()
    blank(b)
    first = len(b.v)
    expose(b)
    # Bake the spatial spectrum once in sRGB and keep the original alloy response.
    v = np.asarray(b.v)
    surf = v[first:]
    surf[:,6:] = diffraction(surf[:,0],surf[:,1],*surf[:,6:10].T)
    b.v = v
    b.save(path)


if __name__ == '__main__':
    wafer('wafer.npz')
