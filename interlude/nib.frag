#version 430
uniform vec2 aa;
uniform vec4 pose;
in vec2 uv;
out vec4 pixel;
float sq(float t){return t*t;}
float shine(float t,float radius){return exp(-abs(t)/radius);}
float cone(float x){
 float blade=2.+.174*x+17.*smoothstep(31.,105.,x)-12.*smoothstep(104.,175.,x);
 return mix(blade,44.+6.*smoothstep(173.,224.,x),smoothstep(144.,147.,x))+11.*smoothstep(338.,367.,x);
}
float extent(vec2 p){return max(max(-p.x,p.x-1152.),abs(p.y)-cone(p.x));}
void main(){
 vec2 p=(uv-.5*aa)*vec2(1920.,-1080.)+vec2(0,1080)-pose.xy;
 vec2 q=mat2(cos(pose.z),-sin(pose.z),sin(pose.z),cos(pose.z))*p;
 float x=q.x;
 float a=extent(q);
 float y=q.y/max(cone(x),1.);
 float z=sqrt(max(0.,1.-y*y));
 float shade=clamp(.41+.25*(x/810.),.36,.87);
 float w=max(0.,x*.07+2.);
 float ao=extent(q-vec2(2.,1.)*w);
 float shadow=exp(-max(0.,ao)/(w+.2))*shade*(1.-smoothstep(16.,763.,x));
 vec3 c=vec3(.059,.024,.01);
 float opacity=shadow;
 if(a<1.){
  float spec=.64+.31*z-.36*y;
  vec3 gold=vec3(.726,.401,.134);
  vec3 milk=vec3(1.24,1.04,.609);
  float edge=shine(y+.72,.111)+shine(y-.86,.069);
  float slice=shine(y+.35+.12*sin(.071*x),.26)+.21*shine(y-.73,.04);
  float trim=shine(x-151.,5.)+shine(x-164.,3.)+shine(x-317.,2.)+shine(x-302.,8.);
  if(x<147.||trim>.127){
   c=gold*spec+milk*(.47*slice+.8*edge+.34*trim);
   c*=.7+.21*cos(3.4*y-1.34)+.081*cos(y*9.);
   float engraving=shine(length((q-vec2(112.,0.))*vec2(.74,1.))-17.,1.32)
                +shine(length((q-vec2(112.,0.))*vec2(.74,1.))-22.,.98)+shine(abs(y)-.843,.033);
   c*=1.-.51*engraving;
   c+=milk*.46*shine(abs(y)-.791,.031);
   c*=1.-.94*(1.-smoothstep(.1,1.17,abs(q.y)))*(1.-smoothstep(64.,68.,x));
   c*=smoothstep(5.,6.1,length(q-vec2(65.,0.)));
   c*=1.-.5*(1.-smoothstep(2.,3.,abs(q.y)))*step(101.,x)*step(x,124.);
  }else{
   c=vec3(.038,.03,.027)*spec+vec3(.84,.72,.62)*(.14*edge+.41*shine(y+.576,.04)+.131*shine(y+.373,.117)+.045*shine(y-.73,.18));
   c*=1.-.33*smoothstep(319.,455.,x);
  }
  opacity=max(shadow,1.-smoothstep(-.56,.56,a));
 }
 pixel=vec4(c,opacity*pose.w);
}
