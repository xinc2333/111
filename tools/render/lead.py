"""Render two 2160p exposures for each opening frame."""

import subprocess as sp
import time

import cv2
import numpy as np

from scenes.edition import First
from scenes.opening import FF, TRACK, graded
from tools.render.project import CACHE, OPENING

END = 246


def count(i):
    return 96


class Reference(First):
    native = 3840
    shutter = 0.22

    def pair(self, i):
        for delta in (0.0, 0.5):
            self.phase_offset = delta
            yield self.expose(i, count(i))


def render():
    CACHE.mkdir(exist_ok=True, parents=True)
    OPENING.parent.mkdir(exist_ok=True, parents=True)
    a = Reference(3840)
    opts = graded(3840, 11)
    opts[opts.index('-g') + 1] = '120'
    stage = CACHE / 'lead-stage.mp4'
    args = [
        FF,
        '-nostdin',
        '-v',
        'error',
        '-y',
        '-f',
        'rawvideo',
        '-s',
        '3840x2160',
        '-pix_fmt',
        'rgba',
        '-r',
        '120',
        '-i',
        '-',
        '-i',
        TRACK,
        '-map',
        '0:v:0',
        '-map',
        '1:a:0',
        '-map_metadata',
        '-1',
        *opts,
        '-af',
        f'atrim=end_sample={735 * END},asetpts=PTS-STARTPTS',
        '-c:a',
        'aac',
        '-b:a',
        '320k',
        '-movflags',
        '+faststart',
        str(stage),
    ]
    start = time.monotonic()
    with sp.Popen(args, stdin=sp.PIPE) as pipe:
        for i in range(END):
            pair = list(a.pair(i))
            for data in pair:
                if pipe.stdin.write(data) != len(data):
                    raise OSError('short frame')
            # Even 120 Hz exposures are exactly centered on score ticks.
            v = [np.frombuffer(p, np.uint8).reshape(2160, 3840, 4) for p in pair]
            scaled = cv2.resize(v[0], (1920, 1080), interpolation=cv2.INTER_LANCZOS4)
            (CACHE / f'lead{i:03}.rgba').write_bytes(scaled.tobytes())
            if i % 15 == 0:
                print(i, round(time.monotonic() - start, 2), flush=True)
    if pipe.returncode:
        raise RuntimeError(pipe.returncode)
    stage.replace(OPENING)


if __name__ == '__main__':
    render()
