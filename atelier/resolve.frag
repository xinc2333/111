#version 430
uniform sampler2D page,neighbour,insert;
uniform float emulsion;
uniform vec4 motion;
uniform vec4 iris;
uniform vec4 transform,nextTransform;
uniform float weight;
in vec2 uv;
out vec4 o;
float s(float t){return smoothstep(0.,1.,t);}
vec2 zoom(vec2 st,vec2 anchor,float mag){return (st-anchor)/mag+anchor;}
float grain(vec2 p){vec3 v=fract(p.xyx*.1031);v+=dot(v,v.yzx+33.33);return fract((v.x+v.y)*v.z);}
vec3 contraction(vec2 st,float t){
 // Source a miniature of the actual title cells before each one develops as live film.
 vec2 org=vec2(964./1920.,1.-440./1080.);
 vec2 dim=vec2(1050./1920.);
 float pull=smoothstep(87.67,88.831,t);
 vec2 sz=mix(vec2(1.027),dim,pull);
 vec2 q=(st-org)/sz+vec2(.5);
 q=mix((st-.5)/sz+.5,q,pull);
 vec2 lattice=vec2(136.,76.);
 vec2 cell=floor(q*lattice);
 vec2 center=(cell+.5)/lattice;
 float id=grain(cell);
 vec2 delta=vec2(grain(cell.yx)-.5,id-.5);
 float noisy=smoothstep(88.15,88.875,t);
 float outphase=smoothstep(88.83,90.106,t+.18*(id-.5));
 float edgeD=max(abs(q.x-.5),abs(q.y-.5))-.5;
 vec3 old=textureLod(page,mix(q,center,noisy)+delta*(.057*noisy),0.).rgb;
 vec3 base=mix(vec3(.901,.865,.789),vec3(.041,.038,.034),pull);
 vec3 noise=vec3(grain(cell+floor(t*24.)))*vec3(1.,.92,.85);
 vec3 film=textureLod(insert,vec2(q.x,1.-q.y),0.).rgb*vec3(.884,.845,.804);
 vec3 tile=mix(old,noise,noisy*(.33+.47*id));
 float v=smoothstep(.03,.97,outphase*1.46-id*.46);
 vec3 print=mix(tile,film,v);
 vec3 col=mix(print,base,smoothstep(-.001,.002,edgeD));
 col+=vec3(.83,.67,.51)*exp(-abs(edgeD)*579.)*noisy*(1.-v);
 return col;
}
void main(){
 vec2 q=uv+motion.xy;
 vec2 p=vec2(iris.x,1.-iris.y);
 vec2 h=(q-p)*vec2(1.77778,1.);
 float w=motion.z;int kind=int(motion.w);
 float k=w*w*(3.-2.*w);
 vec2 b=zoom(q,vec2(transform.y,1.-transform.z),transform.x);
 vec2 y=q;
 float mask=k;
 vec3 ink=vec3(0.);
 if(kind==1){
  float edge=length(h)-w*1.88;
  mask=1.-smoothstep(-.024,.023,edge);
  b=zoom(b,p,1.+.33*k);y=zoom(q,p,.76+.24*k);
  ink=vec3(1.,.235,.04)*exp(-abs(edge)*88.)*sin(3.14159*w);
 }else if(kind==2){
  float d=h.x+.19*h.y+1.5-3.13*w;
  mask=1.-smoothstep(-.025,.014,d);
  b.x+=k*.064;
  y.x-=.064*(1.-k);
  ink=vec3(.66,.57,.46)*exp(-abs(d)*27.)*sin(3.14159*w);
 }else if(kind==3){
  float d=abs(h.x)-1.64*w;
  mask=1.-smoothstep(-.024,.023,d);b.x+=sign(h.x)*k*.14*sin(3.14159265*q.x);y=zoom(y,p,1.23-.23*k);
  ink=vec3(.91,.28,.04)*exp(-abs(d)*84.)*sin(3.14159*w);
 }else if(kind==4){
  b=zoom(b,p,1.+.71*k);y=zoom(y,p,.82+.18*k);
 }else if(kind==5){
  float d=abs(h.y)-.81*w;mask=1.-smoothstep(-.019,.019,d);
  b=zoom(b,p,1.+.13*k);y=zoom(y,p,1.3-.3*k);
  ink=vec3(.72,.56,.34)*exp(-abs(d)*54.)*sin(3.14159*w);
 }else if(kind==6){
  float d=h.x+1.54-w*3.1+.013*sin(h.y*12.);
  mask=1.-smoothstep(-.019,.012,d);b.x+=.04*exp(-abs(d)*26.);
  ink=vec3(.6,.49,.34)*exp(-abs(d)*28.)*sin(3.14159*w);
 }
 // Ease off the transform at the film gate so the edge texel never becomes a streak.
 if(kind==1||kind==4)y=q+(y-q)*sin(3.14159265*q);
 vec3 c=emulsion>87.67?contraction(b,emulsion):textureLod(page,b,0.).rgb;
 if(kind>0)c=mix(c,textureLod(neighbour,zoom(y,vec2(nextTransform.y,1.-nextTransform.z),nextTransform.x),0.).rgb,mask)+ink;
 c=min(max(c*iris.z+iris.w,0.),3.4);
 o=vec4(c*c*weight,weight);
}
