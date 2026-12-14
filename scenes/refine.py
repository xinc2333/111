"""Agent workstation layouts and chapter titles."""
from .rush import *
from .console_09 import *
from .proof_09 import pulses,evolve

def texture10(c,file):
    with Image.open('assets/edition/'+file+'.png') as im:
        tx=c.texture(im.size,3,im.convert('RGB').tobytes())
    tx.repeat_x=tx.repeat_y=False
    tx.build_mipmaps()
    return tx

class Screen9(Table):
    def __init__(self,a,base):
        super().__init__(a,base)
        self.program['carshow']=12
        self.motor=texture10(a.ctx,'auto10')
    def render(self,vertices):
        self.motor.use(12)
        super().render(vertices)

def border(a,x,y,w,h,r,col,k,n=2):
    for sign in [-1,1]:
        v=x+sign*w/2
        a.line(v,y-h/2+r,v,y+h/2-r,col,n,k)
        u=y+sign*h/2
        a.line(x-w/2+r,u,x+w/2-r,u,col,n,k)
        for dx in [-1,1]:
            p=np.linspace(0,pi*.5,12)
            a.path(vec(x+dx*(w/2-r+r*np.cos(p)),y+sign*(h/2-r+r*np.sin(p))),col,n,k)

def welcome(a,s,g):
    # Carry the shell prompt into the project; no intermediate splash.
    h=ease(124.421,124.92,s)
    u=381.-69*h
    v=374.-71*h
    a.text('Claude Code',u+101,v-21,62-12*h,CHALK,'term',alpha=g)
    a.text('~/studio/rehearsal',u+104,v+43,33,DIM,'term',alpha=g)
    d=10.1-1.38*h
    for j,row in enumerate(['  ##########  ','  ##########  ','  ## #### ##  ','#### #### ####','##############','  ##########  ','  # #    # #  ','  # #    # #  ']):
        for l,p in enumerate(row):
            if p=='#':a.rect(u+(l-6.5)*d,v+(j-3.5)*d,d+.45,d+.45,(.89,.499,.351),g)
    q=618.-176.*h
    a.line(225,q-52,1710,q-52,DIM,1.75,g*.68)
    a.line(225,q+51,1710,q+51,DIM,1.75,g*.68)
    a.text('>',231,q,47,CLAY,'term',alpha=g)
    prompt='修正排练单的时间格式'
    n=a.text(prompt[:int((len(prompt)+.99)*ease(123.901,124.378,s))],285,q,47,CHALK,'body500',alpha=g)
    a.rect(298+n,q,18,44,CLAY,g*(1.-h))
    return ease(124.783,125.031,s)

def card(a,s):
    k=1.-ease(137.069,137.389,s)
    a.image('openai',157,222,103,103,P,ease(134.779,135.149,s)*k)
    reveal(a,'ChatGPT',234,219,97,134.771,s,P,'en',k,.32,18,-3)
    reveal(a,'对话式图像生成',105,345,54,134.934,s,GOLD,'body500',k)
    for j,(lo,v) in enumerate([(135.082,'将合照转为手绘风格。'),(136.404,'增添细雨。')]):
        g=ease(lo,lo+.246,s)*k
        y=498+j*111;w=(499,268)[j]
        a.rect(103+w*.5,y,w,86,P,g*.13,42)
        a.text(v,133,y,43,P,'body500',alpha=g)
    k=ease(137.483,137.795,s)*(1-ease(138.782,139.123,s))
    if k:
        a.text('ChatGPT   /   首周生成超过',761,114,51,P,'body500',.5,k,1.2)
        a.text('张图像',761,788,57,P,'body500',.5,k,5.)
        for sign in (-1,1):
            a.line(761+sign*152,790,761+sign*(152+233*k),790,GOLD,2,k*.71)

def premiere(a,s):
    end=1.-ease(146.822,147.21,s)
    f=ease(144.445,144.888,s)*end
    if f>0:
        reveal(a,'Veo 3',115,245,154,144.411,s,P,'en',end,.26,28,-4.)
        reveal(a,'这场车展',113,424,81,144.588,s,P,'body500',end,.22,15)
        reveal(a,'从未发生过。',111,545,81,144.753,s,EM,'body700',end,.22,15)
        a.text('画面、对白和环境声同步生成',117,706,38,P,'body500',alpha=f*ease(145.073,145.396,s))
        u=round((s-142)*44100)
        data=pulses()[u-4788:u+4788].reshape(84,-1)
        x=np.arange(84)*6.4+118
        v=2+np.sqrt(np.mean(data**2,axis=1))*85*np.sin(np.arange(84)*pi/84)
        a.lines(vec(x,797-v),vec(x,797+v),GOLD,3.85,f*.92)
    if 143.364<s<144.869:
        k=ease(143.364,143.648,s)*(1-ease(144.321,144.638,s))
        a.disc(143,124,12,BAD,k)
        a.text('REC',170,123,36,CHALK,'term',alpha=k)
        a.text('00:00:0%d:%02d'%divmod(max(0,round(s*60)-8603),60),1783,123,31,CHALK,'term',1,k)
        for x,d in ((92,1),(1828,-1)):
            for y,e in ((82,1),(851,-1)):
                a.path(vec([x+d*79,x,x],[y,y,y+e*56]),CHALK,3,k*.93)

class Reprise(Rush):
    date_track=[(3733,20250203),(3841,20250224),(3910,20250306),(3980,20250319),(4070,20250325),(4140,20250403),(4210,20250514),(4280,20250520),(4350,20250523),(4460,20250721),(4600,20250807)]
    dates=[(i,x) for i,x in Rush.dates if i not in (8251,8265)]
    dates=sorted(dates+[(8218,4092),(8248,4140)])
    def terminal_header(self,s,g):return welcome(self,s,g)
    def insert9(self,s):
        if s<128.:return console(self,s)
        self.text('7',695,424,667,P,'body700',.5)
        self.text('亿',1200,426,494,P,'body700',.5)
    def material(self,k):
        return '\n'.join(code(n+'.glsl') for n in ('motion_09','contact_09','olympia_09','premiere'))
    def program(self,k):
        if k not in self.nodes:self.nodes[k]=Screen9(self,Reel.program(self,k))
        return self.nodes[k]
    def title(a,s):
        if s<134.61:
            if s>127.258:newsprint(a,s)
        elif s<139.36:
            if s<134.989:measure(a,s)
            card(a,s)
        if 138.79<s<143.4:evolve(a,s)
        if 143.36<s<147.5:premiere(a,s)
        if s>159.112:headlines(a,s)
