"""Sample-locked soundtrack. Run python -m tools.render.soundtrack from the repo.

Requires SciPy and FFmpeg with librubberband. All EDL ranges are half open.
The FLAC and the paper demo are only ever opened for reading.
"""
import hashlib
import json
from pathlib import Path
import re
import subprocess as sp
import tempfile
import wave

import numpy as np
from scipy import __version__ as SCIPY_VERSION, ndimage, signal

ROOT = Path(__file__).resolve().parents[2]
FLAC = ROOT / 'assets/audio/skyclad_observer.flac'
PAPER = ROOT / 'assets/edition/veo3_paper.mp4'
MASTER = ROOT / 'build/rolls/master_audio.wav'
SR, SPF, LENGTH = 44100, 735, 12186888
SUNO, VEO = (6195, 6454), (8610, 8892)
WINDOWS = {'suno': SUNO, 'veo': VEO}
SCORE = ROOT / 'assets/audio/beats.json'
GRID = json.loads(SCORE.read_text('utf8'))
BEAT = GRID['beat']
FF = ['ffmpeg', '-v', 'error', '-xerror', '-nostdin']
FLAC_SHA = '73f5c812477bcea913c967b14196b89a5ccfc0b872880ac7e691ef23b176fe15'
PAPER_SHA = 'd9c0250a2361508968373c57b01ff76cd78a6dec1c5a8724a551d144bd7e9736'


def _digest(path):
    with open(path, 'rb') as f:
        return hashlib.file_digest(f, 'sha256').hexdigest()


def _inputs():
    if _digest(FLAC) != FLAC_SHA or _digest(PAPER) != PAPER_SHA:
        raise ValueError('Unexpected source recording or Veo 3 demo')
    return dict(script=_digest(__file__), flac=FLAC_SHA, demo=PAPER_SHA, score=_digest(SCORE),
                scipy=SCIPY_VERSION, numpy=np.__version__,
                ffmpeg=sp.check_output(FF + ['-version']).splitlines()[0].decode())


def _decode(path, fmt='s16le'):
    raw = sp.check_output(FF + ['-i', str(path), '-map', '0:a:0', '-f', fmt, '-'])
    return np.frombuffer(raw, '<i2' if fmt == 's16le' else '<f4').reshape(-1, 2)


def _write(path, data):
    path.parent.mkdir(exist_ok=True, parents=True)
    with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as f:
        tmp = Path(f.name)
        with wave.open(f, 'wb') as dst:
            dst.setparams((2, 2, SR, len(data), 'NONE', ''))
            dst.writeframes(data.astype('<i2', copy=False).tobytes())
    tmp.replace(path)


def _ramp(x, lo, hi):
    return .5 - .5 * np.cos(np.pi * np.clip((x - lo) / (hi - lo), 0., 1.))


def _db(x):
    return 20 * np.log10(np.maximum(x, 1e-12))


def _gain(db):
    return np.power(10., db * .05)


def _filter(x, freq, kind='lowpass'):
    sos = signal.butter(2, freq, btype=kind, fs=SR, output='sos')
    return signal.sosfiltfilt(sos, x, axis=0)


def _smooth(x, width):
    y = ndimage.uniform_filter1d(x, round(SR * width), axis=0)
    return ndimage.uniform_filter1d(y, round(SR * width), axis=0)


def _limit(x):
    # Inter-sample headroom, stereo-linked lookahead. Symmetric filters keep
    # all transients at their input sample. Never normalize untouched regions.
    peaks = abs(signal.resample_poly(x, 4, 1, axis=0)).reshape(-1, 8).max(axis=1)
    guard = ndimage.maximum_filter1d(peaks, 531)
    g = _smooth(np.minimum(1., _gain(-.87) / np.maximum(guard, 1e-6)), .0028)
    g = np.minimum(g, _gain(-.71) / np.maximum(peaks, 1e-6))
    t = np.arange(len(x))
    g = 1 + (g - 1) * _ramp(np.minimum(t, t[::-1]), 48, 164)
    return x * g[:, None]


def _tonal(x):
    # Common soft mask for both channels. Only sustained instruments go
    # through the pitch shifter, never the attack of the kit.
    kw = dict(nperseg=2048, noverlap=1792, fs=SR)
    _, _, spec = signal.stft(x.T, **kw)
    mag = np.sqrt(np.mean(abs(spec) ** 2, axis=0))
    sustained = ndimage.median_filter(mag, size=(1, 23))
    attacks = ndimage.median_filter(mag, size=(21, 1))
    mask = sustained ** 2 / (sustained ** 2 + (.87 * attacks) ** 2 + 1e-15)
    return signal.istft(spec * mask, **kw)[1].T[:len(x)]


def _transpose(x, semitones):
    opts = (f'rubberband=tempo=1:pitch={2 ** (semitones / 12):.14f}:formant=preserved'
            ':pitchq=quality:channels=together:transients=mixed:phase=laminar')
    raw = sp.check_output(FF + ['-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-',
                               '-af', opts, '-f', 'f32le', '-'], input=x.astype('<f4').tobytes())
    y = np.frombuffer(raw, '<f4').reshape(-1, 2).astype(float)
    # Match the shift engine's envelope to the sustained part, with handles
    # on either side. Its latency is independent of the dry rhythm path.
    def envelope(z):
        return _smooth(np.sum(z * z, axis=1), .006) ** .5
    cc = signal.correlate(envelope(y), envelope(x), method='fft')
    off = int(np.argmax(cc[len(x) - 1025:len(x) + 1024])) - 1024
    return np.pad(y, ((1024, 1024), (0, 0)))[1024 + off:1024 + off + len(x)]


def _hum(beat):
    # A distinct alto line an octave below the guitar. Articulate the
    # closed lips on each beat, opening into a rounded vowel on the hold.
    notes = np.interp(beat, [-.1, .13, .44, .58, .91, 1.09, 1.87, 2.05, 2.42, 2.57, 3.22, 3.5],
                      [51.3, 52, 52, 54, 54, 56, 56, 59, 59, 56, 56, 52])
    seconds = beat * BEAT
    t = beat % 1
    opening = _ramp(t, .02, .32) * (1 - _ramp(t, .69, .98))
    vibrato = np.sin(2*np.pi * 5.27 * seconds + .28*np.sin(2*np.pi * 1.83 * seconds))
    notes += (.05 + .092 * opening) * vibrato + .024 * np.sin(93 * seconds)
    f0 = 440 * 2 ** ((notes - 69) / 12)
    phase = np.cumsum(f0, axis=0) * (2 * np.pi / SR)
    tone = np.zeros_like(beat)
    # Nasal resonance and two moving formants on a gently tilted spectrum.
    for h in range(1, 22):
        f = f0 * h
        a = (1.32 * np.exp(-.5*((f - 260) / 117)**2)
             + (.36 + .65 * opening) * np.exp(-.5*((f - 349 - 95 * opening) / 90)**2)
             + (.28 + .55 * opening) * np.exp(-.5*((f - 1000 - 90 * opening) / 155)**2)
             + .42 * np.exp(-.5*((f - 2520) / 270)**2))
        tone += (a + .065) * np.sin(h * phase + .19*h**1.39) / h**.91
    breath = np.random.default_rng(71).standard_normal(beat.shape)
    air = _filter(breath, [1150, 4180], 'bandpass')
    return (tone + .084 * air) * (.56 + .44 * opening)


def _answer(beat):
    # The solo sits above a C# pedal. Repeat the same bass pickup and
    # upper fifth in each key so the listener can track the modulation.
    bass = np.zeros_like(beat)
    bell = np.zeros_like(beat)
    for downbeat, transpose in [(4, 0), (6, 2), (8, 3), (10, 3)]:
        for offset, interval in [(0, 0), (.75, 7), (1.5, 12)]:
            pos = beat - downbeat - offset
            env = _ramp(pos, 0, .032) * (1 - _ramp(pos, .38, .63))
            phase = 2 * np.pi * 69.296 * 2 ** ((transpose + interval) / 12) * pos * BEAT
            bass += env * (np.sin(phase) + .53 * np.sin(phase * 2) + .28 * np.sin(phase * 3))
        for offset, interval in [(0, 7), (.5, 12), (1, 7), (1.5, 12)]:
            pos = beat - downbeat - offset
            env = _ramp(pos, 0, .026) * (1 - _ramp(pos, .15, .56))
            phase = 2 * np.pi * 277.183 * 2 ** ((transpose + interval) / 12) * pos * BEAT
            bell += env * (np.sin(phase) + .39 * np.sin(phase * 2) + .19 * np.sin(phase * 3))
    return .164 * bass + .125 * bell * _ramp(beat, 4.94, 5.02)


def _suno(pcm):
    lo, hi = (f * SPF for f in SUNO)
    pad = SR // 2
    orig = pcm[lo-pad:hi+pad] / 32768.
    harmonic = _tonal(orig)
    percussion = orig - harmonic
    step = _transpose(harmonic, 2)
    lifted = _transpose(harmonic, 3)
    t = (np.arange(len(orig)) - pad)[:, None] / SR
    beat = (t + SUNO[0] / 60 - GRID['bar0']) / BEAT - 71 * 4
    # The 259-frame negative spans twelve beats. These entrances match
    # scenes.harbour.stems and the original kit's three successive attacks.
    drum = _ramp(beat, 2.48, 3.20)
    bass = _ramp(beat, 3.78, 4.05)
    guitar = _ramp(beat, 4.87, 5.15)
    climb = _ramp(beat, 5.86, 6.02)
    lift = _ramp(beat, 7.86, 8.03)
    # Retain a little room and the top of the original solo above the hum.
    center = harmonic.mean(axis=1, keepdims=True)
    lead = _filter(center, [218, 1950], 'bandpass')
    room = .29 * (harmonic - center) + .18 * _filter(center, 2380, 'highpass')
    vocal = 1 - _ramp(beat, 2.56, 3.89)
    intro = (1 - guitar) * ((1 - .41 * vocal) * (1.51 * lead + room) + .24 * _hum(beat) * vocal)
    low = 1.18 * (bass - guitar) * _filter(harmonic, 210)
    band = guitar * ((1 - climb) * harmonic + 1.2 * (climb - lift) * step + 1.2 * lift * lifted)
    band += (band - band.mean(axis=1, keepdims=True)) * .52
    # Let the kit land on time, but open the cymbal band gradually. The
    # first snare shares a transient with the guitar pick at 104.34 s.
    attack = _filter(percussion, 1420, 'highpass')
    kit = (.17 + .83 * drum) * percussion - .52 * drum * (1 - _ramp(beat, 3.67, 4.85)) * attack
    mix = intro + low + band + kit + _answer(beat)
    pick = _ramp(t, .975, 1.13) * (1 - _ramp(t, 1.35, 1.59))
    mix -= pick * .43 * _filter(mix, 1270, 'highpass')
    # Keep the dynamic contour of the record as the arrangement opens up.
    energy = lambda y: _smooth(np.mean(y*y, axis=1, keepdims=True), .082)
    mix *= np.clip(np.sqrt(energy(orig) / np.maximum(1e-8, energy(mix))), .77, 1.58)
    mix *= _gain(-1.65 * (1 - drum))
    gate = _ramp(t, .004, .123) * (1 - _ramp(t, (hi-lo)/SR-.061, (hi-lo)/SR-.005))
    return (orig + gate * (mix - orig))[pad:-pad]


def _paper():
    # scenes/stereo.py + scenes/sound_09.glsl sample at (T - 143.12) * 41.8.
    # Each 24 fps source frame consumes exactly 2,000 AAC samples. Decode
    # from PTS 0 so the MP4 edit list handles priming before the sample cut.
    source = _decode(PAPER, 'f32le').astype(float)
    start = 31768  # (143.5 - 143.12) * 41.8 * 2000
    return signal.resample_poly(source[start:], 441, 836, axis=0, window=('kaiser', 12.))


def _veo(pcm):
    lo, hi = (f * SPF for f in VEO)
    song = pcm[lo:hi] / 32768.
    t = np.arange(len(song))[:, None]
    paper = _paper()
    # Accommodate the demo's very quiet paper textures and two loud sweeps
    # with linked compression. Keep the mix anchored to the original voice.
    # Carve out the two natural folding gestures between the opening and
    # closing sweeps. Focus the dry crinkle below the cymbal wash and
    # preserve the short cracks with a linked transient envelope.
    pos = t[:len(paper)] / SR
    fold = _ramp(pos, .62, .85) * (1 - _ramp(pos, 3.12, 3.69))
    body = _filter(paper, [380, 3400], 'bandpass')
    air = _filter(paper, 6550, 'highpass')
    fx = paper - .48 * _filter(paper, 180) + fold * (1.12 * body - .52 * air)
    rms = _smooth(np.mean(fx * fx, axis=1, keepdims=True), .056) ** .5
    bite = _smooth(np.mean(fx * fx, axis=1, keepdims=True), .035) ** .5
    attack = np.clip(_db(bite) - _db(rms), -3, 6)
    level = 2.45 + fold * (2.1 + .47 * attack)
    fx *= _gain(np.clip(-(.74 * (_db(rms) + 18)) + level, -3., 21.))
    # Keep the papery upper partials, but pull the low impact and boxy
    # resonances behind the lyrics. All rides span more than 35 ms.
    low = _filter(fx, 230)
    thud = _ramp(pos, 1.91, 2.07) * (1 - _ramp(pos, 2.41, 2.53))
    crease = _ramp(pos, 2.235, 2.29) * (1 - _ramp(pos, 2.34, 2.40))
    fx -= fold * (.49 * (_filter(fx, 1410) - low) + (.14 + .1 * thud) * low)
    fx *= _gain(-5.2 * crease - 2.25 * thud)
    fade = _ramp(np.minimum(t, len(fx) - 1 - t), 0, .25 * SR)
    insert = fade * np.pad(fx, ((0, len(song)-len(fx)), (0, 0)))
    # Leave the last part of the release to the original song as the paper
    # freezes and turns. The generated sound ends before the 8s video does.
    bed = song + fade * ((_gain(-2.8) - 1) * song +
                         (_gain(-3.5) - _gain(-2.8)) * _filter(song, [950, 11200], 'bandpass'))
    return bed + insert


def _render():
    pcm = _decode(FLAC)
    if pcm.shape != (LENGTH, 2) or hashlib.sha256(pcm).hexdigest() != (
            'b85b9ccb710e947147807a5d94c8aa179151b63e29886a992a96ba4194792013'):
        raise ValueError('Unexpected source PCM')
    out = pcm.copy()
    for frames, process in ((SUNO, _suno), (VEO, _veo)):
        a, b = (f * SPF for f in frames)
        mix = _limit(process(pcm))
        if not np.isfinite(mix).all() or abs(mix).max() >= _gain(-.3):
            raise ValueError(f'Non-finite or clipped audio in {frames}')
        out[a:b] = np.rint(mix * 32768).astype('<i2')
    return out


def ensure():
    """Return the path to the canonical, unpadded PCM16 master."""
    key = _inputs()
    stamp = MASTER.with_suffix('.json')
    if MASTER.is_file() and stamp.is_file():
        try:
            if json.loads(stamp.read_text('utf8')) == dict(inputs=key, wav=_digest(MASTER)):
                return MASTER
        except json.JSONDecodeError:
            pass
    _write(MASTER, _render())
    stamp.write_text(json.dumps(dict(inputs=key, wav=_digest(MASTER)), indent=2), 'utf8')
    return MASTER


def _correlate(ref, mix):
    # Keep the channels separate before summing, so out-of-phase stereo
    # content does not disappear. Positive lag means the mix is late.
    cc = sum(signal.correlate(mix[:, c], ref[:, c], method='fft') for c in (0, 1))
    idx = int(np.argmax(cc))
    norm = np.sqrt(np.sum(ref ** 2) * np.sum(mix ** 2))
    return dict(lag_samples=idx - len(ref) + 1, r=round(float(cc[idx] / max(norm, 1e-12)), 6))


def _pitch(ref, mix):
    # An independent spectral check. Do not trust the pitch-shifter option
    # without measuring the notes that actually survived the final mix.
    hz = np.fft.rfftfreq(32768, 1/SR)
    def spectrum(x):
        return abs(np.fft.rfft(x * np.hanning(len(x))[:, None], n=32768, axis=0)).mean(axis=1)
    freq = np.linspace(80, 8500, 2000)
    a = np.interp(freq, hz, spectrum(ref))
    target = spectrum(mix)
    scores = []
    for step in range(-4, 6):
        b = np.interp(freq * 2 ** (step / 12), hz, target)
        norm = np.sqrt(np.sum(a*a) * np.sum(b*b))
        scores.append(float(np.sum(a*b) / max(norm, 1e-12)))
    return dict(semitones=int(np.argmax(scores)) - 4, cosine=round(max(scores), 5))


def _beats(a, b, dry, mix, suno):
    first = round((a/SR - GRID['bar0']) / BEAT)
    rows = []
    def mark(n):
        return round((GRID['bar0'] + n * BEAT) * SR)
    n = first
    while mark(n) < b:
        p, q = max(mark(n), a) - a, min(mark(n+1), b) - a
        row = dict(beat=n, pcm=[p+a, q+a], **_correlate(dry[p:q], mix[p:q]))
        if suno:
            row.update(_pitch(dry[p:q], mix[p:q]))
        rows.append(row)
        n += 1
    return rows


def _lufs(x):
    stats = sp.run(['ffmpeg', '-nostdin', '-hide_banner', '-nostats', '-f', 'f32le',
                    '-ac', '2', '-ar', str(SR), '-i', '-', '-af', 'ebur128=framelog=verbose',
                    '-f', 'null', '-'], input=x.astype('<f4').tobytes(), stderr=sp.PIPE,
                   check=True).stderr.decode(errors='replace')
    measured = re.findall(r'I:\s+(-?\d+(?:\.\d+)?) LUFS', stats)
    return float(measured[-1]) if measured else -120.


def _rms_db(x):
    return float(_db(np.sqrt(np.mean(x*x))))


def _window(frames, orig, out):
    a, b = (f * SPF for f in frames)
    dry, mix = orig[a:b] / 32768., out[a:b] / 32768.
    beat_rows = _beats(a, b, dry, mix, frames == SUNO)
    peak = float(_db(abs(mix).max()))
    true_peak = float(_db(abs(signal.resample_poly(mix, 8, 1, axis=0)).max()))
    edges = []
    for idx in (a, b):
        def jump(x):
            return _rms_db(x[idx:idx+4410]/32768.) - _rms_db(x[idx-4410:idx]/32768.)
        edges.append(dict(sample=idx,
                          splice_96_samples_exact=bool(np.array_equal(
                              orig[idx-48:idx+48], out[idx-48:idx+48])),
                          dry_jump_100ms_db=round(jump(orig), 4), mix_jump_100ms_db=round(jump(out), 4)))
    def max_step(x):
        db = [_rms_db(x[k:k+17640]/32768.) for k in range(a-22050, b+4410, 4410)]
        return round(float(abs(np.diff(db)).max()), 4)
    dry_lufs, mix_lufs = _lufs(dry), _lufs(mix)
    step = max_step(out)
    ok = (peak < -.3 and true_peak < -.3 and step < 2.5 and abs(dry_lufs - mix_lufs) < 3.5
          and all(e['splice_96_samples_exact'] and abs(e['mix_jump_100ms_db']) < 3 for e in edges)
          and all(r['lag_samples'] == 0 and r['r'] > .15 for r in beat_rows))
    if frames == SUNO:
        ok &= [row['semitones'] for row in beat_rows] == [0]*6 + [2]*2 + [3]*4
    return dict(ok=ok, frames=list(frames), pcm=[a, b], length=b-a,
                changed_sample_frames=int(np.count_nonzero(np.any(orig[a:b] != out[a:b], axis=1))),
                peak_dbfs=round(peak, 5), true_peak_8x_dbtp=round(true_peak, 5),
                dry_lufs=dry_lufs, mix_lufs=mix_lufs,
                dry_max_400ms_rms_step_100ms_db=max_step(orig), mix_max_400ms_rms_step_100ms_db=step,
                edges=edges, beats=beat_rows)


def _veo_sync(orig, out):
    a, b = (f * SPF for f in VEO)
    # Deliberately subtract only an approximate, constant music bed. A
    # correlation maximum against the independently decoded native sound
    # verifies both its presence and its actual position in the printed mix.
    residual = (out[a:b] - .71 * orig[a:b]) / 32768.
    paper = _paper()
    events = []
    for start, end in ((1.30, 1.88), (1.9, 3.), (3.65, 4.8), (4.9, 5.98), (7.1, 7.75)):
        p, q = (round((143.12 + t * 24 / 41.8) * SR) - a for t in (start, end))
        events.append(dict(source_seconds=[start, end], mix_pcm=[a+p, a+q],
                           **_correlate(paper[p:q], residual[p:q])))
    return dict(ok=all(e['lag_samples'] == 0 and e['r'] > .65 for e in events),
                source='assets/edition/veo3_paper.mp4', source_hz=48000, source_fps=24,
                screen_source_frame='clamp((t - 143.12) * 41.8, 0, 190.99)',
                source_start_sample=31768, resample_ratio='441/836', native_pcm_range=[a, a+len(paper)],
                cosine_fades_samples=11025, duck_db=[-2.8, -3.5], events=events)


def audit(path=None):
    """Read back the WAV or a lossless mux. Never repair a failed audit in place."""
    path = Path(path) if path is not None else MASTER
    src = _decode(FLAC)
    out = _decode(path)
    stream = json.loads(sp.check_output(['ffprobe', '-v', 'error', '-select_streams', 'a:0',
        '-show_entries', 'stream=sample_rate,channels,codec_name,start_pts', '-of', 'json',
        str(path)]))['streams'][0]
    if (src.shape != out.shape or src.shape != (LENGTH, 2) or int(stream['sample_rate']) != SR
            or stream['channels'] != 2 or stream.get('start_pts', 0) != 0
            or stream['codec_name'] not in ('pcm_s16le', 'alac')):
        raise ValueError(('Unexpected audio format, start or duration', stream, src.shape, out.shape))
    inputs = _inputs()
    outside = []
    for first, last in ((0, SUNO[0]*SPF), (SUNO[1]*SPF, VEO[0]*SPF), (VEO[1]*SPF, LENGTH)):
        different = np.count_nonzero(np.any(src[first:last] != out[first:last], axis=1))
        outside.append(dict(pcm=[first, last], sample_frames=last-first, mismatches=int(different)))
    windows = {name: _window(bounds, src, out) for name, bounds in WINDOWS.items()}
    sync = _veo_sync(src, out)
    deterministic = bool(np.array_equal(out, _render()))
    ok = (deterministic and not any(span['mismatches'] for span in outside)
          and all(win['ok'] for win in windows.values()) and sync['ok'])
    return dict(ok=ok, inputs=inputs, sample_rate=SR, samples_per_frame=SPF, sample_frames=LENGTH,
                channels=2, bpm=GRID['bpm'], beat_seconds=BEAT, first_bar_seconds=GRID['bar0'],
                pcm_sha256=hashlib.sha256(out).hexdigest(), deterministic_reprint=deterministic,
                outside_mix=outside, windows=windows, veo_sync=sync)


if __name__ == '__main__':
    output = ensure()
    report = audit(output)
    if not report['ok']:
        raise RuntimeError(json.dumps(report, ensure_ascii=False, indent=2))
    print(output)
