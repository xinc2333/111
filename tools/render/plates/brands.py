"""Use the original vector masters and the photographed Tokyo plates on the film."""
from types import FunctionType
from scenes import deliberation,chorus
from scenes.reels import Reel,ease,fade
from scenes.faces import logo
from tools.compositing.middle import camera as old
from .screen import expo,PAPER,BRASS,SIGNAL,ASH
from .matrix import snap


def open_weights(a,t):
    """The names stay on the vault doors. The scale belongs to their sill."""
    f=fade(t,56.106,59.03,.411,.35)
    if f:
        logo(a,'meta',99,186+15*(1-f),288,f)
        a.words('Llama 2',91,371,168,56.322,t,PAPER,'contrast',f,-5.,.325,.046,32)
        a.words('开放权重',100,536,106,56.612,t,SIGNAL,'headline',f,-3.,.247,.047)
        k=expo(56.895,57.391,t)
        a.line(105,641,105+404*k,641,BRASS,.95,.59*f*k)
        a.words('支持本地部署与微调',104,697,20,56.945,t,PAPER,'grotesk',f,1.96,.258,.036)
        for j,label in enumerate(('7B','13B','70B')):
            landed=fade(t,56.805+j*.079,58.334,.192,.179)
            x=901+319*j
            a.text(label,x,447,94,PAPER,'headline',.5,landed,-3.2,mw=238)
        key=fade(t,57.146,58.766,.294,.29)
        a.text('2 万亿词元预训练',1220,853,19,BRASS,'grotesk',.5,key,2.2)
        for direction in [-1,1]:
            edge=1220+direction*437
            a.line(1220+direction*100,853,edge,853,BRASS,.91,key*.65)
            a.line(edge,846,edge,860,PAPER,.93,key*.9)
    chorus.copies(a,t)


def projection_titles(a,t):
    if t<62.54 or t>=70.335:return
    f=fade(t,62.824,63.498,.173,.228)
    if f:
        a.text('Google  DeepMind',960,738,20,PAPER,'mono',.5,f,2.)
    f=fade(t,63.393,67.265,.378,.298)
    if f:
        a.text('发布演示',108,112,18,BRASS,'grotesk',alpha=f,track=1.8)
        a.line(210,112,292,112,BRASS,.85,.7*f)
        a.text('02′45″',315,111,18,PAPER,'figures',alpha=f,track=1.5)
        a.words('原生多模态',106,477,20,63.626,t,PAPER,'grotesk',f,2.,.218,.021)
        a.text('Ultra    Pro    Nano',282,477,18,BRASS,'mono',alpha=f*ease(63.906,64.253,t))
        a.line(106,528,106+572*expo(63.834,64.417,t),528,BRASS,.9,.57*f)
        a.words('我知道了！',104,609,20,65.187,t,PAPER,'headline',f,1.4,.174,.038)
        a.words('你在玩猜拳！',98,735,108,65.569,t,SIGNAL,'lead',f,-4.,.206,.063,24)
    f=fade(t,67.426,70.216,.352,.288)
    if f:
        # The upper three exposures are the inputs. Print their provenance
        # on the film edge and set the missing instruction at reading size.
        for j in range(3):
            alpha=f*ease(67.939+.062*j,68.173+.062*j,t)*(1-ease(69.741,69.981,t))
            a.text('0'+str(j+1),960+395*(j-1),81+13*abs(j-1),17,PAPER,'figures',.5,alpha,2.)
        a.words('实为非实时剪辑',251,619,20,67.48,t,PAPER,'headline',f,.8,.226,.014,10)
        a.text('三张静帧 ＋ 文字提示',963,619,19,BRASS,'grotesk',.5,f*ease(67.714,68.117,t),1.18)
        a.text('你觉得我在做什么？',1672,619,20,PAPER,'grotesk',1,f*ease(67.792,68.151,t),1.)
        length=expo(67.636,68.341,t)
        end=251+1419*length
        a.line(251,658,end,658,BRASS,.92,.57*f)
        for j in range(3):
            x=960+395*(j-1)
            a.line(x,651,x,665,BRASS,.93,f*ease(x-12,x+12,end))
        a.disc(end,658,3.2,SIGNAL,f*length)
        phrase='隐去的提示词：“这是个游戏。”'
        count=sum(t>68.333+.027*j for j in range(len(phrase)))
        # Keep a single kerned line and a stable width as the ink arrives.
        a.text(phrase,241,767+12*(1.-length),102,PAPER,'headline',alpha=f,
               track=-4.2,mw=1510,limit=count,colors=[PAPER]*6+[SIGNAL]*(len(phrase)-6))


class Gemini(old.Letter):
    def title(self,t):
        projection_titles(self,t)

    def material(self,kind):
        source = super().material(kind)
        # Keep RGB from gemini_master.png intact on the four-point
        # aperture and across every letter. Only the camera's flare
        # and background live outside the source alpha.
        source=old.change(source,'vec3 logotype(vec2 p){','vec3 logotype(vec2 p,vec3 paper){')
        source=old.change(source,'vec3 colour=sample1.rgb*sample1.a*mask;',
                          'float coverage=sample1.a*mask; vec3 colour=vec3(0.);')
        source=old.change(source,'return colour*bloom*',
                          'return mix(colour,sample1.rgb-paper,coverage)*bloom*')
        source=old.change(source,'c+=logotype(p);','c+=logotype(p,c);')
        source=old.change(source,'float reveal=ramp(.224,.914,pull);',
                          'float reveal=ramp(62.653,62.902,T);')
        source=old.change(source,'float width=mix(.083+1.36*bloom,1.033,pull);',
                          'float width=mix(.083+1.832*bloom,1.033,pull);')
        source=old.change(source,'colour+=ivory*gauss(dist,.017)*sparkle;',
                          'colour+=ivory*.154*gauss(dist,.017)*sparkle;')
        source=old.change(source,'colour+=vec3(.33,.641,1.12)*sparkle',
                          'colour+=vec3(.33,.641,1.12)*sparkle*.57')
        source=old.change(source,'ramp(66.916,67.613,T)','ramp(66.834,67.307,T)')
        # Retain the warm photographic emulsion of the following paper shot.
        source=old.change(source,'art=mix(art,vec3(bw)*vec3(1.056,.977,.857),.148+.34*stop);',
                          'art=mix(art,vec3(bw)*vec3(1.056,.997,.906),.181+.584*stop);')
        return source


class Tokyo(old.Projection):
    @staticmethod
    def film_stock(source):
        # Work on the transported negative, before the perforations, lens,
        # rain and optical soundtrack. Preserve the actual 30->60 flow pair.
        source=old.Projection.film_stock(source)
        begin=source.index('negative=mix(negative,vec3(lum),.411)')
        end=source.index('vec3 stock=vec3(.058',begin)
        return source[:begin]+r'''
           float dye=texture(stockScan,(filmUV+vec2(t*.052,0.))*.682).g-.5;
           negative*=.975+.057*l+.021*dye;
           negative+=vec3(grain-.5)*.019;
           // Wet asphalt receives the coloured light of the nearby signs.
           // Separate the highlights using the source chroma and luminance.
           float pavement=S(.539,.856,filmUV.y)*S(.039,.326,lum)*(1.-S(.855,.999,lum));
           float cyan=S(.016,.19,negative.b-negative.r);
           float ruby=S(.051,.312,negative.r-negative.g);
           vec3 spill=vec3(-.076,.051,.08)*cyan+vec3(.061,-.038,.122)*ruby;
           negative+=pavement*spill;
           negative+=.096*(negative-vec3(lum));
           negative=max(negative,vec3(.0));
        '''+source[end:]


def sora(a,name,x,y,width,opacity):
    # Use the RGB and alpha channels of the cloud master directly. The
    # title's opening and the first colour in the reel share the same ink.
    logo(a,name,x,y,width*1.53,opacity)


cinema=FunctionType(deliberation.cinema.__code__,dict(vars(deliberation),logo=sora))


class RainPlate:
    def program(self,k):
        if k=='chorus' and k not in self.nodes:
            self.nodes[k]=Tokyo(self,Reel.program(self,k))
        return super().program(k)

    def title(self,t):
        if 76.534 <= t < 79.5:
            if t<76.66:
                deliberation.text_corpus(self,t)
            return cinema(self,t)
        return super().title(t)
