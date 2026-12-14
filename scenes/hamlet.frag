#version 430
uniform float now;
uniform sampler2D letters;
in vec3 world,N,col;
in vec2 st;
flat in int mode;
in float dist;
flat in float through;
out vec4 frag;
#include "hamlet_path.glsl"
float hash(vec2 p){vec3 q=fract(p.xyx*.1031);q+=dot(q,q.yzx+33.33);return fract((q.x+q.y)*q.z);}
float bell(float x,float width){return exp(-x*x/(width*width));}
float footprint(vec2 v,vec3 pad,float angle){
    float lift=max(0.,pad.z-pavement(pad.xy));
    vec2 q=rot(-angle)*(v-pad.xy)/(vec2(.092,.137)+.4*lift);
    return .84*exp(-dot(q,q)-lift*14.);
}
void main(){
 // The last part of the stride is behind a frosted inner glass pane.
 // Use stochastic coverage, before depth testing, so all limbs retire
 // together and never leave an isolated cap or shoe on the threshold.
 if(through>0. && hash(gl_FragCoord.xy+vec2(fract(now*1321.),fract(now*471.))*91.)<through)discard;
 vec3 n=N*inversesqrt(max(dot(N,N),1.e-8));
 vec3 p=world;
 float light=clamp(dot(n,normalize(vec3(-.51,.87,.43))),.0,1.);
 float albedo=.29+.51*light+.127*n.y;
 vec3 c=col*vec3(.86,.843,.894)*albedo;
 float rim=max(dot(n,normalize(vec3(.21,.64,-.729))),0.);
 c+=vec3(.29,.208,.142)*rim*rim;
 float r=length(p.xz);
 vec2 block=mod(p.xz+vec2(3.6615,3.59),vec2(7.323,7.18))-vec2(3.6615,3.59);
 float ao=1.-.37*exp(-abs(p.y)*3.1);
 if(mode==8){
    vec2 q=p.xz*vec2(2.,4.);
    q.x+=mod(floor(q.y),2.)*.5;
    vec2 tile=abs(fract(q)-.5);
    c*=.78+.219*hash(floor(q))-.23*smoothstep(.42,.49,max(tile.x,tile.y));
    float a=length(block);
    ao*=.75+.23*smoothstep(1.64,3.26,a);
 }
 if(mode==3||mode==2){
    vec2 q=st*vec2(13.,mode==3?10.:17.);
    q.x+=.5*mod(floor(q.y),2.);
    vec2 tile=abs(fract(q)-.5);
    c*=.818+.31*hash(floor(q))-.232*smoothstep(.407,.51,max(tile.x,tile.y));
 }
 if(mode==1){
    float curtain=.847+.087*cos(st.x*29.)+.116*st.y;
    float f=hash(floor(p.xz*.89)+floor(p.yy));
    float lightup=smoothstep(51.33,52.07,now-.69*f);
    c=col*curtain*(r<4.?.65:(.28+.67*lightup)*(.57+.52*f));
    if(abs(p.x)>1.&&abs(p.x)<3.1&&abs(p.z-1.989)<.005){
       vec2 a=st-.5;
       c*=.71+.33*exp(-9.*dot(a,a));
       c*=1.-.34*smoothstep(.318,.48,abs(a.x))-.41*smoothstep(.32,.5,abs(a.y));
       float bottle=hash(vec2(floor(st.x*17.),1.));
       if(st.y>.81-.127*bottle&&fract(st.x*17.)<.71)c*=.44;
       if(abs(a.x)<.015&&st.y<.27)c*=.43;
       if(length((a+vec2(0.,.214))*vec2(1.,1.9))<.111)c=vec3(2.23,1.62,.733);
    }
 }
 if(mode==5){
    if(texture(letters,st).r<.4)discard;
    c=col;
 }
 if(mode==6||mode==7){
   float l=length(st-.5);
   if(l>.5)discard;
   c=mix(vec3(.067,.046,.038),vec3(.284,.197,.138),smoothstep(.19,.5,l));
   if(mode==7)c=vec3(.255,.193,.144)+col*(1.-smoothstep(.078,.5,l))*.629;
 }
 vec3 lightPos=vec3(0,1.5,2.5);
 float lac=length((p-lightPos)*vec3(.52,1.15,1.));
 c*=ao*mix(.79,1.03,smoothstep(.08,2.01,p.y));
 c+=vec3(1.01,.437,.143)*(.45+.84*col)*exp(-.44*lac)*(.31+.59*light);
 if(mode==0&&r<4.8&&p.z>2.17)c+=col*.21;
 if(mode==8 || mode==10){
    float splash=exp(-dot((p.xz-vec2(0.,2.46))*vec2(.52,.86),(p.xz-vec2(0.,2.46))*vec2(.52,.86)));
    float pools=exp(-1.46*dot(block-vec2(2.718,2.339),block-vec2(2.718,2.339)));
    c+=vec3(1.,.493,.147)*(.533*splash+.456*pools);
    if(p.z>1.76&&p.z<11.4&&abs(p.x)<8.9){
        for(int i=0;i<5;i++){
            vec3 guest=pathAt(now,float(i));
            vec2 off=p.xz-guest.xy;
            if(dot(off,off)>2.8)continue;
            vec3 l=sole(float(i),-1.),h=sole(float(i),1.);
            float occlusion=max(footprint(p.xz,l,guest.z),footprint(p.xz,h,guest.z));
            vec2 axis=normalize(guest.xy-vec2(.023,1.944));
            vec2 shadow=vec2(dot(off,vec2(axis.y,-axis.x)),dot(off,axis)-.166);
            shadow/=vec2(.217,.413);
            float lightCut=smoothstep(1.940,2.312,guest.y);
            c*=1.-occlusion*lightCut;
            c*=1.-lightCut*(.54*exp(-dot(shadow,shadow))+.23*exp(-dot(off,off)*10.));
        }
    }
    if(mode==10){
        c*=.73+.213*hash(floor(p.xz*341.))+.082*sin(91.*p.z);
        c*=1.-.48*bell(fract(p.x*4.)-.5,.022);
    }
 }
 if(mode==11){
    float grazing=pow(max(0.,.27*n.z+.94*n.y-.19*n.x),12.);
    c+=vec3(.941,.672,.38)*(.192+.816*grazing)*(.89+.112*hash(floor(p.xy*834.)));
 }
 if(mode==12){
    vec2 k=st-.5;
    float edge=max(abs(k.x),abs(k.y));
    c=col*(.494+.209*sin(4.14*st.x)+.096*cos(31.*st.x));
    c*=1.-.534*smoothstep(.36,.491,edge);
    c+=vec3(.689,.559,.41)*bell(k.x-.41*k.y+.26*n.x,.052);
    c+=vec3(.49,.64,.766)*bell(k.x-.42*k.y+.214+.17*n.x,.14)*.27;
 }
 if(mode==13){
    float weave=sin(p.x*617.+p.z*442.)*sin(p.y*612.);
    c*=.939+.061*weave+.042*cos(st.x*19.);
    c+=vec3(.26,.175,.123)*rim*rim;
 }
 if(mode==0&&abs(p.z-2.706)<.005&&p.y>2.2){
    float hem=bell(st.y-.83,.039);
    c*=.917+.072*sin(11.7*st.x)+.066*hem+.047*hash(floor(p.xy*737.));
 }
 if(mode==9){
    // Negative alpha tags the area visible between the two moving hinges.
    // Along it, the distant room yields to the vaults as focus moves back.
    vec2 q=st-.5;
    float edge=max(abs(q.x),abs(q.y));
    float glow=bell(q.x,.34)*bell(q.y,.42);
    c=vec3(.219,.126,.087)+vec3(.563,.298,.095)*glow;
    if(q.y>.184){
        c*=.633-.27*bell(q.y-.213,.011);
        c*=.892+.167*hash(floor(q*vec2(10.,27.)));
    }else if(q.y>-.117){
        float id=hash(floor(q.xx*vec2(17.,7.)));
        if(q.y>.166-id*.135 && fract(q.x*17.)<.592)c*=.455;
    }
    c*=1.-.48*bell(q.y-.178,.017);
    for(int j=-1;j<=1;j++){
        vec2 a=q-vec2(.337*float(j),-.257+.039*float(abs(j)));
        float d=length(a*vec2(1.,1.72));
        if(a.y<0.)c*=1.-.63*bell(a.x,.0042);
        c+=vec3(1.,.575,.216)*(.83*bell(d,.084)+.31*bell(d,.238));
        if(d<.061&&a.y<.009)c=vec3(.432,.212,.091);
        c+=vec3(1.4,.793,.355)*bell(a.y-.01,.006)*bell(a.x,.063);
    }
    c*=1.-.53*smoothstep(.338,.5,edge);
    frag=vec4(c,-18.);
    return;
 }
 c*=.943+.073*hash(floor(st*vec2(525,374)));
 c*=1.-.675*smoothstep(12.,24.,r);
 frag=vec4(c,dist);
}
