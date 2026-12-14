"""Common upload for 8- and 16-bit camera negatives."""
import numpy as np
import cv2,moderngl as gl

def upload(ctx,path,tex=None):
    # A Cycles PNG is an AgX display positive, not a linear HDR buffer.
    data=cv2.imread(str(path),cv2.IMREAD_UNCHANGED)
    if data is None:raise FileNotFoundError(path)
    height,width=data.shape[:2]
    data=cv2.cvtColor(data,cv2.COLOR_BGR2RGB)
    deep=data.dtype==np.uint16
    if deep:data=(data.astype('f')*(1./65535)).astype('f2')
    if tex is None:
        tex=ctx.texture((width,height),3,dtype='f2' if deep else 'f1')
        tex.repeat_x=tex.repeat_y=False
    assert tex.size==(width,height)
    tex.write(data)
    tex.build_mipmaps()
    tex.filter=(gl.LINEAR_MIPMAP_LINEAR,gl.LINEAR)
    return tex
