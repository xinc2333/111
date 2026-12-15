"""Render the 69 scored rolls at native 3840 x 2160, 60 fps.

Run from the repository root:
  python -m tools.render.render_4k frame 4500 -n 1
  python -m tools.render.render_4k roll 12
  python -m tools.render.render_4k parallel --workers 2
  python -m tools.render.render_4k mux
  python -m tools.render.render_4k check
  python -m tools.render.render_4k check-paper
"""

import argparse
import json
import subprocess as sp
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from fractions import Fraction
from pathlib import Path

import av
import cv2
import numpy as np
from PIL import Image

import mv
from scenes.opening import FF, graded
from tools.check_master import audio_check, packets, probe, samples
from tools.render.finish import camera
from tools.render.finish import samples as sample_count
from tools.render.lead import END, Reference
from tools.render.project import CACHE, CHAPTERS, DEST, EDL, TAG

W, H = 3840, 2160
CACHE4K = CACHE.with_name('rolls_4k')
MOV = DEST / f'{TAG}_lossless_4K60.mov'
REFERENCE = DEST / f'{TAG}_1080p60.mp4'
EDL4K = [(lo, hi, CACHE4K / path.name) for lo, hi, path in EDL]


def exposures(lo, hi, override=None):
    """Use the native opening camera, avoiding the 1080p lead cache."""
    cam = None
    try:
        for i in range(lo, hi):
            cls = Reference if i < END else camera(i)
            if type(cam) is not cls:
                if cam is not None:
                    cam.ctx.release()
                    cam = None
                cam = cls(W)
            n = override or sample_count(cam, i)
            data = cam.expose(i, n)
            if len(data) != W * H * 4:
                raise ValueError(f'Expected a full 4K RGBA frame at {i}')
            yield i, data, n
    finally:
        if cam is not None:
            cam.ctx.release()


def check_roll(path, count):
    with av.open(str(path)) as source:
        v = source.streams.video[0]
        if (v.width, v.height, v.average_rate, v.codec_context.name) != (W, H, 60, 'h264'):
            raise ValueError(f'Unexpected video profile in {path}')
        # Validate both decode order and presentation order without buffering pictures.
        pts = []
        for packet in source.demux(v):
            if packet.dts is None:
                continue
            if packet.dts * v.time_base * 60 != len(pts) - 2:
                raise ValueError(f'DTS discontinuity in {path} at packet {len(pts)}')
            pts.append(packet.pts * v.time_base * 60)
        if sorted(pts) != list(range(count)):
            raise ValueError(f'Expected {count} consecutive frames in {path}')


def shoot_roll(j, crf, threads):
    lo, hi, path = EDL4K[j - 1]
    CACHE4K.mkdir(parents=True, exist_ok=True)
    profile = graded(W, crf)
    profile[profile.index('-preset') + 1] = 'medium'
    profile[profile.index('-threads') + 1] = str(threads)
    profile += ['-level:v', '5.2', '-x264-params', 'chroma-qp-offset=-6:aq-mode=3:rc-lookahead=30']
    if j == 19:
        # Match the chroma decimation used for the studio meters in finish.shoot.
        idx = profile.index('-vf') + 1
        profile[idx] = profile[idx].replace('flags=lanczos', 'flags=area+accurate_rnd')

    stage = path.with_suffix('.stage.mp4')
    cmd = [
        FF,
        '-v',
        'error',
        '-nostdin',
        '-y',
        '-f',
        'rawvideo',
        '-s',
        f'{W}x{H}',
        '-r',
        '60',
        '-pix_fmt',
        'rgba',
        '-i',
        '-',
        *profile,
        str(stage),
    ]
    started = time.monotonic()
    steps = []
    with sp.Popen(cmd, stdin=sp.PIPE) as pipe:
        for i, data, n in exposures(lo, hi):
            if pipe.stdin.write(data) != len(data):
                raise OSError(f'Short frame write at {i}')
            if not steps or steps[-1][2] != n:
                steps.append([i, i + 1, n])
            else:
                steps[-1][1] = i + 1
            if (i - lo) % 30 == 0 or i == hi - 1:
                print(f'Roll {j}: frame {i} of {lo}..{hi - 1}, {n} samples', flush=True)
    if pipe.returncode:
        raise RuntimeError(f'Encoder failed for roll {j}: {pipe.returncode}')
    check_roll(stage, hi - lo)
    stage.replace(path)
    report = {
        'roll': j,
        'lo': lo,
        'hi': hi,
        'width': W,
        'height': H,
        'crf': crf,
        'samples': steps,
        'seconds': round(time.monotonic() - started, 2),
        'size_bytes': path.stat().st_size,
    }
    path.with_suffix('.json').write_text(json.dumps(report, indent=2), 'utf8')
    print(f'Completed {path}', flush=True)


def parallel(rolls, workers, crf, threads):
    """Each process owns its GL context. Reuse only complete matching rolls."""
    CACHE4K.mkdir(parents=True, exist_ok=True)
    pending = []
    for j in dict.fromkeys(rolls):
        lo, hi, path = EDL4K[j - 1]
        if path.is_file() and path.with_suffix('.json').is_file():
            try:
                info = json.loads(path.with_suffix('.json').read_text('utf8'))
                if info['crf'] == crf and info['size_bytes'] == path.stat().st_size:
                    check_roll(path, hi - lo)
                    continue
            except (ValueError, OSError, KeyError) as exc:
                print(f'Rebuilding roll {j}: {exc}')
        pending.append(j)

    def run(j):
        log = CACHE4K / f'roll_{j:02d}.log'
        cmd = [
            sys.executable,
            '-u',
            '-m',
            'tools.render.render_4k',
            'roll',
            str(j),
            '--crf',
            str(crf),
            '--threads',
            str(threads),
        ]
        with log.open('w', encoding='utf8') as fp:
            proc = sp.run(cmd, stdout=fp, stderr=sp.STDOUT, check=False)
        if proc.returncode:
            return log
        print(f'Completed 4K roll {j}', flush=True)

    print(f'{len(pending)} rolls to render with {workers} worker(s)', flush=True)
    with ThreadPoolExecutor(max_workers=workers) as pool:
        errors = [str(log) for log in pool.map(run, pending) if log is not None]
    if errors:
        raise SystemExit('See failed roll logs: ' + ', '.join(errors))


def mux():
    from tools.render.soundtrack import ensure

    lines = ['ffconcat version 1.0']
    for lo, hi, path in EDL4K:
        check_roll(path, hi - lo)
        lines += [f"file '{path.name}'", f'duration {(hi - lo) / 60:.9f}']
    edit = CACHE4K / f'{TAG}.ffconcat'
    edit.write_text('\n'.join(lines) + '\n', 'utf8')
    note = CACHE4K / f'{TAG}.ffmeta'
    note.write_text(
        ';FFMETADATA1\n'
        + ''.join(
            f'[CHAPTER]\nTIMEBASE=1/60\nSTART={lo}\nEND={hi}\ntitle={title}\n'
            for (lo, title), hi in zip(CHAPTERS, [c[0] for c in CHAPTERS[1:]] + [mv.LAST])
        ),
        'utf8',
    )
    # Copy video frames without another H.264 encode. The canonical PCM ends
    # 147 samples before the last video boundary and must not be padded.
    DEST.mkdir(parents=True, exist_ok=True)
    stage = MOV.with_suffix('.stage.mov')
    cmd = [
        FF,
        '-nostdin',
        '-v',
        'error',
        '-xerror',
        '-y',
        '-f',
        'concat',
        '-i',
        str(edit),
        '-i',
        str(ensure()),
        '-i',
        str(note),
        '-map',
        '0:v:0',
        '-map',
        '1:a:0',
        '-map_metadata',
        '2',
        '-map_chapters',
        '2',
        '-c:v',
        'copy',
        '-c:a',
        'alac',
        '-sample_fmt',
        's16p',
        '-movie_timescale',
        '44100',
        '-movflags',
        '+faststart',
        '-bsf:v',
        'h264_metadata=colour_primaries=1:transfer_characteristics=1:matrix_coefficients=1:video_full_range_flag=0',
        '-color_primaries',
        'bt709',
        '-color_trc',
        'bt709',
        '-colorspace',
        'bt709',
        '-color_range',
        'tv',
        str(stage),
    ]
    sp.run(cmd, check=True)
    stage.replace(MOV)
    print(MOV)


def check_tail(path):
    # The crystal ending keeps Turing's paper visible during the old black leader.
    # Permit two 8-bit levels of compression residue over the last three frames.
    with av.open(str(path)) as source:
        v = source.streams.video[0]
        v.thread_type = 'AUTO'
        source.seek(int(Fraction(16555, 60) / v.time_base), stream=v)
        seen = []
        for f in source.decode(v):
            i = f.pts * f.time_base * 60
            if i < 16555:
                continue
            if f.is_corrupt or i != 16555 + len(seen):
                raise ValueError(f'Bad tail frame {i}')
            if i == 16555 or i >= 16578:
                peak = f.to_ndarray(format='rgb24', src_colorspace='ITU709').max()
                if (i == 16555 and peak < 20) or (i >= 16578 and peak > 2):
                    raise ValueError(f'Unexpected fade at frame {i}, peak {peak}')
            seen.append(i)
        if len(seen) != mv.LAST - 16555:
            raise ValueError('Incomplete ending')


def verify(path):
    from tools.render.soundtrack import ensure

    if not __debug__:
        raise RuntimeError('Run the validator without -O')
    info = probe(path)
    v = next(s for s in info['streams'] if s['codec_type'] == 'video')
    a = next(s for s in info['streams'] if s['codec_type'] == 'audio')
    assert (v['width'], v['height'], v['avg_frame_rate'], v['codec_name']) == (W, H, '60/1', 'h264')
    assert all(v[k] == 'bt709' for k in ['color_space', 'color_primaries', 'color_transfer'])
    assert (v['start_pts'], a['start_pts'], int(v['nb_frames'])) == (0, 0, mv.LAST)
    assert int(v['duration_ts']) * Fraction(v['time_base']) == Fraction(mv.LAST, 60)
    assert (a['sample_rate'], a['channels'], a['codec_name']) == ('44100', 2, 'alac')
    assert [q['tags']['title'] for q in info['chapters']] == [s for _, s in CHAPTERS]
    for (start, _), chapter in zip(CHAPTERS, info['chapters']):
        assert int(chapter['start']) * Fraction(chapter['time_base']) == Fraction(start, 60)
    packets(path, v, 60, mv.LAST)
    check_tail(path)
    pcm = samples(ensure())
    assert int(a['duration_ts']) * Fraction(a['time_base']) == Fraction(len(pcm), 44100)
    audio_check(path, pcm, exact=True)
    print(f'{path} OK: {mv.LAST} frames, {len(CHAPTERS)} chapters, ALAC stereo')


def paper_luma(path, lo, hi):
    """Mean luma in 48 x 27 tiles, indexed by presentation time."""

    tiles = np.empty((hi - lo, 27, 48), dtype=np.float32)
    with av.open(str(path)) as source:
        video = source.streams.video[0]
        video.thread_type = 'AUTO'
        source.seek(int(Fraction(lo, 60) / video.time_base), stream=video)
        expected = lo
        for frame in source.decode(video):
            i = frame.pts * frame.time_base * 60
            if i < lo:
                continue
            if i != expected or frame.format.name != 'yuv420p':
                raise ValueError(f'{path}: expected YUV420P frame {expected}, got {frame}')
            plane = frame.planes[0]
            y = np.frombuffer(plane, np.uint8).reshape(-1, plane.line_size)
            tiles[expected - lo] = cv2.resize(
                y[: frame.height, : frame.width], (48, 27), interpolation=cv2.INTER_AREA
            )
            expected += 1
            if expected == hi:
                return tiles
    raise ValueError(f'{path}: missing frame {expected}')


def check_paper(path, reference):
    """Compare motion against the approved 1080p60 edit, including the pen cut."""

    failures = []
    for first, last in ((12, 12), (15, 17)):
        lo, hi = EDL4K[first - 1][0], EDL4K[last - 1][1]
        delta = paper_luma(path, lo, hi) - paper_luma(reference, lo, hi)
        # A missing scan can stay dark for several frames or flash for just one.
        # Compare both the absolute error and its change, in 8-bit Y levels.
        for label, error, offset in (('level', delta, 0), ('change', np.diff(delta, axis=0), 1)):
            score = np.abs(error).mean(axis=(1, 2))
            peak = lo + offset + int(score.argmax())
            print(f'Rolls {first}-{last} {label}: peak {score.max():.3f} at F{peak}')
            if score.max() > 1.5:
                failures.append(peak)
    if failures:
        raise ValueError(f'Inspect 4K paper exposure near frames {failures}')


def positive(text):
    number = int(text)
    if number < 1:
        raise argparse.ArgumentTypeError('must be a positive integer')
    return number


def main():
    mv.check_plan()
    parser = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    commands = parser.add_subparsers(dest='job', required=True)
    frame = commands.add_parser('frame', help='Render a single PNG by score frame number')
    frame.add_argument('frame', type=int)
    frame.add_argument('-n', '--samples', type=positive)
    rolls = range(1, len(EDL4K) + 1)
    one = commands.add_parser('roll', help='Render one roll by number, starting at 1')
    one.add_argument('roll', type=int, choices=rolls, metavar='ROLL')
    many = commands.add_parser('parallel', help='Render missing rolls in isolated processes')
    many.add_argument('--workers', type=positive, default=2)
    many.add_argument('--rolls', type=int, nargs='+', choices=rolls, default=rolls, metavar='ROLL')
    for sub in (one, many):
        sub.add_argument('--threads', type=positive, default=6)
        sub.add_argument('--crf', type=int, choices=range(1, 52), default=15, metavar='1..51')
    commands.add_parser('mux', help='Join 4K rolls and the canonical soundtrack in one MOV')
    verify_cmd = commands.add_parser(
        'check', help='Check a 4K MOV, chapters, fade and lossless audio'
    )
    paper = commands.add_parser(
        'check-paper', help='Compare paper exposures against a 1080p master'
    )
    for sub in (verify_cmd, paper):
        sub.add_argument('movie', type=Path, nargs='?', default=MOV)
    paper.add_argument('--reference', type=Path, default=REFERENCE)
    args = parser.parse_args()
    if args.job == 'frame':
        mv.find(args.frame)
        folder = DEST / 'previews_4k'
        folder.mkdir(parents=True, exist_ok=True)
        for i, data, n in exposures(args.frame, args.frame + 1, args.samples):
            dest = folder / f'frame_{i:05d}_n{n}.png'
            Image.frombytes('RGBA', (W, H), data).convert('RGB').save(dest)
            print(dest)
    elif args.job == 'roll':
        shoot_roll(args.roll, args.crf, args.threads)
    elif args.job == 'parallel':
        parallel(args.rolls, args.workers, args.crf, args.threads)
    elif args.job == 'mux':
        mux()
    elif args.job == 'check':
        verify(args.movie)
    elif args.job == 'check-paper':
        check_paper(args.movie, args.reference)


if __name__ == '__main__':
    main()
