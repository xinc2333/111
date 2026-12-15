#version 430
uniform sampler2D film,verse;
uniform sampler2D whaleProof;
uniform vec4 whalePose;
uniform vec4 expo;
in vec2 uv;
out vec4 o;
float rand(vec2 p){vec3 v=fract(p.xyx*.1031);v+=dot(v,v.yzx+33.33);return fract((v.x+v.y)*v.z);}
// Camera clock is in seconds. Plate boundaries are integer frames, half-open.
bool product(int f){
 return (f>=1625 && f<2358) || (f>=2660 && f<3063)
     || (f>=7031 && f<7877)
     || (f>=9601 && f<10169);
}
// Windows restrict the search. Only the logo ink, never the entire
// window or the adjacent photographic plate, bypasses the colour grade.
float markInk(int f,vec2 q,vec3 rgb){
 float blue=smoothstep(.009,.048,rgb.b-rgb.r);
 float rose=smoothstep(.001,.027,rgb.b-rgb.g);
 float lead=max(blue,rose)*smoothstep(.037,.125,rgb.b);
 float white=smoothstep(.42,.78,min(rgb.r,min(rgb.b,rgb.g)))*
             (1.-smoothstep(.024,.086,abs(rgb.r-rgb.b)));
 float clay=smoothstep(.044,.17,rgb.r-rgb.g)*smoothstep(.011,.068,rgb.g-rgb.b);
 if(f >= 1549 && f < 1625 && q.x>712. && q.x<1220. && q.y>284. && q.y<419.)return white;
 if(f >= 3360 && f < 3564 && q.x>94. && q.x<393. && q.y>145. && q.y<240.)return max(lead,white);
 if(f >= 3718 && f < 4040 && q.x>65. && q.x<(f<3833 ? 1610.:810.) && q.y>88. && q.y<690.)
   return lead;
 if(f >= 4594 && f < 4765 && q.x>21. && q.x<222. && q.y>128. && q.y<256.)return max(white,lead);
 if(f >= 5927 && f < 6186 && q.x>85. && q.x<200. && q.y>106. && q.y<222.)return clay;
 if(f >= 6773 && f < 7064 && whalePose.z>1.){
   vec2 a=(q-whalePose.xy)/whalePose.z;
   float sn=sin(whalePose.w),cs=cos(whalePose.w);
   vec2 t=mat2(cs,-sn,sn,cs)*a;
   float sd=min(.5-max(abs(t.x),abs(t.y)),textureLod(whaleProof,.5+t,0.).g)*whalePose.z;
   float hull=smoothstep(-1.9,-.09,sd)*max(white,lead);
   float badge=(f>=6942 && q.x>940. && q.x<1720. && q.y>328. && q.y<768.) ||
               (f>=7026 && q.x>398. && q.x<1130. && q.y>150. && q.y<636.) ?
               smoothstep(.16,.42,rgb.b-rgb.r)*smoothstep(.18,.4,rgb.b-rgb.g):0.;
   return max(hull,badge);
 }
 if(f >= 8092 && f < 8254 && q.x>95. && q.x<222. && q.y>156. && q.y<283.)return white;
 if(f >= 9080 && f < 9430 && q.x<550. && q.y>180. && q.y<485.)return lead;
 if(f >= 9560 && f < 9643 && q.x>405. && q.x<1270. && q.y>85. && q.y<610.)return white;
 if(f >= 10169 && f < 10593 && q.y>110. && q.y<330.){
   if(f<10337 && q.x>34. && q.x<142.)return clay;
   if(f>=10337 && f<10500 && q.x>460. && q.x<617.)return clay;
   if(f>=10500 && ((q.x>400. && q.x<1000.) || (q.x>1230. && q.x<1366.)))return clay;
 }
 return 0.;
}
void main(){
 vec2 p=vec2(uv.x,1.-uv.y),v=p-.5;
 int frame=int(round(expo.x*60.));
 bool original=product(frame);
 vec3 c=sqrt(max(textureLod(film,p,0.).rgb,vec3(0.)));
 vec3 source=c;
 float identity=markInk(frame,uv*vec2(1920.,1080.),source);
 vec3 b=vec3(0.);
 float lodShift=log2(float(textureSize(film,0).x)/1920.);
 for(int j=2;j<=6;j++){
  float k=float(j)+lodShift;vec2 d=.6*exp2(float(j))/vec2(1920.,1080.);
  vec3 f=.25*(textureLod(film,p+d,k)+textureLod(film,p-d,k)+textureLod(film,p+vec2(-d.x,d.y),k)+textureLod(film,p+vec2(d.x,-d.y),k)).rgb;
  vec3 e=sqrt(max(f,vec3(0.)));
  b+=vec3(1.,.55,.2)*max(0.,e.r-.922)*smoothstep(.21,.55,e.r-max(e.b,e.g))*.16;
 }
 // Product phosphors have their own white point. Use a common knee on
 // the RGB vector, preserving the chromaticity of bright saturated marks.
 bool display=original && !(frame>=9601 && frame<9871);
 // The exam page rises over Bing and the invitation closes over Slack.
 // Match both the lens falloff and the paper stock before each cut.
 float paperFade=0.;
 if(frame>=2340 && frame<2358)paperFade=smoothstep(2340.,2357.,float(frame));
 if(frame>=3024 && frame<3063)paperFade=smoothstep(3024.,3062.,float(frame));

 if(display){
  vec3 printLight=(c+expo.y*b*vec3(1.31,.71,.45))*(1.022-.46*dot(v,v));
  printLight=mix(printLight,1.-.195*exp(-(printLight-.805)*5.129),step(.805,printLight));
  c*=1.008-.076*dot(v,v);
  float m=max(max(c.r,c.g),c.b);
  if(m>.896)c*= (.932-.036*exp(-27.77778*(m-.896)))/m;
  if(paperFade>0.)c=mix(c,printLight,paperFade);
 }else{
  c+=expo.y*b*vec3(1.31,.71,.45);
  c*=1.022-.46*dot(v,v);
  c=mix(c,1.-.195*exp(-(c-.805)*5.129),step(.805,c));
 }
 float x=rand(gl_FragCoord.xy+fract(expo.x*.97)*432.);
 float g=rand(floor(gl_FragCoord.xy*.53)+fract(expo.x*.39)*421.);
 c+=expo.z*((x-.5)+.49*(g-.5))*(.39+min(.9,2.2*c.g));
 if(p.y<1./6.){
  vec2 st=vec2(p.x,6.*p.y);
  vec4 cov=texture(verse,st);
  if(cov.a>.001){
   vec3 lum=vec3(.299,.587,.114);
   vec3 local=sqrt(max(vec3(0.),textureLod(film,p,5.+lodShift).rgb));
   vec3 near=sqrt(max(vec3(0.),textureLod(film,p,3.+lodShift).rgb));
   float dark=smoothstep(.403,.592,dot(lum,mix(local,near,.37)));
   vec3 bone=mix(vec3(.98,.93,.85),vec3(.062,.043,.037),dark);
   vec3 orange=mix(vec3(1.,.386,.159),vec3(.65,.093,.026),dark);
   c=c*(1.-cov.a)+bone*cov.r+mix(bone,vec3(.53,.49,.43),.23)*cov.g+orange*cov.b;
  }
 }
 // Dye density after the optical negative. Neutral paper cannot activate the orange halation.
 float val=dot(max(c,vec3(0.)),vec3(.276,.62,.104));
 float saturation=max(max(c.r,c.g),c.b)-min(min(c.r,c.g),c.b);
 float temp=smoothstep(.008,.122,c.r-c.b);
 float chroma=saturation*mix(.27,.99,temp);
 vec3 neutral=vec3(1.016,.997,.960)*val;
 float hue=clamp((c.g-c.b)/max(.001,c.r-c.b),.253,.627);
 vec3 tint=vec3(1.,hue,0.);
 vec3 filtered=neutral+chroma*(tint-dot(tint,vec3(.276,.62,.104)));
 filtered=max(filtered,vec3(.033,.029,.025));
 filtered.r=max(filtered.r,filtered.g);
 filtered.b=min(filtered.b,filtered.g);
 float signal=smoothstep(.19,.38,filtered.r-filtered.g)*smoothstep(.28,.57,filtered.r-filtered.b);
 vec3 capped=clamp(filtered,vec3(0.),vec3(.932,.913,.874)+vec3(.068,0.,0.)*signal);
 vec3 clear=clamp(c,vec3(0.),vec3(.932));

 vec3 press=original?clear:capped;
 // Let the cool steel and warm diffraction coexist inside the instrument.
 float silver=smoothstep(15030.,15074.,float(frame))*(1.-smoothstep(16139.,16194.,float(frame)));
 vec3 stock=clamp(c,vec3(.013,.019,.029),vec3(.996,.986,.963));
 press=mix(press,stock,.97*silver);
 if(paperFade>0.)press=mix(clear,capped,paperFade);
 if(frame>=7031 && frame<7058){
    // Reflection gives way to the phone's native white point as it rises.
    float phone=smoothstep(7031.,7058.,float(frame)-3.*abs(v.x));
    press=mix(capped,clear,phone);
 }
 // Source artwork already has a feathered silhouette, lens transmission
 // and shutter integration. A neutral shoulder keeps its exact hue.
 vec3 proof=source/max(1.,max(source.r,max(source.g,source.b)))+vec3((x-.5)*.007);
 o=vec4(mix(press,clamp(proof,0.,1.),identity)*expo.w,1.);
}
