from .opening import CMD, TRACK
from .console_09 import *
RUST=(.72,.202,.043)
PEN=(.093,.081,.064)
SLATE=(.191,.279,.333)
def scores(a,s,gold):
    accent=RUST if gold else SLATE
    a.line(220,286,1700,286,PEN,3.2,.8)
    a.line(220,297,1700,297,PEN,1.37,.79)
    a.text('IMO',223,215,99,PEN,'en',track=-3.)
    a.text('国际数学奥林匹克',503,223,57,PEN,'body700',track=2.3)
    a.text('2025' if gold else '2024',1697,221,82,accent,'body700',1,track=1.4)
    if not gold:a.text('回顾',1450,237,31,accent,'body500',1,track=3.)
    if gold:
        logo(a,'gemini',235,379,235,1.)
        a.text('Deep Think',499,383,52,PEN,'body700')
        a.text('研究版',813,387,30,PEN,'body500')
    else:
        a.text('AlphaProof + AlphaGeometry 2',231,378,47,PEN,'body500',mw=845)
    lo=152.461 if gold else 149.128
    times=[lo+i*(.404 if gold else .346) for i in range(4)]
    if gold:times.append(154.598)
    total=0
    for j in range(6):
        x=287+j*127
        y=754
        f=ease(times[j],times[j]+.207,s) if j<len(times) else 0.
        a.rect(x,y,107,94,accent,.729,6)
        a.rect(x,y,102,89,PAPER,.965,4)
        if f:
            a.rect(x,y,103,89,accent,f,5)
            a.text('7',x,y-18*(1-f),58,P,'body700',.5,f)
            if f>.5:total+=7
        else:a.line(x-12,y,x+12,y,accent,2,.5)
    a.text(str(total),233,556,176,accent,'body700',track=-6.)
    a.text('/ 42',478,584,79,PEN,'body500')
    f=ease(times[-1]+.13,times[-1]+.41,s)
    a.line(234,665,983,665,accent,2,.585)
    a.text('6 题解出 5 题' if gold else '6 题解出 4 题',680,508,42,PEN,'body500',alpha=f)
    a.text('达到金牌线' if gold else '银牌水平',678,596,60,accent,'body700',alpha=f)

def evolve(a,s):
    k=1.-ease(142.956,143.396,s)
    reveal(a,'AlphaEvolve',89,241,98,139.109,s,P,'en',k,.28,26,-3.,593.)
    reveal(a,'4 × 4 复数矩阵相乘',99,387,50,139.349,s,P,'body500',k)
    reveal(a,'乘法次数',100,548,64,139.632,s,GOLD,'body500',k)
    reveal(a,'打破 56 年纪录',98,730,61,141.786,s,EM,'body700',k)
    for x,n,title,col,lo in [(962,49,'1969',P,139.803),(1578,48,'2025',FOAM,141.659)]:
        h=k*ease(lo,lo+.283,s)
        a.text(title,x,85,34,col,'body500',.5,h,3.)
        a.text(str(n),x,787-13*(1-h),136,col,'body700',.5,h,-4.)
    g=k*ease(141.48,141.983,s)
    if g:
        a.line(1122,801,1402,801,EM,5.,g)
        a.path(vec([1371,1404,1371],[779,801,823]),EM,5.,g)
@lru_cache(1)
def pulses():
    track=sp.check_output(CMD+['-ss','142','-t','7','-i',TRACK,'-vn','-ac','1','-ar','44100','-f','f32le','-'])
    a=np.frombuffer(track,'<f4')
    return a
def veo(a,s):
    end=1.-ease(146.713,147.222,s)
    reveal(a,'Veo 3',100,267,162,143.399,s,P,'en',end,.34,44,-4.3)
    reveal(a,'画面与声音',106,445,68,143.737,s,P,'body500',end,.28,22,1.)
    reveal(a,'一起生成',100,559,79,144.024,s,EM,'body700',end,.26,18,1.6)
    h=ease(144.154,144.613,s)*end
    if h<=0:return
    onset=round((s-142)*44100.)
    a0=pulses()[onset-4788:onset+4788].reshape(84,-1)
    g=np.sqrt(np.mean(a0*a0,axis=1))
    x=np.arange(84)*6.7+107
    v=3+g*78*np.sin(np.arange(84)*pi/84)
    a.lines(vec(x,752-v),vec(x,752+v),GOLD,3.41,h*.86)
    k=ease(145.629,146.658,s)
    if k>0:
        angle=np.arange(180)*math.tau/179
        pulse=175.+579.*k+np.interp(angle,np.arange(84)*math.tau/83.,v)*1.38
        a.path(vec(1283+np.sin(angle)*pulse,464+np.cos(angle)*pulse),P,3.,.766*sin(pi*k))
def headlines(a,s):
    if s<143.4:evolve(a,s)
    if 143.36<s<147.501:veo(a,s)
    if s>159.112:
        k=ease(159.119,159.243,s)
        a.flare(758,707,110,EM,.54*k)
        a.rect(758,707,19,39,P,k)
