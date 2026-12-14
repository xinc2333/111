#version 430
uniform vec4 clock;
uniform int shot;
uniform sampler2D paper,photos;
in vec2 uv;
out vec4 frag;
#define t clock.x
#define u clock.y
#define pulse clock.z
#define S smoothstep
const float PI=3.14159265;
const vec3 gold=vec3(1.45,.56,.16),milk=vec3(1.,.88,.7),ice=vec3(.51,.78,1.);
float h(vec2 p){vec3 q=fract(p.xyx*.1031);q+=dot(q,q.yzx+33.33);return fract((q.x+q.y)*q.z);}
float n(vec2 p){
 vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);
 return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+1.),f.x),f.y);
}
mat2 R(float a){return mat2(cos(a),sin(a),-sin(a),cos(a));}
float fb(vec2 p){
 float a=.52,v=0.;
 for(int i=0;i<6;i++){v+=n(p)*a;p=R(.65)*p*2.07+17.;a*=.49;}return v;
}
float sq(float a){return a*a;}
float line(float x,float w){return 1.-S(w,w+max(.001,fwidth(x)),abs(x));}
vec3 stars(vec2 p){
 vec3 c=vec3(0);
 for(int i=0;i<3;i++){
  vec2 a=p*(36.+22.*float(i))+vec2(t*.18,-t*.12);
  vec2 b=floor(a);float f=h(b);
  float d=length(fract(a)-.16-.68*vec2(h(b+4.),h(b-3.)));
  c+=mix(ice,gold,h(b+10.))*S(.925,1.,f)*exp(-d*(18.+float(i)*10.))*(.5+.5*sin(t+f*1200.));
 }
 return c;
}
vec3 eye(vec2 p,float radius,float open,float spin,float cool){
 p=R(spin*.14)*p/radius;
 float r=length(p),a=atan(p.y,p.x),w=a/6.283185+.5;
 float b=.047+open*.40;
 float d=r-b;
 vec3 color=mix(gold,ice,cool);
 float f=fb(vec2(w*96.,r*5.+spin*.3));
 float fiber=fb(vec2(w*460.+4.*f+sin(r*21.+f*2.)*1.5,r*9.));
 float rim=exp(-abs(d)*19.);
 float caust=pow(.5+.5*cos(a*3.+3.*r+spin),5.);
 float blade=fract(w*16.+r*.65-.55*open);
 float metal=(.12+.88*pow(blade,5.))*(.21+caust);
 vec3 iris=mix(vec3(.048,.057,.061),color,.24+.68*rim)*(.26+fiber*1.9)*(.28+caust*2.);
 iris+=color*sq(fiber)*(.55+rim*2.)*S(.46,.8,fiber);
 iris+=color*(rim*.49+line(d,.004)*1.25);
 iris=mix(iris,ice*metal*.41+color*.22*line(blade,.006),.28+.72*S(.72,.87,r));
 iris*=S(-.002,.002,d)*(1.-S(.89,1.08,r));
 for(int i=0;i<7;i++){
  float j=float(i);
  float e=r-(b+.026+j*.009+step(2.5,j)*(.79-b+j*.017));
  float marks=fract(w*(i%2==0?360.:80.)+spin*.1*j);
  iris+=mix(milk,color,mod(j,2.))*(.11+.83*caust)*(.58*line(e,.00064)+.41*line(marks,.038)*step(0.,e)*step(e,.019));
 }
 iris+=color*(exp(-abs(d)*45.)*.45+exp(-abs(r-.95)*150.)*.18);
 iris+=milk*.54*exp(-sq((r-.83)/.019))*pow(max(0.,cos(a+2.+spin*.2)),46.);
 iris+=ice*.24*exp(-sq((r-.72)/.008))*pow(max(0.,cos(a-.48)),36.);
 return iris;
}
// Ray traversal of axis-aligned cells. The near edges, perforated struts
// and the chambers in each successive plane share a world coordinate system.
vec3 worlds(vec2 p,float e){
 vec3 ro=vec3(.54+.26*sin(e*.64),.47+.23*cos(e*.86),-e*(1.75+.095*e));
 vec3 rd=normalize(vec3(R(.23+e*.09)*p,.88));
 rd.xz=R(sin(e*.57)*.29)*rd.xz;rd.yz=R(.22*cos(e*.41))*rd.yz;
 vec3 inv=1./max(abs(rd),vec3(.000001)),sg=sign(rd);
 vec3 cell=floor(ro),dt=(.5+sg*(.5-fract(ro)))*inv;
 vec3 col=vec3(0);float tr=1.;
 for(int i=0;i<39;i++){
  vec3 mask=step(dt.xyz,dt.yzx)*step(dt.xyz,dt.zxy);
  float dist=min(dt.x,min(dt.y,dt.z));dt+=mask*inv;cell+=mask*sg;
  vec3 x=ro+rd*dist;vec3 v=fract(x);
  vec2 q=mask.z>.5?v.xy:(mask.x>.5?v.yz:v.zx);
  vec2 l=min(q,1.-q);float r=min(l.x,l.y),s=max(l.x,l.y);
  float id=h(cell.xy+cell.z*13.);
  float a=exp(-dist*.15);float fw=.0009*(1.+dist);
  vec3 ink=mix(ice,gold,step(.55,id));
  float edge=abs(r-.046);
  float beam=exp(-edge/(.0012+fw))/(1.+fw*85.);
  float dots=step(.68,fract(s*50.));
  col+=tr*a*ink*(beam*(.42+id*1.6)+.23*exp(-edge*56.));
  if(r<.034){
   col+=tr*a*(vec3(.034,.042,.057)+ink*(.23*step(.91,fract(r*120.))+.33*dots*step(r,.011)));
   break;
  }
  float box=max(abs(q.x-.5),abs(q.y-.5)*1.49);
  if(box<.33 && id>.21){
   vec2 tex=(vec2(floor(id*6.),floor(fract(id*27.)*4.))+.5+(q-.5)*vec2(1.49,2.21))/vec2(6.,4.);
   vec3 memory=textureLod(photos,tex,log2(1.+dist*.46)).rgb;
   col+=tr*a*(ink*(.36*exp(-abs(box-.316)*180.)+.17*exp(-abs(box-.294)*360.))+(.34+.89*id)*memory*mix(ink,vec3(1),.4));
   tr*=.69;
  }
  col+=tr*a*ink*.26*exp(-abs(s-.496)*390.)*(.5+id);
  if(tr*a<.025)break;
 }
 return col*.63+.024*ice;
}
float ocean(vec2 p){
 return fb(p*vec2(3.,13.)+vec2(.25*t,.7*t))+.18*fb(p*vec2(5.,90.)-.5*t);
}
float scene(vec3 p){
 vec3 q=p;q.z=mod(q.z+1.9,3.8)-1.9;q.x=abs(p.x)-2.6;
 float r=length(q.xz),angle=atan(q.z,q.x);
 float column=r-.32-.026*cos(angle*20.)-.04*cos(p.y*.7);
 float base=max(max(abs(q.x),abs(q.z))-.54,min(abs(p.y-.31),abs(p.y-5.2))-.31);
 float trim=r-.43-.052*cos(p.y*36.);
 float cap=max(trim,min(abs(p.y-.69),abs(p.y-4.85))-.22);
 float roof=max(abs(q.x)-.61,abs(p.y-5.68)-.26);
 return min(min(max(column,max(-p.y,p.y-5.)),base),min(cap,roof));
}
vec3 coast(vec2 p){
 vec3 ro=vec3(.26*sin(u*4.),1.48+.035*sin(t*11.),-u*12.);
 vec3 rd=normalize(vec3(p.x,-p.y+.06,-.88));rd.xz=R(-.26-.64*u)*rd.xz;
 vec3 sun=normalize(vec3(.81,.26,-.68));float l=dot(sun,rd);
 vec3 sky=mix(vec3(1.15,.82,.49),vec3(.17,.36,.49),S(-.08,.59,rd.y));
 float cloud=fb(rd.xz/max(.04,rd.y)*.65+3.);
 sky=mix(sky,milk,S(.46,.75,cloud)*S(0.,.22,rd.y));sky+=milk*(pow(max(l,0.),48.)*.45+pow(max(l,0.),1700.)*2.);
 float ridge=.16*fb(rd.xz*7.)+.07*fb(rd.xz*26.)-.1;
 if(rd.y<ridge)sky=mix(vec3(.34,.32,.31),milk,.29+rd.y*2.);
 if(rd.y<0.){
  vec2 q=rd.xz*(-6./rd.y)+ro.xz;
  float m=ocean(q*.28);
  sky=mix(vec3(.06,.19,.23),vec3(.65,.84,.79),m*m)+milk*pow(max(l+.13,0.),18.)*pow(m,4.)*3.;
 }
 float f=.04;
 for(int i=0;i<78;i++){
  vec3 v=ro+f*rd;
  float a=min(scene(v),abs(v.x)<3.35?v.y:10.);
  if(a<.0018+.00035*f){
   vec2 z=vec2(.002,0);
   vec3 no=normalize(vec3(scene(v+z.xyy)-scene(v-z.xyy),scene(v+z.yxy)-scene(v-z.yxy),scene(v+z.yyx)-scene(v-z.yyx)));
   float noise=fb(v.xz*2.+v.y*1.6);
   float shadow=1.;
   if(v.y<.02){
    no=vec3(0,1,0);vec2 j=abs(fract(v.xz*vec2(.7,1.1))-.5);
    noise-=.6*S(.485,.5,max(j.x,j.y));
    shadow=.16+.84*S(.32,.49,abs(mod(v.z+(2.6-v.x)*sun.z/sun.x+1.9,3.8)-1.9));
   }
   vec3 stone=(.52+.54*noise)*(.23*vec3(.87,.81,.76)+milk*1.08*max(0.,dot(sun,no))*shadow);
   return mix(stone,sky,1.-exp(-f*.047));
  }
  f+=a*.8;if(f>52.||v.y<-.1||v.x>3.5||v.y>6.5)break;
 }
 return sky;
}
void main(){
 vec2 p=(uv-.5)*vec2(1.777778,-1.);
 int s=shot;
 vec3 c=vec3(.013,.017,.024);
 if(s<3){
  float a=S(.1,3.95,t);
  vec2 q=R(.105-.063*a)*(p-vec2(.11,.11));q.y*=.648;
  q=q/(1.+q.y*.56);
  vec2 st=mix(vec2(.491,.274),vec2(.675,.459),a)+q*mix(.71,.34,a);
  float d=abs(p.y-.09-.1*p.x);
  float paperInk=textureLod(paper,st,.15+d*6.).r;
  float illum=exp(-sq((p.y-.071-.11*p.x)/.315)-sq((p.x-.18-.14*a)/.85))*S(-.09,.83,t);
  c+=mix(vec3(.06,.043,.034),vec3(1.21,.94,.63),paperInk)*illum*(.83+.19*n(st*1350.));
 }else if(s==4||s==28||s==29||s==30||s==31||s==45||s==62||(s==61&&t>149.1)){
  c=vec3(.975,.926,.822)*(.96+.062*fb(p*8.)+.043*h(floor(p*1750.))-.115*dot(p,p));
 }else if(s==71)c=coast(p)*.74;
 else if(s==73||s==92)c=vec3(0.);
 else{
  vec2 q=p-vec2(.119,-.059);
  float rad=length(q);
  float fog=fb(q*3.+vec2(t*.055,-.04*t));
  float strength=(s==55||s==56||s==57||s==21||s==22||s==23)?.28:1.;
  c+=strength*(vec3(.059,.081,.107)*fog*1.61+gold*.071*exp(-rad*3.)+stars(q)*.85);
  c*=.4+.6*S(-.52,.09,p.x);
  if(s==35||s==36||s==39||s==61||s==63||s==78||s==80||s==81||s==90||s==91){
   float a=t-(s<=36?61.974:s==39?73.63:s==61?148.20:s==63?159.858:s==78?219.74:s<=81?226.704:261.913);
   float z=S(0.,.44,a);
   float r=.43+.087*z;float power=1.;
   if(s==36){r+=.11*S(.6,5.,a);power=1.-.78*S(2.,5.,a);}
   if(s==39||s==78){r+=1.95*pow(S(.2,1.,a),3.);if(s==78)power=.68*(1.-S(.18,.72,a));}
   if(s==61||s==63){r+=2.5*pow(S(.26,.95,a),3.);power=1.-S(.68,1.04,a);}
   if(s==80||s==81){power=S(1.6,5.75,a);r=.82-.33*S(1.6,9.,a);z=1.-S(8.8,9.52,a);q=p+vec2(0.,.04);}
   if(s>=90){q=p+vec2(0.,.091);r=.346+.89*exp(-a*1.66);z=.89-.19*S(1.,8.,a);power=1.-.53*S(4.,8.,a);}
   c=c*(.39+.61*z)+eye(q,r,z,a*.42,s>=90?.77:s==36?.62:.13)*power;
   if(s>=90&&a<4.5&&length(q)<r*.46)c+=worlds(q/r*2.,8.623+a*.64)*(1.-S(.07,.42,length(q)/r))*(1.-S(.2,4.5,a));
  }
  if(s==89)c=worlds(p,t-253.29);
  if(s==72||s==83){
   vec2 h0=vec2(q.x*2.4/(1.22-q.y),q.y*2.-.25*u);
   float cl=fb(1.84*h0+vec2(.09*t,6.4*fb(h0+vec2(.22*u,0.))));
   float ray=fb(vec2(22.*q.x/(q.y+.79),q.y*.66-u*.33));
   vec3 hue=mix(ice,milk,S(.36,.85,cl));
   c+=hue*(.26*pow(cl,1.9)+.57*ray*cl)*(.27+.73*S(-.58,.07,p.x));
  }
  if(s==69||s>=74&&s<=79||s==72||s==83){
   float x=s==72||s==83?.17:s==69?.13:.04;
   float light=exp(-abs(p.x-x)*5.);
   c+=mix(ice,gold,s>=77||s==72?1.:.07)*light*(.09+.53*fog*fog)*(.5+.4*cos(p.y*5.));
  }
 }
 frag=vec4(c,1.);
}
