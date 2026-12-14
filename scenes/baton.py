"""Same actor and timing. Re-block the transitions around the working objects."""
from .balance import *

class FilmActor:
    """One premultiplied, motion-blurred Cycles pass per master frame."""
    def __init__(self,a,portrait=True):
        self.a=a
        self.tex=a.ctx.texture((2560,1440),4,dtype='f2')
        self.tex.swizzle='BGRA'
        self.tex.repeat_x=self.tex.repeat_y=False
        self.i=None
    def draw(self,s):
        import cv2
        i=self.a.frame_no
        if self.i==i:return
        p=f'assets/edition/cycles_10/{i}.png'
        rgba=cv2.imread(p,cv2.IMREAD_UNCHANGED)
        if rgba is None or rgba.shape!=(1440,2560,4) or rgba.dtype!=np.uint16:
            raise ValueError('Missing or invalid Cycles plate '+p)
        data=rgba.astype(np.float32)
        data*=1./65535
        data[:,:,:3]*=data[:,:,3:]
        self.tex.write(np.ascontiguousarray(data[::-1],dtype='f2'))
        self.i=i

class Baton(Balance):
    actor_type=FilmActor
