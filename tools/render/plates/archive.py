"""Press titles in the margin of the historic plates, following the NYT quotation."""
from scenes.opening import Journal
from scenes.prelude import DARK, P, EM, GOLD, V, ease, fade


class ArchiveLabels:
    def text(self,s,x,y,size,c=P,f='sc',*args,**kw):
        # The question and its printed source straddle a protected cut. Keep
        # their original ink and letter spacing, including during development.
        if size==67 and s in ('感','知','机'):
            size=157
            x=93+150*'感知机'.index(s)
            c=P
        elif s=='Perceptron':
            size,f,y,c=19,'mono',626,GOLD
            k=kw.get('alpha',1.)
            self.line(254,y,254+282*k,y,GOLD,.94,.73*k)
        return super().text(s,x,y,size,c,f,*args,**kw)

    def label(self,title,sub,start,end,t,y=348,size=133,lit=False,face='display',track=-3):
        if not start<t<end:
            return
        color,accent=(DARK,V) if lit else (P,GOLD)
        duration=end-start
        move=min(.255,duration*.228)
        speed=min(.044,.195*duration/len(title))
        off=ease(end-.178,end,t)
        glyphs=self.layout(title,face,224)[0]
        x=93.
        for j,(ch,glyph) in enumerate(zip(title,glyphs)):
            step=ease(start+speed*j,start+speed*j+move,t)
            self.text(ch,x+5*(1-step),y+23*(1-step)-9*off,size,color,face,alpha=step*(1-off))
            x+=glyph[0]*size+track
        show=ease(start+move*.4,start+move*1.5,t)*(1-off)
        ly=y+size*.59+42+8*(1.-show)
        if sub=='能否划分两类点？':
            # This is the question itself, not a bibliographic note.
            self.text(sub,97,ly+12,67,accent,'headline',alpha=show,track=-1.6)
            return
        length=self.text(sub,100,ly,20,accent,'mono' if sub.isascii() else 'grotesk',
                         alpha=show,track=1.6)
        self.line(128+length,ly,128+length+147*show,ly,accent,.94,.71*show)

    def title(self,t):
        if t<8.30:
            Journal.title(self,t)
        if self.kind=='intro':
            return
        # The first question gives up exactly its own lower margin to XOR.
        self.label('一条直线，','能否划分两类点？',6.96,9.89,t,
                   361+94*(1-ease(7.94,8.58,t)),139,True,track=-6)
        if 8.03<t<9.858:
            k=fade(t,8.03,9.85)
            self.text('异或难题',101,627,20,DARK,'grotesk',alpha=k,track=2.1)
            self.text('XOR',92,741,153,V,'en',alpha=k,track=-2.4)
        self.label('寒冬','AI Winter',9.985,12.611,t)
        self.label('反向传播','误差沿网络逐层回传',12.605,14.134,t,335,141,track=-4.2)
        self.label('卷积神经网络','识别手写数字',14.147,15.473,t,320,97,True,track=-2.7)
        self.label('深蓝','Deep Blue',15.60,17.05,t,303,139)
        if 15.66<t<17.06:
            k=fade(t,15.69,17.033)
            self.text('战胜卡斯帕罗夫',100,553,20,P,'grotesk',alpha=k,track=1.75)
            self.text('3½  ∶  2½',95,639,99,GOLD,'en',alpha=k,mw=304)
        self.label('ImageNet','百万级图像语义标注',17.06,18.477,t,
                   314,122,False,'en',-2.8)
        self.label('AlexNet','从轮廓到物体',18.48,19.874,t,314,146,False,'en',-3.4)
        if 18.73<t<19.665:
            k=fade(t,18.73,19.665,.185,.166)
            y=652+56*ease(18.45,18.91,t)
            self.line(1208,y-41,1208,y-14,GOLD,1.,k)
            self.rect(1208,y,88,32,DARK,.91*k)
            self.line(1164,y-16,1252,y-16,GOLD,1.,k)
            self.text('山峰',1208,y,19,P,'grotesk',.5,k,2.)
        if 19.775<t<22.932:
            clear=1.-ease(22.575,22.919,t)
            k=ease(19.776,19.978,t)*clear
            self.text('AlphaGo',91,231+18*(1.-k),147,P,'en',alpha=k,track=-3.8)
            self.text('对弈李世石',102,357,20,GOLD,'grotesk',alpha=k,track=2.)
            show=ease(21.025,21.307,t)*clear
            self.line(102,423,102+296*show,423,GOLD,.94,.8*show)
            self.text('第',103,518,20,P,'grotesk',alpha=show)
            width=self.text('37',140,568+25*(1.-show),189,EM,'mono',alpha=show,track=-12)
            self.text('手',153+width,628,20,P,'grotesk',alpha=show)
            self.text('五路肩冲',103,716,20,P,'grotesk',
                      alpha=fade(t,21.316,22.867),track=2.)
        if t>23.0:
            self.future(t)
