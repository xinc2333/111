"""Indexed, split-normal mesh primitives for the power / infrastructure cutaways.

All drawings use 1,000 units per normalized unit. Each part is solid unless it
terminates inside another one. Dimensions and cable saddles live in the drawings.
"""
from contextlib import contextmanager
from functools import lru_cache
from itertools import product
from math import cos, sin, pi, tau
from pathlib import Path

import numpy as np

X, Y, Z = np.eye(3)
I = np.eye(3)
O = np.zeros(3)


def metal(rgb, metallic=.75, roughness=.35, emission=0):
    return tuple(bytes.fromhex(rgb)[k] / 255 for k in range(3)) + (metallic, roughness, emission)


iron = metal('454849', .78, .42)
dark = metal('292D30', .7, .39)
titanium = metal('697175', .77, .32)
steel = metal('A6AAAA', .8, .33)
nickel = metal('D3D3C9', .86, .25)
alloy = metal('909696', .8, .4)
black = metal('111519', .35, .54)
rubber = metal('1C1F21', .07, .54)
porcelain = metal('D9D4BF', .07, .19)
brass = metal('DDA854', .75, .25)
copper = metal('D98040', .87, .3)
bronze = metal('94512B', .76, .32)
amber = metal('FFA53C', .12, .22, 1.9)
blue = metal('42D9FF', .08, .22, 2.0)
green = metal('4CF9B0', .08, .24, 2.1)
jade = metal('74A8A3', .13, .2)
paint = metal('A2A59E', .43, .42)


def unit(v):
    return v / np.linalg.norm(v, axis=-1, keepdims=True)


def basis(z, up=None):
    z = unit(z)
    if up is None:
        up = Y if abs(z[1]) < .96 else Z
    x = unit(np.cross(up, z))
    return np.stack([x, np.cross(z, x), z], axis=-1)


def yaw(t):
    return np.array([[cos(t), -sin(t), 0], [sin(t), cos(t), 0], [0, 0, 1]])


def evenly(n):
    return np.arange(n) * tau / n


@lru_cache(None)
def strip(n, close=True):
    i = np.arange(n if close else n - 1)
    j = (i + 1) % n
    return np.stack([i, j, j+n, i, j+n, i+n], axis=1).reshape(-1, 3)


@lru_cache(None)
def fan(n):
    i = np.arange(1, n-1)
    return np.stack([0*i, i, i+1], axis=-1)


@lru_cache(None)
def block(chamfered):
    """Topological template for a box with planar mitres and corner facets."""
    corners = np.array(list(product([-1, 1], repeat=3)))
    dirs = np.concatenate([I, -I])
    if chamfered:
        dirs = np.vstack([dirs, [a for a in product([-1, 0, 1], repeat=3) if sum(map(abs, a)) > 1]])
    pts, offset, normals, faces = [], [], [], []
    for d in dirs:
        k = np.count_nonzero(d)
        p = corners[(corners @ d) == k]
        u = I[d != 0]
        delta = np.concatenate([u for _ in p])
        p = np.repeat(p, k, axis=0)
        b = (delta - 1) * p if chamfered else np.zeros_like(p)
        xy = (p + b * .4) @ basis(d)
        order = np.argsort(np.arctan2(xy[:, 1], xy[:, 0]))
        faces.extend(fan(len(p)) + len(pts))
        pts.extend(p[order])
        offset.extend(b[order])
        normals.extend([unit(d)] * len(p))
    return tuple(map(np.asarray, (pts, offset, normals, faces)))


class Mesh:
    def __init__(self):
        self.parts = []
        self.offset = 0
        self.pos, self.r, self.spin = O, I, False

    @contextmanager
    def at(self, center=O, axes=I, spin=False):
        prev = self.pos, self.r, self.spin
        self.pos = self.pos + self.r @ center
        self.r = self.r @ axes
        self.spin = self.spin or spin
        try:
            yield
        finally:
            self.pos, self.r, self.spin = prev

    def add(self, points, normals, indices, material):
        mat = np.array(material)
        if self.spin:
            mat[3] += 2.
        p = np.asarray(points) @ self.r.T + self.pos
        n = np.asarray(normals) @ self.r.T
        self.parts.append((p, n, np.broadcast_to(mat, (len(p), 6)), np.asarray(indices)+self.offset))
        self.offset += len(p)

    def box(self, center, size, mat, bevel=0, axes=I):
        half = np.asarray(size) * .5
        if bevel:
            bevel = min(np.min(half)*.92, bevel)
        p, b, n, f = block(bool(bevel))
        self.add((p*half + b*bevel) @ axes.T + center, n @ axes.T, f, mat)

    def beam(self, a, b, width, mat, depth=None, bevel=0, up=None):
        a, b = np.asarray(a), np.asarray(b)
        self.box((a+b)*.5, (width, depth or width, np.linalg.norm(b-a)), mat, bevel, basis(b-a, up))

    def lathe(self, center, profile, mat, n=20, axis=Z, *, loop=False, caps=True,
              start=0, span=tau):
        """Rotate a radius/height path. Profile travels upwards along outer face."""
        partial = abs(span - tau) > 1e-5
        theta = np.linspace(start, start + span, n + int(partial), endpoint=partial)
        vec = np.stack([np.cos(theta), np.sin(theta), 0*theta], axis=-1)
        sides = len(vec)
        profile = np.asarray(profile)
        with self.at(center, basis(axis)):
            p = [r*vec + z*Z for r, z in profile]
            for k in range(len(profile) if loop else len(profile)-1):
                j = (k+1) % len(profile)
                dr, dz = profile[j]-profile[k]
                normals = unit(dz*vec - dr*Z)
                self.add(np.vstack([p[k], p[j]]), np.tile(normals, (2, 1)), strip(sides, not partial), mat)
            if not loop and caps:
                self.add(p[0], np.tile(-Z, (sides, 1)), fan(sides)[:, ::-1], mat)
                self.add(p[-1], np.tile(Z, (sides, 1)), fan(sides), mat)
            if partial and loop:
                # End caps of a cut ring. Polygons here are convex.
                a = np.stack(p)
                for j, sign in [(0, -1), (-1, 1)]:
                    v = np.cross(Z, vec[j]) * sign
                    self.add(a[:, j], np.tile(v, (len(p), 1)), fan(len(p))[:, ::-sign], mat)

    def cyl(self, a, b, radius, mat, n=16, bevel=0, caps=True):
        a, b = np.asarray(a), np.asarray(b)
        h = np.linalg.norm(b-a)
        r = radius
        v = min(bevel, r*.75, h*.45)
        prof = [(r-v, 0), (r, v), (r, h-v), (r-v, h)] if v else [(r, 0), (r, h)]
        self.lathe(a, prof, mat, n, b-a, caps=caps)

    def ring(self, center, r, inner, height, mat, n=64, bevel=0, axis=Z, start=0, span=tau):
        z = height*.5
        v = min(bevel, (r-inner)*.45, z*.9)
        b = inner
        profile = [(r, -z), (r, z), (b, z), (b, -z)]
        if v:
            profile = [(r-v, -z), (r, -z+v), (r, z-v), (r-v, z),
                       (b+v, z), (b, z-v), (b, -z+v), (b+v, -z)]
        self.lathe(center, profile, mat, n, axis, loop=True, start=start, span=span)

    def tube(self, path, radius, mat, n=8, loop=False):
        path = np.array(path, dtype=float)
        tangents = unit(np.roll(path, -1, axis=0) - np.roll(path, 1, axis=0))
        if not loop:
            tangents[0] = unit(path[1]-path[0])
            tangents[-1] = unit(path[-1]-path[-2])
        a = basis(tangents[0])[:, 1]
        frame = []
        for t in tangents:
            a = unit(a - np.dot(a, t)*t)
            frame.append(a)
        dirs = np.array(frame)
        q = evenly(n)
        nx = dirs[:, None, :] * np.cos(q)[None, :, None]
        ny = np.cross(tangents, dirs)[:, None, :] * np.sin(q)[None, :, None]
        normals = (nx+ny).reshape(-1, 3)
        p = np.repeat(path, n, axis=0) + normals * radius
        k = np.arange(len(path)-int(not loop))
        f = strip(n)[None, :, :] + k[:, None, None]*n
        self.add(p, normals, f.reshape(-1, 3) % len(p), mat)

    def torus(self, center, radius, minor, mat, n=32, m=6, axis=Z):
        t = evenly(n)
        path = np.stack([radius * np.cos(t), radius * np.sin(t), 0*t], axis=-1)
        with self.at(center, basis(axis)):
            self.tube(path, minor, mat, m, True)

    def save(self, output):
        p, n, cm, f = (np.concatenate(a) for a in zip(*self.parts))
        p, n, cm = (x.astype(np.float32) for x in [p/1000, n, cm])
        f = f.astype(np.uint32)
        assert np.isfinite(p).all() and np.isfinite(cm).all()
        assert np.allclose(np.linalg.norm(n, axis=1), 1)
        assert f.max() < len(p)
        a, b, c = p[f].transpose(1, 0, 2)
        winding = (np.cross(b-a, c-a) * n[f].sum(1)).sum(1)
        if np.any(winding <= 0):
            raise ValueError(f'{(winding <= 0).sum()} inverted faces near {p[f[winding <= 0][:2]]}')
        print(Path(output).name, len(f), 'triangles', len(p), 'vertices', p.min(0), p.max(0))
        assert np.isclose(p[:, 2].min(), 0) and np.isclose(p[:, 2].max(), 1)
        assert len(f) <= 120000
        np.savez_compressed(output, p=p, n=n, c=cm[:, :3], m=cm[:, 3:], i=f)


def bend(path, radius, steps=4, loop=False):
    pts = np.asarray(path, dtype=float)
    out = [] if loop else [pts[0]]
    for i in (range(len(pts)) if loop else range(1, len(pts)-1)):
        p = pts[i]
        u, v = pts[i-1]-p, pts[(i+1) % len(pts)]-p
        r = min(radius, .49*np.linalg.norm(u), .49*np.linalg.norm(v))
        for t in np.linspace(0, 1, steps+1):
            out.append(p+r*((1-t)**2*unit(u) + t**2*unit(v)))
    if not loop:
        out.append(pts[-1])
    return np.array(out)


def cubic(a, b, c, d, steps=12):
    t = np.linspace(0, 1, steps+1)[:, None]
    return (1-t)**3*a + 3*t*(1-t)**2*b + 3*t*t*(1-t)*c + t**3*d
