"""The first chorus, shots 43–46."""
from .record import Pressing,Pickup
from .chorus import *
from .projector import Projector,start,path_time

def stations():
    # Ten linked circular corridors. The final gate opens towards the page.
    turns=np.array([2.87,-3.79,-1.67,3.75,2.18,-3.48,1.72,-2.96,1.9,-2.3])
    lengths=np.abs(turns)*(55.75+np.arange(10)*27.5)+27.5
    parts=lengths/lengths.sum()
    angles=np.r_[0.,turns.cumsum()]-turns.sum()-2.661
    return np.stack([angles,np.r_[turns,0.],np.r_[0.,parts.cumsum()],np.r_[parts,0.]],axis=1).astype('f')

class Passage(Projector):
    advance=86
    film_end=81.082
    wave_end=86.282
    film_stock=staticmethod(Pickup.film_stock)
    clock=np.array([
        [start,0.,1.],[73.650,.431,.532],[74.514,.812,.317],
        [75.412,1.061,.326],[76.227,1.375,.497],[77.388,2.09,.435],
        [78.689,2.521,.51],[80.037,3.46,.346],[81.083,3.618,.066],
        [81.700,5.04,.812],[82.594,5.69,.42],[83.15,5.917,.26],
        [84.574,6.317,.173],[86.32,6.486,.035],[89.361,6.834,.283],
        [89.997,7.021,.15],[5419/60,7.097,.443]])
    @staticmethod
    def voice_time(s):
        return s+3.952-.76*(1.-ease(81.54,82.947,s))
    def __init__(self,a,base):
        super().__init__(a,base)
        self.program['signalTrack']=7
        self.program['gates'].write(stations().tobytes())
    def render(self,vertices):
        # The exit and the nib live in successive depth passes. Project the
        # actual pen pose into the final pass instead of faking its trajectory.
        u=path_time(self.a.t,self.clock)
        offset=1.-ease(6.79,7.124,u)
        self.program['nibTip']=(885.+647.*offset,271.-158.*offset)
        super().render(vertices)

def text_corpus(a,t):
    f=1.-ease(76.019,76.566,t)
    a.words('人类公开书写的',101,192,20,73.091,t,P,'headline',f,1.86,.282,.031,17)
    a.words('文本',94,357,195,73.407,t,EM,'lead',f,2.,.254,.079,24)
    a.text('，',488,388,119,EM,'headline',alpha=f*ease(73.661,73.901,t))
    a.words('正汇入训练语料',101,521,20,73.819,t,P,'grotesk',f,2.84,.243,.031,12)
    h=ease(74.387,74.682,t)*(1.-ease(76.213,76.573,t))
    a.line(102,632,102+492*ease(74.207,74.605,t),632,GOLD,.96,.51*f)
    a.text('人类公开文本有效存量约',102,674,18,P,'grotesk',alpha=h,track=1.2)
    a.text('300',97,763,122,EM,'mono',alpha=h,track=1.)
    a.text('万亿词元',345,787,20,P,'headline',alpha=h,track=1.87)
    a.text('Epoch AI',102,854,18,GOLD,'mono',alpha=h)
    a.text('2024 年估算',221,854,18,GOLD,'grotesk',alpha=h,track=1.13)

def cinema(a,t):
    f=1.-ease(78.68,79.4,t)
    x=99-74*(1.-f)
    logo(a,'sora',x,192,76,ease(76.577,77.012,t)*f)
    a.words('Sora',x-7,377,207,76.709,t,P,'en',f,-6.08,.42,.066,33)
    a.words('物理世界模拟器',x+3,563,20,77.104,t,P,'headline',f,2.96,.296,.043)
    g=ease(77.398,77.815,t)
    a.line(x+5,635,x+5+337*g,635,GOLD,1.,.537*g*f)
    a.text('最长',x+4,719,20,GOLD,'grotesk',alpha=f*g,track=1.66)
    a.text('60',x+67,709,115,EM,'contrast',alpha=f*g,track=.7)
    a.text('秒',x+204,720,20,GOLD,'grotesk',alpha=f*g)

def voice(a,t):
    f=1.-ease(85.239,85.916,t)
    a.words('GPT-4o',88,257,162,81.704,t,P,'en',f,-3.1,.35,.047,26)
    a.words('端到端实时视听',101,381,20,82.052,t,GOLD,'grotesk',f,3.38,.304,.041)
    a.text('语音平均响应时间',101,787,19,P,'grotesk',alpha=f*ease(82.308,82.687,t),track=1.92)
    # The distance between the stops is read in 20 ms divisions. Follow
    # the pickup's moving origin until its baseline comes to rest.
    span=ease(81.657,82.413,t)
    base=477.-15.*ease(81.7,82.147,t)
    hold=f*ease(81.652,81.908,t)*(1.-ease(84.789,85.209,t))
    travel=ease(83.176,83.496,t)
    for j in range(17):
        x=105+29*j
        length=19 if not j%4 else 34
        k=hold*ease((j-1.)/17,(j+1.)/17,span)
        a.line(x,base+length+16,x,base+16,P if j%4 else GOLD,.84 if j%4 else 1.06,k*.74)
    end=105+464*travel
    a.line(105,base+16,end,base+16,GOLD,1.,hold)
    a.disc(end,base+16,4.3,EM,hold)
    n=ease(83.176,83.496,t)
    count=round(320.*min(1.,max(.0,(a.frame_no/60.-83.176)/.320)))
    tint=tuple(np.array(GOLD)*(1-n)+np.array(EM)*n)
    lit=f*ease(83.176,83.238,t)
    a.text(str(count),404,623,167,tint,'contrast',1,lit,-3.1,mw=325)
    a.text('ms',433,670,20,tint,'mono',alpha=lit)
    if 83.176<t<84.15:
        a.ring(1280,462,348.,GOLD,1.,1.-ease(83.497,84.15,t),arc=n*math.tau,start=-pi*.5)
        a.flare(1280+348*sin(n*math.tau),462-348*cos(n*math.tau),116,P,.96*(1.-ease(83.497,83.966,t)))

def reflection(a,t):
    f=1.-ease(89.342,90.021,t)
    a.words('OpenAI',94,173,85,85.867,t,P,'en',f,-2.7,.317,.048,21)
    a.words('o1',87,343,216,86.082,t,EM,'headline',f,-7.4,.323,.08,29)
    a.words('先推理，再作答',101,509,20,86.309,t,P,'headline',f,2.24,.326,.051,18)
    h=ease(86.576,86.977,t)*f
    if h<=0:return
    a.line(105,622,105+442*h,622,GOLD,.95,h*.574)
    # Compressed example of a single UI session. This is not a benchmark.
    frac=min(1.,max(.0,(a.frame_no/60.-86.21)/(88.416-86.21)))
    count=int(12*(frac-.065*sin(math.tau*frac))+.00001)
    done=ease(88.417,88.552,t)
    a.text('思考中',104,741,20,GOLD,'grotesk',alpha=h*(1.-ease(88.298,88.424,t)),track=2.14)
    a.text('已思考',104,741,20,P,'grotesk',alpha=h*done,track=2.14)
    a.text(str(count),301,723,146,EM,'contrast',.5,h,track=-1.1)
    a.text('秒',427,741,20,P,'grotesk',alpha=h)
    a.line(510,730,524,744,GOLD,1.06,h*done)
    a.line(524,744,538,730,GOLD,1.06,h*done)

class Thought(Pressing):
    cuts=[4385,4643,4902,5161,5419]
    date_track=[(2581,20231207),(2620,20231200),(2724,20240215),(2916,20240513),(3052,20240912),(3174,20241008)]
    dates=[(4385,2597),(4567,2701),(4606,2724),(4856,2893),(4902,2916),(5113,3029),(5161,3052),(5419,3080)]
    def program(self,kind):
        if kind not in self.nodes:self.nodes[kind]=Passage(self,Reel.program(self,kind))
        return self.nodes[kind]
    def material(self,kind):return code('afterimage.glsl')
    def samples(self,i):
        if 4784<=i<4918 or 5113<=i<5180 or i>=5351:return 14
        return 10 if i<4643 or i>=4902 else 8
    def title(a,t):
        if t<76.66:text_corpus(a,t)
        if 76.534<t<79.5:cinema(a,t)
        if 81.696<t<85.932:voice(a,t)
        if 85.842<t<90.048:reflection(a,t)
