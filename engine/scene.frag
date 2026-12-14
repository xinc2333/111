#version 430
in vec2 v,tex;
flat in vec4 color;
flat in vec3 m;
flat in vec2 wh;
uniform sampler2D letters,img;
out vec4 o;
void main(){
 vec2 p=v*2.-1.;float d=length(p);int k=int(m.x);
 o=color;
 if(k==0){
  vec2 b=abs(p)*wh*.5-wh*.5+m.y;
  float a=length(max(b,0.))+min(max(b.x,b.y),0.)-m.y;
  o.a*=clamp(.5-a/max(fwidth(a),.01),0.,1.);
 }else if(k==1 || k==7){
  o.a*=clamp(.5+(1.-d)/max(fwidth(d),.001),0.,1.);
  if(k==7){
   vec3 n=vec3(p,sqrt(max(0.,1.-d*d)));
   float l=max(dot(n,vec3(-.5,-.72,.48)),0.);
   o.rgb*=.21+.82*l;
   o.rgb+=vec3(.9,.83,.72)*(.47*pow(max(dot(n,normalize(vec3(-.4,-.52,1.))),0.),35.)+.23*pow(1.-n.z,3.));
  }
 }else if(k==2){
  o.a*=max(0.,exp(-5.*d)-.007);o.rgb*=1.5;
 }else if(k==3)o.a*=clamp((1.-abs(p.y))*(m.y+1.3)*.5,0.,1.);
 else if(k==4)o.a*=texture(letters,tex).r;
 else if(k==5 || k==8){
  o*=texture(img,tex);
  if(k==8){
   float s=dot(o.rgb,vec3(.3,.6,.1));o.rgb=mix(vec3(.026,.046,.066),vec3(1.13,.89,.57),s);
  }
 }else if(k==6){
  vec2 a=(1.-abs(p))*wh*.5;
  float l=min(a.x,a.y);
  o.rgb+=.13*exp(-max(l,0.)*.8)+.035*pow(.5+.5*cos(p.x*6.+p.y*2.),8.);
 }
 if(o.a<.002)discard;
}
