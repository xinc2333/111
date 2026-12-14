"""Sound synthesis and transitions at the harbour."""
from .tide import *

import sys,shutil

def stems(a,s):
    g=1.-ease(106.86,107.32,s)
    reveal(a,'Suno v4',93,236,139,103.176,s,P,'en',g,.317,24.,-3.)
    reveal(a,'一段哼唱，',102,408,57,103.471,s,P,'body500',g,.284,16.,1.45)
    reveal(a,'生成完整乐曲',98,516,63,104.222,s,EM,'body700',g,.293,16.,.91)
    if s<103.574 or g<=0:return
    # A hummed contour acquires a beat, a bass line and strummed chords.
    x=np.arange(198)/197.
    u=x+s*.176
    y=657.-41*ease(104.125,104.724,s)
    for j,(lo,title) in enumerate([(103.582,'人声'),(104.321,'鼓'),(104.67,'贝斯'),(105.015,'吉他')]):
        h=ease(lo,lo+.382,s)
        if not h:continue
        w=x*h
        beat=math.tau*(s-103.265)/.35928
        tone=GOLD if j else P
        if j==0:
            data=12*np.sin(41*u+2.9*np.sin(11*u))*(.86+.407*np.cos(21*u))
        elif j==1:
            data=21*np.exp(-7*np.mod(5*u,1))*np.cos(217*u)
        elif j==2:
            data=11*np.sin(56*u)*(.62+.34*np.sin(33*u))
        else:data=12*np.cos(136*u)*np.cos(35*u)*np.exp(-1.6*np.mod(7*u,1))
        amp=a.journal.music[min(len(a.journal.music)-1,round((s-101.)*60)),[13,1,5,19][j]]
        yy=y+58*j
        a.text(title,103,yy,26,tone,'body400',alpha=h*g)
        a.line(198,yy,198+405*h,yy,tone,1.2,g*.36*h)
        a.path(vec(198+w*405,yy+data*(.76+.42*amp)),tone,2.44,g*h)
        a.disc(198+405*h,yy,3.6+amp*1.3,EM,h*g)
        a.flare(198+405*h,yy,54,EM,amp*.58*h*g)

class TideDesk(Booth):
    def __init__(self,a,base):
        super().__init__(a,base)
        self.field=sampler(a.ctx)
        self.program['whaleField']=14
    def render(self,vertices):
        self.field.use(14)
        self.program['crestPose']=posture(self.a.t)
        super().render(vertices)

class Harbour(Session):
    dates=Session.dates[:-1]+[(6768,AT[52]-23),(6799,AT[52])]
    def title(self,s):
        if s<103.15:super().title(s)
        if 103.15<s<107.46:stems(self,s)
        if s>107.36:join_tools(self,s,False)
        breakwater(self,s)
    def material(self,k):
        return '#define TIDE 1\n'+code('tide.glsl')+super().material(k)
    def program(self,k):
        if k not in self.nodes:self.nodes[k]=TideDesk(self,Reel.program(self,k))
        return self.nodes[k]
