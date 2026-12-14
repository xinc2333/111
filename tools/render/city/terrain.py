"""Bake terrain and horizon occlusion locally on macOS with Swift and Metal."""
import hashlib
import json
from pathlib import Path
from shutil import copyfile
import subprocess
from tempfile import TemporaryDirectory

import numpy as np


def bake():
    home = Path('assets/edition/metropolis')
    home.mkdir(parents=True, exist_ok=True)
    scripts = [Path(__file__).with_name(name) for name in ('range.swift', 'range.metal')]
    dst = home / 'range.f16'
    with TemporaryDirectory(dir=home.resolve()) as folder:
        stage = Path(folder)
        for script in scripts:
            copyfile(script, stage / script.name)
        subprocess.run(['swiftc', '-O', 'range.swift', '-o', 'bake'], cwd=stage, check=True)
        subprocess.run([stage / 'bake'], cwd=stage, check=True)
        land = np.fromfile(stage / dst.name, '<f2').reshape(384, 4096, 4)
        if not np.isfinite(land).all() or np.ptp(land[:, :, 0]) <= 48:
            raise ValueError('Invalid terrain height field')
        (stage / dst.name).replace(dst)
    manifest = dict(backend='Metal', azimuths=12, probes_per_direction=16,
                    vertices=384 * 4096, triangles=383 * 4096 * 2,
                    maximum_altitude=float(land[:, :, 0].max()),
                    sha256={p.name: hashlib.sha256(p.read_bytes()).hexdigest()
                            for p in [*scripts, dst]})
    (home / 'range.json').write_text(json.dumps(manifest, indent=2) + '\n', encoding='utf8')


if __name__ == '__main__':
    bake()
