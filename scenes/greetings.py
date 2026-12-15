"""Animated interface projected onto the display glass."""
from .reels import *
import re
from engine.core import FONTS
from . import desktop
from timing.dial import mo

class Greetings(Reel):
    cuts=[1625,2056,2315,2660,3005]
    dates=[(1625,AT[18]+64),(1914,AT[24]-26),(1962,AT[24]),(2056,AT[25]),(2139,AT[26]),(2229,AT[27]),(2315,AT[28]),(2660,AT[30]),(3005,AT[31])]
    date_track=sorted(mo+[(AT[25],20230207)])
    def __init__(self,w):
        super().__init__(w)
        pw=w if w>=3840 else min(getattr(self,'native',3840),3840 if w>=1920 else 1920)
        self.panel=self.ctx.texture((pw,pw*9//16),4)
        self.panel.repeat_x=self.panel.repeat_y=False
        self.panel.filter=gl.LINEAR_MIPMAP_LINEAR,gl.LINEAR
        self.panel.build_mipmaps()
        self.screen=self.ctx.framebuffer([self.panel])
    def samples(self,i):
        return 14 if any(l<=i<r for l,r in [(1625,1667),(1733,1790),(1863,1980),(2032,2096),(2127,2164),(2216,2274),(2290,2356),(2459,2517),(2610,2717),(2765,2807),(2933,2991)]) else 10
    def shot(self,i):return 'computer' if i<2315 else 'report' if i<2660 else 'author'
    def material(self,kind):
        city=code('bridge.glsl').split('vec3 city(vec2 p)')[1].split('vec3 render(vec2 p)')[0]
        common='vec3 city(vec2 p)'+city+code('binding.glsl')
        if kind=='report':
            # Keep the same paper, curl and dial; advance on the new music cues.
            page=code('leaves.glsl').split('vec3 afterhours')[0]
            common+=re.sub(r'\bT\b','(44.328+(T-38.5859)*.753)',page)
        return common+code(kind+'.glsl')
    def panel_draw(self,i):
        if i<2315:return desktop.page
    def expose(self,i,n):
        draw=self.panel_draw(i)
        if draw:
            self.frame_no=i;self.t=i/60.;self.s=3
            self.screen.use();self.screen.clear()
            self.ctx.enable(gl.BLEND)
            self.ctx.blend_func=gl.SRC_ALPHA,gl.ONE_MINUS_SRC_ALPHA
            self.atlas.use(0)
            self.prog['aa']=(0.,0.)
            self.prog['scale']=self.panel.size[0]/1920.
            draw(self,self.t)
            self.flush()
            self.ctx.disable(gl.BLEND)
            self.prog['scale']=self.w/1920.
            self.panel.build_mipmaps()
            self.panel.use(5)
            self.program(self.shot(i)).program['panel']=5
        return super().expose(i,n)
    def title(self,t):
        if self.kind=='computer':desktop.overlay(self,t)
        elif self.kind=='report':
            from . import report
            report.draw(self,t)
        else:
            from . import author
            author.draw(self,t)
