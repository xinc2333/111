"""One reflected sky from the tariff to the first message."""
from math import exp,sin,pi
from types import FunctionType
import numpy as np
from scenes import spring_ui as ui
from scenes.house import reveal
from scenes.reels import Reel,vec
from tools.compositing.sea import proof as stock
from .matrix import snap
from .screen import expo,BRASS,ASH
from .whale import Whale,BLUE
from .stems import patch_title

MESSAGE='帮我写一段给家人的新春祝福。'
INK=(.051,.059,.068)
SEA=(.061,.243,.569)
DUST=(.342,.362,.399)
RULE=(.613,.653,.735)
ICE=(.813,.876,.953)
PAPER=(.938,.935,.901)
def rates(a,t):
    a.text('API 每百万输出词元价格',632,229,20,INK,'lead',track=1.2)
    a.text('USD',1287,229,18,INK,'mono',1,track=2.)
    a.line(632,279,1289,279,DUST,.91)
    for j,(name,label,price,lo) in enumerate([('openai','o1',60.,115.323),('deepseek','DeepSeek-R1',2.19,115.777)]):
        y=361+193*j
        tone=INK if not j else (.686,.206,.041)
        k=expo(lo,lo+.344,t)
        w=expo(lo,lo+.538,t)*649*price/60
        if k:
            ui.icon(a,name,666,y,63 if not j else 71,BLUE if j else INK,k)
            a.text(label,720,y,20,INK,'headline',alpha=k)
            a.text(f'\u0024{price:.2f}',1287,y+11*(1.-k),102,tone,'mono',1,k,-2.)
            # Both rulers share a dollar pitch. Clip the last hatched cell
            # precisely to the quoted price, including its fractional part.
            xx=637+np.arange(61)*649/60.
            end=637+w
            a.line(637,y+79,1286,y+79,DUST,.92,k*.77)
            a.lines(vec(xx,y+79),vec(xx,y+83+7*(np.arange(61)%5==0)),DUST,.85,k*.84)
            base=np.arange(624.,end,5.25)
            a.lines(vec(np.maximum(base,637.),y+79-np.maximum(637.-base,0.)),
                    vec(np.minimum(end,base+13.),y+66+np.maximum(0.,base+13.-end)),tone,.84,.62*k)
            a.line(637,y+66,end,y+66,tone,1.,k)
            a.disc(end,y+66,3.7,tone,k)
    a.line(632,691,1289,691,DUST,.91)
    k=expo(115.987,116.287,t)
    a.text('约为 o1 的',915,770,20,INK,'headline',1,k)
    a.text('1/27',967,767,96,(.628,.205,.041),'mono',alpha=k)

def message(a,t):
    ui.navigation(a,t,1.)
    sent=snap(119.333,119.545,t)
    intro=1.-snap(119.212,119.361,t)
    if intro:
        ui.icon(a,'deepseek',960,334,124,BLUE,intro)
        a.text('你好，我是 DeepSeek。',960,453,43,INK,'headline',.5,intro)
    y=622.+94*sent
    k=1.-snap(119.519,119.729,t)
    if k:
        a.rect(960,y,770,102,ui.CLOUD,k,26)
        a.line(604,y+52,1320,y+52,RULE,1.64,k)
        button=snap(118.355,118.563,t)
        tone=ui.tint(INK,SEA,button)
        a.rect(715,y+119,280,70,ICE,k*button,9)
        ui.atom(a,614,y+119,21,tone,k)
        a.text('深度思考（R1）',646,y+117,30,tone,'headline',alpha=k)
        ui.globe(a,901,y+119,17.4,INK,k)
        a.text('联网搜索',934,y+117,30,INK,'headline',alpha=k)
        a.line(1164,y+119,1201,y+119,INK,4.,k)
        a.line(1182,y+100,1182,y+138,INK,4.,k)
        press=exp(-((t-119.344)/.052)**2)
        a.disc(1300,y+119,36-4.5*press,ui.tint(SEA,RULE,sent),k)
        a.line(1300,y+136,1300,y+105,PAPER,4.,k)
        ui.curve(a,1300,y+119,[(-14,-2),(0,-16),(14,-2)],PAPER,4.,k)
        a.text('给 DeepSeek 发送消息',609,y,34,DUST,'grotesk',alpha=sent*k)
    # The same printed baseline rises from the composer into the sent bubble.
    n=3+sum(t>ti for ti in (118.519,118.574,118.622,118.713,118.771,118.859,118.912,118.993,119.047,119.116,119.176))
    x=609+83*sent
    y=622-306*sent
    if sent:
        a.rect(x+301,y+2,690,104,ICE,sent,33)
        a.ring(623,454,42,RULE,1.62,sent)
        ui.icon(a,'deepseek',623,454,57,BLUE,sent)
        busy=expo(119.763,119.916,t)
        if t<119.817:
            a.disc(711,454,9.+2.*sin((t-119.4)*21.),SEA,sent*(1.-busy))
        if busy:
            ui.atom(a,715,454,18.,SEA,busy)
            a.text('已深度思考（用时 0 秒）',755,453,34,DUST,'headline',alpha=busy)
            ui.curve(a,1154,454,[(-9,4),(0,-5),(9,4)],DUST,3.6,busy)
            a.line(689,511,1275,511,RULE,1.16,busy)
            a.text('服务器繁忙，请稍后再试。',685,574,47,INK,'headline',alpha=busy)
            ui.actions(a,t,busy)
    a.text(MESSAGE[:n],x,y,43,INK,'headline')
    a.rect(x+43*n+4,y,3.1,48,SEA,1.-sent)

def store_ease(lo,hi,t):
    # Keep the two printed icon frames apart even while the list settles.
    if lo==117.432:return expo(117.354,117.771,t)
    return ui.ease(lo,hi,t)

store=FunctionType(ui.store_page.__code__,dict(vars(ui),ease=store_ease,
                   INDIGO=BLUE,LINK=SEA,BLACK=INK,MUTED=DUST))

def printed(a,t,j):
    if j==0 and t<117.536:rates(a,t)
    if j==1 and 117.18<=t<118.459:store(a,t)
    if j==0 and t>=118.126:message(a,t)

class Stage(stock.Stage):
    render=FunctionType(stock.Stage.render.__code__,dict(stock.Stage.render.__globals__,printed=printed))

class SpringBase(stock.B):
    def program(self,k):
        if k not in self.nodes:self.nodes[k]=Stage(self,Reel.program(self,k))
        return self.nodes[k]
    def material(self,k):
        s=super().material(k)
        s=s.replace('float sub=swHull(xy+vec2(.61,-.61)*smear);',r'''
            float crossing=ramp(113.317,113.606,T)*(1.-ramp(114.965,115.408,T));
            float glare=S(.0,13.,profile)*gauss(aspect,133.);
            float wave=gauss(inverted-3.,13.+.084*aspect);
            float hair=gauss(inverted,2.2+.043*aspect);
            // Surface slopes scatter the crest of the reflected edge
            // differently from the broad blue return under the silhouette.
            float silver=(.069+.861*pow(sat(fresnel*1.11+.21),3.16));
            float sweep=S(.06,.82,foam);
            water+=crossing*(swSilver*(.27*wave+.65*hair)+swTint*.337*reflection)*glare*silver*(.481+.773*sweep);
            float sub=swHull(xy+vec2(.61,-.61)*smear);''')
        s=s.replace('float focus=gauss(xy.x-crestPose.x,535.)',r'''
            float contact=ramp(113.317,113.606,T)*(1.-ramp(114.715,115.391,T));
            float exposure=gauss(sep,87.)*contact;
            if(exposure>.0002){
                float dx=(xy.x-crestPose.x)/crestPose.z;
                float spray=fb(vec2(17.*dx-.412*dt,sep*.037+dt*.819));
                float mist=gauss(sep+14.+21.*spray,34.+38.*spray);
                float wake=gauss(dx+.203+.356*dt,.231)+gauss(dx-.064-.398*dt,.192);
                float jostle=S(.275,.872,spray);
                float wetEdge=gauss(hull,8.6)*gauss(sep+43.,57.);
                c+=swSilver*exposure*(.113*mist*wake*(.142+.818*jostle)+.428*wetEdge*jostle);
                float salt=fb(vec2(40.*dx+.386*dt,sep*.513-.992*dt));
                float cut=gauss(sep-2.-4.*spray,3.+3.11*salt);
                float churn=gauss(hull-3.,76.);
                c+=moon*contact*churn*cut*S(.219,.774,salt)*(.423+.497*breakTime);
                if(sep>0.)c+=swTint*contact*churn*gauss(sep-8.,32.)*(.112+.106*salt);
            }
            float focus=gauss(xy.x-crestPose.x,535.)''')
        # One phone, one front glass. Follow the original small whale into
        # the header and replace the ink at the glass plane, with no second
        # rounded window growing on top of the first.
        a=s.index('    float open=ramp(118.126')
        b=s.index('\n}',a)
        s=s[:a]+r'''
            float open=ramp(118.126,118.459,T);
            float turn=open*open*(3.-2.*open);
            vec2 here=vec2(-270.,44.);
            vec2 there=vec2(0.,-152.);
            vec2 pos=mix(here,there,turn)+vec2(-31.,-14.)*sin(turn*pi);
            vec4 greeting=plateInk(plate,q);
            float clear=1.-ramp(.0,.422,open);
            float write=ramp(.454,1.,open);
            float absorb=ramp(.0,.15,open);
            float oldMark=1.-S(59.,64.,max(abs(q.x-here.x),abs(q.y-here.y)));
            float newMark=1.-S(63.,67.,max(abs(q.x-there.x),abs(q.y-there.y)));
            float keep=1.-S(63.,67.,max(abs(q.x-pos.x),abs(q.y-pos.y)));
            vec4 icon=plateInk(plate,(q-pos)*(1.071-.071*turn)+there);
            vec4 printA=ranking*clear*(1.-oldMark*absorb);
            vec4 printB=greeting*write*(1.-newMark);
            return printA+printB+icon*keep*absorb;'''+s[b:]
        s=s.replace('receipt(vec2 q,float incoming,vec3 backlight,vec3 bg)','receipt(vec2 q,float incoming,vec3 backlight,vec3 reflection,vec3 bg)')
        s=s.replace('receipt(q,incoming,light,c)','receipt(q,incoming,light,reflection,c)')
        s=s.replace('face*=1.-.066*gauss(cut+1.5,3.2);',r'''
            float rimSky=gauss(abs(uv.x)-377.,97.);
            face*=1.-.082*gauss(cut+1.5,3.2)-.052*rimSky;
            face+=reflection*(.113+.302*rimSky)*(.32+.68*fibres)*(1.-.84*printing.a);
            face+=goldLamp*gauss(tangent+spine,3.17)*lift*(.067+.52*rimSky)*length(backlight);''')
        s=s.replace('glass+=reflection*.592*gauss(abs(q.x)-396.,137.)*(.11+.89*lum);',r'''
            float fresco=gauss(abs(q.x)-396.,119.);
            glass*=1.-.104*fresco;
            glass+=reflection*(.131+.642*fresco)*(.07+.93*lum);
            glass+=reflection*gauss(d+9.,12.)*.377;''')
        s=s.replace('vec3(.974,.982,.997)','vec3(.961,.957,.934)')
        # The glass multiplies the ordinary interface by its transmission
        # curve. Restore just the blue spot ink inside the moving whale.
        s=s.replace('return mix(c,glass,maskD(d));','''
            float crest=S(.315,.49,logo.b-logo.g)*S(.50,.66,logo.b-logo.r);
            glass=mix(glass,logo.rgb,crest);
            return mix(c,glass,maskD(d));''')
        s=s.replace('return mix(c,face,maskD(edge));','''
            float blueInk=S(.31,.49,printing.b-printing.g)*S(.5,.66,printing.b-printing.r);
            face=mix(face,printing.rgb,blueInk);
            return mix(c,face,maskD(edge));''')
        return s

class Incoming(Whale,stock.A):
    def title(self,t):
        patch_title(self,t)
        stock.breakwater(self,t)
class Spring(Whale,SpringBase):
    # The first ranked row becomes legible beneath the lifting receipt.
    dates=[(7043 if i==7058 else i,s) for i,s in SpringBase.dates]
    def title(self,s):
        if s>=117.56:return super().title(s)
        stock.breakwater(self,s)
        k=1-snap(117.108,117.369,s)
        if k<=0:return
        x=stock.posture(s)[0]
        side=ui.ease(115.044,115.788,s)
        y=700.-76.*side
        reveal(self,'DeepSeek-R1',x,y,118.-17.*side,113.709,s,
               (.918,.896,.844),'headline',k,.328,29.,-3.,807,.5)
        g=k*expo(114.069,114.469,s)
        if g:
            y+=109-11*side
            self.text('模型权重开源',x,y,20,BRASS,'body500',.5,g,2.1)
            for d in (-1,1):
                self.line(x+d*94,y,x+d*(94+152*g),y,BRASS,.91,.57*g)
        # The distilled models are six marks on the same engraved ruler.
        f=(1.-snap(117.061,117.286,s))*expo(115.362,115.736,s)
        if f:
            self.text('蒸馏模型',x-355,y+86,19,ASH,'body500',alpha=f)
            for j,name in enumerate(('1.5B','7B','8B','14B','32B','70B')):
                b=f*expo(115.328+j*.063,115.617+j*.063,s)
                u=x+57+106*(j-2.5)
                self.line(u-53,y+79,u-53,y+95,BRASS,.9,b*.72)
                self.text(name,u,y+86,20,(.918,.896,.844),'mono',.5,b)

def choose(i):
    return Incoming if i<6799 else Spring
