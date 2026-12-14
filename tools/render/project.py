"""Score-frame timeline and output paths."""

import json
from pathlib import Path

DEST = Path('out/silicon_chronicles')
CACHE = Path('build/rolls')
OPENING = DEST / 'mind_2160p120.mp4'
TAG = 'silicon_chronicles'


def release_file(name):
    return DEST / name


def place_release(stage, name):
    dest = release_file(name)
    dest.parent.mkdir(exist_ok=True, parents=True)
    stage.replace(dest)
    return dest


PLAN = json.loads(Path(__file__).with_name('plan.json').read_text('utf8'))
EDL = [(lo, hi, CACHE / f'roll_{lo:05}_{hi:05}.mp4') for lo, hi in zip(PLAN['cuts'], PLAN['cuts'][1:])]
CHAPTERS = PLAN['chapters']
