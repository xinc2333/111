"""A freezing pressure plate between the XOR chart and backpropagation."""
from pathlib import Path
from types import FunctionType
from math import cos,sin,pi
import numpy as np
import cv2
from scenes import prelude
from timing import dial
from tools.compositing import early
from .matrix import snap
from .archive import ArchiveLabels


def crystals():
    """A deterministic three-scale deposit of ice on the glass surface."""
    rng=np.random.default_rng(1974)
    capillary=np.zeros((2048,2048),np.uint8)
    def frond(x,y,direction,size,depth,shade):
        if depth<=0 or size<3:
            return
        wobble=rng.uniform(-.12,.12)
        count=6 if depth==3 else 4
        for j in range(count):
            theta=direction+j*wobble/count
            u=x+size*cos(theta)/count
            v=y+size*sin(theta)/count
            cv2.line(capillary,(round(x),round(y)),(round(u),round(v)),
                     round(shade*(1-.41*j/count)),1,cv2.LINE_AA)
            if j<count-1 and depth>1:
                for side in (-1,1):
                    angle=theta+side*rng.uniform(.77,1.15)
                    frond(u,v,angle,size*(1-j/count)*rng.uniform(.26,.55),depth-1,shade*.91)
            x,y=u,v
    for j in range(265):
        side=j%4
        theta=pi*.5*side+rng.uniform(-.593,.593)
        off=1005-rng.exponential(78)
        along=rng.uniform(-965.,965.)
        x=1024+(-off,-along,off,along)[side]
        y=1024+(along,-off,-along,off)[side]
        frond(x,y,theta,rng.uniform(52,396),3,rng.uniform(153,255))
    for j in range(151):
        frond(*rng.uniform(0,2048,2),rng.uniform(0,2*pi),rng.uniform(37,142),2,rng.uniform(90,195))
    return np.dstack((capillary,cv2.GaussianBlur(capillary,(0,0),2.1),
                     cv2.GaussianBlur(capillary,(0,0),7.5)))


def negative(k):
    s=early.setplate(k)
    if k=='bridge':
        s=early.amend(s,'c*=mix(beam,.93,pull*.76);',r'''
        c*=mix(beam,.93,pull*.76);
        // Flag the oblique light over the printed margin. Pull it back
        // with the camera to discover the full field of 361 points.
        float gobo=S(.176,.556,-screen.x)*(1.-S(22.572,22.992,T));
        c=mix(c,vec3(.041,.036,.032),.74*gobo);''')
    if k in ('archive','bridge'):
        # Let the photo index die down under the last letters of ImageNet.
        return early.amend(s,'S(.05,.662,-p.x)*.957','S(.01,.465,-p.x)*.974')
    if k!='line':
        return s
    # The cursor turns, the engraved field stays registered to the sheet.
    s=early.amend(s,'paperColor-=vec3(.15,.23,.28)*lin*chart*S(-.005,.003,signedDist)*.63;',r'''
    float cut=hairline((fract((st.x+st.y)*95.)-.5)/134.35,.0004);
    float halfSpace=lin*(1.-S(.389,.393,polar))*S(-.001,.001,signedDist);
    paperColor-=vec3(.21,.30,.35)*halfSpace*(.128+.79*cut);''')
    s=early.amend(s,'hairline(signedDist,.0026)','hairline(signedDist,.00082)')
    # Retain the original chart through the last missed classification.
    # At the next strong beat a single travelling front reignites the mesh.
    s=early.amend(s,'1.91*S(12.46,12.97,T)','1.91*S(12.713,12.987,T)')
    s=early.amend(s,'float f=ramp(11.59,12.411,T);','float f=ramp(12.705,12.918,T);')
    s=early.amend(s,'vec3 render(vec2 p){',(Path(__file__).with_name('frost.glsl')).read_text('utf8')+
                   r'''
vec3 winterPlate(vec2 p){
    float take=S(9.848,10.162,T+.091*p.x-.024*p.y);
    if(take<=0.)return specimen(p,T-pulse.x-pulse.y*8.);
    vec3 ice=freezeArray(p);
    if(take<1.)ice=mix(specimen(p,T-pulse.x-pulse.y*8.),ice,take);
    return ice;
}
vec3 render(vec2 p){''')
    return s.replace('if(f<=0.)return specimen(p,T-pulse.x-pulse.y*8.);','if(f<=0.)return winterPlate(p);').replace(
            'mix(specimen(p,T-pulse.x-pulse.y*8.),c,f)','mix(winterPlate(p),c,f)')


def position(i):
    start,stop=prelude.AT[5],prelude.AT[6]
    if i<start-15 or i>stop+21:
        return dial.pos(i)
    if i<start:
        return 1969+5*snap(start-15,start,i)
    if i>stop:
        return 1980+6*snap(stop,stop+21,i)
    u=6*(i-start)/(stop-start)
    return 1974+u-.108*sin(2*pi*u)


def scale(a,i):
    if 574<=a.frame_no<=785:
        strength=snap(591,619,a.frame_no)*(1-snap(756,775,a.frame_no))
        # Pass neutral coverage to the date plate while the bulbs cool.
        draw=FunctionType(dial.dial.__code__,dict(vars(dial),pos=position,
                          HOT=(strength,0.,1-strength)),argdefs=dial.dial.__defaults__)
        return draw(a,i)
    return dial.dial(a,i)


program=FunctionType(prelude.Prelude.program.__code__,dict(vars(prelude),make_shader=negative))


class Winter(ArchiveLabels,early.ArchiveFirst):
    legend=FunctionType(prelude.Prelude.legend.__code__,dict(vars(prelude),dial=scale),
                        'legend',None,prelude.Prelude.legend.__closure__)

    def program(self,k):
        node=early.plate(self,program(self,k))
        if k=='line':
            if not hasattr(self,'ice'):
                data=crystals()
                self.ice=self.ctx.texture(data.shape[:2],3,data.tobytes())
                self.ice.repeat_x=self.ice.repeat_y=False
                self.ice.build_mipmaps()
                node.program['icePlate']=13
            self.ice.use(13)
        return node

    def label(self,title,sub,start,end,t,*args,**kw):
        if title=='反向传播':
            start=12.715
        if title!='寒冬':
            return super().label(title,sub,start,end,t,*args,**kw)
        if not 9.929<t<12.716:
            return
        clear=1-snap(12.451,12.716,t)
        cold=snap(9.929,10.198,t)*clear
        white=(.918,.887,.828)
        gilt=(.832,.578,.311)
        self.text('AI 寒冬',91,413+19*(1-cold),177,white,'headline',alpha=cold,track=-4)
        self.line(104,555,104+472*cold,555,gilt,.94,cold)
        show=snap(10.033,10.294,t)*clear
        self.text('单层网络受困于线性不可分',104,603,20,white,'grotesk',alpha=show,track=1)
        self.text('学界质疑与经费骤然冻结',104,639,20,gilt,'grotesk',alpha=show,track=1)
        self.text('1974 — 1980',1243,221,18,gilt,'mono',.5,.96*cold,2.3)
        self.text('20 × 20',1243,843,17,gilt,'mono',.5,.94*cold,2.2)
