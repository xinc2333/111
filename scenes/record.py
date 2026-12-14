"""Section 06. One move into the puddle and its reflection."""
from .chorus import *
from .projector import Projector,face,start

class Pickup(Projector):
    advance=86
    @staticmethod
    def film_stock(shader):
        # Omit the two satellite splashes and optical-track flare. Only the
        # forward step cues the widening groove in this edit.
        return shader.replace('#version 430', '#version 430\n#define SINGLE_TOUCH')
    film_end=81.811
    clock=np.array([
        [start,0.,1.],[73.650,.431,.532],[74.514,.812,.317],
        [75.412,1.061,.326],[76.227,1.375,.497],[77.388,2.09,.435],
        [78.689,2.521,.51],[80.037,3.46,.346],[81.067,3.617,.066],
        [81.829,3.653,.053],[84.403,4.36,.551],[85.292,5.043,.71],
        [86.121,5.717,.418],[87.128,5.955,.205],[88.885,6.43,.357],
        [89.614,6.748,.56],[5419/60,7.097,.443]])
    def __init__(self,a,base):
        super().__init__(a,base)
        self.program['signalTrack']=7
        self.program['recordLabel']=12
        # A custom illustrated centre label, set as part of the record.
        plate=Image.new('RGB',(1024,1024),(207,64,26))
        d=ImageDraw.Draw(plate)
        pale=(255,217,149);red=(111,34,13)
        for r,w,col in [(471,4,pale),(457,2,pale),(442,2,red),(150,3,red),(146,1,pale)]:
            d.ellipse((512-r,512-r,512+r,512+r),outline=col,width=w)
        for i in range(140):
            ang=i*math.tau/140
            cs,sn=math.cos(ang),math.sin(ang)
            dist=422 if i%5 else 401
            d.line((512+dist*cs,512+dist*sn,512+435*cs,512+435*sn),pale,3)
        def line(txt,x,y,f,sz,ink=pale):
            d.text((x,y),txt,font=face(f,sz),fill=ink,anchor='mm')
        line('东 京 雨 夜',512,244,'headline',92)
        line('T O K Y O     R A I N',512,342,'figures',35)
        line('A',224,507,'contrast',113)
        line('33 ⅓',790,497,'grotesk',51)
        line('RPM',790,557,'figures',34)
        for i in range(12):
            pts=[]
            for x in range(240,785,2):
                y=725+8*i+(8+12*math.cos(x*.033))*math.cos(x*.02+i*.36)
                pts.append((x,y))
            d.line(pts,pale,width=3)
        line('0 3    /    2 1',512,861,'figures',32)
        self.label=a.ctx.texture(plate.size,3,plate.tobytes())
        self.label.build_mipmaps();self.label.anisotropy=8.
    def render(self,vertices):
        self.label.use(12)
        super().render(vertices)

def reading(a,t):
    f=1.-ease(75.961,76.608,t)
    a.words('AI',94,209,122,73.103,t,P,'en',f,-2.,.265,.075,24)
    a.words('从哪里',255,217,84,73.241,t,P,'headline',f,4.1,.281,.054,23)
    a.words('学会说话？',91,375,111,73.424,t,EM,'lead',f,-1.6,.26,.044,26)
    k=ease(73.801,74.405,t)
    a.line(103,483,104+446*k,483,GOLD,1.4,.44*k*f)
    a.words('从我们写下的文字里。',101,560,46,73.989,t,P,'grotesk',f,1.2,.221,.033,12)
    h=ease(74.36,74.655,t)*(1.-ease(76.213,76.573,t))
    a.text('公开文本有效存量约',102,696,30,GOLD,'grotesk',alpha=h,track=1.67)
    a.text('300',100,775,74,P,'contrast',alpha=h,track=1.)
    a.text('万亿词元',268,786,39,P,'grotesk',alpha=h,track=1.87)
    a.text('Epoch AI',102,854,26,GOLD,'it',alpha=h)
    a.text('2024 年估算',222,854,23,GOLD,'grotesk',alpha=h,track=1.13)

def music(a,t):
    f=1.-ease(84.412,85.019,t)
    a.words('Suno',91,309,177,81.373,t,P,'en',f,-5.04,.329,.061,29)
    a.words('v3',527,346,93,81.663,t,GOLD,'it',f,1.13,.294,.041,24)
    a.words('从文字生成歌曲',101,488,54,81.776,t,P,'headline',f,2.08,.277,.044)
    g=ease(82.033,82.424,t)*f
    a.line(104,582,104+413*g,582,GOLD,1.37,g*.55)
    a.text('2',98,702+26*(1-g),143,EM,'contrast',alpha=g)
    a.text('分钟',205,734,46,GOLD,'grotesk',alpha=g,track=1.8)
    a.text('含人声和伴奏',104,823,35,P,'grotesk',alpha=f*ease(82.323,82.681,t),track=2.1)

class Pressing(Rain):
    cuts=[4385,4643,4902,5118,5419]
    date_track=[(2581,20231207),(2620,20231200),(2724,20240215),(2812,20240321),(2916,20240513),(3052,20240912)]
    dates=[(4385,2597),(4567,2701),(4606,2724),(4847,2789),(4886,2812),(5079,2893),(5118,2916),(5419,3027)]
    def material(self,kind):return code('grooves.glsl')
    def program(self,kind):
        if kind not in self.nodes:
            self.nodes[kind]=Pickup(self,Reel.program(self,kind))
        return self.nodes[kind]
    def samples(self,i):
        if 4784<=i<4902 or 5063<=i<5134 or i>=5370:return 13
        return 10 if i<4643 or i>=4902 else 8
    def title(a,t):
        if t<76.659:reading(a,t)
        if 76.528<t<79.504:lettering(a,t+1.43712)
        if 81.295<t<85.03:music(a,t)
        if t>=85.287:lettering(a,t-.662*(1.-ease(85.292,86.877,t)))
