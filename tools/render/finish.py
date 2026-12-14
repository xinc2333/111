"""Render individual rolls and join them without re-encoding the video."""

import json
import subprocess as sp
import sys
import time
from pathlib import Path

from PIL import Image

from scenes.opening import FF, graded
from scenes.reels import publish
from tools.render.lead import END, count
from tools.render.project import CACHE, CHAPTERS, DEST, EDL, OPENING, TAG

ROOT = Path(__file__).resolve().parents[2]


def camera(i):
    if i < 7316:
        from tools.render.plates.camera import choose
    elif i < 8351:
        from tools.render.desktop import choose
    elif i < 10593:
        from tools.render.workshop.camera import choose
    elif i < 14215:
        from tools.render.proofs.camera import choose
    else:
        from tools.render.finale import choose
    return choose(i)


def samples(a, i):
    if i < END:
        return count(i)
    if 15030 <= i < 15077 or 15939 <= i < 15960:
        return 192
    return 96


def rgba(a, i):
    if i < END:
        return (CACHE / f'lead{i:03}.rgba').read_bytes()
    return a.expose(i, samples(a, i))


def check(path, n):
    if not path.is_file():
        raise SystemExit(f'{path} is missing. Run python mv.py full first.')
    s = sp.check_output(
        [
            'ffprobe',
            '-v',
            'error',
            '-select_streams',
            'v:0',
            '-show_entries',
            'stream=width,height,r_frame_rate,nb_frames',
            '-of',
            'json',
            str(path),
        ]
    )
    info = json.loads(s)['streams'][0]
    if (info['width'], info['height'], info['r_frame_rate'], int(info['nb_frames'])) != (
        1920,
        1080,
        '60/1',
        n,
    ):
        raise ValueError((path, info, n))


def shoot(j):
    lo, hi, path = EDL[j - 1]
    CACHE.mkdir(parents=True, exist_ok=True)
    if lo == 0:
        sp.run([sys.executable, '-u', '-m', 'tools.render.lead'], check=True)
    cls = camera(lo)
    print('ROLL', j, lo, hi, cls, flush=True)
    a = cls(1920)
    start = time.monotonic()
    profile = graded(1920, 11)
    profile[profile.index('-preset') + 1] = 'medium'
    # Preserve the chroma of one-pixel date ticks beside dark ink. Without
    # this, ringing can invert a 2x2 block on the adjacent dark paper.
    profile += ['-x264-params', 'chroma-qp-offset=-8']
    if j == 19:
        # Do not introduce Lanczos undershoot in the 2:1 chroma decimation
        # of the studio's orange meter needles. Keep full-size luma unchanged.
        n = profile.index('-vf') + 1
        profile[n] = profile[n].replace('flags=lanczos', 'flags=area+accurate_rnd')
    part = path.with_suffix('.stage.mp4')
    cmd = [
        FF,
        '-v',
        'error',
        '-nostdin',
        '-y',
        '-f',
        'rawvideo',
        '-s',
        '1920x1080',
        '-r',
        '60',
        '-pix_fmt',
        'rgba',
        '-i',
        '-',
        *profile,
        str(part),
    ]
    with sp.Popen(cmd, stdin=sp.PIPE) as pipe:
        for i in range(lo, hi):
            data = rgba(a, i)
            if len(data) != 1920 * 1080 * 4 or pipe.stdin.write(data) != len(data):
                raise OSError(f'frame {i}')
            n = samples(a, i)
            if (i - lo) % 60 == 0:
                print('   ', i, n, round(time.monotonic() - start, 2), flush=True)
    if pipe.returncode:
        raise RuntimeError('encoder failed')
    check(part, hi - lo)
    part.replace(path)
    print('OK', j, round(time.monotonic() - start, 2), flush=True)


def batch():
    # Isolate the GL context and texture cache of each shot in a subprocess.
    for a, b, path in EDL:
        if path.is_file() and (a != 0 or OPENING.is_file()):
            check(path, b - a)
            continue
        sp.run([sys.executable, '-u', str(ROOT / 'mv.py'), 'roll', str(a)], check=True)


def mux():
    for start, stop, path in EDL:
        check(path, stop - start)
    DEST.mkdir(parents=True, exist_ok=True)
    publish(type('Release', (), {'native': 1920}), TAG, EDL, CHAPTERS)


def frame(i, folder):
    if i < END:
        from tools.render.lead import Reference

        a = Reference(3840)
        im = Image.frombytes('RGBA', (3840, 2160), next(a.pair(i)))
    else:
        a = camera(i)(1920)
        im = Image.frombytes('RGBA', (1920, 1080), rgba(a, i))
    dst = folder / f'frame_{i:05}.png'
    im.convert('RGB').save(dst)
    print(dst)
