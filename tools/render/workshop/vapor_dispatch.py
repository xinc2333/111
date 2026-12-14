"""Build the eight-sample Metal volume plates and verify the downloaded negatives."""
from pathlib import Path
import argparse
import cv2
import hashlib
import json
import numpy as np
import subprocess as sp
from .ten_dispatch import ASSET, DST, REMOTE, digest, host

SOURCE=Path(__file__).resolve().parent
STAGE=DST/'vapor'
TARGET=ASSET/'vapor'
HOSTDIR=REMOTE+'/vapor'
def ssh(cmd):
    return sp.check_output(['ssh',host(),'cd ~/'+HOSTDIR+' && '+cmd],text=True)
def run():
    sp.run(['ssh',host(),'mkdir -p ~/'+HOSTDIR],check=True)
    sp.run(['scp','-q',str(SOURCE/'vapor.metal'),str(SOURCE/'vapor.swift'),host()+':'+HOSTDIR+'/'],check=True)
    print(ssh('swiftc -O vapor.swift -o vapor && ./vapor 9599:9774 >run.log 2>&1 && cd frames && shasum -a 256 [0-9][0-9][0-9][0-9].png >../SHA256SUMS'))
def receive():
    STAGE.mkdir(parents=True,exist_ok=True)
    TARGET.mkdir(parents=True,exist_ok=True)
    temp=STAGE/'incoming'
    temp.mkdir(exist_ok=True)
    sums=ssh('cd frames && shasum -a 256 [0-9][0-9][0-9][0-9].png')
    files=[(h,n) for h,n in map(str.split,sums.splitlines())]
    if [n for h,n in files]!=[str(i)+'.png' for i in range(9599,9774)]:
        raise SystemExit('Missing volume frames. Finish rendering and repeat --fetch.')
    for j,(h,n) in enumerate(files):
        if (TARGET/n).exists() and digest(TARGET/n)==h:continue
        sp.run(['scp','-q',host()+':'+HOSTDIR+'/frames/'+n,str(temp)],check=True,timeout=90)
        if digest(temp/n)!=h:raise ValueError(n)
        (temp/n).replace(TARGET/n)
        if j%15==0:print('Metal',n,flush=True)
    (STAGE/'SHA256SUMS').write_text(sums,'utf8')
def check():
    sums=(STAGE/'SHA256SUMS').read_text().splitlines()
    if [row.split()[1] for row in sums]!=[str(i)+'.png' for i in range(9599,9774)]:
        raise ValueError('Missing Metal frame')
    unique=set()
    for h,n in map(str.split,sums):
        path=TARGET/n
        if digest(path)!=h:raise ValueError('Metal checksum: '+str(path))
        img=cv2.imread(str(path),cv2.IMREAD_UNCHANGED)
        if img is None or img.dtype!=np.uint16 or img.shape!=(1440,2560,4):
            raise ValueError('Missing RGBA16 pixels: '+str(path))
        if img[:,:,3].min()!=65535:raise ValueError('Incomplete density field: '+str(path))
        unique.add(hashlib.sha256(img).hexdigest())
    if len(unique)!=175:raise ValueError('Repeated Metal pixels')
    report=dict(first=9599,last=9773,unique=len(unique),image='2560x1440 RGBA16',
        field=[736,536,624],samples=8,shutter=.22,max_ray_steps=660,
        source_sha256={n:digest(SOURCE/n) for n in ('vapor.swift','vapor.metal')},
        sha256=digest(STAGE/'SHA256SUMS'))
    print(report)
    (STAGE/'checked.json').write_text(json.dumps(report,indent=2)+'\n','utf8')
if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for flag in ('run','fetch','check'):
        parser.add_argument('--'+flag,action='store_true')
    args=parser.parse_args()
    if not any(vars(args).values()):parser.error('Select one or more actions.')
    if args.run:run()
    if args.fetch:receive()
    if args.check:check()
