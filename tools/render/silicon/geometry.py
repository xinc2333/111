"""Geometry for the two silicon inserts. Draw in units of 1/1000 package width."""
from functools import lru_cache
from math import pi, cos, sin
from pathlib import Path

import numpy as np


@lru_cache(None)
def material(rgb, metal=.8, rough=.29, emit=0.):
    return tuple(c/255 for c in bytes.fromhex(rgb)) + (metal, rough, emit)


def shade(mat, s):
    return tuple(min(1., t*s) for t in mat[:3]) + mat[3:]


def mix(a, b, t):
    return tuple(x+(y-x)*t for x,y in zip(a,b))


@lru_cache(None)
def unit_circle(n):
    return tuple((cos(2*pi*i/n), sin(2*pi*i/n)) for i in range(n))


@lru_cache(None)
def round_box(w, h, r, steps):
    if r == 0:
        return ((w/2,h/2), (-w/2,h/2), (-w/2,-h/2), (w/2,-h/2))
    corners = [(w/2-r,h/2-r), (-w/2+r,h/2-r), (-w/2+r,-h/2+r), (w/2-r,-h/2+r)]
    return tuple((cx+r*cos(theta),cy+r*sin(theta))
                 for i,(cx,cy) in enumerate(corners)
                 for theta in ((i+j/steps)*pi/2 for j in range(steps+1)))


UP = (0,0,1)
DOWN = (0,0,-1)


class Mesh:
    def __init__(self):
        self.v = []
        self.t = []
        self.layer = 0
        self.label = ''
        self.portions = []

    def group(self, label):
        if self.label:
            self.portions.append((self.label, len(self.t)-self.layer))
        self.layer = len(self.t)
        self.label = label

    def face(self, points, mat, normal=UP):
        start = len(self.v)
        self.v.extend((*p,*normal,*mat) for p in points)
        self.t.extend((start,j-1,j) for j in range(start+2,len(self.v)))

    def poly(self, points, z, mat):
        self.face(((x,y,z) for x,y in points), mat)

    def rect(self, x,y,w,h,z, mat):
        a,b,c,d = x-w*.5, x+w*.5, y-h*.5, y+h*.5
        j = len(self.v)
        self.v.extend(((a,c,z,*UP,*mat), (b,c,z,*UP,*mat),
                       (b,d,z,*UP,*mat), (a,d,z,*UP,*mat)))
        self.t.extend(((j,j+1,j+2), (j,j+2,j+3)))

    def frame(self,x,y,w,h,stroke,z,mat):
        for d in (-1,1):
            self.rect(x,y+d*(h-stroke)/2,w,stroke,z,mat)
            self.rect(x+d*(w-stroke)/2,y,stroke,h-2*stroke,z,mat)

    def pad(self,x,y,r,z,mat,n=10):
        self.poly(((x+r*i,y+r*j) for i,j in unit_circle(n)),z,mat)

    def bars(self, points1, points2, mat):
        """Join two CCW rings. The second ring is higher or inset."""
        for i,(bx,by,bz) in enumerate(points1):
            ax,ay,az = points1[i-1]
            cx,cy,cz = points2[i-1]
            nx = (by-ay)*(cz-az)
            ny = (ax-bx)*(cz-az)
            nz = (bx-ax)*(cy-ay)-(by-ay)*(cx-ax)
            inv = (nx*nx+ny*ny+nz*nz)**-.5
            self.face((points1[i-1],points1[i],points2[i],points2[i-1]),mat,
                      (nx*inv, ny*inv, nz*inv))

    def box(self,x,y,w,h,bottom,top,mat,bevel=0,radius=0,steps=1,side=None,edge=None,base=False):
        ring = round_box(w,h,radius,steps)
        p1 = [(x+i,y+j,bottom) for i,j in ring]
        p2 = [(x+i,y+j,top-bevel) for i,j in ring]
        if base:
            self.face(p1[::-1],mat,DOWN)
        if top-bevel > bottom+1e-6:
            self.bars(p1,p2,side or mat)
        if bevel:
            # Small top inset catches a ribbon of light along the polished edge.
            ring = round_box(w-2*bevel,h-2*bevel,max(radius-bevel,radius*.2),steps)
            p3 = [(x+i,y+j,top) for i,j in ring]
            self.bars(p2,p3,edge or mat)
            p2 = p3
        self.face(p2,mat)

    def wire(self,points,width,z,mat,depth=.32):
        """Parallel copper ribbon with mitred bends and no overlap at the joints."""
        normals = []
        for (x,y),(u,v) in zip(points,points[1:]):
            dx,dy = u-x, v-y
            f = (dx*dx+dy*dy)**-.5
            normals.append((-dy*f,dx*f))
        normals = [normals[0]]+normals+[normals[-1]]
        base = len(self.v)
        for i,(x,y) in enumerate(points):
            nx,ny = normals[i]
            mx,my = normals[i+1]
            f = width*.5/(1+nx*mx+ny*my)
            dx,dy = (nx+mx)*f, (ny+my)*f
            self.v.extend(((x-dx,y-dy,z,*UP,*mat), (x+dx,y+dy,z,*UP,*mat)))
            if i:
                k = base+2*i
                self.t.extend(((k-2,k,k+1),(k-2,k+1,k-1)))
        if depth:
            path = self.v[base::2]+self.v[base+1::2][::-1]
            upper = [p[:3] for p in path]
            lower = [(p[0],p[1],z-depth) for p in path]
            self.bars(lower,upper,shade(mat,.77))

    def save(self, path):
        self.group('')
        v = np.asarray(self.v, dtype=np.float32)
        p,n,c,m = np.split(v,4,axis=1)
        p /= 1000.
        i = np.asarray(self.t, dtype=np.uint32)
        assert np.isfinite(v).all()
        assert np.allclose(np.linalg.norm(n,axis=1), 1., atol=1e-5)
        assert np.min(v[:,6:]) >= 0 and np.max(v[:,6:11]) <= 1 and np.max(m[:,2]) <= 3
        tri = p[i]
        cross = np.cross(tri[:,1]-tri[:,0],tri[:,2]-tri[:,0])
        winding = (cross*n[i].mean(axis=1)).sum(axis=1)
        assert np.all(winding>0), (np.sum(winding<=0),tri[winding<=0][:3])
        path = Path(path)
        path.parent.mkdir(parents=True,exist_ok=True)
        np.savez_compressed(path,p=p,n=n,c=c,m=m,i=i)
        print(path, len(i), 'triangles',len(p),'vertices',p.min(axis=0),p.max(axis=0))
        print('  ',dict(self.portions))
