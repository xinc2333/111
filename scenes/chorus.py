"""The open weights shot and the first full-length chorus. All cuts are absolute."""
from .edition import First,Fourth,Fifth,Typography,logo
from .reels import *
from math import pi,sin,cos
from functools import lru_cache


@lru_cache(None)
def seeds():
    return np.random.default_rng(718).random((7,3150))

def machine(a,x,y,w,f,on,kind,t):
    if f<=0:return
    black=(.039,.032,.029)
    idx=kind
    kind=idx%2
    def box(dx,dy,b,h,color=P,k=1,r=0):
        a.rect(x+dx*w,y+dy*w,w*b,w*h,color,f*k,r*w)
    a.flare(x,y,2.1*w,EM,f*(.09+.44*on))
    if kind:
        box(0,.353,.096,.186,GOLD,.88)
        box(0,.428,.365,.021,P,.91,.008)
        box(0,.361,.076,.119,black,.46)
    else:
        box(0,.332,1.171,.035,P,.92,.016)
        box(0,.327,.224,.021,black,.7,.007)
        box(0,.354,1.052,.013,GOLD,.91,.005)
    box(.008,.017,1,.641,(.318,.209,.121),.99,.036)
    box(0,0,1,.641,GOLD,.99,.036)
    box(0,0,.986,.626,black,1,.032)
    box(0,0,.926,.544,(.133,.088,.061),1,.009)
    box(0,0,.924,.54,EM,.17*on)
    box(0,-.22,.92,.093,GOLD,.25)
    for j in [-1,0,1]:a.disc(x+(-.396+.044*j)*w,y-.219*w,.012*w,GOLD,.86*f)
    model=('7B','13B','70B')[idx%3]
    tasks=('tokenizer','config','weights','inference','generate','tokens','embeddings','model','attention')
    text=(f'Llama 2 · {model}',tasks[idx],f'[{idx+1:02}/09]  local','ready')
    for j,row in enumerate(text):
        v=on if j>2 else .773+.227*on
        a.text(row,x-.396*w,y+(-.12+j*.094)*w,.068*w,P if j<3 else GOLD,'mono',alpha=f*v,mw=.82*w)
    wave=.5+.43*sin(t*3.1+idx*.40)
    a.line(x+w*(wave-.51),y-.24*w,x+w*(wave-.34),y+.258*w,GOLD,w*.095,f*.096)
    a.flare(x,y,1.18*w,P,.164*f*on)

def copies(a,t):
    if not 59.013<t<61.363:return
    fly=ease(58.753,59.985,t);blink=ease(60.938,61.435,t)
    f=ease(59.06,59.567,t)*(1.-ease(60.98,61.23,t))
    s=(1.-.599*fly)*(1.-.968*blink)
    ox=960+260.28*(1.-fly)*(1.-blink)
    oy=540+1080*((-.079-.162*fly)*(1.-blink)-.061*blink)
    idx=np.arange(9)
    lane=idx-4
    x=960+lane*211*(.85+.15*fly)
    y=681+lane**2*6+np.where(idx%2,79,-38)
    size=np.where(idx%2,169.,132.)*(.7+.3*fly)
    n,r,h,l,z,k,m=seeds()
    d=(n*9).astype(int)
    j=np.clip((d-4)*.47,-1,1).round()
    age=t-59.045-.078*abs(d-4)-.196*r
    # One wave of copies runs ahead of the downbeat. A second lights every screen.
    first=np.clip(age/(.864+.148*l),0.,1.)
    u=(first+r*.72+.28+np.maximum(age-1.,0.)*(.461+.635*z)+.673*ease(60.52,60.963,t))%1.
    u=np.where(first<1,first*(.28+.72*r),u)
    spread=np.sin(pi*u)
    sx=ox+s*(319*j+(l-.5)*183)
    sy=oy+s*(467*(m-.5))
    def where(v):
        arch=np.sin(v*pi)
        xx=sx+(x[d]-sx)*v+(h-.5)*(12+99*arch)+arch*(d-4)*55
        yy=sy+(y[d]-sy)*v-arch*(81+37*abs(d-4)+(k-.5)*132)
        return vec(xx,yy)
    p=where(u)
    alpha=f*np.clip(6*spread,0,1)*(.16+.82*z)*np.clip(2*age,0,1)
    a.lines(where(u-.018-.025*ease(60.541,60.767,t)),p,GOLD,.7+z*.82,alpha*.62)
    a.sparks(p,13+32*k,EM,.371*alpha)
    a.sparks(p,1.1+3.4*z,P,alpha,1)
    for i in idx:
        g=f*ease(59.199+.047*abs(i-4),59.726+.047*abs(i-4),t)
        on=.46*ease(59.914+.073*abs(i-4),60.336+.073*abs(i-4),t)+.54*ease(60.579,60.762,t)
        machine(a,x[i],y[i]+93*(1-g),size[i],g,on,i,t)
        flash=np.exp(-((t-60.696-.029*abs(i-4))/.093)**2)
        a.flare(x[i],y[i],327.,GOLD,g*flash*.63)

class Vault(Fifth):
    def material(self,kind):
        if kind!='local':return super().material(kind)
        gates=super().material(kind).split('vec3 notebook')[0]
        gates=gates.replace('58.029,58.801','58.291,59.098').replace('amber*(.22+rr*.75+.071*weight)','amber*(.081+rr*.157+.18*weight)+fire*(.64*gauss(gap,.015)+.94*gauss(T-58.83,.105)+.84*gauss(T-60.626,.11))')
        return gates+code('unlock.glsl')
    def panel_draw(self,i):
        if not 3350<=i<3718:return super().panel_draw(i)
    def samples(self,i):
        return 16 if 3654<=i<3689 else 11 if 3495<=i<3654 else super().samples(i)
    def title(a,t):
        if a.kind!='local':return super().title(t)
        f=fade(t,56.106,59.03,.411,.35)
        if f>0:
            logo(a,'meta',99,186+15*(1-f),288,f)
            a.words('Llama 2',94,363,113,56.322,t,P,'en',f,-3.78,.325,.046,32)
            a.words('开放权重',102,511,63,56.612,t,GOLD,'headline',f,3.1,.247,.047)
            a.line(105,598,105+384*ease(56.72,57.231,t),598,GOLD,1.3,.47*f)
            a.words('支持本地部署与微调',102,697,44,56.945,t,P,'grotesk',f,1.16,.258,.036)
            for j,label in enumerate(['7B','13B','70B']):
                alpha=fade(t,56.805+j*.079,58.334,.192,.179)
                a.text(label,1220+319*(j-1),447,70,P,'narrow',.5,alpha,2.8)
            a.text('2 万亿词元预训练',1220,863,32,GOLD,'grotesk',.5,.92*fade(t,57.146,58.766,.294,.29),2.2)
        copies(a,t)


def lettering(a,t):
    if t<77.994:
        f=1.-ease(77.068,77.854,t)
        a.words('人类写下的',92,264,101,73.191,t,P,'headline',f,1.17,.299,.049,21)
        # Draw the first stroke toward the spines as they fall into parallel.
        k=ease(73.586,74.067,t)
        if k>0:
            a.rect(101+107*k,493,214*k,17,EM,f,1.)
            a.flare(101+214*k,493,94,GOLD,.38*f*math.sin(k*pi))
        a.words('切',328,483,236,73.797,t,EM,'lead',f,1.,.315,.045,26)
        e=f*ease(74.39,74.936,t)
        a.text('约',100,709,40,P,'grotesk',alpha=e)
        a.text('300',160,699,79,P,'contrast',alpha=e,track=1.5)
        a.text('万亿词元',339,709,42,P,'grotesk',alpha=e,track=2.1)
        a.text('人类公开文本有效存量',102,779,29,GOLD,'grotesk',alpha=e,track=1.45)
        a.text('Epoch AI',101,834,28,GOLD,'it',alpha=e)
        a.text('2024 年估算',237,834,25,GOLD,'grotesk',alpha=e,track=.8)
    if 77.967<t<80.942:
        f=1.-ease(80.117,80.837,t)
        x=99-74*(1.-f)
        a.image('sora',x+38,192,76,76,EM,alpha=ease(78.014,78.449,t)*f)
        a.words('Sora',x-7,377,207,78.146,t,P,'en',f,-6.08,.42,.066,33)
        a.words('从文字生成视频',x+3,563,49,78.541,t,P,'headline',f,2.96,.296,.043)
        g=ease(78.835,79.252,t)
        a.line(x+5,635,x+5+337*g,635,GOLD,1.45,.537*g*f)
        a.text('最长',x+4,719,36,GOLD,'grotesk',alpha=f*g,track=1.66)
        a.text('60',x+102,709,84,EM,'contrast',alpha=f*g,track=.7)
        a.text('秒',x+226,720,36,GOLD,'grotesk',alpha=f*g)
    if t>84.604:
        f=1.-ease(89.139,89.888,t)
        a.words('GPT-4o',88,257,162,84.683,t,P,'en',f,-3.1,.383,.061,26)
        a.words('端到端实时视听',101,365,40,85.092,t,GOLD,'grotesk',f,3.38,.318,.057)
        e=f*ease(86.031,86.582,t)
        a.text('语音平均响应时间',101,787,36,P,'grotesk',alpha=e,track=1.92)
        # Use the same starting instant for the line, lit arc and readout.
        n=ease(87.128,87.448,t)
        count=round(320.*min(1.,max(.0,(a.frame_no/60.-87.128)/.320)))
        tint=tuple(np.array(GOLD)*(1-n)+np.array(EM)*n)
        lit=e*ease(87.128,87.189,t)
        a.text(str(count),404,623,167,tint,'contrast',1,lit,-3.1,mw=325)
        a.text('ms',430,670,67,tint,'it',alpha=lit)
        if 87.128<t<88.102:
            a.ring(1280,462,348.,GOLD,3.3,1.-ease(87.449,88.102,t),arc=n*math.tau,start=-pi*.5)
            a.flare(1280+348*sin(n*math.tau),462-348*cos(n*math.tau),116,P,.96*(1.-ease(87.449,87.918,t)))

class Rain(Typography,Reel):
    cuts=[4385,4730,4902,5074,5419]
    date_track=[(2581,20231207),(2620,20231200),(2724,20240215),(2916,20240513),(3052,20240912)]
    dates=[(4385,2597),(4671,2701),(4730,2724),(5028,2893),(5074,2916),(5419,3027)]
    def samples(self,i):
        if 4633<=i<4712 or 4960<=i<5094 or i>=5370:return 12
        return 9 if i<4730 or i>=5074 else 7
    def shot(self,i):return 'chorus'
    def material(self,kind):
        return """
        uniform sampler2D composite;
        vec3 render(vec2 p){
            vec3 c=texture(composite,vec2(p.x*.5625+.5,.5-p.y)).rgb;
            return c*(1.-.913*S(.273,.365,p.y)*ramp(79.782,80.618,T)*(1.-ramp(83.353,84.296,T)));
        }"""
    def program(self,kind):
        if kind not in self.nodes:
            from .projector import Projector
            self.nodes[kind]=Projector(self,super().program(kind))
        return self.nodes[kind]
    def title(a,t):lettering(a,t)
