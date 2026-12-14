"""Engraving on the left leaf of the scorebook and on the studio glass."""
import numpy as np
from scenes.house import reveal
from scenes.penmanship import INK,SEPIA
from scenes.reels import vec,ease
from .screen import expo,BRASS,ASH,SIGNAL,PAPER


def scale(a,x,y,w,value,opacity,base,stroke,spacing=5.25):
    """Calibrated to 0–100 %. Clip both ends of each diagonal to the ink."""
    if opacity<=0:return
    tip=x+w*value
    ticks=np.arange(21)
    xx=x+w*ticks/20.
    a.line(x,y,x+w,y,base,.88,opacity*.58)
    a.lines(vec(xx,y),vec(xx,y+4+5*(ticks%5==0)),base,.82,opacity*.71)
    if value<=0:return
    xx=np.arange(x-10.,tip,spacing)
    a.lines(vec(np.maximum(xx,x),y-np.maximum(x-xx,0.)),
            vec(np.minimum(xx+10.,tip),y-10.+np.maximum(0.,xx+10.-tip)),stroke,.84,opacity*.62)
    a.line(x,y-10,tip,y-10,stroke,1.04,opacity)
    a.disc(tip,y-10,3.23,stroke,opacity)


def exam(a,t):
    f=1.-ease(95.474,95.892,t)
    reveal(a,'AIME',90,191,177,90.506,t,INK,'contrast',f,.33,20.,-4.)
    reveal(a,'2024 数学竞赛',101,319,20,90.786,t,INK,'body500',f,.27,14.,.93)
    reveal(a,'平均解题正确率',558,319,18,91.061,t,SEPIA,'body500',f,align=1)
    for j,(name,n,lo) in enumerate([('GPT-4o',12,91.262),('o1 单次作答',74,91.961),('o1 共识投票',83,92.844)]):
        y=426+142*j
        k=expo(lo,lo+.52,t)
        b=f*ease(lo,lo+.226,t)
        if b<=0:continue
        tone=(SEPIA,INK,(.706,.205,.043))[j]
        a.text(name,102,y,20,INK,'headline',alpha=b,track=.44)
        a.text(str(n)+'%',558,y-8+14*(1-k),101,tone,'headline',1,b,-2.)
        scale(a,102,y+63,456,k*n/100.,b,SEPIA,tone)
    a.text('OpenAI 研究版 o1，64 次作答取众数',101,851,18,SEPIA,'body500',
           alpha=f*ease(93.326,93.65,t),mw=475)


def operation(a,t):
    f=1-ease(102.567,102.96,t)
    terra=tuple(v/255 for v in bytes.fromhex('d97757'))
    a.image('claude',141,160,78,78,terra,f*ease(98.89,99.187,t))
    reveal(a,'Computer',96,292,98,98.958,t,PAPER,'contrast',f,.305,19.,-3.,395)
    reveal(a,'Use',96,396,100,99.052,t,PAPER,'contrast',f,.305,19.,-2.)
    reveal(a,'Claude 自主操作计算机',102,487,20,99.312,t,PAPER,'body500',f,.286,14.,.56,394)
    reveal(a,'OSWorld 任务成功率',102,581,18,99.884,t,BRASS,'body500',f)
    for j,(limit,pct,lo) in enumerate([('上限 15 步',14.9,100.084),('上限 50 步',22.,100.502)]):
        k=f*ease(lo,lo+.235,t)
        if k:
            y=659+145*j
            tone=PAPER if not j else SIGNAL
            a.text(limit,102,y,18,ASH,'body500',alpha=k)
            a.text(f'{pct:.1f}%',485,y-10+8*(1.-k),94,tone,'contrast',1,k,-1.6,mw=262)
            scale(a,102,y+62,383,pct*.01*expo(lo,lo+.423,t),k,BRASS,tone)
