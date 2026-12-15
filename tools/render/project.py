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


# Give the new ending its own cache keys so existing city rolls cannot be
# mistaken for the crystal sequence when resuming an earlier render.
def roll_path(lo, hi):
    prefix = 'crystal' if lo >= 14904 else 'roll'
    return CACHE / f'{prefix}_{lo:05}_{hi:05}.mp4'


EDL = [(lo, hi, roll_path(lo, hi)) for lo, hi in zip(PLAN['cuts'], PLAN['cuts'][1:])]
CHAPTERS = PLAN['chapters']
