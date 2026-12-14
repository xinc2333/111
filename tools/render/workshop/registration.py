"""Confirm that the cloth overlay is geometrically registered to each parent pass."""
import hashlib
import json
from pathlib import Path
import runpy
import sys
import numpy as np

ROOT=Path(__file__).resolve().parents[3]/'build/rolls/workshop'

def segment(text,start,end):
    return text[text.index(start):text.index(end,text.index(start)+1)]

def check(layer,begin,end,overlay=None):
    src=ROOT/layer
    dst=ROOT/overlay if overlay else ROOT/'cloth'/layer
    for file in ('chair_10.py','head.png','toy.png'):
        if (src/file).read_bytes()!=(dst/file).read_bytes():
            raise ValueError(f'{layer} {file} differs from original')
    r0=(src/'cycles_10.py').read_text('utf8')
    r1=(dst/'cycles_10.py').read_text('utf8')
    for a,b in [('def lens(s):','@lru_cache(1)'),('def geometry(i):','def make(i):'),
                ('cam.data.sensor_width','def material(name')]:
        if segment(r0,a,b)!=segment(r1,a,b):
            raise ValueError(f'{layer} camera geometry differs at {a}')
    sys.path.insert(0,str(src))
    try:
        before=runpy.run_path(str(src/'suit.py'))['key']
        after=runpy.run_path(str(dst/'suit.py'))['key']
    finally:
        sys.path.pop(0)
    digest=hashlib.sha256()
    for i in range(begin-1,end+1):  # Include both motion-blur neighbors.
        (pts,idx),head,wrist=before(i/60.)
        (new,jnd),neck,palm=after(i/60.)
        hand0=pts[pts[:,9]==3,:3]
        hand1=new[new[:,9]==3,:3]
        if not (np.array_equal(head,neck) and np.array_equal(wrist,palm)
                and np.array_equal(hand0,hand1)):
            raise ValueError(f'{layer} F{i} joint or head position changed')
        if not np.isfinite(new).all() or np.min(jnd)<0 or np.max(jnd)>=len(new):
            raise ValueError(f'{layer} F{i} invalid geometry')
        for v in (hand0,np.array(head),wrist):digest.update(v.tobytes())
        sig=hashlib.sha256(new[:,6:].tobytes()+jnd.tobytes()).hexdigest()
        if i==begin-1:topology=sig
        if sig!=topology:raise ValueError(f'{layer} F{i} changing UVs or topology')
    return dict(layer=overlay or layer,first=begin,last=end-1,including_shutter_neighbors=end-begin+2,
                unchanged_pose_sha256=digest.hexdigest(),UV_and_topology_sha256=topology,
                vertices=len(new),triangles=len(jnd)//3)

if __name__=='__main__' and '--selvedge' in sys.argv:
    report=json.dumps(check('grip',9643,9652,'selvedge'),indent=2)+'\n'
    (ROOT/'selvedge'/'registration.json').write_text(report,'utf8')
    print(report)
elif __name__=='__main__':
    checks=[check('bespoke',9592,9639),check('grip',9634,9652)]
    report=json.dumps(checks,indent=2)+'\n'
    (ROOT/'cloth'/'registration.json').write_text(report,'utf8')
    print(report)
