"""Read H.264 access units, packet timestamps and decoded audio/video."""

import json
import os
import subprocess as sp
from fractions import Fraction

import av
import numpy as np

FF = os.environ.get('FFMPEG_BIN') or 'ffmpeg'
EXCERPTS = [2, 29, 64, 86, 113, 126, 163, 186, 201, 219, 233, 255, 266, 271]


def read(src, *args):
    return sp.check_output([FF, '-nostdin', '-v', 'error', '-xerror', '-i', str(src), *args])


def coded(src):
    # Hash the picture slices only. Muxing updates the colour flags in the SPS.
    data = read(
        src,
        '-map',
        '0:v:0',
        '-c',
        'copy',
        '-bsf:v',
        'h264_mp4toannexb,filter_units=pass_types=1-5',
        '-f',
        'framehash',
        '-',
    ).decode()
    base = Fraction(data.split('#tb 0: ')[1].splitlines()[0]) * 60
    rows = [r.split(',') for r in data.splitlines() if r.startswith('0,')]
    index = {int(r[2]) * base: r[5].strip() for r in rows}
    assert set(index) == set(range(len(rows))), src
    return [index[f] for f in range(len(rows))]


def probe(path):
    return json.loads(
        sp.check_output(
            ['ffprobe', '-v', 'error', '-show_streams', '-show_chapters', '-of', 'json', str(path)]
        )
    )


def samples(path):
    return np.frombuffer(read(path, '-map', '0:a:0', '-f', 's16le', '-'), '<i2').reshape(-1, 2)


def audio_check(path, orig, exact=False):
    raw = samples(path)
    n = len(orig)
    assert n == 12186888 and n <= len(raw) < n + 1024
    excerpt = raw[:n]
    if exact:
        assert np.array_equal(raw, orig), path
    # Check both channels, including quiet passages and the silent tail.
    for off in range(0, n, 44100):
        a = orig[off : off + 44100]
        b = excerpt[off : off + 44100]
        if not np.any(a):
            assert np.array_equal(a, b), (path, off)
            continue
        for ch in (0, 1):
            corr = np.corrcoef(a[:, ch], b[:, ch])[0, 1]
            assert corr > 0.985, (path, off, ch, corr)
    # Check zero delay independently on multiple full-band excerpts. The
    # center of an FFT correlation is unaffected by the encoder's priming.
    offsets = []
    for s in EXCERPTS:
        pos = s * 44100
        a = orig[pos : pos + 44100, 0].astype('f')
        b = excerpt[pos - 2205 : pos + 44100 + 2205, 0].astype('f')
        corr = np.fft.irfft(np.fft.rfft(b, 131072) * np.conj(np.fft.rfft(a, 131072)), 131072)
        offsets.append(int(np.argmax(corr[:4411])) - 2205)
    assert max(map(abs, offsets)) == 0, offsets
    tail = int(np.abs(raw[-112000:].astype('i')).max())
    assert tail <= 66, tail
    return excerpt


def roll_picture(roll):
    a, b, path = roll
    hs = coded(path)
    assert len(hs) == b - a, (path, len(hs))
    return hs


def packets(path, v, fps, n):
    raw = sp.check_output(
        [
            'ffprobe',
            '-v',
            'error',
            '-select_streams',
            'v:0',
            '-show_packets',
            '-show_entries',
            'packet=pts,dts,duration',
            '-of',
            'csv=p=0',
            str(path),
        ]
    )
    p = np.array([list(map(int, s.split(b',')[:3])) for s in raw.splitlines() if s.strip()], np.int64)
    dt = Fraction(1, fps) / Fraction(v['time_base'])
    assert dt.denominator == 1 and len(p) == n
    assert np.array_equal(np.sort(p[:, 0]), np.arange(n) * int(dt))
    assert (np.diff(p[:, 1]) == int(dt)).all()
    assert (p[:, 2] == int(dt)).all()


def decode(path, n):
    """Decode every frame and verify its presentation time and BT.709 colour."""
    with av.open(str(path)) as capture:
        stream = capture.streams.video[0]
        assert (stream.width, stream.height, stream.average_rate) == (1920, 1080, 60)
        stream.codec_context.thread_count = 4
        stream.thread_type = 'AUTO'
        frames = capture.decode(stream)
        for i in range(n):
            image = next(frames, None)
            assert image is not None and image.pts * image.time_base * 60 == i, (path, i)
            assert (image.width, image.height, image.colorspace) == (1920, 1080, 1), (path, i)
            assert not image.is_corrupt, (path, i)
            if i == 16555 or i >= 16578:
                peak = image.to_ndarray(format='bgr24', src_colorspace='ITU709').max()
                if i == 16555:
                    assert peak >= 20, (path, i)  # The article is still visible.
                else:
                    assert peak <= 2, (path, i)  # H.264 rounding near black.
        assert next(frames, None) is None, path
