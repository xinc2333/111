"""09 and 10. Same optical camera and shutter, retimed around the physical paper."""
from pathlib import Path
from types import FunctionType
import cv2, moderngl as gl, numpy as np
from scenes.baton import FilmActor
from scenes.horizon import outset
from scenes.reels import Reel
from scenes.relay_10 import Camera
from scenes.stereo import Native9
from scenes.proof_09 import headlines
from scenes import post_10, rush
from tools.compositing.late import RefinedNine,RefinedTen,replace,span
from . import plates as p
from . import impressions
HERE=Path(__file__).resolve().parent
FILM=HERE.parents[2]/'assets/edition/chair'
def glsl(name):return (HERE/(name+'.glsl')).read_text('utf8')+'\n'

class ScorePress(rush.Table):
    # Use this score sheet only for the workshop camera.
    render=FunctionType(rush.Table.render.__code__,dict(vars(rush),scores=impressions.scores))

class Archive(Native9,ScorePress):
    def render(self,vertices):
        # Once the score certificate clears, reuse its high-precision
        # backing as a printed, fully inked leaf in the camera frustum.
        a=self.a
        if a.t>=157.68 and not getattr(self,'sealed',False):
            c=a.ctx
            self.side.use();self.side.clear()
            c.enable(gl.BLEND);a.atlas.use(0)
            c.blend_func=gl.SRC_ALPHA,gl.ONE_MINUS_SRC_ALPHA,gl.ONE,gl.ONE_MINUS_SRC_ALPHA
            p.question(a)
            a.flush()
            c.disable(gl.BLEND)
            c.blend_func=gl.SRC_ALPHA,gl.ONE_MINUS_SRC_ALPHA
            self.second.build_mipmaps()
            self.second.filter=gl.LINEAR_MIPMAP_LINEAR,gl.LINEAR
            self.sealed=True
        super().render(vertices)

class Studio(RefinedNine):
    archive_start=156.0
    discovery_plate=staticmethod(p.records)
    insert9=p.prompt
    def program(self,k):
        if k not in self.nodes:self.nodes[k]=Archive(self,Reel.program(self,k))
        return self.nodes[k]
    def title(self,s):
        if 131.032<s<134.59:return p.meter(self,s)
        if 134.59<=s<147.5:
            if s<139.36:impressions.contact(self,s)
            if 139.109<s<143.396:impressions.evolve(self,s)
            if 143.938<s<147.422:impressions.reel(self,s)
            return
        if s>157.8:
            if s>159.11:headlines(self,s)
            return
        super().title(s)
    def material(self,k):
        src=super().material(k)
        src=span(src,'    float blur=.19','    return bg*(1.-stroke.a)','    vec4 stroke=texture(page9,uv);')
        for before,after in [
            ('const vec3 ind9=vec3(.162,.391,.717);','const vec3 ind9=vec3(.605,.445,.289);'),
            ('vec3(.253,.658,.91)','vec3(.817,.776,.719)'),
            ('vec3(.24,.43,.66)','vec3(.83,.573,.332)'),
            ('vec3(.27,.39,.55)','vec3(.52,.39,.25)'),
            ('vec3(.56,.721,.835)','vec3(.826,.789,.721)'),
            ('vec3(.04,.034,.092)','vec3(.058,.043,.032)'),
            ('vec3(.75,.89,1.03)','vec3(.86,.825,.79)'),
            ('vec3(.29,.41,.48)','vec3(.454,.431,.401)'),
            ('vec3(.052,.052,.061)','vec3(.037,.035,.033)'),
            ('vec3(.045,.034,.026)','vec3(.031,.025,.018)'),
            ('vec3(.067,.058,.052)','vec3(.016,.013,.010)'),
            ('vec3(.07,.09,.107)','vec3(.093,.089,.077)'),
            ('vec3(.842,.813,.754)','vec3(.784,.753,.705)'),
            ('c+=wood*desk;', 'c+=wood*desk*mix(1.,.42,mc3(134.5,134.92,T));'),
            ('c+=bronze*.091*gauss(v.x+v.y*.53-455.,121.)*desk;',
             'c+=bronze*.037*gauss(v.x+v.y*.53-455.,121.)*desk;'),
            ('vec3(.19,.103,.043)*gauss(q.x,695.)','vec3(.078,.042,.019)*gauss(q.x,695.)'),
            ('float m=gauss(d+.4,1.32)+.32*gauss(d+7.,2.9)+.51*gauss(d+17.,1.4);',
             'float m=gauss(d+.4,.77)+.23*gauss(d+7.,1.1)+.46*gauss(d+17.,.8);'),
            ('float wire=gauss(cell.y,1.66)*.52+gauss(cell.y+2.,1.14)*.495;',
             'float wire=gauss(cell.y,.74)*.61+gauss(cell.y+2.,.67)*.219;'),
            ('float pulse9=ramp(139.394','float pulse9=strike(139.394'),
            ('float detach=ramp(141.699,142.274,T);','float detach=mc3(141.699,142.274,T);'),
            ('1.02*ivory*gauss(scan,7.)','1.09*fire*gauss(scan,2.85)'),
            ('float drag=ramp(151.562,152.449,T);','float drag=mc3(151.562,152.449,T);'),
            ('float drop=ramp(126.937,127.638,T);','float drop=mc3(126.762,127.623,T);'),
            ('float blank=ramp(127.604,127.793,T);','float blank=mc3(127.397,127.816,T);'),
            ('float size=1.+.026*app+.027*push-.303*drop+.016*invitation;',
             '''float tray9=mc3(127.768,128.613,T);
    q.x+=283.*tray9;
    float size=1.+.026*app+.027*push-.303*drop+.016*invitation+.211*tray9;'''),
            ('pivot=mix(pivot,vec2(322.,756.),park);',
             '''pivot=mix(pivot,vec2(322.,756.),park);
    pivot.x-=708.*mc3(127.742,128.561,T)*(1.-mc3(133.374,133.964,T));'''),
            ('float curve9=60.*exp2(clamp((q.y+289.)/144.,-.6,4.1));',
             'float curve9=60.*exp2(clamp((289.-q.y)/144.,-.6,4.1));'),
            ('float v=(q.y-(-289.+a*144.)*lens);',
             'float v=(q.y-(289.-a*144.)*lens);'),
            ('v=mix(v,(xy.y-757.)/(1.+van*1.11),van);',
             'v=mix(v,(xy.y-394.)/(1.+van*1.11),van);'),
            ('vec2(807.,hei),31.','vec2(807.,hei),11.'),
            ('vec2(837.,419.),62.','vec2(829.,407.),25.'),
            ('vec2(835.,415.),59.','vec2(827.,404.),23.'),
            ('q.y+293.,1.','q.y+293.,.82'),
            ('float carry=ramp(134.165,135.151,T);','float carry=mc3(134.13,135.016,T);'),
            ('pivot.x=mix(pivot.x,1292.,ramp(134.036,135.126,T));',
             'pivot.x=mix(pivot.x,1292.,mc3(133.974,134.841,T));'),
            ('pivot.y=mix(pivot.y,427.+7.*sin(2.12*T),carry);',
             'pivot.y=mix(pivot.y,427.,mc3(134.008,134.922,T));'),
            ('float yaw=.164+.29*(1.-show)-.081*park-.036*carry-.097*paint+.141*small;',
             'float yaw=.126+.29*(1.-show)-.081*park-.036*carry-.067*paint+.141*small;'),
            ('float scale=mix(.433,.276,park)+(.701+.011*sin(T*2.7))*carry-.647*small;',
             '''float scale=mix(.433,.276,park)+.701*carry-.647*small;
    float pivot9=sin(pi*mc3(134.076,134.945,T));
    q.x/=1.-.247*pivot9;
    q.y+=.079*q.x*pivot9;'''),
            ('q/=scale*(1.+.000093*q.x*(1.-small)-.00004*q.y*(1.-small));',
             '''q/=scale*(1.+.000093*q.x*(1.-small)-.00004*q.y*(1.-small));
    float crease9=q.x+.374*q.y-927.+1841.*carry;
    q.y+=pivot9*22.*gauss(crease9,161.);'''),
            ('c=mix(c,out9,aa9(cut));','''out9*=1.-.218*pivot9*gauss(crease9+44.,67.);
        out9+=bronze*.324*pivot9*gauss(crease9,3.37);
        c=mix(c,out9,aa9(cut));
        c+=fire*.524*pivot9*gauss(cut,2.4)*gauss(q.y-417.,38.);'''),
            ('float van=ramp(134.264,134.953,T);','float van=mc3(134.067,134.767,T);'),
            ('float f=ramp(148.249,149.071,T);','float f=mc3(148.253,149.145,T);'),
            ('float zoom=ramp(148.57,149.493,T);',
             'float zoom=mc3(148.67,149.482,T);'),
            ('rot(-.184+.23*f)','rot(-.119+.165*f)'),
            ('float div=1.+p.y*.000683*(1.-zoom);',
             'float div=1.+p.y*.000421*(1.-zoom);'),
            ('vec2 m=p/(div*(.462+.57*f+11.31*pow(zoom,4.)));',
             'vec2 m=p/(div*(.676+.102*f+8.87*pow(zoom,3.)));'),
            ('m.y+=1596.*(1.-f);','m.y+=32.*(1.-f);'),
            ('float diamond=length(grid*vec2(.75,1.));',
             '''float diamond=length(grid*vec2(.75,1.));
    vec2 wear9=vec2(hash(grid-4.87),hash(grid+9.57))-.5;
    q=rot((n-.5)*.152*step(.36,diamond))*
        (q-wear9*vec2(21.9,11.2)*step(.36,diamond));'''),
            ('(n-.5)*.19*(1.-root)','(n-.5)*.353*(1.-root)'),
            ('vec2(9.*cos(9.*n),9.*sin(7.*n))','vec2(13.*cos(9.*n),15.*sin(7.*n))'),
            ('vec2 pen=rot(.109+.25*n)*(q-vec2(91.,-11.));',
             '''vec2 pen=rot(-.056+.389*n-.17*wear9.x)*
        (q-vec2((93.+wear9.x*13.)*(1.-2.*step(.73,top9)),-11.+wear9.y*37.));'''),
            ('float back=rounded(q-vec2(0.,91.),vec2(48.,28.),13.);',
             '''vec2 seat9=rot(.383*wear9.x)*(q-vec2(19.*wear9.y,88.+9.*wear9.x));
    float back=rounded(seat9,vec2(48.,26.),11.);'''),
            ('vec2 leg=q-vec2(.0,91.);','vec2 leg=seat9;'),
            ('float day9=.154+.65*slat-.39*mullion;',
             '''float day9=.146+.715*slat-.449*mullion;
    day9*=.415+.59*gauss(m.y-.342*m.x+174.,728.);'''),
            ('float layer9=rounded(rot((top9-.5)*.052)*(sheet-vec2(-.7,2.13)),vec2(67.,49.),.21);',
             '''float layer9=rounded(rot((top9-.5)*.202)*
         (sheet-vec2(-.7,2.13)-wear9*vec2(8.,7.)),vec2(67.,49.),.21);'''),
            ('c+=ivory*.106*gauss(edge10,17.)*flare;', '''c+=ivory*.106*gauss(edge10,17.)*flare;
    float chord=mc3(148.047,148.235,T)*(1.-mc3(149.069,149.34,T));
    float ray=gauss(xy.x-405.,438.)*gauss(xy.y-247.,314.);
    c*=1.-.809*chord*ray;'''),
            ('float flare=gauss(diamond+f*13.-8.4,1.23);',
             'float flare=gauss(diamond+f*11.-8.4,1.23)*.415;'),
            ('float phase=ramp(147.396,148.298,T);',
             'float phase=mc3(147.397,148.284,T);'),
            ('float w=mix(670.,31.,phase);','float w=mix(635.,44.,phase);'),
            ('float turn=ramp(147.453,148.157,T);','float turn=mc3(147.442,148.129,T);'),
            ('side+=ivory*(.55*gauss(k,.0041)+.186*gauss(k,.047));',
             '''side+=bronze*(.41*gauss(k,.0041)+.156*gauss(k,.047));
    side+=fire*.281*gauss(k,.014)*gauss(v.y-.32,.467);'''),
            ('float now=T-156.43;', 'float now=max(0.,T-156.624);'),
            ('float speed=now*1.247+.991*now*now+.56*now*now*now;',
             'float speed=now*.952+.766*now*now+.394*now*now*now;'),
            ('float near9=ramp(156.427,156.905,T);','float near9=mc3(156.129,156.527,T);'),
            ('float push=ramp(156.024,156.982,T);','float push=.073*mc3(155.483,156.299,T);'),
            ('float gate=ramp(149.153,149.563,T);','float gate=mc3(149.129,149.643,T);'),
            ('float arrival=S(157.696,158.242,T);','float arrival=strike(157.696,158.154,T);'),
            ('float slip=S(159.117,159.317,T);','float slip=mc3(158.945,159.246,T);'),
            ('float g=S(.0,.4,arrival)*(1.-ramp(158.896,159.238,T));',
             '''vec2 print9=(q+vec2(960.,471.))/vec2(1920.,1080.);
        vec4 black9=texture(score25,vec2(print9.x,1.-print9.y));
        float g=S(.0,.4,arrival)*(1.-mc3(158.885,159.225,T));
        leaf=mix(leaf,leaf*(1.-black9.a)+black9.rgb,1.-mc3(.37,.84,slip));
        float glow9=sin(pi*mc3(158.437,159.171,T));
        vec2 locus=xy-mix(vec2(758.,613.),vec2(758.,707.),mc3(158.676,159.148,T));
        leaf+=bronze*.29*gauss(length(locus),37.)*glow9;'''),
        ]:
            if before not in src:raise ValueError(before)
            src=src.replace(before,after)
        i=src.index('vec3 answer9(')
        src=src[:i]+span(src[i:],'    vec3 c=sky;','    float entry=',glsl('turn'))
        return glsl('motion')+src

class Physical(FilmActor):
    """A garment correction from the same frame and lens of the same take.
    The supplied geometry and registration match before the material taper.
    After frame 9773, the complete scene becomes a print."""
    @staticmethod
    def read(path):
        frame=cv2.imread(str(path),cv2.IMREAD_UNCHANGED)
        if frame is None or frame.shape!=(1440,2560,4) or frame.dtype!=np.uint16:
            raise ValueError('Missing or invalid 16-bit Cycles source '+str(path))
        return frame
    @classmethod
    def bounce(cls,i,rgba):
        # The ambient and sunset passes share the same pose and lens.
        # Soften only the change of light under the narrow slat shadow.
        # Keep all texture, grain and depth of field from this shutter.
        weight=p.cubic(9634,9639,i)*(1.-p.cubic(9648,9654,i))
        if weight<=0.:return
        layer='hands' if i<9643 else 'edge' if i<=9651 else 'fall'
        ambient=cls.read(FILM/layer/f'{i}.png')
        roi=np.s_[215:700,150:800]
        current=rgba[roi]
        relight=current[:,:,:3].astype(np.float32)-ambient[roi][:,:,:3].astype(np.float32)
        soft=cv2.resize(relight,(130,97),interpolation=cv2.INTER_AREA)
        light=cv2.resize(cv2.GaussianBlur(soft,(0,0),7.07),(650,485),interpolation=cv2.INTER_CUBIC)
        y,x=np.ogrid[215:700,150:800]
        strength=weight*np.exp(-.5*(((x-441.)/119.)**2+((y-478.)/67.)**2)**2)
        strength*=(current[:,:,3]/65535.)**2
        add=np.maximum(.941*light-relight,0)
        add=np.minimum(add,np.array([6814.,5900.,12017.],dtype=np.float32))
        current[:,:,:3]=np.minimum(current[:,:,:3]+strength[:,:,None]*add,65535.)
    def draw(self,s):
        from . import contact
        i=min(9773,max(9599,self.a.frame_no))
        if self.i==i:return
        place=FILM.parent/'window'
        path=place/'desk'/f'{i}.png'
        close=place/'far'/path.name
        if 9643<=i<9652:
            # Single-shutter shoulder geometry through the last nine ticks.
            rgba=self.read(place/'edge'/path.name)
            self.bounce(i,rgba)
        elif i<9643:
            # Both cloth passes use precisely the original pose at this tick.
            # Enter the hand detail while it moves into focus. Return to the
            # broad light as the chair draws away from the lens.
            def cloth(layer):
                img=self.read(place/layer/path.name)
                if layer=='hands':self.bounce(i,img)
                return img
            w=p.cubic(9633,9639,i)
            if w<=0.:rgba=cloth('coat')
            elif w>=1.:rgba=cloth('hands')
            else:rgba=cv2.addWeighted(cloth('coat'),1.-w,cloth('hands'),w,0.)
        elif i<9670:
            grip=place/'fall'/path.name
            w=p.cubic(9633,9639,i)*(1.-p.cubic(9664,9670,i))
            rgba=self.read(grip)
            self.bounce(i,rgba)
            if w<1.:rgba=cv2.addWeighted(self.read(close),1.-w,rgba,w,0.)
        elif i<=9675:rgba=self.read(close)
        elif i<=9686:
            w=p.cubic(9675,9687,i)
            rgba=cv2.addWeighted(self.read(close),1.-w,self.read(path),w,0.)
        else:rgba=self.read(path)
        contact.shade(i,rgba)
        data=rgba.astype(np.float32)
        data*=1./65535
        data[:,:,:3]*=data[:,:,3:]
        self.tex.write(np.ascontiguousarray(data[::-1],dtype='f2'))
        self.tex.build_mipmaps()
        self.tex.filter=gl.LINEAR_MIPMAP_LINEAR,gl.LINEAR
        sky=self.read(place/'vapor'/path.name)
        self.sky.write(np.ascontiguousarray(sky[::-1].astype(np.float32)*(1./65535),dtype='f2'))
        self.sky.build_mipmaps()
        self.sky.filter=gl.LINEAR_MIPMAP_LINEAR,gl.LINEAR
        self.i=i

class Table(Camera):
    def __init__(self,a,base):
        self.a,self.base,self.program=a,base,base.program
        self.actor=Physical(a)
        self.program['puppet']=6
        self.actor.sky=a.ctx.texture((2560,1440),4,dtype='f2')
        self.actor.sky.swizzle='BGRA'
        self.actor.sky.repeat_x=self.actor.sky.repeat_y=False
        self.program['vapor']=7
        self.screens={}
        for i,u in enumerate(('workers','chat','slides')):
            self.program[u]=i+8
            tex=a.ctx.texture((a.w,a.h),4,dtype='f2')
            tex.repeat_x=tex.repeat_y=False
            self.screens[u]=(a.ctx.framebuffer([tex]),tex,i+8)
        self.deck=False
    def render(self,vertices):
        a=self.a;s=a.t
        if 9592<=a.frame_no<=9953:self.actor.draw(s)
        if 164.48<s<169.811:
            if not self.deck:
                self.draw('slides',p.deck,s)
                self.screens['slides'][1].build_mipmaps()
                self.screens['slides'][1].filter=gl.LINEAR_MIPMAP_LINEAR,gl.LINEAR
                self.deck=True
            self.draw('chat',p.chat,s)
        if 168.96<s<172.81:self.draw('workers',p.workers,s)
        if 170.81<s<172.61 and not getattr(self,'linked',False):
            # All four monthly slides have turned away. Reuse their full
            # resolution for the front glass of the sixteenth job.
            self.draw('slides',p.linked,s)
            self.screens['slides'][1].build_mipmaps()
            self.linked=True
        if s>=172.815 and not getattr(self,'bound',False):
            # Once the last compiler pane closes the same three plates
            # carry ink only. The leaf and the seal move in book space.
            self.draw('slides',p.press,174.)
            self.draw('chat',p.release,s)
            self.draw('workers',p.restricted,s)
            for _,tx,n in self.screens.values():
                tx.build_mipmaps()
                tx.filter=gl.LINEAR_MIPMAP_LINEAR,gl.LINEAR
            self.bound=True
        self.actor.tex.use(6)
        self.actor.sky.use(7)
        for fb,tx,n in self.screens.values():tx.use(n)
        self.base.render(vertices=vertices)

class Workshop(RefinedTen):
    @staticmethod
    def build_report(s):
        return p.expo(170.958,171.102,s)
    # Align the release date with the first legible GPT‑5 title, keeping
    # the downstream dates untouched.
    dates=[RefinedTen.dates[0],(9567,4600),*RefinedTen.dates[1:]]
    def scale_date(self,i):
        if not 9903<=i<10159:
            return super().scale_date(i)
        # The chronology marks the product, the file belongs to a demo.
        # Blank the monthly ticks while the fictional work month is in view.
        from timing.dial import HOT,SOFT
        f=p.cubic(9903,9919,i)*(1.-p.cubic(10142,10159,i))
        if f<1:
            from timing.dial import dial
            history=1.-f if i<9986 else p.cubic(10151,10159,i)
            restore=i if i<9986 else 10159
            dial(self,np.interp(restore,*zip(*self.dates)),history)
        if f>0:
            self.line(129,960,551,960,SOFT,1.,.68*f)
            self.line(340,932,340,968,HOT,1.,f)
            self.text('三月办公示例',340,995+9*(1.-f),20,HOT,'body500',.5,p.cubic(.48,.96,f),2.)
    def program(self,k):
        if k not in self.nodes:self.nodes[k]=Table(self,Reel.program(self,k))
        return self.nodes[k]
    def material(self,k):
        src=super().material(k)
        scene=span(glsl('lodge'),'        vec3 pic=texture(puppet','        pic=mix(pic,imStock',glsl('window'))
        scene=replace(scene,'area*=1.-.622*gauss(max(cut*z-22.,0.),59.-29.*fold)*pin;',
                      'area*=1.-(.622-.528*fold)*gauss(max(cut*z-13.,0.),59.-38.*fold)*pin;')
        src=span(src,'    if(T>159.887&&T<163.199){','    if(T>=165.882',scene)
        src='uniform sampler2D vapor;\n'+src
        src=replace(src,'vec3 gazette(vec2 xy,vec3 desk){',glsl('book')+'vec3 gazette(vec2 xy,vec3 desk){')
        src=span(src,'    float lift=sin(pi*change);','    float slit=abs(q.x)/1080.;',glsl('print'))
        src=replace(src,'    if(T>167.47&&T<172.604)c=workshop(xy,c);',glsl('fan')+
                    '    if(T>=168.947&&T<172.604)c=workshop(xy,c);')
        # Only the post-Keynote glass panes take the new perspective. Keep
        # the same sampling of each physical leaf through the first turn.
        src=span(src,'    vec2 q=rot(.022-.048*team','    vec2 grid=clamp(floor(2.*q/zone',
                 glsl('compiler'))
        src=replace(src,'if(d>14.)return c;','if(d>14. && final10<=0.)return c;')
        src=replace(src,'    return c;\n}\n// Bound announcements',
                    glsl('linked')+'    return c;\n}\n// Bound announcements')
        for a,b in [
            ('vec3(.091,.155,.219)','mix(vec3(.089,.144,.223),vec3(.088,.057,.033),mc3(165.048,165.494,T))'),
            ('vec3(.113,.334,.52)','mix(vec3(.114,.334,.624),vec3(.359,.203,.094),mc3(165.048,165.494,T))'),
            ('vec2(.477,.459)','vec2(.477,.477)'),
            ('vec2(.952,.915)','vec2(.952,.952)'),
            ('vec3 desk=studyTable(xy);','''vec3 desk=studyTable(xy);
    float matte=mc3(165.295,166.67,T)*(1.-mc3(171.96,172.57,T));
    desk=mix(desk,vec3(.037,.034,.030)+desk*.133,matte);'''),
            ('c=glass10(c,q,edge+9.,z,368.*cos(T*1.13));',
             'c=mix(c,glass10(c,q,edge+9.,z,368.*cos(T*1.13)),.537);'),
            ('vec2(552.,354.),56.','vec2(552.,354.),24.'),
            ('vec2(584.,386.),83.','vec2(574.,376.),42.'),
            ('vec2 center=mix(vec2(1372.,567.),vec2(1265.-11.*coast,469.+29.*coast),team);',
             'vec2 center=mix(vec2(1288.,535.),vec2(1265.-9.*coast,469.+24.*coast),team);'),
            ('vec2 zone=vec2(896.,504.)*(1.+.182*team+.088*divide+.029*coast);',
             'vec2 zone=vec2(1112.,625.5)*(1.+.014*team+.049*divide+.029*coast);'),
            ('float divide=ramp(169.634,170.56,T);','float divide=mc3(169.634,170.56,T);'),
            ('float bank10=mc3(169.67,170.47,T);',
             '''// The same retreat runs across the turn from paper to glass.
    float release10=1.-mc3(168.526,169.267,T);
    center-=vec2(304.,31.)*release10;
    zone*=1.+.216*release10;
    float bank10=mc3(169.67,170.47,T);'''),
            ('vec2(.487,.476),sp','vec2(.477,.464),sp'),
            ('c=mix(c,vec3(.164,.123,.091),alpha*(1.-S(1.,3.,d)));',
             'c=mix(c,vec3(.109,.078,.044),alpha*(1.-S(.1,1.,d)));'),
            ('vec3(.027,.043,.053)*wash','vec3(.023,.017,.011)*wash'),
            ('c=mix(c,solder,glassRise*(1.-S(1.3,3.,d))*S(-4.7,-3.,d));',
             'c=mix(c,solder,glassRise*(1.-S(.16,.88,d))*S(-1.1,-.38,d)*.42);'),
            ('.63*glassRise);','.18*glassRise);'),
            ('float tap=ramp(167.481+.071*id,167.956+.083*id,T);',
             'float tap=strike(166.763+.068*id,167.444+.068*id,T);'),
            ('float teamPage=ramp(169.045+.053*id,169.413+.049*id,T);',
             'float teamPage=mc3(169.116+.044*id,169.436+.042*id,T);'),
            ('float team=ramp(169.035,169.569,T);',
             '''float team=ramp(169.035,169.569,T);
    float flagged=mc3(169.76,170.23,T)*(1.-mc3(172.01,172.36,T));
    c*=1.-.49*flagged;'''),
            ('bronze*alpha*(.235+.47*streak)*gauss(d,1.18)',
             'bronze*alpha*(.235+.47*streak)*(1.-.52*flagged)*gauss(d,1.08+.1*(1.-flagged))'),
            ('vec2 leaf=(at-grid2*leading)*sub-.5*extent;',
             '''vec2 leaf=(at-grid2*leading)*sub-.5*extent;
    vec2 slot=grid*2.+grid2;
    float module=slot.x+4.*slot.y;
    float localClock=T-170.456-.026*module;
    float signedOff=strike(.0,.15,localClock);
    float receipt=signedOff*(1.-mc3(.10,.43,localClock));
    // Each glass carrier rises slightly on its own check, then settles.
    leaf.y+=sp*(2.05*receipt+.82*cos(1.92*module));
    leaf*=1.+sp*(.012*sin(4.79*module)-.013*receipt);'''),
            ('panel+=vec3(.037,.024,.015)*gauss(leaf.x+.37*leaf.y-54.,73.);',
             '''float paneShift=leaf.x+.37*leaf.y-54.-31.*sin(1.15*module)*sp;
    panel+=vec3(.031,.021,.012)*gauss(paneShift,73.);
    panel+=sp*receipt*vec3(.093,.042,.011)*gauss(leaf.x-103.+27.*leaf.y/100.,87.);
    // The completed panes recede around the final kernel build.
    float lastJob=step(14.5,module);
    panel*=1.-sp*signedOff*(1.-lastJob)*(.197+.38*final10);
    panel*=1.-lastJob*mc3(.0,.09,final10);
    panel+=vec3(.105,.041,.008)*sp*signedOff*lastJob*gauss(leaf.y+57.,26.);'''),
            ('float turn=1.-S(-32.,32.,fold);','float turn=1.-S(-.72,.72,fold);'),
            ('color+=ivory*.237*gauss(fold,2.1)*sin(pi*teamPage);',
             '''float lift9=sin(pi*teamPage);
    color=mix(color,vec3(.606,.521,.384)*(.516+.549*gauss(fold-3.,6.)),
              (1.-S(-.54,.54,abs(fold)-7.))*lift9);
    color+=bronze*.41*gauss(fold,1.14)*lift9;'''),
            ('float dock=ramp(165.837,166.517,T);',
             'float dock=mc3(165.841,166.534,T);'),
            ('if(T>168.967&&T<169.655)c=mix(c,desk,ramp(168.979,169.363,T));',
             '''if(T>166.903&&T<169.655){
        // The receipt recedes into the desk as the last leaf is drawn.
        float veil=mc3(166.903,167.741,T);
        c=mix(c,desk,veil);
    }'''),
            ('vec2(960.-431.*dock,474.+21.*dock)','vec2(960.-568.*dock-151.*mc3(166.803,167.538,T),474.+21.*dock)'),
            ('1.092-.355*dock+.017*cos(3.2*T)','1.092-.511*dock+.003*cos(3.2*T)-.254*mc3(166.803,167.538,T)'),
        ]:
            if a not in src:raise ValueError(a)
            src=src.replace(a,b)
        return glsl('motion')+src
    def title(self,s):
        if s<159.806:outset(self,s)
        if 159.405<s<162.19:
            u=p.expo(159.432,159.886,s)
            lift=p.cubic(159.759,160.298,s)
            k=u*(1.-p.cubic(160.399,160.678,s))
            x=954+459*lift
            y=481-319*lift
            scale=.854+.146*u-.48*lift
            self.image('openai',x-424*scale,y,229*scale,229*scale,impressions.WHITE,k)
            self.text('GPT-5',x+104*scale,y+3*scale,256*scale,p.B,'lead',.5,k,-8.1*scale)
            name=k*p.expo(160.084,160.247,s)
            self.line(1132,289,1667,289,p.BRASS,1.1,name*.68)
            self.text('Sam Altman',1132,338,20,p.B,'term',alpha=name,track=1.5)
            self.text('2025.08.07',1667,338,19,p.BRASS,'term',1,name,1.)
        if 162.859<s<164.702:
            k=p.expo(163.196,163.682,s)*(1-p.cubic(164.386,164.674,s))
            x=100-126*(1-k)
            self.text('Gemini',x+5,217,20,p.B,'term',alpha=k,track=1.8)
            self.line(x+119,217,x+413,217,p.BRASS,1.,k*.756)
            impressions.register(self,x+413,217,6.,p.BRASS,k)
            self.text('Nano',x-5,366,158,p.B,'lead',alpha=k,track=-5.4)
            self.text('Banana',x-5,523,135,p.ORANGE,'lead',alpha=k,track=-4.5,mw=438)
            h=k*p.expo(163.348,163.829,s)
            self.text('生成桌面手办模型',x+5,694,20,p.B,'body500',alpha=h,track=1.4)
            self.line(x+201,694,x+201+216*h,694,p.BRASS,.95,h*.77)
            self.disc(x+201+216*h,694,2.5,p.ORANGE,h)
        if 166.07<s<169.39:
            k=p.expo(166.283,166.617,s)*(1.-p.cubic(10144.,10154.,s*60.))
            lift=p.cubic(166.642,167.238,s)
            drawer=p.cubic(166.833,167.409,s)
            follow=p.cubic(166.803,167.797,s)*(1.-p.cubic(168.526,169.267,s))
            x=1288.-304.*follow
            y=399.-296.*lift-37.*drawer
            self.text('OpenClaw',x,y,186.-91.*lift-44.*drawer,p.B,'body700',
                      .5,k*(1.-.514*drawer),-3.5+2.2*drawer)
            self.text('个人常驻智能体接入日常办公软件',x,y+158.-73.*lift,
                      20,p.BRASS,'body500',.5,k*(1.-p.cubic(166.833,167.209,s)),1.45)
        if 168.835<s<172.392:
            p.opus(self,s+.108*post_10.ease(172.01,172.224,s))
        if 172.292<s<172.82:
            p.press(self,s-.058*(1.-post_10.ease(172.384,172.61,s)))
def choose(i):
    if not 7316<=i<10593:raise ValueError(i)
    return Studio if i<9558 else Workshop
