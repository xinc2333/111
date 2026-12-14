
// Camera test. Walk through five masonry bays towards sunset. The arch spandrels,
// columns, abaci and tiled ground are all part of the same distance field.
float portico(vec3 v){
 vec3 q=vec3(abs(v.x)-2.54,v.y,mod(v.z+1.88,3.76)-1.88);
 float l=length(q.xz);
 float m=abs(v.y-2.16);
 float pillars=max(l-.321-.073*cos(v.y*.78)-.014*cos(18.*atan(q.z,q.x)),m-2.15);
 float foot=box(vec3(q.x,m-1.97,q.z),vec3(.561,.2,.561));
 float cap=max(l-.423-.051*cos(q.y*51.),abs(m-1.62)-.21);
 float crown=box(vec3(q.x,v.y-4.243,q.z),vec3(.589,.137,.594));
 float roundArch=length(vec2(v.x,v.y-4.3));
 float lintel=box(vec3(v.x,v.y-5.536,q.z),vec3(3.11,1.24,.446));
 float arch=max(lintel,2.095-roundArch);
 float rib=max(abs(roundArch-2.283)-.188,abs(q.z)-.501);
 rib=max(rib,4.301-v.y);
 float beam=box(vec3(q.x,v.y-4.423,0),vec3(.492,.202,0.59));
 float d=min(min(pillars,min(foot,cap)),min(crown,min(beam,min(arch,rib))));
 return max(d,-v.z-4.363);
}
vec3 sunset(vec3 rd,vec3 sun){
 float s=max(dot(sun,rd),0.);
 float y=max(.003,rd.y+.026);
 vec2 v=rd.xz/y;
 float n=fb(v*vec2(.268,.674)+vec2(.028*T,0.));
 float n2=fb(v*vec2(.26,1.083)+.011*T);
 vec3 sky=mix(vec3(1.28,.688,.297),vec3(.095,.107,.138),S(-.064,.417,rd.y));
 sky+=bronze*gauss(rd.y,.066)*.31;
 float shade=S(.421,.782,n+.058*n2)*S(.016,.154,rd.y);
 sky=mix(sky,vec3(.246,.184,.162)*(.63+.82*n),shade*.83);
 sky+=ivory*gauss(n-.47,.047)*S(.023,.231,rd.y)*.29;
 sky+=vec3(1.,.72,.383)*(.57*pow(s,76.)+.62*pow(s,438.))+ivory*1.77*S(.99923,.99947,s);
 float ridge=.136*fb(rd.xz*7.)+.046*fb(rd.xz*34.)-.041;
 ridge*=.14+.86*S(.041,.511,abs(rd.x-.147));
 if(rd.y<ridge)sky=mix(vec3(.222,.157,.126),sky,.33+rd.y*1.9);
 return sky;
}
float wave(vec2 p){
 float height=0.,amp=.39;
 float elapsed=T-194.;
 vec2 q=p;
 for(int i=0;i<6;i++){
    float u=float(i);
    float phase=q.x*.8+q.y*.72+elapsed*(1.46+.91*u);
    float m=sin(phase+.43*sin(.563*q.x-.61*q.y+.54*elapsed));
    height+=amp*(m+.183*m*m);
    q=rot(1.354)*q*1.82+.24*cos(phase);
    amp*=.462;
 }
 return height;
}
vec3 surf(vec3 ro,vec3 rd,vec3 sun){
 float len=max(.015,(-.71-ro.y)/rd.y);
 vec3 hn=vec3(0.,1.,0.);
 float foam=0.;
 for(int j=0;j<4;j++){
    vec2 q=ro.xz+rd.xz*len;
    float h=wave(q);
    len=mix(len,(-.71+h-ro.y)/rd.y,.56);
    foam=h;
 }
 vec2 q=ro.xz+rd.xz*len;
 float epsilon=.007+.00066*len;
 vec2 e=vec2(epsilon,0.);
 hn=normalize(vec3(wave(q-e.xy)-wave(q+e.xy),2.*epsilon,wave(q-e.yx)-wave(q+e.yx)));
 float white=S(.19,.59,foam)*S(.26,.81,fb(q*9.));
 vec3 ref=reflect(rd,hn);
 float glint=max(0.,dot(ref,sun));
 float fres=pow(1.-max(0.,dot(hn,-rd)),3.);
 vec3 sea=vec3(.053,.089,.104)*(.89+.54*foam);
 sea+=vec3(.23,.206,.187)*fres+.14*vec3(.51,.466,.39)*hn.y;
 sea+=bronze*(.23*pow(glint,6.)+.86*pow(glint,72.)+1.47*pow(glint,640.));
 sea+=ivory*(.74*white+.042*noise(q*118.));
 sea=mix(sea,vec3(.833,.508,.311),1.-exp(-.0026*len));
 return sea;
}
vec3 shore(vec2 p){
 float dt=T-193.79488;
 float u=ramp(0.,6.284,dt);
 float sea=ramp(3.07,6.094,dt);
 vec3 ro=vec3(.183*sin(1.013*dt),1.735+.048*cos(dt*5.36)+.425*sin(3.*u)-1.712*sea,12.84-3.16*dt-5.1*u);
 float pan=.043*sin(.914*dt)+.107*sea;
 vec3 rd=normalize(vec3(rot(.016*sin(dt*2.28))*p*vec2(1.,-1.),-.86));
 rd.xz=rot(pan)*rd.xz;
 rd.yz=rot(-.083+.286*sea+.024*sin(dt*1.514))*rd.yz;
 vec3 sun=normalize(vec3(.142,.121,-.937));
 float f=.04;
 bool hit=false;
 vec3 v;
 if(ro.z> -4.43){
  for(int j=0;j<70;j++){
    v=ro+f*rd;
    if(v.z< -4.63||abs(v.x)>3.316||v.y>6.842)break;
    float h=portico(v);
    if(h<.0012+.00048*f){hit=true;break;}
    f+=max(.0017,h*.81);
  }
 }
 float ground=rd.y<-.00001?-ro.y/rd.y:198.;
 vec3 hitPos=ro+ground*rd;
 bool floorHit=hitPos.z>=-4.406&&abs(hitPos.x)<3.21&&ground<188.&&(!hit||ground<f);
 float l=max(dot(rd,sun),.0);
 if(!hit&&!floorHit){
   vec3 c=rd.y<0.?surf(ro,rd,sun):sunset(rd,sun);
   return c+bronze*.102*pow(l,18.);
 }
 vec3 n;
 if(floorHit){
   v=hitPos;f=ground;n=vec3(0,1,0);
 }else{
   vec2 e=vec2(.0025,0);
   n=normalize(vec3(portico(v+e.xyy)-portico(v-e.xyy),portico(v+e.yxy)-portico(v-e.yxy),portico(v+e.yyx)-portico(v-e.yyx)));
 }
 vec2 st=v.xz+v.y*vec2(.792,.143);
 float grain=fb(st*4.)+.26*noise(st*108.)+.11*noise(st*913.);
 float lit=max(0.,dot(n,sun));
 vec3 mat=vec3(.867,.683,.482)*(.537+.516*grain);
 if(floorHit){
   vec2 grid=abs(fract(v.xz*vec2(.663,.93))-.5);
   float crack=max(grid.x,grid.y);
   float shade=1.;
   for(int j=-1;j<5;j++){
      float dz=v.z-3.76*float(j);
      float off=abs(abs(v.x-dz*sun.x/sun.z)-2.54);
      shade*=1.-(1.-S(.323,.389+.009*max(0.,dz),off))*S(-.19,.38,dz);
   }
   float rayLight=S(.0,1.9,v.z+4.31);
   mat*=1.-.66*S(.483,.498,crack);
   mat+=ivory*.22*gauss(crack-.476,.004);
   float track=.43*gauss(abs(v.x)-1.65,.013)+.38*gauss(abs(v.x)-1.733,.009);
   mat+=bronze*track;
   mat*=.21+.38*shade+.34*(1.-rayLight);
   float spec=dot(reflect(rd,n),sun);
   mat+=bronze*(.18+.85*shade)*(.58*pow(max(spec,0.),98.)+track)*(.62+.6*noise(v.xz*113.));
   return mat+bronze*.11*gauss(v.x-.63,.76);
 }
 float edgeLight=pow(1.-sat(dot(-rd,n)),4.);
 vec3 stone=mat*(.153+.823*lit+.086*n.y+.082*edgeLight);
 float j=length(vec2(v.x,v.y-4.30));
 if(j<2.51&&v.y>=4.312)stone*=1.-.62*band(radial(vec2(v.x,v.y-4.3)),48.,.024);
 stone+=bronze*(.044+.086*lit)*gauss(abs(v.x)-2.13,.08);
 float haze=(1.-exp(-.033*f));
 return mix(stone,vec3(1.19,.668,.323),haze*(.36+.5*pow(l,21.)));
}
float swell(float x){
 float age=T-199.44;
 return -.122+.151*ramp(199.28,200.92,T)-.172*ramp(201.19,203.81,T)
    +(.066*sin(6.32*x-2.37*age)+.037*cos(11.*x-3.044*age)+.015*sin(21.*x+1.14*age))*(1.-ramp(204.03,206.02,T));
}
vec3 crossSection(vec2 p){
 float age=T-199.44;
 float h=swell(p.x);
 float d=p.y-h;
 float f=1.-ramp(204.721,205.764,T);
 vec3 sky=mix(vec3(.098,.085,.077),vec3(1.027,.656,.31),gauss(d,.159));
 float cloud=fb(p*vec2(3.,9.)-vec2(.153*age,.0));
 sky+=bronze*.29*cloud;
 float l=length(p-vec2(.241,h-.058));
 sky+=ivory*.72*gauss(l,.041)+bronze*.43*gauss(l,.16);
 float flow=fb(vec2(3.1*p.x,.79*p.y)+vec2(-.041*age,.34));
 vec3 bottom=mix(vec3(.037,.052,.064),vec3(.093,.172,.182),flow);
 float shafts=fb(vec2(p.x*23.+p.y*7.,p.y-.16*age));
 float foam=fb(p*vec2(63.,154.)+vec2(-.92*age,.16*age));
 bottom+=bronze*(shafts*shafts+.071)*gauss(d,.241);
 bottom+=ivory*(.44+.5*foam)*gauss(d,.009+foam*.04);
 vec3 c=mix(sky,bottom,S(-.002,.002,d));
 c+=ivory*gauss(d,.0027)*.76;
 return mix(night(p),c,f);
}
// A receding vortex. Angular speed falls with radius and the stirring stops
// at the score's full stop. The small cores rotate through the silence.
vec3 filament(vec2 p){
 float age=T-205.292;
 float zoom=ramp(209.273,215.85,T);
 float line=ramp(215.387,216.997,T);
 vec2 ctr=vec2(.234-.234*gauss(age,.92),-.038);
 vec2 v=(p-ctr)/(1.+2.38*zoom);
 v.x/=max(.009,1.-line);
 float r=length(v);
 float phase=(.48*age+1.5)*(1.-.44*zoom);
 float phi=atan(v.y,v.x)+phase+.71/(.061+r);
 vec2 uv=r*vec2(cos(phi),sin(phi));
 float stripe=uv.x+.047*sin(uv.y*21.)+.041*fb(uv*18.);
 float a=.5+.5*cos(176.*stripe);
 float plot=pow(a,9.)*.43+.28*pow(.5+.5*cos(471.*stripe),19.);
 plot*=1.-S(.0008,.0061,fwidth(stripe));
 float intensity=gauss(r,.25)*S(.006,.036,r);
 float edge=gauss(stripe,.042);
 vec3 c=night(p);
 vec3 pigment=mix(vec3(.89,.79,.632),fire,zoom*.75+.25*cos(phi-1.4));
 c+=pigment*intensity*(.063+.24*plot+.312*edge)*(.41+.76*noise(uv*143.));
 c+=fire*.421*gauss(p.x-ctr.x,.012)*line;
 return c;
}
vec3 render(vec2 p){
 if(T<200.716){
   vec3 c=shore(p);
   if(T<194.476){
     float x=S(193.795,194.277,T-.17*length(p));
     c=mix(night(p)+fire*.32*gauss(p.x,.181)*gauss(p.y+.061,.208),c,x);
   }
   if(T>199.251){
     float y=p.y+.046*sin(5.1*p.x-T*3.22)+.21*fb(p*6.+vec2(.0,1.54*T));
     float d=y+.78*(T-199.251)-.598;
     c=mix(c,crossSection(p),S(-.011,.091,d));
     c+=ivory*gauss(d,.064)*(.16+.89*fb(p*66.+T*.76));
   }
   c*=1.-.84*gauss(p.x+.657,.342)*gauss(p.y+.261,.217)*(1.-ramp(196.956,197.461,T));
   c*=1.-.83*(1.-S(-.44,-.133,p.x))*S(.173,.359,p.y);
   return c;
 }
 if(T<204.34)return crossSection(p);
 if(T<205.817)return mix(crossSection(p),filament(p),ramp(204.523,205.708,T+.071*p.x));
 return filament(p);
}
