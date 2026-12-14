#version 430
in vec2 uv;
out vec4 frag;
uniform vec4 timeline;
uniform vec2 res;
uniform float gain;
uniform sampler2D paper,folio,memory;
#define T timeline.x
#define t timeline.y
#define beat timeline.z
#define kick timeline.w
#define S smoothstep
#define sat(x) clamp(x,0.,1.)
const float pi=3.1415926536, tau=6.28318531;
const vec3 ink=vec3(.026,.024,.023),ivory=vec3(.979,.928,.82),fire=vec3(1.42,.31,.071);
float sq(float v){return v*v;}
mat2 rot(float a){return mat2(cos(a),sin(a),-sin(a),cos(a));}
float hash(vec2 a){vec3 q=fract(a.xyx*.1031);q+=dot(q,q.yzx+33.33);return fract((q.x+q.y)*q.z);}
float noise(vec2 a){
 vec2 v=floor(a),f=fract(a);f=f*f*(3.-2.*f);
 return mix(mix(hash(v),hash(v+vec2(1,0)),f.x),mix(hash(v+vec2(0,1)),hash(v+vec2(1)),f.x),f.y);
}
float fb(vec2 p){
 float z=0.,a=.51;
 for(int j=0;j<6;j++){z+=noise(p)*a;p=rot(.56)*p*2.06+23.16;a*=.49;}
 return z;
}
float edge(float d,float r){return 1.-S(r,r+max(.0004,fwidth(d)),abs(d));}
float gp(float x,float w){return exp(-abs(x)/w);}
float band(float x,float f,float w){return 1.-S(w,w+max(.001,fwidth(x)*f),abs(fract(x*f)-.5));}
float box(vec3 p,vec3 b){vec3 d=abs(p)-b;return min(max(max(d.x,d.y),d.z),0.)+length(max(d,0.));}
vec3 ray(vec3 eye,vec3 at,vec2 p,float focal){
 vec3 z=normalize(at-eye),x=normalize(cross(z,vec3(0,1,0))),y=cross(x,z);
 return normalize(focal*z+x*p.x-y*p.y);
}
vec3 dust(vec2 p,float seed,float speed){
 vec3 c=vec3(0);
 for(int j=0;j<4;j++){
  vec2 a=p*(9.+j*9.)+vec2(.06,-.11)*T*speed+seed;
  vec2 k=floor(a);float d=length(fract(a)-.16-.68*vec2(hash(k+9.),hash(k+19.)));
  c+=ivory*S(.74,1.,hash(k))*(.5+.5*sin(hash(k+4.)*460.+T))*exp(-d*(24.+j*5.));
 }
 return c;
}
vec3 render(vec2 p);
void main(){
 vec2 p=(uv-.5)*vec2(16./9.,-1.);
 vec3 c=render(p);frag=vec4(max(vec3(0.),c)*gain,1);
}
