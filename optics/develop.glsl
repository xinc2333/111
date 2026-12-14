#version 430
in vec2 uv;
out vec4 outColor;
uniform sampler2D src;
uniform vec4 settings;
uniform vec2 light;
float rnd(vec2 p){vec3 x=fract(p.xyx*.1031); x+=dot(x,x.yzx+33.33);return fract((x.x+x.y)*x.z);}
void main(){
 vec2 q=vec2(uv.x,1.-uv.y),p=q-.5;
 vec3 c=textureLod(src,q,0.).rgb;
 vec3 fog=vec3(0);
 for(int i=2;i<=6;i++){
  vec2 d=exp2(float(i))*.56/vec2(textureSize(src,0));
  vec3 a=.25*(textureLod(src,q+d,i).rgb+textureLod(src,q-d,i).rgb+textureLod(src,q+vec2(-d.x,d.y),i).rgb+textureLod(src,q+vec2(d.x,-d.y),i).rgb);
  fog+=max(a-.25,0.)*.2;
 }
 c+=fog*settings.y*vec3(1.22,.68,.43);
 c*=1.039-.56*dot(p,p);
 c=mix(c,1.-.19*exp(-(c-.81)*5.26),step(.81,c));
 float r=rnd(gl_FragCoord.xy+fract(settings.x*.533)*758.);
 c+=settings.z*(r-.5)*(.42+min(1.,c.g*2.4));
 outColor=vec4((c+light.x)*light.y,1.);
}
