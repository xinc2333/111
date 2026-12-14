"""Numerically mill a distance field from the punctuation at (2626.48,2309.57) on the scan.
Run on Apple Silicon in an isolated directory with the original Mind negative.
"""
import cv2, numpy as np
from pathlib import Path
def engrave(scan,root):
    cv2.setNumThreads(10)
    tile=cv2.imread(str(scan),0)[2240:2318,2606:2640]
    assert tile.shape==(78,34)
    hi=cv2.resize(255-tile,(34*48,78*48),interpolation=cv2.INTER_CUBIC)
    mask=cv2.GaussianBlur(hi,(0,0),32)>102
    def dt(x):return cv2.distanceTransform(x.astype('uint8'),cv2.DIST_L2,cv2.DIST_MASK_PRECISE)
    sdf=(dt(~mask)-dt(mask))/48
    ny,nx=np.gradient(cv2.GaussianBlur(sdf,(0,0),9)*48)
    field=np.dstack([.5-sdf/38,.5+nx*.46,.5+ny*.46])
    field=np.clip(field*65535,0,65535).astype(np.uint16)
    cv2.imwrite(str(root/'punctum.png'),np.ascontiguousarray(field[:,:,::-1]))
    # Waterjet-cut concentric wavetrains on the reverse of the two identity plates.
    # Mill at 6144² to keep hairlines continuous on grazing panels.
    A=6144
    plate=np.zeros((A,A),np.float32)
    for j in range(2):
        theta=np.linspace(0,np.pi*2,12288)
        for k in range(84):
            r=.306+.00394*k+.132*np.sin(theta*(13 if not j else 18)+.106*k+j*np.pi*.5)
            x=.5+.47*r*np.cos(theta)
            y=.5+.47*r*np.sin(theta)
            xy=np.stack((x,y),axis=1)*A
            cv2.polylines(plate,[np.rint(xy).astype('i')],True,.64 if j else 1.,3)
    im=cv2.resize(plate,(3072,3072),interpolation=cv2.INTER_AREA)
    p=np.linspace(-.5,.5,3072,endpoint=False,dtype=np.float32)
    r=np.hypot(p,p[:,None]);noise=np.random.default_rng(1950).normal(0,.006,im.shape).astype('f')
    brushed=np.zeros_like(im)
    for scale in (4,16,64,256,1024):
        freq=np.random.default_rng(scale).normal(0,.034,(3072//scale,3072)).astype('f')
        brushed+=cv2.resize(freq,(3072,3072),interpolation=cv2.INTER_CUBIC)
    bound=(.5+.27*np.sin(r*7684.)+.09*np.sin(r*6331.)+noise)
    engrave=np.dstack((bound,brushed+.5,im))
    cv2.imwrite(str(root/'lathe.png'),np.clip(engrave[:,:,::-1]*255,0,255).astype(np.uint8))
if __name__=='__main__':engrave(Path('mind.png'),Path('.'))
