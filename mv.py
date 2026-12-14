"""《小克小克，我们的未来会变成什么样......》 · 60 fps 渲染工具"""

import argparse
import os
from itertools import pairwise
from pathlib import Path

os.chdir(Path(__file__).resolve().parent)
from tools.render.project import CHAPTERS, DEST, TAG, release_file
from tools.render.project import EDL as ROLLS

LAST = ROLLS[-1][1]
PREVIEWS = DEST / 'previews'


def find(i):
    if not 0 <= i < LAST:
        raise SystemExit(f'Frame must be in 0..{LAST - 1}')
    return next(r for r in ROLLS if r[0] <= i < r[1])


def check_plan():
    head = 0
    for a, b, path in ROLLS:
        if a != head or a >= b:
            raise ValueError(path)
        head = b
    if head != 16581 or len(ROLLS) != 69:
        raise ValueError('score length')
    if not all(e[0] < f[0] for e, f in pairwise(CHAPTERS)):
        raise ValueError('chapter order')
    if CHAPTERS[0][0] != 0 or CHAPTERS[-1][0] >= LAST:
        raise ValueError('chapter range')


def clip(first, stop):
    import subprocess as sp

    from scenes.opening import FF
    from tools.render.soundtrack import ensure

    master = release_file(TAG + '_1080p60.mp4')
    if not master.is_file():
        raise SystemExit(f'{master} is missing. Run python mv.py full first.')
    path = PREVIEWS / f'clip_{first:05}_{stop:05}.mp4'
    sp.run(
        [
            FF,
            '-v',
            'error',
            '-nostdin',
            '-y',
            '-ss',
            str(first / 60),
            '-i',
            str(master),
            '-i',
            str(ensure()),
            '-map',
            '0:v:0',
            '-map',
            '1:a:0',
            '-map_chapters',
            '-1',
            '-vf',
            f'trim=end_frame={stop - first},setpts=PTS-STARTPTS',
            '-af',
            f'atrim=start_sample={first * 735}:end_sample={stop * 735},asetpts=PTS-STARTPTS',
            '-c:v',
            'libx264',
            '-crf',
            '11',
            '-c:a',
            'aac',
            '-b:a',
            '320k',
            '-aac_pns',
            '0',
            '-aac_is',
            '0',
            '-aac_ms',
            '0',
            '-cutoff',
            '22050',
            '-movie_timescale',
            '44100',
            '-movflags',
            '+faststart',
            str(path),
        ],
        check=True,
    )
    print(path)


def main():
    check_plan()
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest='job', required=True)
    commands.add_parser('list', help='List roll boundaries and camera classes')
    commands.add_parser('full', help='Render missing rolls, mux and check both movies')
    commands.add_parser('mux', help='Join the rendered rolls with the soundtrack')
    commands.add_parser('check', help='Verify the movies against the rolls and soundtrack')
    for name, usage in [
        ('frame', 'Render a PNG'),
        ('roll', 'Render the roll containing this frame'),
        ('clip', 'Extract [frame, stop) from the MP4 with synchronized sound'),
    ]:
        sub = commands.add_parser(name, help=usage)
        sub.add_argument('frame', type=int, help=f'Zero-based frame number (0..{LAST - 1})')
        if name == 'clip':
            sub.add_argument('stop', type=int, help=f'Exclusive end frame (up to {LAST})')
    args = parser.parse_args()
    if args.job in ('roll', 'frame', 'clip'):
        roll = find(args.frame)
    if args.job == 'clip' and not args.frame < args.stop <= LAST:
        parser.error(f'stop must be greater than frame and at most {LAST}')
    if args.job in ('clip', 'frame'):
        PREVIEWS.mkdir(parents=True, exist_ok=True)
    if args.job == 'clip':
        clip(args.frame, args.stop)
        return
    if args.job != 'check':
        from tools.render import finish

        if args.job == 'list':
            for j, (a, b, path) in enumerate(ROLLS, 1):
                cls = finish.camera(a)
                print(f'{j:02d}  {a:5d} {b:5d}  {cls.__module__}.{cls.__name__}', path)
        elif args.job == 'frame':
            finish.frame(args.frame, PREVIEWS)
        elif args.job == 'roll':
            finish.shoot(ROLLS.index(roll) + 1)
        elif args.job == 'full':
            finish.batch()
        if args.job in ('mux', 'full'):
            finish.mux()
    if args.job in ('check', 'full'):
        from tools.render.validate import verify

        try:
            verify()
        except FileNotFoundError as exc:
            raise SystemExit(str(exc)) from exc


if __name__ == '__main__':
    main()
