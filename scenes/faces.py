"""A separate type case for the editorial master. Does not modify desktop UI fonts."""
from .reels import *
from engine.core import font
from PIL import ImageFont
from functools import lru_cache
from pathlib import Path
STOCK=Path('assets/edition')
from engine.typecase import cases, font as face,layout as compose_line
default=dict(display='headline',en='roman',it='italic',sc='grotesk',mono='figures',jp='mincho',mb='narrow')
alternate=dict(display='lead',en='narrow',it='italic',sc='book',mono='figures',jp='mincho',mb='narrow')
class Typography:
    native=1920
    scheme=default
    facsimile=False
    face_font=staticmethod(face)
    def layout(self,txt,f,res):
        # Preserve Latin UI and brand lettering. Use the same Chinese family
        # for captions, quoted messages, titles, and type printed on props.
        if f in ('sc','sans','bold','display','heavy','lead','grotesk') and any('\u3400'<=ch<='\u9fff' for ch in str(txt)):
            role={'sans':'grotesk','bold':'headline','heavy':'lead'}.get(f,self.scheme.get(f,f))
            if self.in_caption:role='grotesk'
            return self.compose(str(txt),role,res)
        if self.facsimile:return super().layout(txt,f,res)
        role=self.scheme.get(f,f)
        if self.in_caption and f=='sc':role='grotesk'
        if self.in_caption and f=='mono':role='figures'
        return self.compose(str(txt),role,res)
    @lru_cache(14000)
    def compose(self,txt,key,res):
        return compose_line(self,str(txt),key,res)
    def panel_draw(self,i):
        fn=super().panel_draw(i)
        if fn is None:return
        def ui(a,t):
            a.facsimile=True
            try:fn(a,t)
            finally:a.facsimile=False
        return ui
    def text(self,s,x,y,size,c=P,f='sc',align=0,alpha=1,track=0,mw=1800,z=0,rot=None,limit=None,colors=None):
        if self.in_caption:
            if f=='sc':size*=1.046;track=2.05
            if f=='mono':size*=.955
        if not self.facsimile and f=='it' and size<=45:size*=1.125
        return super().text(s,x,y,size,c,f,align,alpha,track,mw,z,rot,limit,colors)
@lru_cache(None)
def mark(a,name):
    im=Image.open(LOGOS/(name+'_master.png')).convert('RGBA')
    # Mixer already squares sample values before photometric accumulation.
    tex=a.ctx.texture(im.size,4,im.tobytes())
    tex.repeat_x=tex.repeat_y=False;tex.build_mipmaps()
    return tex
def logo(a,name,x,y,width,opacity,**kw):
    if opacity<=.0:return
    texture=mark(a,name)
    a.image(texture,x+width*.5,y,width,width*texture.height/texture.width,(1.,1.,1.),opacity,**kw)
