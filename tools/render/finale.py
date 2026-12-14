"""Two windows and a continuous descent through the full stop.
The only glyph contour in the final instrument comes from the scanned journal.
"""
from pathlib import Path
import moderngl as gl
import cv2,numpy as np
from scenes.edition import First
from scenes.opening import Journal
from scenes.reels import Reel,vs,code,read
P=Path(__file__).resolve().parent
MILLED=Path('assets/edition')
def choose(i):return Chambers if i<14904 else Gate if i<15077 else Pyramid
def stock(ctx,path,deep=False):
    x=cv2.imread(str(path),cv2.IMREAD_UNCHANGED)
    if x is None:raise FileNotFoundError(path)
    x=cv2.cvtColor(x,cv2.COLOR_BGR2RGB)
    if deep:x=(x.astype('f')/65535).astype('f2')
    tex=ctx.texture((x.shape[1],x.shape[0]),3,x.tobytes(),dtype='f2' if deep else 'f1')
    tex.build_mipmaps()
    tex.repeat_x=tex.repeat_y=not deep
    tex.filter=gl.LINEAR_MIPMAP_LINEAR,gl.LINEAR
    return tex
class Lens(First):
    legend=Reel.legend
    def scale_date(self,i):
        # The chronology stops with the manuscripts at F14214.
        return
    def title(self,time):pass
    def __init__(self,w=1920):
        super().__init__(w)
        vertex=vs.replace('out vec2 uv;','out vec2 uv;uniform vec2 shift;').rstrip()[:-1]+'uv-=shift*.5;}'
        body=read('common')+'\n'+code('journal.glsl').split('// Each socket')[0]+'\n'
        body+='\n'.join((P/f).read_text('utf8') for f in ('objective.glsl','threshold.glsl',self.material))
        if self.material in ('gate.glsl','crown.glsl'):
            body=body.replace('// City optics',(P/'city/optics.glsl').read_text('utf8'))
        if self.material=='gate.glsl':
            chat=(P/'chambers.glsl').read_text('utf8').replace('vec3 render(vec2 p)','vec3 conversation(vec2 p)')
            body=body.replace('// Cutaway light',chat+'\n// Cutaway light')
        pr=self.ctx.program(vertex_shader=vertex,fragment_shader=body)
        self.journal=self.ctx.vertex_array(pr,[])
        for name,unit in [('lathe',9),('punctum',10),('words',11),('paper',2),('gain',1.)]:
            if name in pr:pr[name]=unit
        self.surface=stock(self.ctx,MILLED/'lathe.png');self.surface.use(9)
        if 'punctum' in pr:
            self.punctum=stock(self.ctx,MILLED/'punctum.png',True)
            self.punctum.use(10)
        if 'machine' in pr:
            pr['machine']=4
            pr['travel']=5
            pr['steam']=6
        if 'words' in pr:
            from .chat import bind
            bind(self,pr)
    def samples(self,i):return 192 if 15030<=i<15077 or 15939<=i<15960 else 96
    def expose(self,i,n=None):
        if i<16444:return Journal.expose(self,i,n or self.samples(i))
        if i>=16555:return b'\x00\x00\x00\xff'*(self.w*self.h)
        if i<=16514:
            self.dialog=Journal.expose(self,i,n or 96)
            self.dialog_at=i
        elif getattr(self,'dialog_at',0)!=16514:
            self.dialog=Journal.expose(self,16514,96)
            self.dialog_at=16514
        # A small exposure pull in the toe takes the grain down as the cursor
        # flickers. Keep the amber send key bright until the last fade.
        u=np.clip((i-16514)/41.,0.,1.)
        values=np.arange(256,dtype=float)
        toe=np.clip((i-16476)*.128,0.,4.86)*np.clip((96-values)/62.,0.,1.)
        gain=(1-u*u*(3-2*u))
        lut=(gain*np.maximum(0.,values-toe)).astype('f')
        if not hasattr(self,'dither'):
            self.dither=np.random.default_rng(1950).random((self.h,self.w,1),dtype='f')
        data=(cv2.LUT(np.frombuffer(self.dialog,np.uint8).reshape(self.h,self.w,4),lut)+self.dither).astype('u1')
        data[:,:,3]=255
        return data.tobytes()
class Chambers(Lens):material='chambers.glsl'
class Pyramid(Lens):
    material='crown.glsl'
    def expose(self,i,n=None):
        if 15030<=i<16195 and not hasattr(self,'real'):
            from .levels import District
            self.real=District(self,self.journal)
            self.journal=self.real
        return super().expose(i,n)
class Gate(Pyramid):material='gate.glsl'
