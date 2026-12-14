#version 430
in vec2 uv;
out vec4 outColor;
uniform vec4 settings;
uniform vec2 light;
uniform sampler2D src;
float rnd(vec2 p){vec3 x=fract(p.xyx*.1031); x+=dot(x,x.yzx+33.33);return fract((x.x+x.y)*x.z);}
void main(){
 vec2 u=vec2(uv.x,1.-uv.y),p=u-.5;
 float n=rnd(gl_FragCoord.xy+fract(settings.x*.41)*837.);
 vec3 c=textureLod(src,u,0.).rgb;
 if(settings.w>.001){
  vec3 blur=vec3(0.);
  for(int i=0;i<9;i++)blur+=textureLod(src,u-p*(float(i)+n)*settings.w*.11,0.).rgb;
  c=mix(c,blur/9.,min(1.,settings.w*10.));
 }
 vec3 b=vec3(0.);
 for(int i=1;i<=5;i++){
  float l=float(i)+.6;
  vec2 d=exp2(l)/vec2(textureSize(src,0))*.64;
  vec3 t=textureLod(src,u+d,l).rgb+textureLod(src,u-d,l).rgb+textureLod(src,u+vec2(d.x,-d.y),l).rgb+textureLod(src,u+vec2(-d.x,d.y),l).rgb;
  b+=max(t*.25-.065,0.)*.2;
 }
 c+=settings.y*b;
 c*=1.015-dot(p,p)*.57;
 c=mix(c,1.-.23*exp(-(c-.77)*4.35),step(.77,c));
 c+=settings.z*(n-.5)*(.47+min(1.,c.g*2.));
 c+=light.x*vec3(1.,.81,.59)*exp(-dot(p,p)*6.);
 outColor=vec4(c*light.y,1.);
}
