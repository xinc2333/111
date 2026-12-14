#version 430
in vec2 uv;
out vec4 o;
uniform vec4 param;
uniform vec2 aa;
uniform vec4 centerA,centerB;
uniform sampler2D trace;
#define S smoothstep
const float pi=3.14159265, tau=6.28318531;
const vec3 ivory=vec3(.989,.94,.834),orange=vec3(1.29,.316,.05);
float rand(vec2 p){vec3 s=fract(p.xyx*.1031);s+=dot(s,s.yzx+33.33);return fract((s.x+s.y)*s.z);}
float noise(vec2 p){
 vec2 f=fract(p),v=floor(p);f=f*f*(3.-2.*f);
 return mix(mix(rand(v),rand(v+vec2(1,0)),f.x),mix(rand(v+vec2(0,1)),rand(v+1.),f.x),f.y);
}
float sq(float x){return x*x;}
float gp(float d,float a){return exp(-abs(d)/a);}
float grid(float d,float w){return 1.-S(0.,w,abs(fract(d+.5)-.5));}
mat2 rot(float a){return mat2(cos(a),sin(a),-sin(a),cos(a));}
float shadow(vec2 p,vec4 placement,float height){
 vec2 off=placement.xy-vec2(960,540);
 float r=placement.w*2300./(2300.-placement.z);
 vec2 u=rot(.29)*(p-vec2(960,540)-off*2300./(2300.-placement.z)-vec2(24,41)*height);
 u.x*=1.03;u.y*=1.023;
 float d=length(u)-r;
 return .44*(1.-S(-63.*height,72.*height,d))+.26*gp(d,60.*height)+.11*gp(d,188.*height);
}
vec3 instrument(vec2 q,float t,float pulse){
 float d=length(q);float a=atan(q.y,q.x)/tau;
 float roll=t-5.033;
 float fade=S(4.967,5.51,t)*(1.-S(6.77,7.544,t));
 float r=323.+52.*(1.-fade);
 float rise=S(4.939,5.624,t)*(1.-S(6.826,7.413,t));
 float rad=d/r;
 float spec=pow(abs(sin(6.283*a+.52*t)),12.);
 float ticking=grid(a*240.-roll*6.,.192);
 float ticks=step(rad,1.)*step(.976-.034*step(.75,cos(a*tau*48.-roll*7.54)),rad)*ticking;
 vec3 gold=vec3(.93,.69,.42);
 vec3 brass=mix(gold*.29,ivory,spec);
 vec3 c=brass*(.95*ticks+gp(d-r,1.3)+.72*gp(d-r-14.,.892)+.37*gp(d-r+26.,1.3));
 float f=d-r-23.;
 c+=brass*(.37*gp(f,5.87)+gp(f-5.,1.7)+.72*gp(f+8.,1.87));
 c+=gold*(.066*gp(f,74.)+gp(f-2.,1.54)*spec);
 c+=ivory*.24*gp(d-r+12.,.66);
 c+=brass*gp(d-r*.717,.84)*.48;
 float glass=1.-S(.982,1.,rad);
 c+=ivory*(.063*pow(rad,6.)+.024+.15*gp(q.y+.36*q.x+221.,33.)*gp(q.x+116.,156.))*glass;
 c+=orange*.16*gp(d-r*.737,79.)*rise;
 return c*fade;
}
void main(){
 vec2 p=(uv-.5*aa)*vec2(1920.,-1080.)+vec2(0,1080);
 float t=param.x,pulse=param.y;
 vec2 q=p-vec2(1280.,462.);
 vec3 c=vec3(.029,.023,.021)+vec3(.138,.097,.067)*exp(-dot(q,q)/381000.)*(.53+.29*noise(p*.003+t*.06));
 if(t<4.939){
  float f=1.-S(1.28,2.15,t);
  float d=length(q);
  float gridlines=grid(atan(q.y,q.x)*57.3+t*4.,.061);
  c+=ivory*(.077*gp(d-404.,.9)+.074*gridlines*gp(d-426.,40.))*f;
  c+=orange*.081*gp(d-265.,259.)*f;
  c+=vec3(.041,.016,.004)*S(3.37,4.24,t);
 }
 if(t>4.668&&t<7.76){
  c+=instrument(q,t,pulse);
  float k=S(4.67,5.184,t);
  float h=S(5.,5.46,t)*(1.-S(6.728,7.29,t));
  vec2 w=texture(trace,vec2(p.x/1920.,.5)).rg;
  float y=mix(477.,462.,h);
  float ph=abs(p.y-y);
  float gate=1.-S(45.,46.,abs(p.y-477.));
  float bar=S(513.,870.,p.x)*(1.-S(6.75,7.76,t));
  float big=(4.+58.*abs(w.x))*(1.-h)+h*abs(w.x)*119.*bar;
  c+=orange*(.19*gp(ph,35.)+(.91-.574*h)*(1.-S(big,big+1.7,ph)))*k;
  c+=ivory*.34*gate*(1.-h)*k*gp(ph-44.,1.);
  for(int j=-2;j<=2;j++){
   float a=exp(-sq((p.x-1239.)/398.));
   float stroke=(p.y-y)-(55.+156.*pulse)*a*sin(p.x*.016+t*12.+float(j)*.28)*cos(p.x*.008-t*7.);
   c+=mix(ivory,orange,.51+.2*float(j))*(.82*gp(stroke,1.58)+.091*gp(stroke,8.55))*h;
  }
 }
 if(t>6.688){
  vec2 u=rot(-.057+.021*sin(t*1.07))*(p-vec2(1264,444));
  float fibre=noise(u*vec2(1.62,.33))*.033+noise(u*vec2(.147,1.874))*.04;
  float variation=.088*noise(u*.005)+.038*noise(u*.059)+fibre;
  float d=length(u);
  vec3 stock=vec3(.963,.916,.824)*(.824+.071*gp(d,572.)+variation);
  float angle=atan(u.y,u.x)/tau;
  float horiz=grid(u.y/92.,.016);float vert=grid((u.x+36.)/92.,.018);
  float small=grid(u.x/18.4,.073)+grid(u.y/18.4,.068);
  float dia=S(8.26,9.14,t);
  float etch=(.042*small*.4+.079*horiz+.054*vert)*(1.-dia*.69);
  stock-=vec3(.78,.56,.24)*etch*S(623.,881.,p.x);
  stock-=vec3(.166,.34,.364)*gp(u.x+602.,.96)*(1.-dia);
  stock-=vec3(.062,.065,.058)*gp(u.x+606.,.96)*(1.-dia);
  float ruler=step(d,420.)*step(399.,d)*grid(angle*360.-t*3.41,.18);
  float iris=.134*gp(d-422.,1.29)+.19*gp(d-427.,1.32)+.151*ruler;
  stock-=iris*dia;
  float split=S(9.482,10.31,t);
  float fall=shadow(p,centerA,1.)*S(9.,9.585,t)+shadow(p,centerB,.84)*S(9.538,10.21,t);
  stock*=1.-min(.85,fall);
  // Trace of the drafting compass on the same vellum that receives the medals.
  vec2 prev=rot(-.16+.036*t)*(p-vec2(676,458));
  stock-=.076*dia*(gp(prev.y-4.,1.5)+gp(prev.y,1.01))*S(600.,894.,p.x);
  stock-=vec3(.24,.16,.113)*gp(prev.x+15.,1.4)*dia;
  float advance=6.671+.526*(1.-p.x/1920.)+.09*sq((p.y-457.)/467.)+.013*noise(p*.029)+.004*noise(p*.22);
  float e=S(advance-.027,advance+.061,t);
  float imprint=gp(advance-t,.019);
  vec3 shadowLight=c*(1.-.52*gp(t-advance,.065));
  vec3 folded=stock*(1.-.14*gp(t-advance,.071))+.16*ivory*gp(t-advance-.061,.039);
  c=mix(shadowLight,folded,e)+orange*.49*imprint;
 }
 o=vec4(c,1.);
}
