"""Verify the city bake scripts, textures and terrain against their manifests."""
import hashlib
import json
from pathlib import Path

import numpy as np
from PIL import Image


def verify(folder=Path('assets/edition/metropolis')):
    here = Path(__file__).resolve().parent
    files = {
        'metal': (here / 'foundry.py', folder / 'relief.png', folder / 'tooling.npz'),
        'stator': (here / 'stator.py', folder / 'stator.png'),
        'range': (here / 'range.swift', here / 'range.metal', folder / 'range.f16'),
    }
    for name, paths in files.items():
        meta = json.loads((folder / (name + '.json')).read_text(encoding='utf8'))
        if set(meta['sha256']) != {p.name for p in paths}:
            raise ValueError(f'Unexpected files in {name}.json')
        for path in paths:
            with path.open('rb') as source:
                digest = hashlib.file_digest(source, 'sha256').hexdigest()
            if digest != meta['sha256'][path.name]:
                raise ValueError(f'SHA-256 mismatch for {path}')
        if name == 'range':
            land = np.fromfile(folder / 'range.f16', '<f2').reshape(384, 4096, 4)
            if (meta['backend'] != 'Metal' or meta['azimuths'] * meta['probes_per_direction'] != 192
                    or meta['triangles'] != 3137536 or meta['vertices'] != 4096 * 384
                    or not np.isfinite(land).all() or land[:, :, 0].max() != meta['maximum_altitude']):
                raise ValueError('Invalid terrain')
        else:
            if (meta['engine'] != 'CYCLES' or meta['samples'] != 192
                    or meta['triangles'] < (500000 if name == 'metal' else 300000)):
                raise ValueError(f'Invalid bake settings in {name}.json')
            with Image.open(paths[1]) as image:
                if image.size != (4096, 4096) or image.mode != 'RGB':
                    raise ValueError(f'Unexpected texture format for {paths[1]}')
                image.verify()
    with np.load(folder / 'tooling.npz', allow_pickle=False) as data:
        height = data['height']
        if (height.shape != (4096, 4096) or height.max() <= 40000
                or data['normal'].shape != (4096, 4096, 3)):
            raise ValueError('Invalid relief maps')


if __name__ == '__main__':
    verify()
    print('City assets verified.')
