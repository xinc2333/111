"""Offline high-resolution cellulose relief & fine brass brushing. Run on the Studio."""
from pathlib import Path
import cv2, numpy as np
from concurrent.futures import ThreadPoolExecutor
cv2.setNumThreads(2)
N=4096
def texture(index):
    rng=np.random.default_rng(index+1950)
    def rnd():return rng.standard_normal((N,N),dtype=np.float32)
    def smooth(x,sx,sy):return cv2.GaussianBlur(x,(0,0),sx,sigmaY=sy)
    a=rnd()
    if index==2:
        h=1.5*smooth(a,1.1,13)+.71*smooth(rnd(),.36,4)+.25*rnd()
    else:
        fibres=np.zeros_like(a)
        for j in range(13):
            n=47000
            field=np.zeros_like(a)
            y,x=rng.integers(0,N,(2,n))
            field[y,x]=rng.choice([-1.,1.],n)
            length=int(rng.integers(7,36))
            q=np.arange(-length,length+1)
            phi=rng.uniform(0,np.pi)
            k=np.zeros((2*length+1,2*length+1),np.float32)
            k[length+np.rint(q*np.sin(phi)).astype(int),length+np.rint(q*np.cos(phi)).astype(int)]=np.exp(-2.5*(q/length)**2)
            fibres+=cv2.filter2D(field,-1,k)
        h=.17*a+.65*smooth(fibres,.65,.8)+.5*smooth(a,1.6,1.5)+1.4*smooth(rnd(),6,12)
        if index==1:h=cv2.Sobel(h,-1,1,0)-.73*cv2.Sobel(h,-1,0,1)
    return (127.5+38*h/h.std()).clip(0,255).astype('uint8')
with ThreadPoolExecutor(3) as pool:
    a=np.stack(list(pool.map(texture,range(3))),axis=2)
cv2.imwrite('stock.png',a[:,:,::-1],[cv2.IMWRITE_PNG_COMPRESSION,2])
