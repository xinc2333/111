"""Show the seemingly spontaneous answer before revealing the missing hint."""
from .reels import *
black=(.074,.061,.053)
red=(.691,.173,.069)
rust=(.49,.137,.066)
def newspaper(a,t):
    # Reconstructed print clipping. The English line is the published headline.
    a.rect(960,540,1920,1080,(.998,.987,.964))
    a.line(79,64,1841,64,black,6)
    a.line(79,80,1841,80,black,1.7)
    a.text('TechCrunch',83,159,69,black,'lead',track=-2.)
    a.text('7 DECEMBER 2023',1839,161,43,black,'figures',1,track=3.)
    a.line(80,234,1840,234,black,2.7)
    a.text('Gemini',116,397,179,black,'roman',track=-5.)
    a.text('演示遭质疑',812,397,155,red,'display',track=5.,mw=989)
    a.text('Google’s best Gemini demo was faked',960,600,88,black,'italic',.5,track=2.3,mw=1692)
    a.line(91,727,1829,727,black,2.1)
    a.text('谷歌回应',113,854,62,rust,'lead',track=3.)
    a.line(446,791,446,921,red,3.)
    a.text('回答来自模型，演示并非实时。',504,851,73,black,'grotesk',track=3.8,mw=1321)
    a.line(79,991,1841,991,black,1.7)
    a.line(79,1008,1841,1008,black,5.7)

def titles(a,t):
    if t<62.54 or t>=70.335:return
    f=fade(t,62.824,63.498,.173,.228)
    if f:
        a.text('Google  DeepMind',960,738,39,P,'grotesk',.5,f,3.8)
    f=fade(t,63.393,67.265,.378,.298)
    if f:
        a.words('原生多模态',106,443,42,63.626,t,P,'grotesk',f,4.7,.218,.021)
        a.text('Ultra    Pro    Nano',108,516,33,GOLD,'italic',alpha=f*ease(63.906,64.253,t),track=2.05)
        a.line(106,591,106+487*ease(63.834,64.417,t),591,GOLD,1.61,.501*f)
        a.text('发布演示',108,112,31,GOLD,'grotesk',alpha=f,track=4.)
        a.text('02′45″',316,111,27,P,'figures',alpha=.774*f,track=1.)
        a.disc(274,111,3.6,EM,f)
        a.words('我知道了！',104,679,48,65.187,t,P,'grotesk',f,2.,.174,.038)
        a.words('你在玩猜拳！',102,789,72,65.569,t,GOLD,'display',f,.7,.206,.063,24)
    f=fade(t,67.426,70.216,.352,.288)
    if f:
        a.words('实为非实时剪辑',100,661,66,67.48,t,P,'display',f,.7,.271,.029,22)
        a.text('三张静帧 ＋ 文字提示',102,792,43,GOLD,'grotesk',alpha=f*ease(67.714,68.117,t),track=1.04)
        a.line(632,630,632,630+216*ease(67.67,68.146,t),GOLD,1.6,f*.627)
        a.words('你觉得我在做什么？',712,670,46,67.792,t,P,'grotesk',f,1.7,.212,.024)
        g=ease(68.302,68.728,t)
        a.rect(696+504*g,792,1008*g,109,EM,f*g,5)
        # Fully typeset at F4133. Hold the whole line until the clipping
        # starts turning in at F4192, a 59-frame reading window.
        a.words('隐去的提示词：“这是个游戏。”',735,790,62,68.445,t,black,'lead',f,1.04,.163,.019,2)
        for j in range(3):
            alpha=f*ease(67.939+.062*j,68.173+.062*j,t)*(1-ease(69.741,69.981,t))
            a.text('0'+str(j+1),960+395*(j-1),81+13*abs(j-1),23,P,'figures',.5,alpha)
