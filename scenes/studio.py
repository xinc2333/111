"""Bars 62–78."""
from .opening import CMD, TRACK
from .lab import *
from .house import House,reveal
from .penmanship import INK
from .ports import bank,dial_hands

def soundbank():
    # Per-frame RMS in 32 log-spaced bands. Padding lets the attack and
    # release of the mixer meters continue smoothly outside the live shot.
    data=sp.check_output(CMD+['-ss','101','-t','8','-i',TRACK,'-vn','-ac','1','-ar','44100','-f','f32le','-'])
    song=np.frombuffer(data,'<f4')
    win=np.hanning(4096)
    bins=np.fft.rfftfreq(4096,1/44100)
    bands=np.geomspace(47,15000,33)
    weights=np.exp(-.5*(np.log((bins[None,:]+1.)/np.sqrt(bands[1:]*bands[:-1])[:,None])/.116)**2)
    windows=np.lib.stride_tricks.sliding_window_view(song,4096)[::735]
    power=np.abs(np.fft.rfft(win*windows,axis=1))**2
    levels=np.log(1.+np.sqrt(power@weights.T))
    norm=np.maximum(.1,np.percentile(levels,97,axis=0))
    values=np.clip((levels/norm-.36)/.692,0.,1.)
    for i in range(1,len(values)):
        values[i]=np.maximum(.73*values[i]+.27*values[i-1],values[i-1]*.877)
    return values.astype('f')

def windows_clock(s):
    # Preserve the cursor's four exact landing poses. Compress dead travel.
    if s<96.073:return s,s
    press=96.073+2.*(s-96.073)
    screen=press if s<98.945 else 101.817+(s-98.945)*1.334
    return press,screen

class Booth(Bench):
    def __init__(self,a,base):
        super().__init__(a,base)
        self.lines.program['fromStudio']=1
        self.music=soundbank()
        self.meters=a.ctx.texture((32,len(self.music)),1,self.music.tobytes(),dtype='f4')
        self.meters.repeat_x=self.meters.repeat_y=False
        self.program['spectrum']=8
        self.program['analysisRows']=float(len(self.music))
    def render(self,vertices):
        a=self.a;c=a.ctx;s=a.t
        press,screen=windows_clock(s)
        self.program['edit']=(press,screen)
        self.meters.use(8)
        self.layers(a,c,s,press,screen if s<=103.30 else 108.)

def exam(a,s):
    f=1.-ease(95.474,95.892,s)
    reveal(a,'AIME',90,187,173,90.506,s,INK,'en',f,.33,20.,-2.)
    reveal(a,'2024 数学竞赛',101,304,20,90.786,s,N,'body500',f,.27,14.,.93)
    reveal(a,'平均解题正确率',102,368,18,91.061,s,SEPIA,'body400',f)
    for j,(name,n,lo) in enumerate([('GPT-4o',12,91.262),('o1 单次作答',74,91.961),('o1 共识投票',83,92.844)]):
        y=463+134*j
        k=ease(lo,lo+.39,s)
        b=f*ease(lo,lo+.226,s)
        if b<=0:continue
        color=(SEPIA,N,V)[j]
        a.text(name,102,y,20,INK,'body500',alpha=b)
        a.text(str(n)+'%',558,y-11+13*(1-k),97,color,'body700',1,b,-1.2)
        a.rect(330,y+51,456,1.,SEPIA,b*.37)
        a.rect(102+228*k*n/100,y+50,456*k*n/100,1.1,color,b,.3)
    a.text('OpenAI 研究版 o1，64 次作答取众数',101,852,18,SEPIA,'body400',alpha=f*ease(93.326,93.65,s),mw=475)

def prize(a,s):
    # Keep both citations visible. The second award fills the space below
    # the first, so the viewer never has to re-read an entirely new slide.
    g=1.-ease(98.564,98.917,s)
    reveal(a,'诺贝尔奖',96,172,143,95.867,s,N,'body700',g,.29,18.)
    for j,(lo,title,reason,names) in enumerate([
        (96.032,'物理学奖','人工神经网络',['John Hopfield  ·  Geoffrey Hinton']),
        (97.392,'化学奖','蛋白质设计与结构预测',['David Baker  ·  Demis Hassabis','John Jumper'])]):
        y=332+281*j
        k=ease(lo,lo+.225,s)*g
        if k<=0:continue
        accent=ease(97.337,97.628,s) if j else (1.-ease(97.337,97.628,s))
        color=tuple(l+(h-l)*accent for l,h in zip(N,V))
        reveal(a,title,101,y,92,lo,s,color,'body700',g,.236,12.,2.)
        reveal(a,reason,102,y+78,20,lo+.072,s,N,'body500',g,.214,9.,.96)
        for m,name in enumerate(names):
            reveal(a,name,103,y+123+34*m,18,lo+.12,s,SEPIA,'body400',g,.207,6.,width=532)
    a.line(105,543,105+457*ease(96.62,97.32,s),543,SEPIA,1.0,.52*g)
    if s>97.66:
        k=ease(97.712,98.106,s)*g
        for x,y,title,dy in [(963,794,'物理学奖',-1),(1555,128,'化学奖',1)]:
            shade=k*(1.-ease(98.559,98.764,s)) if dy>0 else k*(1.-ease(98.659,98.834,s))
            a.text(title,x,y,18,SEPIA,'body500',.5,shade,1.22)
            a.line(x,y+dy*29,x,y+dy*67,SEPIA,1.,shade)

def operation(a,s):
    f=1-ease(102.567,102.96,s)
    a.image('claude',141,160,78,78,(1.06,.438,.219),f*ease(98.89,99.187,s))
    reveal(a,'Computer',95,315,95,98.958,s,P,'en',f,.305,19.,-2.,392)
    reveal(a,'Use',95,431,95,99.052,s,P,'en',f,.305,19.,-2.)
    reveal(a,'Claude 自主操作计算机',103,536,20,99.312,s,P,'body500',f,.286,14.,.33,394)
    h=ease(99.824,100.263,s)
    a.line(103,623,103+386*h,623,GOLD,1.,.51*h*f)
    reveal(a,'OSWorld 任务成功率',103,680,19,99.884,s,GOLD,'body500',f)
    reveal(a,'14.9%',101,764,54,100.084,s,P,'body700',f)
    reveal(a,'上限 15 步',103,837,18,100.084,s,GOLD,'body500',f)
    reach=ease(100.364,100.582,s)
    x=269.+40.*reach
    a.line(269,764,x,764,GOLD,1.,reach*f)
    for d in (-1,1):a.line(x-12.,764.+d*10.,x,764,GOLD,1.,reach*f)
    reveal(a,'上限 50 步',335,837,18,100.404,s,GOLD,'body500',f)
    reveal(a,'22.0%',335,764,54,100.502,s,EM,'body700',f)

def sound(a,s):
    f=1-ease(106.892,107.445,s)
    reveal(a,'Suno v4',93,266,142,103.176,s,P,'en',f,.317,24.,-3.)
    reveal(a,'AI 音乐生成',102,415,48,103.492,s,GOLD,'body500',f,.279,12.,1.31)
    reveal(a,'一段哼唱，',102,556,54,103.962,s,P,'body500',f)
    reveal(a,'生成完整乐曲',102,659,61,104.664,s,EM,'body700',f)

def join_tools(a,s,clock=True):
    if s<112.35:bank(a,s)
    if clock and s>111.96:dial_hands(a,s)
    f=1-ease(109.339,109.686,s)
    if f:
        reveal(a,'每个应用',100,329,98,107.371,s,P,'body700',f,.286,14.,1.12)
        reveal(a,'单独适配',100,461,98,107.531,s,P,'body700',f,.286,14.,1.12)
        reveal(a,'各类工具',100,593,98,107.724,s,EM,'body700',f,.286,14.,1.12)
    b=1.-ease(111.962,112.808 if clock else 112.307,s)
    if b>0:
        reveal(a,'MCP',93,316,144,109.552,s,P,'en',b,.307,19.,-2.)
        reveal(a,'模型与外部世界',104,495,20,109.846,s,P,'body500',b,.284,13.,1.3)
        reveal(a,'统一接口',98,644,100,110.294,s,EM,'body700',b,.249,16.,1.34)

class Session(House,Study):
    cuts=[5419,5764,5937,6195,6454,6799]
    date_track=[(3052,20240912),(3174,20241008),(3215,20241009),(3308,20241022),(3401,20241119),(AT[50],20241125),(AT[52],20250120)]
    dates=[(5419,3080),(5728,3151),(5764,3174),(5823,3192),(5850,3215),(5907,3285),(5937,3308),(6164,3378),(6195,3401),(6420,AT[50]-23),(6454,AT[50]),(6799,AT[52]-24)]
    # Frame 5419 still carries the last syllable from chapter six.
    # Keep its existing glyphs until it has sung out, and dissolve the
    # ruler between chapters without a one-frame size jump.
    composing_caption=False
    def layout(self,txt,f,res):
        if self.composing_caption:return Typography.layout(self,txt,f,res)
        return super().layout(txt,f,res)
    def text(self,s,x,y,size,c=P,f='sc',align=0,alpha=1,track=0,**kw):
        if self.in_caption and self.frame_no<5446:
            blend=ease(5426,5446,self.frame_no)
            self.composing_caption=True
            try:
                result=Typography.text(self,s,x,y,size,c,f,align,alpha*(1-blend),track,**kw)
            finally:self.composing_caption=False
            if not blend:return result
            alpha*=blend
        return super().text(s,x,y,size,c,f,align,alpha,track,**kw)
    def material(self,k):
        return '#define STUDIO 1\n'+code('relay.glsl')+code('bench.glsl').split('vec3 render(vec2 p){')[0]+code('session.glsl')
    def program(self,k):
        if k not in self.nodes:self.nodes[k]=Booth(self,Reel.program(self,k))
        return self.nodes[k]
    def title(a,s):
        if s<96.26:
            exam(a,s)
            # Buy a little more time to read 204 before the circle rounds out.
            write(a,s+.152*ease(92.6,94.5,s)*(1-ease(95.108,95.635,s)))
        if 95.85<s<99.06:prize(a,s)
        if 98.886<s<102.971:operation(a,s)
        if 103.15<s<107.46:sound(a,s)
        if s>107.36:join_tools(a,s)
    def samples(self,i):
        if i<5764 or 5821<=i<=5968 or 6133<=i<6470 or i>=6713:return 14
        return 10
