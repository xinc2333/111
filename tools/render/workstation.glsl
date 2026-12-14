// The film coordinates are 1920 x 1080, irrespective of preview scale.
// The aperture integration and the native task field share a common axis.
vec3 render(vec2 p){
    float f=T*60.;
    vec2 xy=p*1080.+vec2(960.,540.);
    vec3 charcoal=vec3(10.,9.,8.)/255.;
    if(f<7877.){
        vec3 terminal=vec3(.043,.039,.035);
        vec2 focus=(xy-vec2(960.,464.))/vec2(610.,369.);
        float d=length(focus);
        // A 33-frame exposure pull follows the new plane of focus.
        float v=S(7640.,7673.,f-2.12*d);
        float light=gauss(d,.62)*gauss(f-7650.,3.);
        vec3 page=vec3(.902,.911,.917)+.018*cos(p.y-p.x+T*.54);
        vec3 stock=mix(terminal,page,v)+light*vec3(.127,.054,.012);
        return stock*(1.-.119*S(.351,.57,p.y));
    }
    float fold=S(8064.,8092.,f);
    vec3 walnut=vec3(.063,.046,.034)+vec3(.097,.056,.021)*
                gauss(p.y+.08*p.x-.091,.29)*gauss(p.x-.223,.612);
    vec3 bg=mix(charcoal,walnut,fold);
    if(f<7893. || fold>.999)return bg;
    vec2 q=xy;
    q.x=1292.+(q.x-1292.)/max(.001,1.-fold);
    float limit=head(f);
    vec3 y=horizon(q.x);
    float below=q.y-y.x;
    float cover=S(firstNode-.65,firstNode+.65,q.x)*(1.-S(limit-.65,limit+.65,q.x));
    vec3 signal=vec3(1.13,.346,.096);
    vec3 brass=vec3(.784,.588,.322);
    // The diagonal graver is 0.84 px wide, running at 45 degrees.
    // A variable pitch along the normal preserves the 45 degree cut and the
    // width of each groove. Successive cuts terminate at different depths.
    float diagonal=(q.x+q.y)*.70710678;
    float freq=.065+.000046*diagonal;
    float press=diagonal*(.065+.000023*diagonal);
    float phase=abs(fract(press)-.5)/freq;
    float pair=mod(floor(press),2.);
    float ridge=.5+.5*cos(press*.125+2.2*sin(diagonal*.0067));
    float finish=1.-pair*S(17.,114.+68.*ridge,below);
    float band=mod(floor(press),4.);
    finish*=mix(1.,1.-S(88.,358.,below),step(1.9,band));
    finish*=.72+.28*ridge;
    float hatch=(1.-S(.16,.68,phase))*S(1.,3.,below)*(1.-S(846.,848.,q.y))*finish;
    float shadow=exp(-max(0.,below)*.0047);
    float bandWidth=max(2.,q.y>=y.x ? y.y-y.x : y.x-y.z);
    float bounds=gauss(below,bandWidth*.78)*(1.-S(845.,848.,q.y));
    vec3 cut=brass*(hatch*(.205+.51*shadow)+.03*shadow*step(0.,below)*step(q.y,848.));
    // Secondary, bowed contour cuts follow the measured slope. The thin
    // diagonal burin remains visible in the gaps between contour families.
    float bed=max(1.,848.-y.x);
    float stratum=clamp(below/bed,0.,1.);
    float relief=pow(stratum,.86);
    float bend=sin(stratum*3.14159);
    float latitude=relief*29.+bend*(1.7*sin(q.x*.0156+.74*stratum)+.68*sin(q.x*.036-2.81*stratum));
    float pxPerCut=max(.027,length(vec2(dFdx(latitude),dFdy(latitude))));
    float etched=(1.-S(.12,.72,abs(fract(latitude)-.5)/pxPerCut));
    float die=(.5+.5*cos(latitude*.498+sin(q.x*.0126)));
    float edge=max(0.,1.-S(.135,.249,pxPerCut))*S(2.,19.,below)*(1.-S(830.,848.,q.y));
    vec3 graver=mix(brass,ivory,.22*die);
    cut+=graver*etched*edge*(.155+.356*die)*(.91-.31*stratum);
    cut+=brass*.103*bounds*S(firstNode,firstNode+120.,q.x);
    cut+=signal*(.122*gauss(below,13.)+.33*gauss(below,3.)+.97*gauss(below,1.16));
    vec2 spark=q-vec2(limit,horizon(limit).x);
    float r=length(spark);
    float pulse=1.-S(7985.,8006.,f);
    vec3 glow=signal*(.16*gauss(r,94.)+.67*gauss(r,22.)+gauss(r,6.4));
    glow+=ivory*gauss(r,3.7)+signal*.34*gauss(spark.y,1.21)*gauss(spark.x,32.);
    return bg+(cut*cover+glow*(.18+.82*pulse))*S(7893.,7899.,f)*(1.-fold);
}
