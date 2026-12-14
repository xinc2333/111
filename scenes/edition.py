"""Typography and camera setup for the first five chapters."""
from .doorway import Doorway, Voices
from .faces import Typography, default, alternate,logo,face,mark,STOCK
from .reels import *
from .prelude import Prelude
from PIL import ImageDraw
class First(Typography,Prelude):
    cuts=[0,534,1329,1625]
    def samples(self,i):
        if i<332:return 24 if 201<=i<266 else 12
        return 14 if any(l<=i<h for l,h in [(372,416),(531,564),(788,806),(829,861),(908,940),(1000,1037),(1158,1201),(1264,1302),(1366,1408),(1451,1475),(1514,1569)]) else 9
class Fourth(Typography,Voices):
    def __init__(self,w):
        # Resolve the glyphs in the panel, before the 1.875x macro push.
        # The compositing target itself stays on the master 1080p grid.
        self.native=3840
        super().__init__(w)
        del self.native
class Fifth(Typography,Doorway):
    date_track=sorted(Voices.date_track+[(2581,20231207)])
    dates=Doorway.dates[:-2]+[(4040,2554),(4208,2581),(4385,2597)]
    def shot(self,i):
        return 'printshop' if i>=3718 else super().shot(i)
    def material(self,kind):
        if kind!='printshop':return super().material(kind)
        return super().material('prism').split('vec3 prism(vec2 p)')[0]+code('projection.glsl')
    def program(self,kind):
        node=super().program(kind)
        if kind=='printshop':
            pg=node.program
            if not hasattr(self,'photoset'):
                src=Image.open(STOCK/'rps.png').convert('RGB')
                self.photoset=self.ctx.texture(src.size,3,src.tobytes())
                self.photoset.repeat_x=self.photoset.repeat_y=False
                self.photoset.build_mipmaps()
                pg['hands']=10;pg['wordmark']=11;pg['panel']=5
            self.photoset.use(10)
            mark(self,'gemini').use(11)
        return node
    def panel_draw(self,i):
        if i<3718:return super().panel_draw(i)
        if i>=4180:
            from .cutting import newspaper
            return newspaper
    def title(self,t):
        if self.kind!='printshop':return super().title(t)
        from .cutting import titles
        titles(self,t)
    def town_type(a,t,f):
        a.words('斯坦福',102,137,34,51.182,t,GOLD,'grotesk',f,5.5,.279,.026)
        a.words('AI',92,268,133,51.198,t,P,'en',f,-4,.337,.081,24)
        a.words('小镇',260,266,119,51.309,t,P,'display',f,1.,.318,.056,28)
        a.text('Smallville',101,388,52,GOLD,'it',alpha=f*ease(51.51,51.856,t),track=1.)
        a.line(102,467,102+382*ease(51.517,52.043,t),467,GOLD,1.55,f*.586)
        for j,(n,label,start) in enumerate([('25','位 AI 居民',51.491),('12','人收到邀请',51.994),('5','人如约而至',53.159)]):
            g=ease(start,start+.315,t)
            if not g:continue
            y=[546,647,769][j]
            co=EM if j==2 else P
            a.text(n,151,y+24*(1-g),115 if j==2 else 73,co,'contrast',.5,f*g,1.4)
            a.words(label,242,y+4,45 if j==2 else 39,start+.076,t,co,'lead' if j==2 else 'grotesk',f,1.23,.266,.037)
    def llama_type(a,t,f):
        logo(a,'meta',99,186+15*(1-f),288,f)
        a.words('Llama 2',94,363,113,56.322,t,P,'en',f,-3.78,.325,.046,32)
        a.words('开放模型权重',102,510,53,56.751,t,GOLD,'sc',f,2.41,.326,.041)
