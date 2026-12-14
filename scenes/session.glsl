uniform vec2 edit;
uniform sampler2D spectrum;
uniform float analysisRows;
float music(float n,float ofs){
    return texture(spectrum,vec2((n+.5)/32.,((T-101.+ofs)*60.-2.2864)/analysisRows)).r;
}
// A side-address condenser mic suspended in an elastic isolation cage.
// The capsule, two metal hoops and elastic suspension are in object space.
// Front-facing side of the diaphragm is +Z, screen-down is +Y.
const vec3 brass=vec3(1.04,.606,.26);
const vec3 nickel=vec3(.88,.82,.729);
const vec3 amber=vec3(1.04,.324,.067);
float rr(vec2 point,vec2 extents){
    vec2 h=abs(point)-extents;
    return length(max(h,0.))+min(0.,max(h.x,h.y));
}
vec2 closestPart(vec2 a,vec2 b){return a.x<b.x?a:b;}
vec2 mike(vec3 pos){
    float r=length(pos.xz),y=pos.y;
    // Woven rounded head basket, tapered enamel body, plated split rims.
    vec2 hit=vec2(rr(vec2(r,y+179.),vec2(38.,46.))-77.,1.);
    hit=closestPart(hit,vec2(rr(vec2(r,y+61.),vec2(114.,10.))-4.,2.));
    hit=closestPart(hit,vec2(rr(vec2(r+.076*y,y-87.),vec2(106.,141.))-6.,3.));
    hit=closestPart(hit,vec2(rr(vec2(r,y-234.),vec2(87.,8.))-4.,2.));
    hit=closestPart(hit,vec2(rr(vec2(r,y-273.),vec2(46.,29.))-6.,4.));
    if(y< -25.)return hit;
    vec2 rails=vec2(r-191.,abs(y-142.)-69.);
    hit=closestPart(hit,vec2(length(rails)-8.4,5.));
    hit=closestPart(hit,vec2(length(vec2(r-120.,abs(y-142.)-48.))-5.6,5.));
    // Polar folds repeat the hooks and the two sets of crossed elastic.
    vec2 q=pos.xz;
    q=abs(q);
    if(q.x>q.y)q=q.yx;
    if(q.x>.41421356*q.y)q=vec2(q.y-q.x,q.y+q.x)*.70710678;
    float x=q.x;
    vec2 mount=vec2(x,q.y-191.);
    hit=closestPart(hit,vec2(rr(vec2(length(mount),y-142.),vec2(6.,79.))-4.,6.));
    hit=closestPart(hit,vec2(rr(vec2(length(mount),abs(y-142.)-66.),vec2(11.,7.))-3.,2.));
    float z=clamp(abs(y-142.)/66.,0.,1.);
    vec2 wire=vec2(67.526+67.526*z,163.026-27.973*z);
    vec2 other=vec2(67.526-67.526*z,163.026+27.973*z);
    // Two spans on each side of a post. Secondary distance bound in y
    // keeps the elastic inside the brass rims.
    float cord=length(vec3(vec2(x,q.y)-other,max(abs(y-142.)-66.,0.)))-4.7;
    cord=min(cord,length(vec3(vec2(x,q.y)-wire,max(abs(y-142.)-66.,0.)))-4.7);
    hit=closestPart(hit,vec2(cord*.68,7.));
    float pin=rr(vec2(q.y-118.,abs(y-142.)-47.),vec2(16.,8.));
    hit=closestPart(hit,vec2(max(pin,x-7.)-2.8,5.));
    return hit;
}
vec3 normalAt(vec3 pos){
    vec2 k=vec2(.64,-.64);
    return normalize(k.xyy*mike(pos+k.xyy).x+k.yyx*mike(pos+k.yyx).x+
        k.yxy*mike(pos+k.yxy).x+k.xxx*mike(pos+k.xxx).x);
}
float grille(vec2 v,out float metallic){
    vec2 thread=rot(.79)*v/5.55;
    vec2 phase=fract(thread)-.5;
    float crossing=sin(pi*thread.x)*sin(pi*thread.y);
    float a=gauss(phase.x,.204);
    float b=gauss(phase.y,.204);
    metallic=max(a,b);
    float g=mix(a,b,.5+.5*crossing);
    return (.55*max(a,b)+.475*g)*(.81+.17*cos(phase.y*4.66));
}
vec3 alloy(vec3 n,vec3 eye,vec3 pos,vec3 tint,float spread){
    vec3 l=reflect(eye,n);
    float env=gauss(l.x+.62+.15*l.y,.18*spread)*.9+.48*gauss(l.x+.214,.04*spread);
    float front=S(-.22,.342,l.z);
    float rim=pow(1.-max(0.,-dot(n,eye)),3.);
    float soft=.106+.205*max(0.,dot(n,normalize(vec3(-.6,-.9,.53))));
    float boxLight=gauss(l.x-.71-.18*l.y,.108*spread)*.93+
                   gauss(l.x-.55-.28*l.y,.043*spread)*.91;
    vec3 color=tint*(soft+env*(.31+.69*front)+.715*gauss(l.y+.73,.19));
    color+=brass*(.57*boxLight+gauss(l.z+.38,.186)*.59);
    color+=fire*(1.22*rim+.87*gauss(l.z+.784,.129));
    return color;
}
vec3 shadeMic(vec3 pos,float id,vec3 eye){
    vec3 n=normalAt(pos);
    vec3 l=reflect(eye,n);
    float a=atan(pos.x,pos.z), y=pos.y;
    float grain=noise(pos.xy*vec2(.43,2.6));
    float lightRight=pow(max(0.,dot(n,normalize(vec3(.81,-.51,-.32)))),2.);
    vec3 dieMetal=alloy(n,eye,pos,brass,.92);
    vec3 silver=alloy(n,eye,pos,nickel,1.24);
    vec3 c=dieMetal;
    if(id==1.){
        float pole=clamp((-225.-y)/78.,.0,.999);
        vec2 cloth=vec2(a*(113.-34.*pole),max(y,-225.)-78.*asin(pole));
        float spec;
        float weave=grille(cloth,spec);
        float shadow=S(-72.,-99.,y);
        float glow=gauss(sin(a+.50),.42)*gauss(y+178.,116.);
        vec3 diaphragm=brass*(.043+.36*gauss(a-.36,.35)*gauss(y+169.,83.));
        c=diaphragm+(.29+.49*weave)*silver*weave+brass*weave*(.22+glow+.84*lightRight);
        c+=nickel*spec*(.424*gauss(a+.67,.165)+.4*gauss(y+271.,12.));
        c=mix(c,dieMetal,lip(abs(sin(a-1.1))*length(pos.xz)-7.7));
        c*=.54+.45*shadow;
    }
    if(id==2.){
        c=dieMetal;
        c*=1.-.74*gauss(abs(y+61.)-6.,1.);
        c+=ivory*.63*gauss(y+71.,1.)*gauss(a+.51,.72);
    }
    if(id==3.){
        c=silver*.386+vec3(.068,.048,.033)*(.52+.48*n.z);
        c*=.92+.12*grain;
        c+=brass*(.54*gauss(y+39.,1.6)+.24*gauss(y+31.,1.3));
        c*=1.-.58*gauss(y+44.,5.);
        c*=1.-.53*gauss(y-142.,90.);
        c*=1.-.47*gauss(abs(y-142.)-47.,7.);
        // Enamel badge and an illuminated cardioid motif.
        vec2 v=vec2((a-.231)*108.,y-13.);
        float badge=rounded(rot(pi*.25)*v,vec2(28.,28.),5.);
        c=mix(c,vec3(.061,.036,.019),lip(badge));
        c+=brass*(.94*gauss(badge,1.6)+.34*gauss(badge+4.,.81));
        float logo=length(v-vec2(0,2.))-13.+6.*sin(atan(v.y-2.,v.x));
        c+=ivory*.92*gauss(logo,1.62)*lip(badge);
        c+=amber*(.15*gauss(length(v),26.)+1.0*gauss(length(v),3.5));
    }
    if(id==4.){
        c=.46*silver*(.56+.44*cos(y*1.18));
        c+=brass*(gauss(y-253.,2.)+gauss(y-298.,2.));
    }
    if(id==5.)c=silver*.562+dieMetal*.295;
    if(id==6.)c=silver*.422;
    if(id==7.){
        c=silver*(.138+.068*cos(1.44*y+118.*a))+ink;
        c+=brass*(.35*lightRight+.071);
    }
    c+=amber*lightRight*(.31+.43*music(4.,0.));
    return c*(.933+.108*grain);
}
vec3 transducer(vec2 px,vec3 bg,float lens){
    float dt=T-104.48;
    vec2 center=vec2(1242.-28.*dt,405.+16.*sin(dt*1.24));
    float scale=1.03+.048*cos(1.32*dt)-.176*ramp(106.508,107.453,T);
    vec2 local=(px-center)/scale;
    local=rot(-.151+.059*sin(.87*dt))*local;
    float pan=.329+.151*sin(1.72*dt);
    float tilt=.224+.061*cos(dt*.99);
    vec3 eye=vec3(0.,0.,1480.);
    vec3 raydir=normalize(vec3(local,-1480.));
    eye.yz=rot(tilt)*eye.yz;
    raydir.yz=rot(tilt)*raydir.yz;
    eye.xz=rot(-pan)*eye.xz;
    raydir.xz=rot(-pan)*raydir.xz;
    vec3 col=bg;
    if(abs(local.x)<268. && abs(local.y)<362.){
        float s0=1149.;
        for(int j=0;j<88;j++){
            vec3 pos=eye+raydir*s0;
            vec2 hit=mike(pos);
            if(hit.x<.416){
                col=shadeMic(pos,hit.y,raydir);
                break;
            }
            if(s0>1810.)break;
            s0+=.85*hit.x;
        }
    }
    return col;
}
// Back wall: dark wood baffles behind the glass, audio driven lamps,
// console level strips and two moving-coil meters. No extra audio is mixed.
vec3 roomSound(vec2 px,float dt){
    vec2 q=px-vec2(1220.,376.);
    vec2 wall=px+vec2(12.*dt-52.*dt,8.*dt);
    float a=noise(vec2(floor(wall.x/68.),.05));
    float stripe=.5+.5*cos(wall.x*.0924);
    vec3 c=ink*1.02+vec3(.026,.008,.002);
    c+=brass*(.036+.026*stripe+.038*a)*S(512.,1056.,px.x)*gauss(q.y,415.);
    float light=gauss(q.x-286.+.46*q.y,173.)+.47*gauss(q.x+228.+.43*q.y,93.);
    c+=brass*(.24*light*gauss(q.y+346.,327.)+.147*gauss(length(q),237.));
    c+=amber*.251*gauss(length(q),388.)*(.58+music(2.,0.));
    c+=brass*.086*light*noise(wall*.005);
    c+=dust(q/862.,7.,1.54)*(.37+.6*light);
    float f=wall.x/43.;
    float u=fract(f)-.5;
    float amp=music(mod(floor(f)+12.,32.),-.038);
    float edge=423.+87.*sin(f*.137);
    float delta=wall.y-edge;
    float led=gauss(u,.207)*gauss(fract(delta/22.)-.5,.255);
    c+=mix(amber,brass,.54)*(led*.24+.061*amp)*S(572.,905.,px.x)*gauss(delta,105.)*S(32.,-9.,abs(delta)-amp*117.);
    // Traffic bokeh outside the booth.
    for(int i=0;i<3;i++){
        vec2 v=wall/(109.+32.*float(i))+float(i)*2.381;
        vec2 cell=floor(v);
        float intensity=hash(cell+vec2(8.,2.));
        float d=length(fract(v)-.2-.6*vec2(hash(cell),hash(cell+11.)));
        float size=.071+.151*hash(cell-41.);
        c+=mix(brass,amber,hash(cell+6.))*.416*S(.795,1.,intensity)*S(size+.038,size-.063,d)
          *(1.+.19*sin(T*2.43+cell.y))*S(456.,1096.,px.x)*(1.-S(640.,804.,px.y));
    }
    // Staggered baffles and the thin silvered return from the studio
    // window. Keep the wall still enough to see the meter movement.
    float ridge=mod(wall.x+.009*wall.y,68.)-34.;
    float grain=noise(wall*vec2(.052,.006));
    float finish=S(515.,963.,px.x)*gauss(q.y+96.,477.);
    float timber=gauss(ridge-7.,9.)-.64*gauss(ridge+3.,7.);
    c*=1.-finish*.208*gauss(ridge+6.,9.);
    c+=brass*finish*(.041+.042*grain)*(.317+timber)*(.59+.47*light);
    float pane=wall.x-.346*wall.y-1331.+127.*dt;
    c+=nickel*.037*gauss(q.y+218.,247.)*(gauss(pane,91.)+.41*gauss(pane+169.,21.));
    return c;
}
vec3 gauge(vec2 origin,float l,float needle){
    float bezel=rounded(origin,vec2(135.,72.),16.);
    float r=length(origin-vec2(.0,102.));
    float a=atan(origin.x,102.-origin.y);
    float tick=(a+.781)/1.562;
    vec3 c=ink;
    float light=.71+.29*cos(origin.x*.017-1.46);
    c+=brass*light*(.76*gauss(bezel+2.,1.1)+.47*gauss(bezel+8.,1.7)+.29*gauss(bezel+4.,1.68));
    vec3 face=vec3(1.17,.728,.284)*(.75+.18*light+.04*l);
    float dark=S(.035,-.005,tick)+S(.965,1.005,tick);
    float big=band(tick,8.,.021);
    float small=band(tick,40.,.089);
    float line=gauss(r-127.,1.5)+max(small,big)*S(129.,131.,r)*(1.-S(138.+8.*big,139.+8.*big,r));
    vec3 paint=mix(vec3(.096,.047,.019),vec3(.858,.089,.019),S(.44,.46,a));
    face=mix(face,paint,clamp((1.-dark)*line,0.,1.));
    face*=1.-.31*gauss(r*(a-needle)-5.,2.8);
    face=mix(face,ink,lip(abs(r*(a-needle))-1.88)*S(154.,150.,r));
    face+=ivory*.17*gauss(origin.x+origin.y*.71+39.,34.);
    face*=.63+.37*S(-14.,-35.,bezel);
    c=mix(c,face,lip(bezel+13.));
    return c;
}
vec3 console(vec2 xy,vec3 bg){
    vec2 pt=xy-vec2(1212.,858.);
    pt.y+=.026*pt.x+11.*sin(T-103.5);
    pt.x/=1.+pt.y*.00047;

    float left=S(556.,842.,xy.x);
    float lv=music(9.,-.082);
    vec3 c=vec3(.058,.039,.025)+nickel*(.029*noise(pt*.7)+gauss(pt.y+81.,2.1)*.13);
    float x=pt.x;
    float strip=x/58.;
    float u=fract(strip)-.5;
    float gain=music(mod(floor(strip)+47.,32.),-.062);
    float key=hash(vec2(floor(strip),7.32));
    float panel=rounded(vec2(u*58.,pt.y-74.),vec2(25.,154.),6.);
    c+=nickel*(.058+.052*key)*lip(panel);
    c+=brass*(.084*gauss(panel,1.19)+.19*gauss(pt.y+91.,1.24));
    float lamp=rounded(vec2(58.*u,pt.y+63.),vec2(15.,6.),2.1);
    c+=mix(brass,fire,key)*(.45+.59*gain)*(lip(lamp)+.212*gauss(lamp,8.));
    float knob=length(vec2(u*58.,pt.y+28.));
    c*=1.-.88*lip(knob-18.);
    c+=brass*gauss(knob-15.,1.4)*S(.43,-.23,u);
    float knobAngle=atan(pt.y+28.,u*58.);
    c+=ivory*.81*gauss(knobAngle+2.65-2.36*key,.114)*S(5.,7.,knob)*(1.-S(13.,15.,knob));
    float fader=rounded(vec2(u*58.,pt.y-28.-92.*key),vec2(18.,14.),3.);
    float edge=gauss(u,.067)*S(-2.,7.,pt.y);
    c*=1.-.83*edge;
    c+=ivory*.27*band(pt.y/145.,17.,.107)*gauss(abs(u)-.28,.086)*S(-6.,8.,pt.y);
    c=mix(c,nickel*(.26+.42*gauss(pt.y-32.-92.*key,6.3)),lip(fader));
    c+=amber*.83*gauss(pt.y-26.-92.*key,1.38)*lip(fader);
    if(abs(x)<324. && abs(pt.y)<88.){
        c=vec3(.074,.052,.038)+brass*.123*gauss(abs(pt.y)-86.,2.4);
        vec2 origin=vec2(abs(x)-154.,pt.y);
        if(x<0.)origin.x=-origin.x;
        float strength=x<0.?(.5*music(2.,.0)+.31*lv+.19*music(5.,-.032)):(.36*music(22.,.0)+.31*music(16.,-.032)+.33*music(11.,-.025));
        // Inertia on the first beat after the saved rehearsal entry.
        float launch=gauss(T-102.661,.143)-.33*gauss(T-102.853,.138);
        float needle=clamp(-.83+strength*1.43+.344*launch,-.764,.766);
        c=mix(c,gauge(origin,lv,needle),lip(rounded(origin,vec2(135.,72.),16.)));
    }
    float visibility=left*S(-136.,-114.,pt.y)*(1.-S(944.,1133.,xy.y)*.72);
    return mix(bg,c,visibility);
}
vec3 recording(vec2 xy,vec3 c){
    float dt=T-104.814;
    float pull=1.-ramp(102.97,103.983,T);


    vec2 anchor=vec2(1376.,844.);
    vec2 point=vec2(1530.,843.)+vec2(-137.,-15.)*ramp(102.541,103.281,T);
    vec2 pt=mix(xy,anchor+(xy-point)*.537,pull);
    pt.y+=92.*ramp(106.65,107.672,T);
    vec3 booth=roomSound(pt,dt);

    // Braided lead and black enamel pivot arm pass behind the basket.

    float dx=pt.x-1227.+28.*dt-92.*sin((pt.y-626.)/192.);
    float cable=abs(dx)-15.;
    if(pt.y>567.){
        booth=mix(booth,ink+brass*(.366*gauss(dx+10.,1.84)+.189*gauss(dx-6.,3.17)),lip(cable));
    }
    float y=pt.y-584.+.27*(pt.x-1384.)-.052*dt*(pt.x-1384.);
    float arm=S(1245.,1300.,pt.x);
    vec3 strut=ink+nickel*(.23*gauss(abs(y)-13.,1.24)+.32*gauss(y+6.,4.));
    booth=mix(booth,strut,lip(abs(y)-14.)*arm);
    float edge=length(pt-vec2(1434.,571.-4.*dt));
    booth=mix(booth,ink+brass*(.38*gauss(edge-24.,2.)+.36*gauss(edge-11.,1.2)),lip(edge-29.));
    booth=console(pt,booth);
    booth=transducer(pt,booth,pull);
    booth+=brass*.19*gauss(pt.x-1301.-.37*(431.-pt.y),73.)*gauss(pt.y-116.,168.);
    booth*=1.-.29*ramp(936.,1083.,pt.y);
    booth*=1.-.85*(1.-S(492.,825.,xy.x))*pull;
    return mix(c,booth,ramp(102.096,102.561,T));
}
vec3 render(vec2 p){
    vec2 xy=p*1080.+vec2(960.,540.);
    vec3 c=texture(composite,vec2(.5+.5625*p.x,.5-p.y)).rgb;
    if(edit.x<102.29)c=develop(p,xy,c,edit.x);else c=desk(xy);
    if(T>102.096 && T<107.80)c=recording(xy,c);
    if(edit.y>101.3 && T<=103.30)c=glaze(xy,c,edit.y);
    if(T>106.96)c=coupling(xy,c);
#ifdef TIDE
    if(T>111.91)c=marine(xy,c);
#endif
    return c;
}
