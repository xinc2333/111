"""Read back a complete export and check the GL layout and full rotation envelope.

python tools/render/powerworks/verify.py assets/edition/powerworks
"""
from pathlib import Path
import sys

import numpy as np


def clearance(p, i, spin):
    # All turning surfaces lie inside a coaxial cylinder. Separate fixed
    # triangles into those beneath it and those outside it. The projection
    # onto each face's radial direction bounds its minimum distance to the axis.
    z0 = p[spin, 2].min()
    radius = np.linalg.norm(p[spin, :2], axis=1).max()
    fixed = p[i[~spin[i[:, 0]]]]
    top = fixed[:, :, 2].max(axis=1)
    vertical = z0 - top[top < z0].max()
    sides = fixed[top >= z0, :, :2]
    x = sides.mean(1)
    x /= np.linalg.norm(x, axis=1, keepdims=True)
    radial = (x[:, None, :] * sides).sum(2).min() - radius
    print(f'  all angles: axial clearance >= {vertical:.5f}, radial >= {radial:.5f}')
    assert min(vertical, radial) > 0


def verify(path):
    with np.load(path, allow_pickle=False) as data:
        assert set(data.files) == set('pncmi')
        p, n, c, m, i = (data[k] for k in 'pncmi')
    assert all(a.dtype == np.float32 and a.shape == p.shape and np.isfinite(a).all()
               for a in (p, n, c, m))
    assert i.dtype == np.uint32 and i.shape[1] == p.shape[1] == 3 and i.max() < len(p)
    assert 20000 <= len(i) <= 120000 and np.allclose(np.linalg.norm(n, axis=1), 1)
    assert np.allclose(p.min(0)+p.max(0), [0, 0, 1]) and np.isclose(np.ptp(p[:, 2]), 1)
    spin = m[:, 0] >= 2
    assert spin.any() == (path.stem == 'rotor')
    assert np.ptp(spin[i].astype(int), axis=1).max() == 0
    assert m.min() >= 0 and (m[:, 0]-spin*2).max() <= 1
    assert m[:, 1].max() <= 1 and m[:, 2].max() <= 3 and c.min() >= 0 and c.max() <= 1
    a, b, d = p[i].transpose(1, 0, 2)
    assert np.all((np.cross(b-a, d-a)*n[i].sum(1)).sum(1) > 0)
    print(f'{path.name}: {len(i)} triangles, {len(p)} vertices, {spin[i[:,0]].sum()} moving triangles')
    if spin.any():
        clearance(p, i, spin)


if __name__ == '__main__':
    for name in ('rack', 'rotor', 'tower', 'transformer'):
        verify(Path(sys.argv[1]) / (name + '.npz'))
