"""Render the ambient and foreground plates on a Metal host."""
import argparse
import hashlib
import json
import os
import re
import subprocess as sp
import time
import cv2
import numpy as np
from .sunset import AMBIENT, DST, FILES, LAYERS, ROOT

ASSET=ROOT/'assets/edition/window'
REMOTE='silicon-chronicles/workshop'
BLENDER='/Applications/Blender.app/Contents/MacOS/Blender'
PASSES={name:(ASSET/name,first,end) for name,(_,first,end) in LAYERS.items()}
for name,(_,first,end) in AMBIENT.items():
    PASSES['ambient/'+name]=(ASSET.parent/'chair'/name,first,end)

def host():
    value=os.getenv('RENDER_HOST','').strip()
    if not value or value.startswith('-') or any(ch.isspace() for ch in value):
        raise SystemExit('Set RENDER_HOST to the SSH alias for your Metal host.')
    return value

def digest(path):
    with path.open('rb') as f:
        return hashlib.file_digest(f,'sha256').hexdigest()

def upload():
    for layer in PASSES:
        stage=DST/layer
        remote=REMOTE+'/'+layer
        sp.run(['ssh',host(),'mkdir -p ~/'+remote],check=True)
        sp.run(['scp','-q',*[str(stage/x) for x in FILES],f'{host()}:{remote}/'],check=True)
        msg='cd ~/'+remote+' && shasum -a 256 '+' '.join(FILES)
        sums=sp.check_output(['ssh',host(),msg],text=True)
        verify_source(stage,sums)
        (stage/'SOURCE_SHA256').write_text(sums,'utf8')

def verify_source(stage,sums):
    entries=[row.split() for row in sums.splitlines()]
    if [n for h,n in entries]!=list(FILES):
        raise ValueError('Incomplete source manifest for '+str(stage))
    for h,n in entries:
        if digest(stage/n)!=h:
            raise ValueError('Source checksum mismatch for '+str(stage/n))

def launch():
    for layer,(_,first,end) in PASSES.items():
        print('Rendering',layer,first,end,flush=True)
        cmd=(f'cd ~/{REMOTE}/{layer} && {BLENDER} -b --factory-startup '
             f'--python-exit-code 1 -P cycles_10.py -- {first}:{end} >roll.log 2>&1 && tail -7 roll.log')
        sp.run(['ssh',host(),cmd],check=True)

def fetch(layer,dest,first,end):
    dest.mkdir(exist_ok=True,parents=True)
    temp=DST/layer/'recv'
    temp.mkdir(exist_ok=True,parents=True)
    remote=REMOTE+'/'+layer+'/cycles_10'
    msg='cd ~/'+remote+' && shasum -a 256 [0-9][0-9][0-9][0-9].png'
    sums=sp.check_output(['ssh',host(),msg],text=True,timeout=120)
    got=[]
    for h,n in map(str.split,sums.splitlines()):
        if not re.fullmatch(r'[0-9]{4}[.]png',n) or int(n[:4]) not in range(first,end):continue
        if not (dest/n).exists() or digest(dest/n)!=h:
            sp.run(['scp','-q',f'{host()}:{remote}/{n}',str(temp)],check=True,timeout=60)
            if digest(temp/n)!=h:raise RuntimeError(n)
            frames=cv2.imread(str(temp/n),cv2.IMREAD_UNCHANGED)
            if frames is None or frames.shape!=(1440,2560,4) or frames.dtype!=np.uint16:raise ValueError(n)
            (temp/n).replace(dest/n)
        got.append((h,n))
    print(time.strftime('%H:%M:%S'),layer,len(got),'of',end-first,flush=True)
    if [n for h,n in got]!=[str(i)+'.png' for i in range(first,end)]:return False
    (temp.parent/'SHA256SUMS').write_text(''.join(h+'  '+n+'\n' for h,n in got),'utf8')
    return True
def check():
    for layer,(dest,first,end) in PASSES.items():
        stage=DST/layer
        verify_source(stage,(stage/'SOURCE_SHA256').read_text('utf8'))
        entries=[row.split() for row in (stage/'SHA256SUMS').read_text().splitlines()]
        if [n for h,n in entries]!=[str(i)+'.png' for i in range(first,end)]:
            raise ValueError('Gap in '+layer)
        unique=set()
        for h,n in entries:
            path=dest/n
            if h!=digest(path):raise RuntimeError(path)
            frame=cv2.imread(str(path),cv2.IMREAD_UNCHANGED)
            if frame is None or frame.shape!=(1440,2560,4) or frame.dtype!=np.uint16:
                raise ValueError('Not a 2560x1440 RGBA16 source: '+str(path))
            if frame[:,:,3].max()!=65535:raise ValueError('No solid foreground: '+str(path))
            unique.add(hashlib.sha256(frame).hexdigest())
        if len(unique)!=end-first:raise ValueError('Repeated pixels in '+layer)
        (stage/'checked.json').write_text(json.dumps(dict(first=first,last=end-1,unique=len(unique),source_hash=digest(stage/'SOURCE_SHA256'),sha256=digest(stage/'SHA256SUMS'),image='2560x1440 RGBA16'),indent=2)+'\n')
        print(layer,len(unique),flush=True)
    check_collar()
def check_collar():
    path=ASSET/'collar.npz'
    expected=json.loads((DST/'collar.json').read_text('utf8'))
    frames=range(9629,9774)
    if (expected['sha256']!=digest(path) or expected['frames']!=len(frames)
        or expected['samples']!=9 or expected['first']!=frames.start
        or expected['last']!=frames.stop-1):
        raise ValueError('Invalid collar mattes')
    with np.load(path,allow_pickle=False) as masks:
        if masks.files!=list(map(str,frames)):raise ValueError('Missing material pass')
        for i in frames:
            matte=masks[str(i)]
            if (matte.shape!=(1024,1024,2) or matte.dtype!=np.uint8
                or matte[:,:,0].max()!=255 or np.any(matte[:,:,0]<matte[:,:,1])):
                raise ValueError('Invalid collar matte '+str(i))
    print('collar',len(frames),flush=True)
if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for flag in ('upload','run','fetch','check'):
        parser.add_argument('--'+flag,action='store_true')
    args=parser.parse_args()
    if not any(vars(args).values()):parser.error('Select one or more actions.')
    if args.upload:upload()
    if args.run:launch()
    if args.fetch:
        for layer,(dest,first,end) in PASSES.items():
            if not fetch(layer,dest,first,end):
                raise SystemExit('Missing frames in '+layer+'. Finish rendering and repeat --fetch.')
    if args.check:check()
