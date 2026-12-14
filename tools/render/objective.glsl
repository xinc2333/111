uniform sampler2D lathe;
float frame(){return T*60.;}
float q3(float x){x=sat(x);return x<.5?4.*x*x*x:1.-4.*(1.-x)*(1.-x)*(1.-x);}
float c3(float a,float b,float u){return q3((u-a)/(b-a));}
float accel(float a,float b,float u){return (1.-exp2(-8.*sat((u-a)/(b-a))))*1.00392157;}
float rule(float x,float w){return 1.-S(w-.5,w+.5,abs(x));}
const vec3 orange=vec3(1.31,.364,.079),bone=vec3(.923,.893,.824),br=vec3(.91,.62,.315);
float tri(vec2 x,float angle,float radius){return gauss(dot(x,vec2(cos(angle),sin(angle))),radius);}
float scratch(vec2 st,float lod){return textureLod(lathe,st,lod).g-.5;}
float glow(float x,float w){return exp2(-1.4427*x*x/(w*w));}
// A shared entrance pupil, in units of picture height, on both sides of the splice.
vec3 entrance(vec2 p,float F){
 float r=length(p),a=atan(p.y,p.x);
 float light=.5+.5*sin(3.*a+.84*F/60.);
 float teeth=band(a/tau,84.,.15);
 vec3 coat=vec3(.034,.033,.031)+.065*br*(1.+sin(6.*a+42.*r))*glow(r-.391,.164);
 coat+=br*(.14+light*.39)*(teeth*.36+.35+.12*cos(541.*r))*glow(r-.418,.038);
 coat+=br*(.41+light)*(glow(r-.38,.002)+glow(r-.451,.001)+.28*glow(r-.444,.003));
 coat+=orange*(.12*glow(r-.31,.09)+.86*glow(r-.352,.003));
 coat+=br*.45*glow(r-.437,.0015);
 vec3 aperture=ink+orange*(.18*glow(r,.09)+.25*glow(r,.019)+glow(r,.003));
 aperture+=br*(.02+.065*light)*glow(r-.32,.07);
 return mix(aperture,coat,S(.349,.352,r));
}
