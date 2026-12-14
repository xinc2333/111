"""Three pieces of smoked glass, contact-printed before the camera moves."""
from pathlib import Path
from tools.compositing.early import CabinetFourth
from .matrix import snap
from .chat import launch
from .history import bing,restriction,audience,exam_page
from scenes.reels import ease
from .channel import slack, title as claude_title

INK=(.061,.057,.054)
ENAMEL=(.125,.114,.101)
PAPER=(.920,.895,.845)
BRASS=(.913,.67,.379)
SIGNAL=(1.18,.373,.083)
ASH=(.687,.646,.602)
HAIR=(.65,.561,.468)
def expo(a,b,t):
    k=min(1,max(0,(t-a)/(b-a)))
    return (1-2**(-8*k))/.99609375

# Match the tracked zoom exactly as the final reaction becomes the seal.
workspace_glsl=r'''
vec3 render(vec2 p){
    vec3 bg=signatures(p);
    if(T<46.045)return bg;
    float inView=snap(46.078,46.77,T);
    float lead=snap(46.62,47.26,T);
    float drift=snap(47.312,47.833,T);
    float push=snap(47.889,49.031,T);
    float z=.119+.871*inView+.061*lead+.469*push;
    vec2 origin=vec2(-.294,-.063)+vec2(.294*inView+.3671*push,-.053*drift-.26636*push);
    bg=mix(bg,base(p),inView);
    return display(p,z,.024*(1.-push),(-.014+.027*lead)*(1.-push),origin,ramp(.134,.469,inView),false,bg);
}
'''
cadence=r'''
float snap(float a,float b,float frameT){
   float k=clamp((frameT-a)/(b-a),0.,1.);
   return k<.5?4.*k*k*k:1.-4.*(1.-k)*(1.-k)*(1.-k);
}
'''
bing_glsl=Path(__file__).with_name('lock.glsl').read_text('utf8')
# Identical optics for the last Slack frame and the first wax seal frame.
def workspace_plate(src):
    a=src.index('    vec2 uv=rot(.245')
    b=src.index('vec3 display(',a)
    return src[:a]+r'''
    vec2 uv=rot(.233+.036*cos(T*.68))*(q-.41*p);
    float sky=gauss(uv.x+.217+.13*sin(T*.81),.099)*gauss(uv.y+.3,.48);
    float light=gauss(uv.x-.198,.057)*gauss(uv.y-.23,.39);
    vec3 glazing=ivory*(.027*sky+.021*light+.15*gauss(edge+.005,.0012));
    return img*(.994-.053*gauss(edge,.036))+glazing+bg*.012;
}
'''+src[b:]

def panel_shader(src,k):
    src=cadence+src
    if k=='workspace':
        src=workspace_plate(src).split('// Slack unfolds')[0]+workspace_glsl
    if k=='interruption':
        src=src.split('// The browser remains live')[0]+bing_glsl
        src=src.replace('ramp(38.997,39.299,T)','snap(38.74,39.299,T)')
        # Keep the examination paper's engraved ink neutral at the cut to reel 06.
        src=src.replace('vec3 stock=pageStack(paperPos);',
                        'vec3 stock=pageStack(paperPos); stock=mix(stock,vec3(1.026,.998,.951)*dot(stock,vec3(.276,.62,.104)),S(-.051,.016,stock.b-stock.r));')
    src=src.replace('1.11*S(.39,.82,abs(q.x+.047))+.69*S(.229,.412,abs(q.y+.041))',
                    '.463*S(.56,.83,abs(q.x+.047))+.34*S(.255,.427,abs(q.y+.041))')
    src=src.replace('(.44+fresnel)','(.128+.53*fresnel)').replace('bg*.092','bg*.024')
    src=src.replace('silver+coat0','silver*.291+coat0*.536')
    src=src.replace('.93+.044*gauss','.984+.016*gauss')

    return src
class Circuit(CabinetFourth):
    def panel_draw(self,i):
        if i<2044:return launch
        if i<2358:return bing
        if i>=2660:return slack
    def material(self,k):
        s=panel_shader(super().material(k),k)
        if k=='voices':
            for atom in ['S(27.111','ramp(28.213','ramp(29.041','ramp(29.344','ramp(30.901']:
                s=s.replace(atom,'snap('+atom.split('(')[1])
            s=s.replace('vec2(.151*dolly+.106*meet,-.154*dolly+.491*action+.043*meet)',
                        'vec2(.062*dolly-.015*meet,-.109*dolly+.159*action+.05*meet)')
            s=s.replace('.319*dolly+.556*meet','.18*dolly+.396*meet')
            s=s.replace('snap(28.213,29.067,T)','snap(28.419,29.121,T)')
            s=s.replace('if(T>31.31)c=mix','c*=1.-.78*ramp(.285,.391,p.y)*action*(1.-home); if(T>31.31)c=mix')
        return s
    def title(self,t):
        if self.frame_no<2056:return audience(self,t)
        if self.kind=='report':return exam_page(self,t-.71856*(1.-ease(39.298,41.46,t)))
        if self.kind=='interruption' and self.frame_no>=2056:return restriction(self,t)
        if self.kind=='workspace':return claude_title(self,t)
        return super().title(t)
