// Single travelling crest. In the last instant the two sides coincide at
// the centre of the optical pickup. Both instruments use the same PCM window.
uniform sampler2D composite,signalTrack;
uniform vec4 gates[11];
uniform vec2 nibTip;
const vec3 red=vec3(1.29,.316,.05);
float pulseWidth(float x,float w){return 1.-S(w-.73,w+.73,abs(x));}
vec3 toVoice(vec2 x,vec3 c){
    float age=max(.0,T-80.26666);
    float open=ramp(80.53,81.605,T);
    float collapse=ramp(80.64,81.454,T);
    float a=1.-ramp(81.532,81.867,T);
    vec2 center=mix(vec2(902.+62.*age,512.+76.*age),vec2(960.,477.),collapse);
    float r=2.26*1.15*(22.+264.*pow(age,.779))+913.*open;
    vec2 q=x-center;
    float crown=sqrt(max(0.,r*r-q.x*q.x))*.225*(1.-collapse);
    float tone=texture(signalTrack,vec2(x.x/1920.,.5)).x;
    float modulate=ramp(80.943,81.659,T);
    float amp=1.57+(2.43+58.*abs(tone))*modulate;
    float d=abs(q.y)-crown;
    float mask=ramp(80.481,80.787,T)*S(-3.,7.,r-abs(q.x));
    float tail=gauss(d+11.*(1.-collapse),1.47)+.43*gauss(d+23.*(1.-collapse),1.06);
    vec3 baseTone=vec3(.029,.023,.021)+bronze*.086*gauss(length(x-vec2(1280.,462.)),488.);
    vec3 line=mix(ivory,red,open)*(.865*pulseWidth(d,amp)+.28*tail*(1.-collapse)+.254*gauss(d,20.));
    vec3 pool=mix(c,baseTone,ramp(80.592,81.071,T));
    pool+=mask*line;
    return mix(c,pool,a);
}
// Each polar lane has an entrance, a signed turn, a distance station and a
// traversal time. The gaps are common to the adjacent levels of the maze.
float phaseDist(float a){return abs(mod(a+pi,tau)-pi);}
float courseRadius(int i){return 42.+27.5*float(i);}
float wall(vec2 q){
    float r=length(q),a=atan(q.y,q.x);
    if(r<30.||r>328.)return 150.;
    int i=clamp(int(floor((r-42.)/27.5)),0,9);
    int b=clamp(int(floor((r-42.)/27.5+.5)),0,10);
    vec4 g=gates[i];
    float ring=abs(r-courseRadius(b));
    float gap=phaseDist(a-gates[b].x)*courseRadius(b);
    float edge1=length(vec2(ring,max(.0,11.-gap)));
    // Additional gaps connect the cul-de-sacs to the outer passages.
    float decoy=phaseDist(a-gates[b].x-3.14159)*courseRadius(b);
    if(b>0&&b<10)edge1=max(edge1,10.-decoy);
    float span=mod((a-g.x)*sign(g.y),tau);
    float outside=tau-abs(g.y);
    float stepAngle=outside/floor(3.+float(i)*.5);
    float spoke=abs(mod(span-abs(g.y),stepAngle)-.5*stepAngle)*r;
    float radial=abs(r-courseRadius(i)-13.75);
    float edge2=length(vec2(spoke,max(.0,radial-13.75)));
    if(span<abs(g.y))edge2=100.;
    return min(edge1,edge2)-3.46;
}
float progressB(){
    float k=clamp((T-86.21)/(88.416-86.21),0.,1.);
    return k-.065*sin(tau*k);
}
vec3 mechanism(vec2 xy){
    float finish=progressB();
    float drop=ramp(85.492,86.58,T);
    float lift=ramp(88.681,89.632,T);
    float rotate=.44*(1.-drop)-.145*finish+.145*lift;
    float zoom=1.-.085*(1.-drop)+.051*finish+.126*lift;
    vec2 v=xy-vec2(1280.-35.*lift,462.-17.*lift);
    v/=zoom;
    v.y/=1.-.155*drop*(1.-lift);
    v/=1.+.000205*drop*(1.-lift)*v.y;
    vec2 q=rot(-rotate)*v;
    float r=length(q);
    float a=atan(q.y,q.x);
    vec3 bg=vec3(.028,.024,.02)+bronze*.094*gauss(r,556.);
    bg+=bronze*.088*gauss(r-355.,71.);
    if(r>403.)return bg;
    float key=pow(max(.0,cos(a+2.18+.13*sin(2.28*T))),7.);
    float bounce=pow(max(.0,cos(a-.613)),9.);
    float illum=.19+.96*key+.432*bounce;
    vec3 metal=mix(bronze,ivory,.28*key);
    float reflection=gauss(q.x+.533*q.y-336.*sin(T*1.62),68.);
    if(r>324.){
        vec3 surround=brassRing(a,r/895.-.367,q/895.,.76,rotate);
        float ring=gauss(r-332.,1.)+.48*gauss(r-398.,1.23)+.39*gauss(r-391.,1.6);
        float angle=fract((a+pi*.5)/tau);
        float ticks=1.-S(.16,.24,abs(fract(angle*60.+.5)-.5));
        float hand=1.-S(.017,.039,phaseDist((angle-finish)*tau));
        float passed=(1.-S(finish,finish+.002,angle))*drop;
        vec3 face=mix(surround,bg,S(385.,402.,r))+metal*illum*ring;
        face+=red*passed*(.995*gauss(r-343.,1.67)+.22*gauss(r-343.,9.)+.67*ticks*pulseWidth(r-349.,4.));
        face+=ivory*hand*gauss(r-344.,6.)*drop;
        return face;
    }
    vec3 ground=vec3(.037,.029,.028)+bronze*.047*noise(q*1.23);
    ground+=bronze*(.084*illum+.056*reflection);
    float wd=wall(q);
    float base=wall(q+vec2(1.4,-5.93));
    float shadow=wall(q+vec2(-5.,-8.));
    ground*=.479+.521*S(.0,8.,shadow);
    if(base<1.||wd<.97){
        float side=min(base,wall(q+vec2(.67,-2.71)));
        vec3 bevel=bronze*(.114+.275*illum+.044*noise(vec2(q.x*3.,q.y*.35)));
        ground=mix(ground,bevel,1.-S(-.55,.58,side));
    }
    float slope=wall(q+vec2(1.,1.7))-wd;
    float brass=.277+.48*illum+.133*noise(q*1.78)+.262*reflection;
    vec3 face=metal*(brass-.16*slope);
    ground=mix(ground,face,1.-S(-.81,.69,wd));
    ground+=ivory*gauss(wd+.566,.75)*(.18+illum*.4)*max(.0,-slope);
    if(r<42.){
        ground=mix(ground,vec3(.073,.048,.039),1.-S(24.,38.,r));
        ground+=metal*(.44*gauss(r-31.,1.04)+.69*gauss(r-24.,1.03));
        ground+=red*(.87*gauss(r,19.)+.43*gauss(r,7.));
    }
    int i=clamp(int(floor((r-42.)/27.5)),0,9);
    vec4 g=gates[i];
    float u=mod((a-g.x)*sign(g.y),tau);
    float lane=courseRadius(i)+13.75;
    float travel=min(u,abs(g.y))*lane;
    float end=phaseDist(a-g.x-g.y)*lane;
    float start=phaseDist(a-g.x)*lane;
    float fromRing=(u<=abs(g.y)?0.:min(end,start));
    float arc=length(vec2(r-lane,fromRing));
    float z=g.z+g.w*travel/(abs(g.y)*lane+27.5);
    float dist=arc;
    if(end<dist&&r>lane){
        dist=end;
        z=gates[i+1].z-g.w*(lane+27.5-r)/(abs(g.y)*lane+27.5);
    }
    if(start<dist&&r<lane){
        dist=start;
        z=g.z-max(.0,lane-r)/4120.;
    }
    float path=1.-S(finish,finish+.004,z);
    float ember=gauss(finish-z,.009)*(1.-lift);
    float trail=gauss(dist,2.28)+.43*gauss(dist,7.8);
    ground+=red*(1.072*path*trail+.063*path*gauss(dist,19.));
    ground+=ivory*ember*(gauss(dist,5.6)+.5*gauss(dist,14.));
    ground+=red*.312*gauss(r-309.*sqrt(finish),24.);
    return ground;
}
vec3 render(vec2 p){
    vec2 xy=p*1080.+vec2(960.,540.);
    vec3 c=texture(composite,vec2(.5+.5625*p.x,.5-p.y)).rgb;
    if(T>81.69&&T<86.29){
        // Retain the fine lines inside the loudest peaks of the pickup.
        float high=max(.715,max(c.r,max(c.g,c.b)));
        float shoulder=high-.715;
        float roll=(.715+.585*shoulder/(.585+shoulder))/high;
        c*=mix(1.,roll,ramp(81.69,82.09,T));
    }
    if(T<81.89){
        if(T>80.452)c=toVoice(xy,c);
        return c*(1.-.93*S(.275,.363,p.y)*ramp(78.34,79.134,T)*(1.-ramp(80.66,81.18,T)));
    }
    if(T<85.3)return c;
    float r=length(xy-vec2(1280.,462.));
    float sweep=ramp(85.32,86.261,T);
    float cut=1.-S(456.*sweep-57.,456.*sweep+6.,r);
    float enter=max(cut,ramp(85.687,86.276,T));
    float flare=gauss(r-428.*sweep,12.)*sin(pi*sweep);
    vec3 developed=mechanism(xy)+bronze*.296*flare;
    if(T<=88.292)return mix(c,developed,enter);
    // Cast a moving shadow under the paper edge. The brightest part of
    // this turn is the contact at the nib, never the whole sheet.
    float turn=ramp(89.112,90.303,T);
    float h=xy.y-390.;
    float fold=xy.x-2160.+2520.*turn+.163*h-.00012*h*h;
    float page=S(-3.,4.,fold);
    float pressure=sin(pi*turn);
    c*=1.-pressure*(.31*gauss(fold-107.,202.)+.13*gauss(fold,31.));
    c+=pressure*ivory*(.24*gauss(fold-7.,6.)+.071*gauss(fold-34.,16.));
    developed*=1.-.69*pressure*gauss(fold+22.,83.);
    vec3 touch=vec3(0.);
    // Use the actual exit of the final corridor to carry the light past the bezel.
    if(T>88.292 && T<89.78){
        float outflow=ramp(88.292,89.38,T);
        float tilt=ramp(88.681,89.632,T);
        vec2 axis=vec2(1280.-35.*tilt,462.-17.*tilt);
        float angle=gates[10].x-.145*(1.-tilt);
        vec2 dir=vec2(cos(angle),sin(angle));
        vec2 plane=xy-axis;
        plane.y/=1.-.155*(1.-tilt);
        plane/=1.051+.126*tilt;
        plane/=1.+.000205*(1.-tilt)*plane.y;
        float beyond=dot(plane,dir)-305.;
        float crossLine=dot(plane,vec2(-dir.y,dir.x));
        float tip=beyond-91.*outflow;
        float stamp=ramp(88.292,88.423,T)*(1.-ramp(89.35,89.753,T));
        developed+=stamp*(red*(gauss(crossLine,2.35)+.48*gauss(crossLine,8.))*S(-2.,2.,beyond)*(1.-S(-2.,2.,tip))+
                         ivory*(1.025*gauss(length(vec2(tip,crossLine)),5.4)+.34*gauss(length(vec2(tip,crossLine)),28.)));
        vec2 exitPoint=dir*(305.+91.*outflow);
        exitPoint/=1.-.000205*(1.-tilt)*exitPoint.y;
        exitPoint*=vec2(1.,1.-.155*(1.-tilt))*(1.051+.126*tilt);
        float take=ramp(89.338,89.732,T);
        vec2 point=mix(axis+exitPoint,nibTip,take);
        point.y-=46.*sin(pi*take);
        float spot=length(xy-point);
        touch=sin(pi*take)*(red*gauss(spot,52.)*.41+ivory*gauss(spot,8.));
    }
    float touchdown=ramp(89.607,89.735,T)*(1.-ramp(90.16,90.316,T));
    float dist=length(xy-nibTip);
    touch+=bronze*touchdown*(.51*gauss(dist,6.)+.145*gauss(dist,39.));
    return mix(developed,c,page)+touch;
}
