"""The recording booth, its patch panel and the single connector."""
from math import pi
import numpy as np
from scenes.house import reveal
from scenes.ports import bank
from scenes.reels import vec,ease,GRID
from .screen import PAPER,BRASS,ASH,SIGNAL,expo,snap


def recording(a,t):
    f=1.-snap(106.86,107.32,t)
    if f<=0:return
    reveal(a,'Suno v4',92,207,161,103.176,t,PAPER,'contrast',f,.317,24.,-4.)
    reveal(a,'一段哼唱，',103,342,20,103.471,t,BRASS,'body500',f,.284,16.,1.45)
    reveal(a,'生成完整乐曲',96,451,97,104.222,t,PAPER,'lead',f,.293,16.,-3.)
    if t<103.574:return
    # Keep the four drawn traces phase-locked to the live meter bank.
    # Densities are instrument envelopes. They share one moving cursor.
    music=a.journal.music
    clock=np.clip((t-101.)*60,0.,len(music)-1.001)
    row=int(clock)
    spectrum=music[row]+(music[row+1]-music[row])*(clock-row)
    beat=(t-GRID['bar0'])/GRID['beat']
    cursor=(beat*.25)%1.
    x0=178.
    width=452.
    carrier=expo(103.585,104.112,t)
    guide=x0+width*cursor
    bottom=567.
    u=np.linspace(0,1,380)
    level=np.arange(17)
    xx=x0+width*level/16.
    a.lines(vec(xx,550),vec(xx,546-6*(level%4==0)),BRASS,.88,f*.71*carrier)
    a.line(x0,550,x0+width*carrier,550,BRASS,.86,f*.54*carrier)
    for j,(lo,name,band) in enumerate(((103.582,'人声',13),(104.321,'鼓',1),
                                       (104.67,'贝斯',5),(105.015,'吉他',19))):
        h=expo(lo,lo+.43,t)
        if not h:continue
        tone=BRASS if j else PAPER
        y=598.+65.*j
        k=h*f
        a.text(name,103,y,18,tone,'body500',alpha=k,track=.87)
        x=x0+width*u*h
        z=(x-x0)/width
        phase=4*z+beat
        if j==0:
            signal=np.sin(10*6.283*z+2.95*np.sin(13.*z+.64*beat)+1.2*beat)
            signal*=.59+.41*np.cos(19.*z+beat)
        elif j==1:
            signal=1.28*np.exp(-6.7*(phase%1.))*np.sin(phase*74)
        elif j==2:
            signal=.81*np.sin(12.57*phase)*(.74+.26*np.cos(6.28*z+beat))
        else:
            signal=np.cos(43.*phase)*np.cos(11.*phase)*np.exp(-1.3*((phase*2.)%1.))
        wave=signal*(14.9+8.7*spectrum[band])
        a.line(x0,y,x[-1],y,BRASS,.84,k*.38)
        a.path(vec(x,y+wave),tone,1.09,k)
        # A short trail shows the selected part of each oscillation.
        hit=np.exp(-((z[:-1]-cursor+.052)/.081)**2)
        a.path(vec(x,y+wave),SIGNAL,1.23,k*hit)
        p=np.arange(0,len(x),4)
        a.lines(vec(x[p],y),vec(x[p],y+wave[p]),tone,.82,k*.32*h)
        bottom=y+24
    lit=f*carrier*np.sin(pi*cursor)**.46
    a.line(guide,542,guide,bottom,SIGNAL,.91,lit*.83)
    a.disc(guide,550,3.1,SIGNAL,lit)
    a.flare(guide,550,71,SIGNAL,.36*lit)


def connection(a,t):
    if t<112.35:bank(a,t)
    f=1-snap(109.286,109.63,t)
    if f:
        # The first line sits on the upper bus. Its lead continues to
        # the actual socket on the left edge of the tangle.
        reveal(a,'每个应用',104,300,20,107.371,t,BRASS,'headline',f,.263,12.,1.44)
        k=expo(107.46,107.947,t)*f
        a.line(214,300,214+362*k,300,BRASS,.93,k*.64)
        a.line(576,300,614,315,BRASS,.93,k*expo(107.781,108.024,t))
        a.disc(614,315,2.8,BRASS,k*expo(107.781,108.024,t))
        reveal(a,'单独适配',92,445,130,107.531,t,PAPER,'lead',f,.286,14.,-5.)
        reveal(a,'各类工具',94,594,128,107.724,t,SIGNAL,'lead',f,.286,14.,-4.)
    b=1.-snap(111.962,112.307,t)
    if b:
        reveal(a,'MCP',91,330,199,109.552,t,PAPER,'contrast',b,.307,19.,-5.)
        reveal(a,'模型与外部世界',104,463,20,109.846,t,BRASS,'headline',b,.284,13.,1.2)
        h=expo(109.962,110.71,t)
        g=b*ease(109.962,110.103,t)
        tip=295.+348*h
        a.line(295,462,tip,462,BRASS,.96,g*.75)
        a.disc(tip,462,3.22,SIGNAL,g)
        a.flare(tip,462,66,SIGNAL,g*.4)
        reveal(a,'统一接口',94,609,122,110.294,t,SIGNAL,'lead',b,.249,16.,-3.65)


def patch_title(a,t):
    if t<107.32:recording(a,t)
    if t>107.36:connection(a,t)
