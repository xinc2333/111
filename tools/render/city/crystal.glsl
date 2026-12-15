// Pull back through the lid of the central die. Distances here are in
// lattice periods. The incident ray intersects the top, cut bevels and
// vertical walls of the first package in its path.
const vec3 electrum=vec3(1.,.707,.361);
const vec3 frostBlue=vec3(.42,.681,.974);
const float periodPx=6.4;
float travelPhase(float f){
    return .307*S(16073.,16162.,f)+.693*S(16125.,16231.,f);
}
float facet(vec2 p){
    vec2 a=abs(p);
    return max(max(a.x,a.y),.5*(a.x+a.y+.072));
}
float cutPlane(vec2 a,vec2 b,float w){
    b=mix(b,vec2(.00001),lessThan(abs(b),vec2(.00001)));
    vec2 hitT=sign(b);
    vec2 d=(-w*hitT-a)/b;
    return max(d.x,d.y);
}
float dieHit(vec2 a,vec2 b){
    vec2 diag=vec2(a.x+a.y,a.x-a.y);
    vec2 vel=vec2(b.x+b.y,b.x-b.y);
    float z=max(0.,max(cutPlane(a,b,.448),cutPlane(diag,vel,.824)));
    // The upper 0.042 units are polished at 45 degrees.
    if(z>.30 || facet(a+z*b)>.4481)return 8.;
    for(int i=0;i<4;i++){
        vec2 h=a+z*b;
        vec2 g=abs(h);
        vec2 n=sign(h)*(abs(g.x-g.y)<.072?vec2(.5):g.x>g.y?vec2(1.,0.):vec2(0.,1.));
        float k=facet(h)-.406-z;
        if(k<.00001)break;
        z+=k/max(.0001,1.-dot(n,b));
    }
    return z<=.30 && facet(a+z*b)<.4481?z:8.;
}
vec3 casing(vec2 uv,float z,vec2 id,vec2 b,float phase,float power,float seed,float f){
    float a=facet(uv);
    vec2 g=abs(uv);
    float tangent=g.x>g.y?uv.y:uv.x;
    float pin=1.-S(.16,.237,abs(fract(tangent*29.)-.5));
    float close=1.-S(.41,.64,phase);
    float ridge=glow(a-.392,.0027)+.42*glow(a-.376,.0018);
    float sweep=dot(id+uv,vec2(.711,.428))+2.6-9.*phase;
    float glint=close*(glow(sweep,.284)+.45*glow(sweep-.32,.062));
    float gold=power*(.4+.6*seed);
    vec3 c;
    if(z<.0001){
        // The living chamber is visible through the first window. At grazing
        // angles the glass displaces the inner image relative to its rim.
        float enter=S(.0,.163,phase);
        vec2 v=(uv+.063*b*enter)*max(1.066,2.36*exp(-5.68*phase));
        float r=length(uv);
        float macro=S(.29,.54,phase);
        vec3 room=vec3(0.);
        if(macro<1.){
            room=district(clamp(v,vec2(-.8888,-.49995),vec2(.8888,.49995)),f);
            room*=1.-S(.456,.512,abs(v.y))*S(16073.,16088.,f);
            room*=1.-S(.821,.922,abs(v.x))*S(16073.,16088.,f);
            room*=mix(.29,1.,power);
        }
        // At distance replace subpixel machinery with its terraces and iris.
        vec3 plate=vec3(.044,.062,.086)+.045*frostBlue*glow(a-.316,.034);
        plate+=electrum*gold*(.155*glow(a-.178,.016)+.084*glow(a-.251,.012));
        plate+=electrum*power*(.94*glow(r-.048,.024)+.31*glow(r,.14)+.65*glow(r,.051));
        c=mix(room,plate,macro);
        c+=enter*(frostBlue*(.13*glint+.12*glow(a-.401,.021))+
            electrum*(.112+.49*gold+.68*glint)*ridge*close);
        c+=enter*glow(a-.36,.011)*pin*electrum*(.056+.21*gold)*close;
        c+=enter*glow(r,.22)*electrum*.056*power;
    }else{
        // Split highlights on the four sides and the narrow diagonal cuts.
        vec2 n=sign(uv)*(abs(g.x-g.y)<.072?vec2(.707):g.x>g.y?vec2(1.,0.):vec2(0.,1.));
        float key=dot(n,vec2(-.6,-.8));
        float spec=pow(max(0.,.5+.5*key),5.);
        float edge=glow(z-.003,.002)+glow(z-.037,.003);
        float depth=1.-S(.046,.245,z);
        vec3 nickel=frostBlue*(.09+.26*spec+.34*glint);
        vec3 brass=electrum*(.11+.37*spec+.24*glint+.074*gold);
        c=mix(nickel,brass,.36+.54*glow(z-.029,.011))*depth;
        c+=edge*(.28+.55*glint+.31*spec)*mix(frostBlue,electrum,gold)*close;
        c*=1.-.7*S(.041,.044,z);
        c+=electrum*(.15+.24*gold)*pin*S(.047,.057,z)*depth*close;
        c+=frostBlue*.25*glow(z-.077,.005)*close;
    }
    return c;
}

vec3 silicon(vec2 p,float f){
    float phase=travelPhase(f);
    float pitch=exp(mix(log(2.36),log(periodPx/1080.),phase));
    float arc=sin(pi*phase);
    float tilt=.53*arc;
    float lens=1.54;
    vec2 u=rot(.219*arc)*p;
    float k=cos(tilt),h=sin(tilt);
    vec2 slope=vec2(u.x,u.y*k-lens*h)/(lens*k+u.y*h);
    vec2 top=vec2(u.x*k,u.y)*(lens/(lens*k+u.y*h))/pitch;
    vec2 base=floor(top+.5);
    float z=dieHit(top-base,slope);
    vec2 id=base;
    if(z>.0){
        for(int j=1;j<=3;j++){
            vec2 adj=base+sign(slope)*vec2(j%2,j/2);
            float hitT=dieHit(top-adj,slope);
            if(hitT<z){id=adj; z=hitT;}
        }
    }
    vec2 cell=id*periodPx;
    float sdf=rounded(cell,vec2(527.,73.),73.);
    float rng=fract(52.982*fract(dot(id,vec2(.06711056,.00583715))));
    float radius=length(id);
    float wave=pow(max(0.,(f-16101.)/113.),3.85)*87.;
    float wake=S(-.69,.48,wave-radius+.44*rng);
    float ember=mix(.024+.083*rng,.6+.4*rng,wake);
    if(radius<.1)ember=1.;
    float front=glow(radius-wave,.7+.07*wave)*S(16083.,16114.,f);
    float boundary=1.-S(-1.,1.,sdf);
    float rim=glow(sdf+3.,4.35);
    float send=1.-S(44.,49.,length(cell-vec2(454.,0.)));
    float circuit=S(16179.,16216.,f);
    float power=ember*(1.-.85*circuit)+.42*front;
    float fill=S(16183.,16212.,f-.022*abs(cell.x));
    float band=glow((f-16197.)*21.-abs(cell.x),93.);
    vec3 c=vec3(.013,.017,.024);
    if(z>1. && phase<.56){
        // Parallel copper buses on the carrier, visible down the channels.
        vec2 q=fract(top+.30*slope+.5)-.5;
        float run=min(abs(q.x),abs(q.y));
        float wires=glow(fract(run*29.)-.5,.152);
        float lug=glow(fract(run*9.)-.5,.35);
        float via=glow(length(abs(q)-.437)-.023,.006);
        c+=((.055+lug*.107)*wires*electrum*(1.-S(.29,.38,run))+
            frostBlue*(.051*lug+.061*via))*(1.-S(.36,.56,phase));
    }
    if(z<1.){
        vec2 uv=top-id+slope*z;
        c=casing(uv,z,id,slope,phase,power,rng,f);
        c+=electrum*front*.095;
        float beam=glow(length(uv),.28);
        float outPin=fill*max(rim,send);
        c+=electrum*(.14+.86*rng)*(.28+.94*beam)*outPin;
        c+=electrum*band*(.11+.83*rim)*(.21+.79*beam);
    }
    // A second pulse leaves the original cell. A fan of gold interconnects
    // runs horizontally, turns through 45 degrees and meets the outer row.
    float live=S(16141.,16165.,f)*(1.-S(16204.,16228.,f));
    if(live>0.){
        vec2 xy=abs(top);
        float lead=pow(max(0.,(f-16142.)/67.),2.74)*82.;
        float bloom=0.;
        for(int j=0;j<5;j++){
            float lane=float(j);
            float y=.5+lane;
            float dx=xy.x-(4.-lane)*(2.5+lane*.43)-1.5;
            float dy=max(0.,min(dx,10.5-.276*(4.-lane)-y));
            float cable=abs(xy.y-y-dy);
            float pulse=glow(xy.x+.27*dy+.41*lane-lead,1.26+.081*lead);
            float on=S(-.5,.5,lead-xy.x-.41*lane)*S(.0,.75,xy.x)*mix(1.,S(y-1.,y+1.,xy.x),S(.1,1.,lane));
            float wire=glow(cable,.036+.073*phase);
            bloom+=on*(wire*(.23+.49*pulse)+glow(cable,.49)*(.039+.28*pulse));
        }
        float corona=glow(length(top),1.4+.037*lead)*(1.-S(16168.,16195.,f));
        c+=live*boundary*(electrum*bloom+vec3(1.,.55,.19)*corona*.38);
    }
    vec3 night=vec3(.027,.028,.034)+vec3(.018,.028,.047)*glow(p.y+.08,.32);
    vec2 pos=top*periodPx;
    float edge=rounded(pos,vec2(527.,73.),73.);
    float halo=.098*glow(edge,74.)+.18*glow(edge,12.);
    c=mix(c,night,.36*circuit);
    c=mix(night,c,boundary);
    c+=electrum*fill*(halo+.24*glow(length(pos-vec2(454.,0.)),47.));
    return c;
}
vec3 render(vec2 p){
    float f=frame();
    if(f<=16073.)return district(p,f);
    if(f>=16249.)return returnToPrint(p,f);
    vec3 c=silicon(p,f);
    if(f<16224.)return c;
    return mix(c,returnToPrint(p,f),ease5(16224.,16249.,f));
}
