"""Sections 05 to 07. All camera classes return full-song Journal exposures."""
from pathlib import Path
import cv2
import numpy as np
from PIL import Image
from scenes.reels import Reel, gl
from scenes.edition import Fifth
from scenes.chorus import Vault
from scenes.cloud import Cloud
from scenes.deliberation import Thought, Passage
from scenes.projector import trace,source
from scenes.studio import Session
from scenes.harbour import Harbour
from .village import Village

HERE=Path(__file__).resolve().parent


def shader(name):
    return (HERE/name).read_text('utf8')


def change(src,old,new):
    if old not in src:
        raise RuntimeError('Unknown stage junction '+old[:49])
    return src.replace(old,new)


class Stock:
    native=1920
    def __init__(self,w=1920):
        if isinstance(self,Fifth):
            self.native=3840
        super().__init__(w)
        self.native=1920
        with Image.open('assets/edition/stock.png') as plate:
            self.stock_scan=self.ctx.texture(plate.size,3,plate.convert('RGB').tobytes())
        self.stock_scan.build_mipmaps()
        self.stock_scan.filter=gl.LINEAR_MIPMAP_LINEAR,gl.LINEAR
        self.stock_scan.anisotropy=8.

    def expose(self,i,n=None):
        self.stock_scan.use(15)
        return super().expose(i,self.samples(i) if n is None else n)

    def program(self,kind):
        if kind not in self.nodes:
            if kind=='mail':
                self.nodes[kind]=Village(self,Reel.program(self,kind))
            elif kind=='chorus':
                self.nodes[kind]=Projection(self,Reel.program(self,kind))
            else:
                super().program(kind)
                if kind=='laboratory':
                    press=relief_press(self.ctx)
                    self.nodes[kind].press.release()
                    self.nodes[kind].press=press
        node=self.nodes[kind]
        node.program['stockScan']=15
        self.stock_scan.use(15)
        return node

    def material(self,k):
        src=super().material(k)
        if k in ('mail','local','printshop'):
            src=lantern(src,k)
        elif k=='chorus':
            src=chorus(src)
        elif k=='laboratory':
            src=studio(src)
        else:
            raise ValueError(k)
        return shader('stock.glsl')+'\n'+src

    def samples(self,i):
        fast=any(a<=i<b for a,b in (
            (3021,3097),(3216,3398),(3498,3563),(3654,3761),(4002,4101),
            (4188,4278),(4321,4440),(4564,4632),(4770,4942),(5124,5180),
            (5331,5431),(5713,5780),(5848,5895),(5911,5961),(6133,6218),(6407,6454)))
        return 24 if fast else 12


class Letter(Stock,Fifth):pass
class Brass(Stock,Vault):pass
class Rain(Stock,Cloud):pass
class Coil(Stock,Thought):pass
class Desk(Stock,Session):pass
class Booth(Stock,Harbour):pass


def choose(i):
    if not 3005<=i<6454:
        raise ValueError('Middle camera frames span [3005, 6454)')
    if i<3350:return Letter
    if i<3718:return Brass
    if i<4385:return Letter
    if i<4902:return Rain
    if i<5419:return Coil
    return Desk if i<6195 else Booth


def lantern(src,k):
    if k in ('mail','local'):
        src=change(src,'float grain=noise(q*vec2(1174,2500));',
             '''vec3 detail=feel(q*1488.+vec2(j*359.,82.));
             float grain=.53+.46*detail.b+.203*detail.g+.38*(noise(q*vec2(1174,2500))-.5);''')
        src=change(src,'return c*op;', '''float corner=length(abs(q)-vec2(.112,.278));
          float cutline=gauss(corner-.0042,.00089)+.18*gauss(corner-.007,.0012);
          c*=.98+.13*detail.b+.035*detail.g;
          c+=ivory*cutline*(.241+.659*beam)*(1.-opening);
          c+=bronze*gauss(d+.012,.00072)*(.161+.267*beam);
          return c*op;''')
    if k=='mail':
        src=change(src,'raw.a< -14.? .51:smoothstep(1.,12.-9.5*focus,abs(raw.a))',
            '''raw.a< -14.? .18+.137*ramp(55.28,55.69,T):
            smoothstep(1.36,12.-7.34*focus,abs(raw.a))''')
        src=change(src,'vec3 c=textureLod(hamlet,pos,blur*2.6).rgb;', '''
            vec3 c=textureLod(hamlet,pos,blur*2.35).rgb;
            float fstop=blur*blur*2.46;
            if(fstop>.16){
                vec3 b=vec3(0.);
                for(int j=0;j<6;j++){
                    float a=2.39996*float(j);
                    vec2 d=vec2(cos(a),sin(a))*sqrt(float(j)+.5)/vec2(1920.,1080.);
                    b+=textureLod(hamlet,pos+d*fstop,1.58*blur).rgb;
                }
                c=mix(c,b/6.,.43*blur);
            }''')
        src=change(src,'float through=raw.a< -14.?ramp(55.31,55.768,T):ramp(55.793,55.831,T);',
           '''float through=raw.a< -14.?ramp(55.364,55.787,T):ramp(55.715,55.828,T);''')
        src=change(src,'vec3 sheet=texturePaper(q*.382);','''
            vec3 pulp=feel((q+.72)*1461.);
            vec3 sheet=texturePaper(q*.382)*(.988+.049*pulp.r+.077*pulp.g);''')
        src=change(src,'sheet=mix(sheet,wax,seal);','''
            float swirl=sin(114.*r+3.3*noise(q*61.));
            wax*=.86+.109*swirl+.17*pulp.g;
            wax+=vec3(.97,.566,.326)*(.463*gauss(r-.152,.002)*gauss(q.x+.06,.073)
               +.142*gauss(r-.102,.006)*gauss(q.y+.09,.018));
            sheet=mix(sheet,wax,seal);''')
    if k in ('local','printshop'):
        src=change(src,'metal*=.57+.54*layer+.086*noise(1729.*q);',
            '''metal*=.59+.52*layer+.047*noise(1729.*q)+.16*feel(q*1462.).b;
            metal+=bronze*.14*gauss(q.y-.31*q.x+.12,.034)*gauss(r-.271,.092);''')
    if k=='printshop':
        src=change(src,'float width=mix(.083+3.965*bloom,1.033,pull);',
            'float width=mix(.083+1.36*bloom,1.033,pull);')
        src=change(src,'float pull=ramp(62.248,62.994,T)','float pull=ramp(62.226,62.874,T)')
        src=change(src,'float reveal=ramp(.565,.973,pull);',
            'float reveal=ramp(.224,.914,pull);')
        src=change(src,'float mask=1.-S(.076+.95*reveal,.079+1.02*reveal,glint.x+glint.y);',
            'float mask=mix(1.-S(.044,.083,glint.x+glint.y),1.,reveal);')
        src=change(src,'vec3 paper5=art*texturePaper(z*1.33);',
            '''vec3 pulp=feel(z*1582.+317.);
            vec3 paper5=art*texturePaper(z*1.33)*(.962+.088*pulp.r+.112*pulp.g);
            paper5*=.959+.105*gauss(z.x+.31*z.y+.246-.051*cos(1.51*T),.437);''')
        src=change(src,'art*=1.-.47*gauss(edge,.009);','''
            art*=1.-.47*gauss(edge,.009);
            art+=ivory*(.12*gauss(edge+.013,.0027)
               +.034*gauss(q.x+.36*q.y-.35*sin(2.79*T),.066));
            art*=1.+.036*feel(q*1692.+vec2(1123.*col,0.)).g;''')
    return src


class Projection(Passage):
    """Transport the original 30 Hz Tokyo negative along measured motion.

    Forward/backward consistency controls occlusion rejection. The velocity
    estimate is cached across all shutter samples and the next half frame.
    """
    @staticmethod
    def film_stock(src):
        src=Passage.film_stock(src)
        src=change(src,'uniform sampler2D pages;', 'uniform sampler2D pages, currentFlow, stockScan;')
        src=change(src,'vec3 col=mix(texture(movie,q).rgb,texture(tween,q).rgb,phase);','''
            vec4 travel=texture(currentFlow,q);
            float sub=clamp(phase+.5*(fract(song*60.+.5)-.5),0.,1.);
            vec2 fwd=travel.rg*vec2(1./640.,1./360.);
            vec2 back=travel.ba*vec2(1./640.,1./360.);
            vec3 old=texture(movie,q-fwd*sub).rgb;
            vec3 future=texture(tween,q-back*(1.-sub)).rgb;
            float error=length(travel.rg+travel.ba);
            float edge=smoothstep(.41,2.25,error)+smoothstep(.11,.41,length(old-future));
            float fraction=mix(sub,smoothstep(.24,.76,sub),min(1.,edge));
            vec3 col=mix(old,future,fraction);''')
        src=change(src,'negative=mix(negative,vec3(lum),.52)*vec3(1.163,1.016,.841);',
            '''negative=mix(negative,vec3(lum),.411)*vec3(1.103,1.017,.901);
            negative*=1.+.031*(texture(stockScan,(filmUV+vec2(t*.052,0.))*.682).g-.5);''')
        return change(src,'float distEdge=.718-abs(v);','''
            vec3 cotton=texture(stockScan,vec2(f*.778,v*.172)+vec2(0.,.147*float(layer))).rgb-.5;
            tint*=.98+.071*cotton.r+.102*cotton.g;
            float distEdge=.718-abs(v);''')

    def __init__(self,a,base):
        super().__init__(a,base)
        self.vel=a.ctx.texture((640,360),4,dtype='f2')
        self.vel.repeat_x=self.vel.repeat_y=False
        self.reel.program['currentFlow']=12
        self.reel.program['stockScan']=15
        self.detection=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM)
        self.detection.setFinestScale(0)
        self.detection.setVariationalRefinementIterations(4)
        self.motion_key=-1
        self.greys=[None,None]

    def load(self,i):
        sample,self.level=trace(self.song,i)
        self.signal.write(sample)
        self.frame=i
        j=i+self.advance
        self.k=max(0,(j-4644)//2)
        if not (4530<=j<=5087 and i/60<=self.film_end+.05):
            return
        for index,at in enumerate((self.k,self.k+1,self.k+48)):
            slot=at%2 if index<2 else 2
            if self.cache[slot]==at:continue
            video=self.a.movie if index<2 else self.secondary
            if int(video.get(1))!=at:video.set(1,at)
            ok,im=video.read()
            assert ok and im.shape==(1080,1920,3)
            self.planes[slot].write(im)
            self.cache[slot]=at
            if slot<2:
                im=cv2.resize(im,(640,360),interpolation=cv2.INTER_AREA)
                self.greys[slot]=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY)
        if self.motion_key==self.k:return
        x,y=self.greys[self.k%2],self.greys[1-self.k%2]
        f=self.detection.calc(x,y,None)
        b=self.detection.calc(y,x,None)
        velocity=np.concatenate([f,b],axis=2).clip(-46.,46.).astype('f2')
        self.vel.write(velocity.tobytes())
        self.motion_key=self.k

    def render(self,vertices):
        self.vel.use(12)
        super().render(vertices)


def chorus(src):
    src=change(src,'vec3 render(vec2 p){','vec3 pickup(vec2 p){')
    src=change(src,'float amp=1.57+(2.43+58.*abs(tone))*modulate;',
        '''float amp=1.57+(2.43+53.*abs(tone))*modulate;
        float ridge=abs(abs(q.y)-crown)-amp;''')
    src=change(src,'pool+=mask*line;', '''
        float signalEdge=gauss(ridge,1.445)*modulate;
        pool+=mask*(line*(1.-.28*modulate)+ivory*(.34*signalEdge+.18*gauss(d,1.97)));
        pool+=bronze*.146*mask*gauss(ridge-4.,6.7);
    ''')
    src=change(src,'float brass=.277+.48*illum+.133*noise(q*1.78)+.262*reflection;',
        '''float brass=.281+.49*illum+.102*noise(q*1.78)+.267*reflection;
        brass+=.176*feel(q*1.833).b;''')
    return src+'\n'+shader('pickup.glsl')


def relief_press(ctx):
    # Differentiate the die in medal coordinates. The same scratch follows
    # the engraved crest on its rotation into the desk lamp.
    metal=source('brass.frag')
    metal=change(metal,'uniform sampler2D die;','uniform sampler2D die, stockScan;')
    metal=change(metal,'float fleck=rand(floor(p*1477.+point.z*7.))-.5;','''
        vec3 stamp=texture(stockScan,p*.271+vec2(.523+.318*unit,.572)).rgb-.5;
        float fleck=.76*(rand(floor(p*1477.+point.z*7.))-.5)+.34*stamp.b;''')
    metal=change(metal,'slope+=fleck*.084+.021*p*sin(r*2009.);','''
        slope+=fleck*.049+.017*p*sin(r*1777.);
        slope+=vec2(stamp.g*.071,stamp.b*.116)+vec2(-p.y,p.x)*.008*cos(74.*r);''')
    metal=change(metal,'c*=.739+fleck*.083;', '''
        float rim=exp(-sq((r-.968)/.011))+.42*exp(-sq((r-.906)/.0027));
        float bounce=exp(-sq((reflected.x-.34*reflected.y+.714)/.116));
        c+=ivory*(.159*bounce+.26*rim)*(.67+.21*N.z+.49*stamp.b);
        c*=.731+fleck*.069+.093*stamp.b;
        c=mix(c,c*vec3(.979,1.023,1.063),.27+.613*polish);''')
    pg=ctx.program(vertex_shader=source('brass.vert'),fragment_shader=metal)
    pg['die']=6
    pg['stockScan']=15
    return ctx.vertex_array(pg,[])


def studio(src):
    src=change(src,'float grain=noise(sxy*vec2(.472,1.893));',
          '''vec3 drawn=feel(sxy*1.429);
          float grain=.45+.42*drawn.b+.167*drawn.r+.256*(noise(sxy*vec2(.472,1.893))-.5);''')
    src=change(src,'float blur=.094+.44*gauss(panel.y+418.,96.)+1.34*sin(pi*rise);',
          '''float blur=.063+.281*gauss(panel.y+418.,84.)+1.29*sin(pi*rise);
          blur+=1.63*gauss(pane+3.,19.);''')
    src=change(src,'b+=ghost*(.61+.39*grain);', '''
        vec2 lightbox=reflected-vec2(341.+36.*sin(T*1.89),-398.);
        lightbox.y+=.396*lightbox.x;
        float overhead=gauss(lightbox.x,298.)*gauss(lightbox.y,52.);
        float vent=gauss(lightbox.x,337.)*gauss(lightbox.y-62.,12.);
        float catch0=gauss(pane+8.2,1.17);
        float catch1=gauss(pane+3.,1.32);
        vec3 aTint=mix(vec3(.768,.846,1.),ivory,.44+.452*sin(T*.872));
        ghost+=aTint*(.133*overhead+.053*vent+.12*catch0*(.33+.67*sill));
        ghost+=bronze*.252*catch1*(.247+.753*rail);
        b*=1.-.143*gauss(pane+.9,12.)-.127*gauss(pane+8.2,1.55);
        b+=ghost*(.86+.24*grain);
    ''')
    src=change(src,'vec3 fold=vec3(.848,.751,.609)*(.945+.055*fibre);',
          '''vec3 fold=vec3(.838,.733,.615)*(.924+.056*fibre)*glancing(bent);
          fold*=.942+.13*gauss(edge+39.,32.)-.083*gauss(edge+104.,8.);
          fold+=bronze*.094*gauss(edge+12.,1.55);''')
    src=change(src,'c=develop(p,xy,c,edit.x);else c=desk(xy);','''
          c=develop(p,xy,proofPaper(xy,c),edit.x);else c=desk(xy);''')
    src=change(src,'float grain=noise(pos.xy*vec2(.43,2.6));','''
        vec3 relief=feel(pos.xy*1.447+pos.z*vec2(1.21,-.234));
        float grain=.52+.544*relief.b+.22*(noise(pos.xy*vec2(.43,2.6))-.5);''')
    src=change(src,'float weave=grille(cloth,spec);','''
        float weave=grille(cloth,spec);
        float pore=sin(.53*cloth.y-.43*cloth.x)*cos(.47*cloth.x+.39*cloth.y);
        weave*=.941+.061*pore+.099*relief.b;''')
    src=change(src,'vec3 dieMetal=alloy(n,eye,pos,brass,.92);',
          '''vec3 dieMetal=alloy(n,eye,pos,brass,.864)*(.959+.149*relief.b);
          dieMetal+=ivory*.13*gauss(l.x-.613+.24*l.y,.053);''')
    src=change(src,'float ridge=mod(wall.x+.009*wall.y,68.)-34.;',
          '''float slat=floor((wall.x+.009*wall.y)/68.);
          float ridge=mod(wall.x+.009*wall.y,68.)-34.;
          float oak=noise(vec2(wall.x*.046+sin(slat),wall.y*.0065+.23*slat));
          float fibre=feel(vec2(wall.x*1.19+slat*81.,wall.y*.628)).b;
          float fillet=gauss(ridge+8.,1.8)*(.381+.63*oak);
          c*=1.-.206*fillet+.046*fibre;
          c+=brass*.044*gauss(ridge-8.,2.11)*oak*gauss(q.y+172.,211.);''')
    src=change(src,'float led=gauss(u,.207)*gauss(fract(delta/22.)-.5,.255);',
          '''float led=gauss(u,.207)*gauss(fract(delta/22.)-.5,.255);
          led*=.62+.32*noise(vec2(floor(f),floor(delta/22.)))+.192*amp;''')
    return src
