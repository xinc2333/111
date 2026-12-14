"""Crest of the voice, the last maze exit, the rehearsal sheet and its appointment."""
from types import FunctionType
from math import pi,sin,cos,exp
import numpy as np
from scenes import studio,lab,workbench,deliberation
from scenes.reels import Reel,vec
from tools.compositing.middle import camera as old
from .matrix import snap
from .screen import expo, BRASS,PAPER,INK,SIGNAL,ASH,HAIR
from .ordinate import exam,operation
from .stems import patch_title

class Voice:
    def material(self,k):
        s=super().material(k)
        s=s.replace('c+=lamp*inside*lens;',r'''
         // Polished aluminium holder and a fluted optical waveguide.
         float st=gauss(radius-271.,31.)*gauss(z.y+232.,143.);
         float bounds=gauss(radius-295.,3.)+.67*gauss(radius-285.,.91);
         float lines=pow(.5+.5*cos(214.*a),5.);
         float glaze=pow(clamp(1.-facing,.0,1.),2.);
         c+=lamp*inside*lens*.69;
         c*=1.-.18*st;
         c+=lens*bronze*(.08*glaze+.091*bounds*(.72+.28*lines));
         if(inside>.0001){
             float peak=max(c.r,max(c.g,c.b));
             float factor=(.562+.394*(1.-exp(-max(.0,peak-.562)*2.43)))/max(.01,peak);
             c*=mix(1.,min(1.,factor),inside*lens*.794);
             c.g*=1.-.218*S(.58,.868,c.g)*lens;
             c.b*=1.-.193*S(.49,.732,c.b)*lens;
         }''')
        s=s.replace('max(.715,max(c.r,max(c.g,c.b)))','max(.599,max(c.r,max(c.g,c.b)))').replace('high-.715','high-.599').replace('(.715+.585*shoulder/(.585+shoulder))','(.599+.506*shoulder/(.506+shoulder))')
        s=s.replace('touchdown=ramp(89.607,89.735,T)*(1.-ramp(90.16,90.316,T))','touchdown=ramp(89.607,89.735,T)')
        s=s.replace('touch+=bronze*touchdown*(.51*gauss(dist,6.)+.145*gauss(dist,39.));','''touch+=red*touchdown*(.91*gauss(dist,4.5)+.225*gauss(dist,29.));
           float connect=ramp(89.79,90.06,T);
           vec2 delta=xy-nibTip;
           float inkPath=gauss(delta.y+.244*delta.x,1.2)*gauss(delta.x-47.,62.)*S(.0,7.,delta.x);
           touch+=red*connect*inkPath*.55;''')
        return s
    def title(self,t):
        if t<76.534:
            def wait(a,b,x):
                if abs(a-74.387)<.002:
                    return snap(a+.026,b+.050,x)
                return snap(a,b,x)
            text=FunctionType(deliberation.text_corpus.__code__,dict(vars(deliberation),ease=wait))
            return text(self,t)
        return super().title(t)

from .brands import RainPlate

class Rain(RainPlate,Voice,old.Rain):
    date_track=[*old.Rain.date_track[:2],(2640,20240100),*old.Rain.date_track[2:]]
class Coil(Voice,old.Coil):pass

INK2=(.16,.14,.116)
PULP=(.91,.882,.821)
LEAD=(.242,.201,.164)
DIM=(.39,.34,.296)
VERMILION=(.747,.213,.045)
TEA=(.625,.564,.488)
def agenda(a,t):
    if t>107.56:return
    # Sheet structure is laid out in the glass coordinates. The cursor clicks
    # a real cell. After selection, the same 20:00 goes into the datebook.
    a.rect(1173,490,1334,913,PULP)
    a.line(609,111,1738,111,LEAD,1.)
    a.text('乐队排练表',608,174,57,INK,'lead',track=.75)
    a.text('2024.10',1738,182,32,LEAD,'mono',1,track=1.21)
    a.line(609,236,1738,236,LEAD,1.)
    select=snap(103.058,103.259,t)
    rows=[('日期','负责人','地点','开始时间'),('周三','阿哲','一号棚','18:00'),('周四','小满','二号棚','19:00'),
          ('周五','小满','三号棚','20:00'),('周六','阿哲','一号棚','14:00')]
    for x in [711,905,1102,1336,1604]:
        a.line(x,237,x,611,TEA,.93)
    for j,row in enumerate(rows):
        y=273+j*75
        if j==3:
            k=snap(102.421,103.16,t)
            a.rect(712+446*k,y,892*k,74,(.887,.456,.161),.269*k)
            a.line(712+892*k,y-35,712+892*k,y+35,VERMILION,3.8,sin(pi*k))
            a.rect(1470,y,268,74,VERMILION,select)
        a.text(f'{j:02d}',619,y,24,LEAD if j!=3 else VERMILION,'mono')
        for m,item in enumerate(row):
            x=(805,1005,1213,1472)[m]
            fg=LEAD if not j else INK
            if j==3 and m==3:
                fg=tuple(u*(1-select)+v*select for u,v in zip(INK,PAPER))
            a.text(item,x,y,42 if j else 33,fg,'mono' if j and m==3 else 'headline' if not j or j==3 else 'grotesk',.5)
        a.line(609,y+37,1738,y+37,LEAD if j in (0,4) else TEA,1.)
    done=expo(106.141,106.394,t)
    paste=snap(104.403,104.702,t)
    expose=expo(103.249,103.686,t)
    a.rect(1173,740,1128,185,INK,expose,6)
    a.line(783,675,783,810,HAIR,1.,expose*.78)
    a.text('周五',694,698,33,ASH,'headline',.5,expose,1.6)
    a.text('25',696,769,70,PAPER,'mono',.5,expose)
    a.text('乐队排练',839,703,45,PAPER,'lead',alpha=expose)
    a.text('三号棚',839,776,32,BRASS,'headline',alpha=expose,track=3.)
    a.line(1094,675,1094,810,HAIR,1.,expose*.78)
    a.text('新建日历提醒',1145,701,31,ASH,'grotesk',alpha=expose)
    n=sum(t>at for at in (104.781,104.944,105.052,105.224,105.359))
    a.text('20:00'[:n],1147,771,58,PAPER,'mono',alpha=expose)
    a.line(1148,808,1333,808,BRASS,1.87,expose)
    a.rect(1150+34.8*n,767,3.5,49,SIGNAL,paste*(1.-snap(105.51,105.795,t)))
    down=exp(-((t-106.129)/.089)**2)
    a.rect(1571,744,211-16*down,87-7*down,VERMILION,expose,5)
    a.text('保存',1572,743,39,PAPER,'headline',.5,expose*(1-done),2.5)
    if done:
        a.rect(1571,744,211,87,PAPER,done,5)
        a.text('已加入日历',1572,744,31,INK,'lead',.5,done)
    a.text('Claude',610,878,31,LEAD,'mono')
    a.line(808,878,1738,878,TEA,1.)
    a.line(808,878,808+930*done,878,VERMILION,2.08,done)
    x,y=1696.,285.
    for lo,hi,u,v,bend in [(101.798,102.458,1083,317,-65),(102.496,103.118,1437,486,46),
                  (103.649,104.398,1197,753,-53),(104.498,104.931,1376,731,-29),
                  (105.552,106.096,1597,753,18),(106.23,106.59,1701,808,-21)]:
        k=snap(lo,hi,t)
        x+=(u-x)*k
        y+=(v-y)*k+bend*sin(pi*k)
    for tk in (103.13,104.401,106.13):
        k=snap(tk,tk+.37,t)
        if k:a.ring(x,y,10+48*k,VERMILION,2.32,(1.-k)*.84)
    w=1.-.17*down
    col=INK if y<618 else PAPER
    # Filled tangential cross-section of the draper's pointer.
    for u,v,q in [((0,0),(4,53),(17,39)),((0,0),(17,39),(47,37)),((11,26),(28,63),(39,58)),((11,26),(39,58),(26,32))]:
        o=vec(x+u[0]*w,y+u[1]*w)
        f=np.linspace(.01,1.,49)
        h=vec(x+(v[0]+(q[0]-v[0])*f)*w,y+(v[1]+(q[1]-v[1])*f)*w)
        a.lines(np.broadcast_to(o,h.shape),h,col,1.22,.967)
class Studio(studio.Booth):
    layers=FunctionType(lab.Bench.layers.__code__,dict(vars(lab),desktop=agenda))
    def render(self,vertices):
        a=self.a;c=a.ctx;s=a.t
        press,screen=studio.windows_clock(s)
        if 98.28<s<98.945:screen=101.343+.474*(s-98.28)/.665
        self.program['edit']=(press,screen)
        self.meters.use(8)
        self.layers(a,c,s,press,screen if s<=103.30 else 108.)
def lift_caption(start,end,t):
    if abs(start-98.559)<.0005 or abs(start-98.659)<.0005:return snap(98.268,98.441,t)
    if abs(start-98.564)<.0005:return snap(98.526,98.680,t)
    return studio.ease(start,end,t)

def cast_gold(filename):
    shader=old.source(filename)
    if filename!='brass.frag':return shader
    # Surface features move in the die's coordinates. Key, fill and the
    # surrounding black cards remain fixed in the studio coordinate frame.
    shader=shader.replace('vec3 gold=vec3(.93,.62,.28);','vec3 gold=vec3(.882,.608,.329);')
    shader=shader.replace('vec3 dark=vec3(.174,.083,.031);','vec3 dark=vec3(.113,.074,.042);')
    return shader.replace('c*=.75+.29*smoothstep(-1.,.5,-p.y-.32*p.x);',r'''
        float burnish=.267+.712*polish;
        float pearl=dot(reflected,normalize(vec3(.375,-.627,.558)));
        float cold=exp(-sq((reflected.x-.732*reflected.y+.313)/.236));
        float blackCard=exp(-sq((reflected.y+.711*reflected.x-.128)/.247));
        vec2 localLight=p.xy+vec2(.49*cos(light),.51*sin(light));
        float caustic=exp(-sq((localLight.y+localLight.x*.22-.45)/.302));
        float fluting=exp(-sq((r-.916)/.009))+exp(-sq((r-.973)/.012));
        float brushing=sin(r*619.+11.*a)*.018+fleck*.045;
        c*=.941-.473*blackCard+.099*caustic+brushing;
        c*=.778+.296*smoothstep(-1.,.5,-p.y-.32*p.x);
        c*=vec3(.981,1.062,1.146);
        c+=ivory*(.131*cold*burnish+.342*fluting*(.23+.77*caustic)+.488*pow(max(.0,pearl),71.));
        c=mix(c,c*vec3(.888,.817,.746),clamp(1.-occlusion,.0,1.));
        c*=1.-.145*exp(-sq((r-.943)/.0027));''')

second_press=FunctionType(old.relief_press.__code__,dict(vars(old),source=cast_gold))

class Roll(old.Desk):
    title=FunctionType(studio.Session.title.__code__,dict(vars(studio),
              exam=exam,operation=operation,sound=patch_title,
              prize=FunctionType(studio.prize.__code__,dict(vars(studio),ease=lift_caption))))
    def text(self,s,x,y,size,*args,**kw):
        # Only the route annotations on the handwritten leaf. The hand,
        # equation, engraved dies, desktop and shared captions stay native.
        if self.frame_no<5764 and not self.in_caption and s in (
            '步行 9 公里  ·  时速 3 公里','停留 24 分钟','分钟','2024  AIME  I','第 1 题'):
            size=20
        return super().text(s,x,y,size,*args,**kw)
    def program(self,k):
        if k not in self.nodes:
            node=Studio(self,Reel.program(self,k))
            press=second_press(self.ctx)
            node.press.release()
            node.press=press
            self.nodes[k]=node
        return super().program(k)
    def material(self,k):
        src=super().material(k)
        src=src.replace('float touch=ramp(90.316,90.378,T)*(1.-ramp(90.391,90.979,T));',
            '''float touch=1.-ramp(90.391,90.874,T);
            vec2 relay=xy-vec2(885.,271.);
            c+=fire*.37*gauss(relay.y+.244*relay.x,1.2)*gauss(relay.x-47.,62.)*S(.0,7.,relay.x)*(1.-ramp(90.314,90.491,T));''')
        src=src.replace('return xy.x-2157.+2540.*ramp(101.041,102.225,value)-.107*h-.000104*h*h;',r'''
             float v=clamp((T-98.214)/.813,0.,1.);
             float turn=v-.11*sin(6.2831853*v);
             return xy.x-2160.+2540.*turn-.147*h-.000067*h*h;''')
        src=src.replace('float opacity=S(-1.8,2.2,front)*ramp(101.3,101.427,windowTime);',
           'float opacity=S(-1.8,2.2,front)*ramp(101.3,101.368,windowTime);')
        src=src.replace('float roll=sin(pi*ramp(101.041,102.225,pressTime));',
           'float roll=sin(pi*ramp(98.214,99.027,T));')
        src=src.replace('float arrive=ramp(101.467,102.134,windowTime);',
           'float arrive=ramp(98.24,98.838,T);')
        src=src.replace('.049*cos(1.1*(windowTime-101.2))*arrive;',
           'mix(.028,.049*cos(1.1*(windowTime-101.2)),ramp(98.973,99.412,T))*arrive;')
        src=src.replace('.63*gauss(front-28.,101.)','.21*gauss(front-28.,71.)')
        src=src.replace('1.29*sin(pi*rise);','.14*sin(pi*rise);')
        src=src.replace('float rise=ramp(106.398,107.519,windowTime);',
            '''float travel=clamp((windowTime-106.308)/1.248,0.,1.);
            float rise=travel-.086*sin(6.2831853*travel);''')
        src=src.replace('vec2 bent=xy+vec2(-56.,23.)*gauss(edge,88.);','''vec2 bent=xy+vec2(-98.,24.)*gauss(edge,88.);
         bent.y+=11.*sin(.008*bent.x)*gauss(edge+44.,114.);''')
        return src

class Mixing(old.Booth):
    title=patch_title

def choose(i):
    if i<4902:return Rain
    if i<5419:return Coil
    if i<6195:return Roll
    return Mixing
