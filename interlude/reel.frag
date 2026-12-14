#version 430
uniform vec4 param;
uniform sampler2D scroll,movie,nextFrame,adjacent,trace,edgeType;
in vec3 pos;
in vec2 film;
in float curl;
flat in int layer;
out vec4 result;
#define S smoothstep
const vec3 ember=vec3(1.33,.298,.047),cream=vec3(1.02,.931,.797);
float sq(float x){return x*x;}
float rand(vec2 p){vec3 s=fract(p.xyx*.1031);s+=dot(s,s.yzx+33.33);return fract((s.x+s.y)*s.z);}
float rect(vec2 d,float radius){return length(max(d,0.))+min(max(d.x,d.y),0.)-radius;}
float grad(float d){return 1.-S(-.5,.5,d/max(fwidth(d),.00005));}
void main(){
 float t=param.x;
 if(layer!=0&&film.x< -3.68+7.3*S(.893,1.722,t))discard;

 vec2 uv=film;
 float v=uv.y;
 vec3 crossprod=cross(dFdx(pos),dFdy(pos));
 vec3 N=normalize(crossprod);
 vec3 V=normalize(vec3(960.,540.,2350.)-pos);
 if(dot(N,V)<0.)N=-N;
 float facing=max(.0,dot(N,V));
 vec3 light=normalize(vec3(-.54,-.97,.88));
 float l=abs(dot(N,light));
 float haze=1.-S(1340.,2050.,pos.z);
 float reveal=S(1.35,2.25,t)*float(layer==0);
 float run=S(1.04,1.82,t);
 float f=uv.x*.48+t*.379+.16*t*t;
 if(layer==0)f=mix(f,.125+.124*uv.x,run);
 vec2 st=vec2(fract(f),(float(layer)+.5+v*.691)*.2);
 vec3 tint=textureGrad(scroll,st,dFdx(vec2(f,uv.y*.137)),dFdy(vec2(f,uv.y*.137))).rgb;
 float distEdge=.718-abs(v);
 float paper=fract(f*4.);
 float fibre=rand(floor(st*vec2(3313.,3733.)))-.5;
 float bright=pow(1.-facing,3.);
 float crease=exp(-abs(paper-.012)*63.);
 vec3 c=tint*(.318+.77*l+.041*fibre)*(1.-.33*crease);
 c+=cream*(bright*.23+.21*pow(max(0.,dot(normalize(light+V),N)),14.));
 c+=ember*.72*exp(-distEdge*187.);
 c*=mix(1.,.05,S(92.,1942.,-pos.z));
 c+=vec3(.051,.035,.02)*S(.54,.968,bright);
 if(layer==0&&t>1.18){
   float cell=floor(uv.x+.5);
   vec2 a=vec2(uv.x-cell,v);
   // Stochastic halftone reveal, organised in tiny gravure cells.
   vec2 centre=vec2(.5)+a*vec2(1./.974,1./.996);
   vec2 g=a*vec2(366.,208.);
   float grain=rand(floor(g));
   float front=1.38+.406*(.5+a.x)+.086*(.5+a.y)+.285*grain;
   float emulsion=S(front-.156,front+.173,t);
   float pebbles=S(1.24,1.687,t)*(1.-S(1.85,2.38,t));
   vec2 dots=fract(g)-.5;
   float radial=length(dots);
   vec2 filmUV=mix(centre,centre-dots/vec2(366.,208.),pebbles);
   vec3 negative;
   if(cell==0.||cell==1.)negative=(cell==0.?texture(movie,clamp(filmUV,.0005,.9995)):texture(nextFrame,clamp(filmUV,.0005,.9995))).rgb;
   else{
    float j=mod(422.+floor(30.*t)+cell*15.,384.);
    vec2 gate=(vec2(mod(j,16.),floor(j/16.))+.004+.992*clamp(filmUV,.0,1.))/vec2(16.,24.);
    negative=textureGrad(adjacent,gate,dFdx(filmUV)/vec2(16.,24.),dFdy(filmUV)/vec2(16.,24.)).rgb;
   }
   float lum=dot(negative,vec3(.274,.617,.109));
   negative=mix(negative,vec3(lum),.52)*vec3(1.163,1.016,.841);
   negative+=(negative-vec3(lum))*.295;
   negative+=vec3(.103,.038,.013)*pow(lum,2.);
   negative*=.96+.07*l;
   negative+=cream*(grain-.5)*.062;
   negative*=.905;
   vec3 stock=vec3(.058,.044,.035)+cream*(.024*fibre+.024*sin(uv.x*5.+1.5*t));
   vec2 bound=abs(a)-vec2(.479,.482);
   float gate=grad(rect(bound,.009));
   float perfs=rect(abs(vec2((fract((uv.x+.019)*8.)-.5)*.125,abs(v)-.646))-vec2(.022,.032),.009);
   if(perfs<.0&&t>front)discard;
   stock+=cream*exp(-abs(perfs)*384.)*.37;
   stock+=vec3(.238,.113,.039)*exp(-abs(perfs)*27.)*.29;
   stock+=vec3(.087,.05,.023)*exp(-abs(abs(v)-.688)*820.);
   float edge=abs(abs(v)-.506);
   stock+=ember*.37*exp(-edge*401.);
   stock+=vec3(.72,.329,.073)*exp(-distEdge*633.);
   float X=gl_FragCoord.x/param.z;
   vec2 wav=texture(trace,vec2(X,.5)).rg;
   float depth=abs(v-.553);
   float amp=mix(.0037+.027*abs(wav.x),.00174+.02525*abs(wav.x),S(4.57,4.956,t));
   float wave=1.-S(amp-.0005,amp+.0005,depth);
   stock+=mix(cream,ember,S(3.98,5.12,t))*wave*.96;
   stock+=ember*.26*exp(-depth*73.);
   stock+=cream*.31*exp(-abs(depth-mix(.037,.0191,S(4.67,4.919,t)))*900.);
   float edgeInk=abs(v+.556);
   float baseline=(v+.556)/.061+.5;
   float marginal=texture(edgeType,vec2(a.x+.5,clamp(baseline,0.,1.))).r;
   stock+=vec3(1.,.661,.316)*marginal*(1.-S(.027,.031,edgeInk))*.75;
   float serial=1.-S(.0,.064,abs(fract(a.x*164.)-.5));
   stock+=cream*serial*step(.287,a.x)*step(a.x,.473)*step(edgeInk,.02)*.41;
   stock+=cream*.28*exp(-abs(distEdge-.009)*841.);
   vec3 image=mix(stock,negative,gate);
   vec3 developed=mix(c,image,emulsion);
   float dotValue=S(.0,.098,radial-.415+.43*dot(developed,vec3(.27,.62,.11)));
   c=mix(developed,(.143+.845*dotValue)*cream,pebbles*.958);
   float gleam=1.821*(t-1.555)-a.x-.16*a.y;
   c+=vec3(.834,.247,.059)*exp(-sq(gleam/.126))*.73;
   float sheen=sin(4.8*uv.x+1.57*t+.57*v)*.5+.5;
   c+=cream*emulsion*(.057*pow(sheen,9.)+.046*bright);
   c+=ember*(.28*exp(-abs(a.x+.491)*517.))*emulsion;
   c*=mix(1.,.694+.306*gate,emulsion);
 }
 float edgeLight=exp(-abs(pos.z-254.)*.0012);
 c*=mix(.57+.48*edgeLight,1.,reveal);
 if(layer!=0)c*=1.-.21*S(1.07,1.607,t);
 c*=mix(haze,1.,reveal);
 float trim=S(4.642,5.031,t);
 float cover=1.-S(.026,.164,abs(v-.553));
 if(t>4.642)c*=mix(1.,cover,trim);
 if(t>4.81){
   float signal=texture(trace,vec2(gl_FragCoord.x/param.z,.5)).r;
   float fromHead=abs(1080.-gl_FragCoord.y*1920./param.z-477.);
   float w=4.+58.*abs(signal);
   vec3 base=vec3(.031,.025,.024)+vec3(.102,.073,.043)*exp(-sq((gl_FragCoord.x/param.z-.666)*3.1));
   vec3 luminance=base+ember*(.19*exp(-fromHead/35.)+.93*(1.-S(w,w+1.7,fromHead)))+cream*.34*exp(-abs(fromHead-44.)/1.2);
   c=mix(c,luminance,S(4.954,5.053,t));
 }
 result=vec4(c,1.);
}
