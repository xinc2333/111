"""Chapter 09. Live interfaces behind glass."""
from .east import *
from .cloud import Cloud
from .console_09 import console,discovery,newsprint
from .proof_09 import scores,headlines
from .press_09 import etchings

class Table:
    """Print the live UI on an FBO, then photograph it with dimensional glass."""
    def __init__(self,a,base):
        self.a,self.base,self.program=a,base,base.program
        c=a.ctx
        self.col=c.texture((a.w,a.h),4,dtype='f2')
        self.col.repeat_x=self.col.repeat_y=False
        self.target=c.framebuffer([self.col])
        self.second=c.texture((a.w,a.h),4,dtype='f2')
        self.second.repeat_x=self.second.repeat_y=False
        self.side=c.framebuffer([self.second])
        self.program['score25']=10
        self.program['queries']=11
        self.archive=None
        self.program['page9']=7
        self.program['band9']=8
        with Image.open('assets/edition/room_03.png') as im:
            self.band=c.texture(im.size,3,im.convert('RGB').tobytes())
        self.band.build_mipmaps()
        self.band.repeat_x=self.band.repeat_y=False
        self.program['album9']=9
        with Image.open('assets/edition/prints_09.png') as im:
            self.album=c.texture(im.size,3,im.convert('RGB').tobytes())
        self.album.build_mipmaps()
    def render(self,vertices):
        a=self.a;c=a.ctx;s=a.t
        if s>getattr(a,'archive_start',156.27) and self.archive is None:
            atlas=c.texture((1920,1080),4)
            tmp=c.framebuffer([atlas]);tmp.use();tmp.clear()
            c.enable(gl.BLEND)
            c.blend_func=gl.SRC_ALPHA,gl.ONE_MINUS_SRC_ALPHA,gl.ONE,gl.ONE_MINUS_SRC_ALPHA
            a.atlas.use(0)
            etchings(a);a.flush()
            c.disable(gl.BLEND);c.blend_func=gl.SRC_ALPHA,gl.ONE_MINUS_SRC_ALPHA
            atlas.build_mipmaps()
            self.archive=atlas
            tmp.release()
        self.target.use();self.target.clear()
        extra=getattr(a,'insert9',None)
        if s<131.82 or 148.12<s<157.33 or extra and 137.02<s<139.65:
            c.enable(gl.BLEND)
            c.blend_func=gl.SRC_ALPHA,gl.ONE_MINUS_SRC_ALPHA,gl.ONE,gl.ONE_MINUS_SRC_ALPHA
            a.atlas.use(0)
            if extra and (s<127.93 or 137.02<s<139.65):extra(s)
            elif s<127.93:console(a,s)
            if 127.34<s<131.8:getattr(a,'discovery_plate',discovery)(a,s)
            if 148.12<s<152.537:scores(a,s,False)
            a.flush()
            if s>151.31:
                self.side.use();self.side.clear()
                scores(a,s,True)
                a.flush()
            c.disable(gl.BLEND);c.blend_func=gl.SRC_ALPHA,gl.ONE_MINUS_SRC_ALPHA
        a.f0.use()
        self.col.use(7);self.band.use(8);self.album.use(9)
        self.second.use(10)
        if self.archive is not None:self.archive.use(11)
        self.base.render(vertices=vertices)

class Rush(House,Typography,Reel):
    native=1920
    cuts=[7316,7661,7877,8092,8351,8610,8892,9127,9386,9558]
    date_track=[(3733,20250203),(3841,20250224),(3910,20250306),(3980,20250319),(4070,20250325),(4140,20250403),(4210,20250514),(4280,20250520),(4350,20250600),(4460,20250721),(4600,20250807)]
    dates=[(7316,3817),(7334,3841),(7635,3887),(7661,3910),(7853,3957),(7877,3980),(8065,4047),(8092,4070),(8251,4117),(8265,4140),(8327,4187),(8351,4210),(8582,4257),(8610,4280),(8671,4327),(8696,4350),(8903,4437),(8955,4460),(9558,4576)]
    def layout(self,txt,f,res):
        if f=='term':return self.compose(str(txt),'figures',res)
        return super().layout(txt,f,res)
    def shot(self,i):return 'rush'
    def material(self,k):return '\n'.join(code(n+'.glsl') for n in ('motion_09','contact_09','glass09','olympia_09','expose09'))
    def program(self,k):
        if k not in self.nodes:self.nodes[k]=Table(self,Reel.program(self,k))
        return self.nodes[k]
    def title(self,s):
        if 127.28<s<139.44:newsprint(self,s)
        if 138.79<s:headlines(self,s)
    def samples(self,i):
        return 14 if any(l<=i<h for l,h in [(7316,7365),(7635,7695),(7834,7893),(8070,8134),(8220,8404),(8587,8643),(8780,8967),(9080,9158),(9366,9558)]) else 10
