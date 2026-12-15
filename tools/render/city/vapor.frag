#version 430
uniform sampler2D source;
uniform sampler3D turbulence;
uniform float moment,focal;
uniform mat3 basis;
uniform vec3 eye,chimneys[16];
in vec2 uv;
layout(location=0) out vec4 vapor;
layout(location=1) out vec4 weather;
const vec3 gold=vec3(1.,.598,.31),flame=vec3(1.,.297,.079),cream=vec3(1.,.864,.687);
float tint(float x,float w){return exp(-x*x/(w*w));}
float fog(vec3 a){
 return .55*textureLod(turbulence,a,0.).r+
        .26*textureLod(turbulence,a*2.21,0.).r+
        .13*textureLod(turbulence,a*4.58,0.).r+
        .06*textureLod(turbulence,a*9.7,0.).r;
}
void main(){
 vec2 p=(uv-.5)*vec2(1.7777778,1.);
 vec3 ray=normalize(vec3(p,focal)*basis);
 vec3 inv=1./ray;
 float depth=textureLod(source,uv,0.).a;
 vec3 C=vec3(0.);float A=0.;
 float rise=smoothstep(15941.,16042.,moment);
 // A broad, slanting bank of clouds above the basin. Evaluate the turbulence
 // once per negative, then resolve the skyline edge per exposure in optics.
 // The sky is an elevated, forward-lit layer. The ridges have their
 // own depth and motion, separate from this atmospheric contribution.
 float wind=(moment-15800.)*.000032;
 float z=ray.z;
 vec2 compass=normalize(ray.xy+vec2(.0000001));
 float south=pow(max(0.,dot(compass,vec2(-.022,-.99976))),8.);
 float north=pow(max(0.,dot(compass,vec2(-.141,.990))),7.);
 vec3 sig=normalize(vec3(-.068,-1.,.207));
 vec3 sun=normalize(vec3(-.206,.978,.142));
 float s1=distance(ray,sig),s2=distance(ray,sun);
 float bright=.76*south+.58*north;
 float sunset=tint(z-.136,.256);
 float high=smoothstep(.11,.71,z);
 vec3 lower=mix(vec3(.52,.397,.276),vec3(.889,.639,.366),sunset);
 vec3 sky=mix(lower,vec3(.135,.113,.102),high);
 vec3 ambient0=vec3(.781,.631,.49);
 sky+=cream*bright*.28*sunset;
 vec3 cloudRay=vec3(ray.xy*.41+eye.xy*.00014-vec2(wind,0.),z*2.63+ray.x*.231);
 float deck=fog(cloudRay);
 float curl=fog(cloudRay*vec3(2.63,2.63,4.8)+deck*.31);
 float streak=deck+.38*(curl-.50)+.13*sin(4.8*ray.x+5.3*z);
 float shade=smoothstep(.43,.81,streak)*smoothstep(-.013,.29,z);
 sky=mix(sky,vec3(.228,.179,.143)+gold*.105*bright,shade*.54);
 sky+=cream*(.073*curl+.065*tint(streak-.528,.05))*sunset;
 sky+=gold*(.391*tint(s1,.111)+.207*tint(s2,.133));
 sky*=.86;

 // Low strata in the distance, cut off by the actual depth of the machinery.
 vec3 foot=eye+ray*min(depth,202.);
 float ridge=foot.z-.016*foot.x;
 float banks=fog(vec3(foot.xy*.005+.5,wind*.56+ridge*.018));
 float basin=tint(ridge-4.,6.4)*smoothstep(43.,122.,length(foot.xy));
 float soften=smoothstep(.29,.69,banks);
 float veil=(.184+.81*soften)*basin*smoothstep(48.,166.,depth);
 weather=vec4(sky,veil);
 // The valley has low, blue strata. There is no individual plume above a stack.
 // Integrate the light of the instrument through the air in world coordinates.
 vapor=vec4(0.);
 if(moment<15133.||depth<.63*chimneys[15].z)return;
 float lit=smoothstep(15864.,15958.,moment);
 float dmax=min(depth,264.);
 float ds=(dmax-4.)/48.;
 vec3 q=eye+ray*(4.+.5*ds);
 vec3 beacon=vec3(0.,0.,37.7);
 for(int i=0;i<48;i++,q+=ray*ds){
    vec3 b=q-beacon;
    float plain=tint(q.z-6.-.026*q.x,7.)*smoothstep(37.,124.,length(q.xy));
    float ribbons=tint(q.z-11.+.057*q.x-.037*q.y,3.7)*smoothstep(43.,99.,length(q.xy));
    float pool=lit*tint(length(b),25.);
    float beam=lit*tint(length(b.xy),10.+.21*abs(b.z))*tint(b.z-12.,45.);
    float nave=lit*tint(q.x,4.5)*tint(q.y+51.,7.1)*tint(q.z-3.,4.4);
    if(pool+beam+plain+ribbons+nave<.009)continue;
    float n=fog(q*vec3(.0053,.0053,.019)+vec3(.23-wind,.41,.07));
    float mass=smoothstep(.231,.715,n);
    float ext=mass*(.012*plain+.022*ribbons+.005*pool+.004*beam);
    ext+=.059*nave;
    float a=(1.-exp(-ext*ds))*(1.-A);
    vec3 illumination=mix(vec3(.094,.162,.27),vec3(.32,.46,.57),.72*mass);
    illumination+=vec3(1.,.735,.365)*(1.16*pool+.83*beam);
    illumination+=vec3(.66,.54,.36)*nave;
    C+=a*illumination;
    A+=a;
 }
 vapor=vec4(C,A)*smoothstep(15133.,15210.,moment);
}
