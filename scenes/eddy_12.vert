#version 430
// Advect fine tracer threads on a deformed vortex ring. Each strand is a
// distinct space curve. Roll the ring onto its edge and unwind into a neck.
uniform float seconds;
uniform vec2 jitter;
uniform float density;
out vec3 dye;
const float PI=3.14159265,TAU=2.*PI;
float hash1(float x){return fract(sin(x*1.37621+18.275)*18432.334);}
mat2 rot(float a){return mat2(cos(a),sin(a),-sin(a),cos(a));}
float square(float x){return x*x;}
float bell(float x){return exp(-x*x);}
#define S smoothstep
void main(){
 float id=float(gl_InstanceID),u=float(gl_VertexID)/320.;
 float a=hash1(id+843.),b=hash1(id+282.),c=hash1(id+10.),d=hash1(id+106.);
 float s=seconds;
 bool driven=s<195.;
 float age=driven?s-182.25:s-205.292;
 float opening=S(-1.08,.45,age);
 float turn=driven?S(184.24,187.65,s):S(209.49,212.71,s);
 float rush=driven?S(186.,188.,s):S(212.49,216.51,s);
 float shut=driven?S(187.1,187.81,s):S(215.38,216.735,s);
 float clock=.83*age+.12*sin(age*1.73)+2.97*rush;
 float rad=.114+.212*opening+.045*sin(age*1.304)+.049*b;
 float pol=TAU*u;
 float spin=pol-.62*clock-.048*(c-.5);
 float layer=floor(a*8.);
 float strand=layer*.785398+.054*(b-.5)+.17*pow(d,6.);
 // Eight folds of rolled dye with several scales of secondary billow.
 float ring=rad*(.91+.101*cos(3.*spin)+.059*sin(5.*spin+.84*clock));
 float curl=(3.*pol+strand-2.3*clock)+.64*sin(4.*spin-b)+.27*cos(9.*spin-2.*clock);
 float shell=(.048+.077*sqrt(c)+.046*pow(d,8.))*(.47+.53*opening)*(.98+.16*sin(7.*spin+b));
 float rim=ring+shell*cos(curl);
 vec3 v=vec3(rim*cos(pol),rim*sin(pol),shell*sin(curl)+.077*cos(2.*spin)+.032*sin(6.*spin-age));
 v.yz=rot(.50+.39*cos(.9*age)+turn*.38)*v.yz;
 v.xy=rot(.39*age-.8)*v.xy;
 v.xz=rot(.42*sin(.74*age))*v.xz;
 float h=u*2.-1.;
 float width=.012+.071*(1.-rush)+(.65+.47*rush)*h*h;
 float twist=strand+.6*(c-.5)+.17*b+1.21*sin(5.*h+.92*clock)-clock*2.86
      +(2.63+rush*2.56)*atan(h*5.6)+.35*sin(11.*h-3.*clock);
 float band=width*(.71+.64*c+.44*pow(d,8.));
 vec3 whirl=vec3(band*cos(twist),.97*h,band*sin(twist));
 whirl.x+=.156*sin(4.*h+age)*sin(5.98*h)*(1.-rush);
 whirl.yz=rot(.67*(1.-rush))*whirl.yz;
 whirl.xy=rot(-.44*(1.-rush))*whirl.xy;
 v=mix(v,whirl,turn);
 v.xz*=1.-.9995*shut;
 float cx=driven?.234:.027+.262*S(.27,2.81,age)-.289*S(213.469,216.612,s);
 if(driven)cx+=.019*sin(age*3.)+.156*(1.-S(182.353,183.168,s));
 float persp=1.73/(1.73-v.z);
 vec2 q=v.xy*persp+vec2(cx,-.039);
 if(!driven && s<205.66){
   float under=S(205.139,205.653,s);
   q.y=mix(.052+q.y*.456,q.y,under);
   q.x=mix(.021+(q.x-.021)*.68,q.x,under);
 }
 float off=driven?S(187.02,187.81,s):S(216.313,216.78,s);
 float on=driven?S(182.317,183.97,s):S(204.067,205.182,s);
 float phase=fract(u*3.-clock*(.28+.018*d)-a);
 float tracer=pow(max(0.,cos(TAU*phase)),68.);
 float shimmer=.55+.33*sin(pol*12.+b-4.*clock)+.13*sin(pol*39.-clock*11.+8.*c);
 float facing=clamp(.6+.8*v.z-.61*v.y,.14,1.28);
 float hot=driven?.96:clamp(.14+.63*turn+.46*rush,0.,1.);
 vec3 silver=vec3(.47,.827,.94),brass=vec3(1.34,.632,.17);
 vec3 base=mix(silver,brass,hot);
 if(layer==2.||layer==6.)base=vec3(1.42,.294,.031);
 if(layer==0.||layer==4.)base=vec3(.973,.9,.75);
 float diffuse=.084*pow(facing,1.9)*shimmer;
 float edge=pow(abs(sin(curl+.51)),12.);
 float power=(.009+diffuse+.019*edge)*(.54+.68*d)+.141*tracer*(.29+.71*c);
 power*=mix(1.,.06+.94*S(.0,.15,length(v.xz)),shut);
 power*=mix(1.,S(.001,.082,min(u,1.-u)),sin(turn*PI));
 power*=S(-.276,-.014,q.x+shut*.35)*(1.-.912*S(.239,.414,q.y));
 if(!driven && s<205.66) power*=mix(S(-.103,-.064,q.y),1.,S(205.151,205.638,s));
 dye=base*power*on*(1.-off)*density;
 gl_Position=vec4(q*vec2(1.125,-2.)+jitter,0,1);
}
