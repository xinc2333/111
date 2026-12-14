"""Full-track prelude. The paper and the plate share one quotation track."""
from .opening import Journal, HERE, DEST, LOGOS, FF, TRACK, TAIL, downbeat, GRID, FPS
from atelier.film import read, vs, P, A, V, N, ease, go, boards, verse_flow, vec, rx, ry, rz, poly
from timing.dial import dial
from timing.score import AT
from pathlib import Path
from PIL import Image
import argparse, math, time, subprocess
import numpy as np
import moderngl as gl

def F(n):
    return round(downbeat(n)*60)
SPLIT=F(10)
FINISH=F(18)
assert (TAIL,SPLIT,FINISH)==(332,936,1625)
dates=[(F(x),AT[y]) for x,y in [(2,3),(5,4),(6,5),(8,6),(9,7),(10,8),(11,9),(12,10),(13,11),(15.46,14),(16,15),(16.34,16),(16.70,17),(17,18)]]
dates.append((FINISH,AT[18]+64))
dates=np.array(dates)
EM=(1.14,.402,.134)
GOLD=(.912,.698,.449)
DARK=(.104,.076,.056)
def code(name):
    return (HERE/name).read_text('utf8')
def fade(t,start,end,leadin=.22,out=.185):
    return ease(start,start+leadin,t)*(1-ease(end-out,end,t))

def make_shader(passname):
    original=code('journal.glsl')
    brass=original.split('// Each socket')[0]
    def plate():
        return original.split('vec3 render(vec2 p)')[0].replace(
            'float turn=S(-.12,1.45,dt);','float turn=S(-.12,1.45,dt)*(1.-ramp(1.77,3.38,dt));')
    if passname=='line':
        return plate()+code('post.glsl')+code('fold.glsl')
    if passname=='archive':
        # The chessmen use the original signed-distance carvings.
        lathe=Path('atelier/first.glsl').read_text('utf8').split('vec3 board(')[0]
        return brass+lathe+code('post.glsl')+code('album.glsl')+code('archive.glsl')
    return brass+code('album.glsl')+code('bridge.glsl')

class Prelude(Journal):
    def __init__(self,w):
        super().__init__(w)
        self.initial=self.journal
        self.nodes={}
        self.house=[]
        self.hues=np.random.default_rng(1950).random((490,6)).astype('f')
    def program(self,kind):
        if kind in self.nodes:return self.nodes[kind]
        vertex=vs.replace('out vec2 uv;', 'out vec2 uv;uniform vec2 shift;').rstrip()[:-1]+'uv-=shift*.5;}'
        pr=self.ctx.program(vertex_shader=vertex,fragment_shader=read('common')+'\n'+make_shader(kind))
        for key,val in [('gain',1.),('paper',2),('photos',3),('pulse',(GRID['bar0'],GRID['beat']))]:
            if key in pr:pr[key]=val
        if 'stones' in pr:pr['stones'].write(np.array(go,'f').tobytes())
        if 'pieces' in pr:
            data=np.zeros((32,4),'f')
            for i,(x,y,ch) in enumerate(boards[-1]):
                data[i]=[x-3.5,y-3.5,1+'pnbrqk'.index(ch.lower()),1 if ch.isupper() else -1]
            pr['pieces'].write(data.tobytes())
        self.nodes[kind]=self.ctx.vertex_array(pr,[])
        return self.nodes[kind]
    def expose(self,i,n=6):
        self.kind='intro' if i<TAIL else 'line' if i<F(9.53) else 'archive' if i<F(12.19) else 'bridge'
        self.journal=self.initial if self.kind=='intro' else self.program(self.kind)
        if self.kind in ('archive','bridge'):self.pic('photos').use(3)
        return super().expose(i,n)
    def legend(self,i):
        if self.kind=='intro':return super().legend(i)
        c=self.ctx
        self.line_fb.use();self.line_fb.clear()
        self.in_caption=True
        c.enable(gl.BLEND);self.atlas.use(0)
        c.blend_func=gl.SRC_ALPHA,gl.ONE_MINUS_SRC_ALPHA,gl.ONE,gl.ONE_MINUS_SRC_ALPHA
        self.vao,self.letters_vao=self.letters_vao,self.vao
        self.ink=(1.,0.,0.);self.aux=(0.,1.,0.);self.acc=(0.,0.,1.)
        self.t=self.frame_no/FPS
        if self.t>=26.88:verse_flow(self,1052,1012,.5)
        dt=np.interp(self.frame_no,dates[:,0],dates[:,1])
        self.date_expanding=AT[18]<dt<AT[18]+19
        dial(self,dt)
        self.date_expanding=False
        if AT[18]<dt<AT[18]+19:
            u=ease(AT[18],AT[18]+19,dt)
            # Develop the existing year into a date. Only one copy of "2022" is exposed.
            size=34.-5.*u
            w=self.layout('2022.11.30','mono',112)[1]*29+9*1.42
            year=self.layout('2022','mono',112)[1]*29+3*1.42
            self.text('2022',340-(w-year)*.5*u,995,size,self.acc,'mono',.5,1.,1.8-.38*u)
            self.text('.11.30',340-w*.5+year+1.42,995,29,self.acc,'mono',0,ease(.806,1.,u),1.42)
        self.flush()
        self.vao,self.letters_vao=self.letters_vao,self.vao
        c.blend_func=gl.SRC_ALPHA,gl.ONE_MINUS_SRC_ALPHA
        c.disable(gl.BLEND);self.line_tex.use(1)
        self.in_caption=False
    def text(self,txt,x,y,*args,**kw):
        if getattr(self,'date_expanding',False) and y==995 and txt in ('2022','2022.11.30'):
            return 0
        return super().text(txt,x,y,*args,**kw)
    def label(self,title,sub,start,end,t,y=315,size=90,lit=False,face='display',track=2):
        color,accent=(DARK,V) if lit else (P,EM)
        dur=end-start
        speed=min(.043,.192*dur/max(len(title),1))
        move=min(.28,dur*.234)
        out=ease(end-.178,end,t)
        if t<start or t>=end:return
        cursor=94
        for j,ch in enumerate(title):
            step=ease(start+speed*j,start+speed*j+move,t)
            self.text(ch,cursor+10*(1-step),y+24*(1-step)-9*out,size,color,face,alpha=step*(1-out))
            cursor+=self.layout(ch,face,104 if size<100 else 200)[1]*size+track
        a=ease(start+move*.4,start+move*1.5,t)*(1-out)
        self.text(sub,99,y+size*.69+32+10*(1-a),min(38,size*.453),accent,'it' if sub.isascii() else 'sc',alpha=a,track=1.75 if not sub.isascii() else .9)
    def title(self,t):
        if t<8.30:super().title(t)
        if self.kind=='intro':return
        self.label('一条直线，','能否划分两类点？',6.96,9.89,t,327+103*(1-ease(7.94,8.58,t)),88,True)
        if 8.03<t<9.858:
            k=fade(t,8.03,9.85)
            self.text('异或难题',98,638,36,DARK,'sc',alpha=k,track=3.4)
            self.text('XOR',97,757,109,V,'en',alpha=k,track=3.)
        self.label('寒冬','AI Winter',9.985,12.611,t,372,122)
        self.label('反向传播','误差沿网络逐层回传',12.605,14.134,t,311,83)
        self.label('卷积神经网络','识别手写数字',14.147,15.473,t,298,75,True)
        self.label('深蓝','Deep Blue',15.60,17.05,t,317,98)
        if 15.66<t<17.06:
            a=fade(t,15.69,17.033)
            self.text('战胜卡斯帕罗夫',99,537,37,P,'sc',alpha=a)
            self.text('3½  ∶  2½',96,636,76,GOLD,'en',alpha=a)
        self.label('ImageNet','百万级图像语义标注',17.06,18.477,t,308,101,False,'en',-1.)
        self.label('AlexNet','从轮廓到物体',18.48,19.874,t,308,111,False,'en',-1.)
        if 18.73<t<19.665:
            show=fade(t,18.73,19.665,.185,.166)
            y=652+56*ease(18.45,18.91,t)
            self.rect(1208,y,157,51,(1.1,.774,.41),show)
            self.text('山峰',1208,y,32,DARK,'sc',.5,show,4.)
        if 19.775<t<22.932:
            off=1.-ease(22.575,22.919,t)
            f=ease(19.776,19.978,t)*off
            self.text('AlphaGo',95,239+18*(1.-f),101,P,'en',alpha=f,track=-1.)
            self.text('对弈李世石',99,341,43,GOLD,'sc',alpha=f,track=2.)
            h=ease(21.025,21.307,t)*off
            self.line(100,418,100+296*h,418,GOLD,1.44,.63*h)
            self.text('第',99,542,54,P,'sc',alpha=h)
            w=self.text('37',167,535+32*(1-h),125,P,'mono',alpha=h,track=-8)
            self.text('手',182+w,542,54,P,'sc',alpha=h)
            self.text('五路肩冲',100,658,42,EM,'sc',alpha=fade(t,21.316,22.867),track=4)
        if t>23.0:self.future(t)
    def future(self,t):
        from .layers import build
        build(self,t)
