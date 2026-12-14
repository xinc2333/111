"""From a single cursor to the moment a team can @mention Claude."""
from .greetings import Greetings,mo
from .reels import *
from . import desktop

def opening(a,t):
    if t<32.25:
        desktop.launch(a,t,True)
    else:
        a.rect(960,540,1920,1080,(0,0,0))
        a.text('100,000,000',960,498,333.,(1.,1.,1.),'uiB',.5,1,-8.,mw=1695)
def bing(a,t):
    from .interruption import screen
    screen(a,t)
def channel(a,t):
    from .workspace import slack
    slack(a,t)
class Voices(Greetings):
    native=1920
    cuts=[1625,2056,2358,2660,3005]
    dates=[(1625,AT[18]+64),(1914,AT[24]-26),(1962,AT[24]),(2056,AT[25]),(2136,AT[26]),(2229,AT[27]),(2320,AT[27]+12),(2358,AT[28]),(2660,AT[30]),(2790,AT[31]),(3005,AT[32]-24)]
    date_track=sorted(mo+[(AT[25],20230207),(AT[31],20230330)])
    def expose(self,i,n):
        if 2044<=i<2358:
            # A separate, deterministic exposure of the crowd mask is
            # necessary on either side of the cut, even for random access.
            if getattr(self,'numerals',None) is None:
                self.numerals=self.ctx.texture(self.panel.size,4)
                target=self.ctx.framebuffer([self.numerals])
                target.use()
                target.clear()
                self.frame_no=i
                self.t=i/60
                self.ctx.enable(gl.BLEND)
                self.atlas.use(0)
                self.prog['aa']=(0.,0.)
                self.prog['scale']=self.panel.size[0]/1920.
                self.panel_draw(2000)(self,33.)
                self.flush()
                self.ctx.disable(gl.BLEND)
                self.prog['scale']=self.w/1920.
                self.numerals.build_mipmaps()
                self.numerals.repeat_x=self.numerals.repeat_y=False
                target.release()
            self.numerals.use(13)
            self.program('interruption').program['indicator']=13
        return super().expose(i,n)
    def samples(self,i):
        return 14 if any(l<=i<r for l,r in [(1625,1680),(1733,1790),(1858,1970),(2036,2100),(2128,2153),(2223,2297),(2324,2393),(2465,2531),(2610,2717),(2765,2833),(2910,2963)]) else 9
    def shot(self,i):return 'voices' if i<2044 else 'interruption' if i<2358 else 'report' if i<2660 else 'workspace'
    def panel_draw(self,i):
        if i<2044:return opening
        if i<2358:return bing
        if i>=2660:return channel
    def material(self,kind):
        import re
        city=code('bridge.glsl').split('vec3 city(vec2 p)')[1].split('vec3 render(vec2 p)')[0]
        shared='vec3 city(vec2 p)'+city+code('binding.glsl')
        if kind in ('workspace','report'):
            shared+=code('author.glsl').split('// The source')[0]
        if kind in ('interruption','report'):
            shared+='float clockExam(){return timeline.x-.71856*(1.-S(39.298,41.46,timeline.x));}\n'
            shared+=re.sub(r'\bT\b','(44.328+(clockExam()-38.5859)*.753)',code('leaves.glsl').split('vec3 afterhours')[0])
            shared+=code('exam_leaf.glsl')
            if kind=='report':return shared+code('report.glsl')
            mask=code('voices.glsl').split('vec3 seats(')[1].split('vec3 render(')[0]
            shared+=code('computer.glsl').split('vec3 voices')[0]
            shared+='uniform sampler2D indicator;\nvec3 seats('+mask.replace('textureLod(panel,','textureLod(indicator,')
            return shared+code('interruption.glsl')
        return shared+code('computer.glsl').split('vec3 voices')[0]+code(kind+'.glsl')
    def title(self,t):
        a=self
        if self.kind=='voices' or self.frame_no<2056:
            if t<32.09:return
            f=fade(t,32.458,34.25,.279,.225)
            a.words('ChatGPT',734,188,111,32.468,t,P,'en',f,-2.17,.253,.017)
            a.text('上线约两个月，月活跃用户达 1 亿',960,739,53,P,'sc',.5,f*ease(32.5,32.908,t),2.53)
            a.text('瑞银据 Similarweb 流量估算',960,827,26,GOLD,'sc',.5,f*ease(32.518,32.916,t),.72)
        elif self.kind=='report':
            from . import report
            report.draw(self,t-.71856*(1.-ease(39.298,41.46,t)))
        elif self.kind=='interruption':
            from .interruption import titles
            titles(self,t)
        else:
            from .workspace import titles
            titles(self,t)
