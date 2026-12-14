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
 if(moment<=15133.){vapor=vec4(0.);return;}
 for(int j=0;j<16;j++){
   vec3 base=chimneys[j];
   float h=base.z;
   float nearPlume=1.-smoothstep(18.,60.,length(eye-base));
   float breath=.5+.5*sin(float(j)*5.839+.062*(moment-15580.));
   float leaning=.56+.28*sin(float(j)*1.52);
   vec3 center=base+h*vec3(.26,.071,.542);
   vec3 r=h*vec3(.71,.59,.56);
   vec3 a=(center-eye)*inv, b=r*abs(inv);
   vec3 lo=a-b,hi=a+b;
   float first=max(0.,max(lo.x,max(lo.y,lo.z)));
   float last=min(depth,min(hi.x,min(hi.y,hi.z)));
   if(last<=first)continue;
   float ds=(last-first)/36.;
   vec3 q=(eye+ray*(first+ds*.5)-base)/h;
   for(int k=0;k<36;k++,q+=ray*ds/h){
      float u=q.z;
      vec3 v=q;
      float wind0=.41+.127*cos(float(j)*29.)+.051*breath;
      v.xy-=vec2(wind0,.074+.114*leaning)*u*u;
      v.xy-=u*.047*vec2(cos(2.3*float(j)+6.*u+.7*breath),sin(4.*u+leaning));
      float width=.153+(.224+.084*leaning)*u;
      float d=length(v.xy)/width;
      if(d>1.28||u<-.01)continue;
      vec3 st=v*.327+vec3(.051*float(j),.14,-.0021*(moment-15700.));
      float n=fog(st);
      float density=smoothstep(.18,.58,n+.131-.45*d)*(1.-smoothstep(.16,1.09,u));
      float alpha=(1.-exp(-density*(.56+.31*breath+.32*nearPlume)*ds))*(1.-A);
      vec3 color=vec3(.864,.791,.692)*(.46+.23*n-.29*v.x/width+.12*u);
      color+=flame*.19*tint(u-.069,.12);
      color*=1.-.071*rise;
      vec3 steam=vec3(1.,.91,.789)*(.614+.36*n-.237*v.x/width+.091*breath);
      color=mix(color,steam,.86*nearPlume);
      // A plume takes its tint from the distance to its own mouth.
      // The sky or a building behind it may be hundreds of units farther.
      float depthTint=smoothstep(27.,91.,length(eye-base));
      color=mix(color,vec3(.871,.372,.114),.27*depthTint);
      C+=color*alpha;A+=alpha;
   }
 }
 vapor=vec4(C,A)*smoothstep(15133.,15208.,moment);
 // Airborne moisture lights up along the flanks and behind the measuring
 // instrument. Integrate three-dimensional banks clipped at the first surface.
 if(moment>15851. && depth>21.){
    float ds=(min(depth,238.)-20.)/32.;
    vec3 q=eye+(20.+.5*ds)*ray;
    vec3 scatter=vec3(0.);
    float opacity=0.;
    for(int i=0;i<32;i++,q+=ray*ds){
       float slope=q.z-.105*q.x+.041*q.y;
       float basin0=tint(slope-9.,5.6)+.61*tint(slope-17.,7.4);
       float kicker=tint(slope-28.,14.)*tint(q.x-26.,62.)*tint(q.y-37.,38.);
       float high=tint(length(q-vec3(0.,0.,39.)),14.);
       if(basin0+kicker+high<.022)continue;
       vec3 st=vec3(q.xy*.0052-vec2(wind*1.3,0.),slope*.015);
       float n=fog(st);
       float scarf=tint(slope-11.,3.8)*smoothstep(46.,91.,length(q.xy));
       float ext=smoothstep(.278,.703,n)*(.0088*basin0+.019*kicker+.012*high+.018*scarf);
       float tau=(1.-exp(-ext*ds))*(1.-opacity);
       vec3 light=vec3(.153,.098,.068)+gold*(.081+.183*soften);
       light+=vec3(1.,.363,.063)*(.87*scarf+.25*tint(s2,.422));
       light+=gold*(.811*kicker+.35*high)+flame*tint(length(q.xy),14.)*.52;
       scatter+=light*tau;
       opacity+=tau;
    }
    vapor+=vec4(scatter,opacity)*(1.-vapor.a)*smoothstep(15851.,15948.,moment);
 }
}
