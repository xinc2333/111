"""Validate the two movies against the encoded rolls, chapter list and mix."""

import subprocess as sp
from concurrent.futures import ThreadPoolExecutor
from fractions import Fraction

import numpy as np

from tools.check_master import (
    FF,
    audio_check,
    coded,
    decode,
    packets,
    probe,
    roll_picture,
    samples,
)
from tools.render.project import CHAPTERS, EDL, OPENING, TAG, release_file


def lead():
    v = probe(OPENING)['streams'][0]
    assert (v['width'], v['height'], v['avg_frame_rate']) == (3840, 2160, '120/1')
    packets(OPENING, v, 120, 492)
    lines = sp.check_output(
        [
            FF,
            '-nostdin',
            '-xerror',
            '-loglevel',
            'error',
            '-i',
            str(OPENING),
            '-map',
            '0:v:0',
            '-fps_mode',
            'passthrough',
            '-f',
            'framemd5',
            '-',
        ]
    ).decode()
    images = [line.split(',')[-1].strip() for line in lines.splitlines() if line.startswith('0,')]
    assert len(images) == 492
    # The first 13 frames at 120 Hz form a black leader.
    assert all(s not in images[:i] for i, s in enumerate(images) if i > 12)


def mixed_peaks(path, pcm):
    from scipy.signal import resample_poly

    for key, a, b in [('Suno', 6195, 6454), ('Veo3', 8610, 8892)]:
        x = pcm[a * 735 : b * 735] / 32768.0
        db = 20 * np.log10(np.abs(x).max())
        tp = 20 * np.log10(np.abs(resample_poly(x, 8, 1, axis=0)).max())
        assert max(db, tp) < -0.3, (path, key, db, tp)


def verify():
    if not __debug__:
        raise RuntimeError('Run the validator without -O')
    masters = {
        release_file(TAG + '_1080p60.mp4'): 'aac',
        release_file(TAG + '_lossless_1080p60.mov'): 'alac',
    }
    for path in [*masters, *(path for _, _, path in EDL)]:
        if not path.is_file():
            raise FileNotFoundError(f'{path} is missing. Run python mv.py full first.')
    from tools.render.soundtrack import audit, ensure

    mix = ensure()
    audio = audit(mix)
    assert audio['ok'], audio
    src = samples(mix)
    if OPENING.is_file():
        lead()
    with ThreadPoolExecutor(max_workers=4) as pool:
        expected = [h for roll in pool.map(roll_picture, EDL) for h in roll]
    assert len(expected) == 16581 and len(EDL) == 69
    for path, fmt in masters.items():
        print('Verifying', path, flush=True)
        meta = probe(path)
        v = next(s for s in meta['streams'] if s['codec_type'] == 'video')
        a = next(s for s in meta['streams'] if s['codec_type'] == 'audio')
        assert (v['width'], v['height'], v['avg_frame_rate'], v['codec_name']) == (
            1920,
            1080,
            '60/1',
            'h264',
        )
        assert all(v[k] == 'bt709' for k in ['color_space', 'color_primaries', 'color_transfer'])
        assert (v['start_pts'], a['start_pts'], int(v['nb_frames'])) == (0, 0, 16581)
        assert (a['sample_rate'], a['channels'], a['codec_name']) == ('44100', 2, fmt)
        assert int(a['duration_ts']) * Fraction(a['time_base']) == Fraction(len(src), 44100)
        assert int(v['duration_ts']) * Fraction(v['time_base']) == Fraction(16581, 60)
        assert [q['tags']['title'] for q in meta['chapters']] == [s for _, s in CHAPTERS]
        assert all(
            abs(int(q['start']) * Fraction(q['time_base']) - Fraction(i, 60)) <= Fraction(1, 1000)
            for (i, _), q in zip(CHAPTERS, meta['chapters'])
        )
        assert coded(path) == expected
        packets(path, v, 60, 16581)
        pcm = audio_check(path, src, exact=fmt == 'alac')
        mixed_peaks(path, pcm)
        if fmt == 'aac':
            assert 290000 < int(a['bit_rate']) < 340000, a['bit_rate']
        decode(path, 16581)
        print(
            f'{path.name} OK, 16581 frames, {len(CHAPTERS)} chapters, {fmt.upper()} stereo', flush=True
        )
