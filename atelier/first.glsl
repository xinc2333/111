uniform vec4 pieces[32];
float form(vec3 r,int k){
 float h=r.y,d=length(r.xz);
 float base=max(d-.36+.055*S(.048,.128,h),abs(h-.069)-.069);
 base=min(base,length(vec2(d-.281,h-.151))-.041);
 float col=max(d-.12-.174*exp(-max(0.,h-.13)*6.),abs(h-.403)-.259);
 float rim=length(vec2(d-.179,h-.637))-.048;
 float head=length(r-vec3(0,.835,0))-.179;
 if(k==4){
  head=max(d-.256,abs(h-.784)-.122);
  head=max(head,-max(d-.177,h-.953));
  if(h>.84)head=max(head,-min(abs(r.x),abs(r.z))+.049);
 }else if(k==2){
  head=box(r-vec3(.029,.762,0),vec3(.122,.19,.119));
  head=min(head,box(r-vec3(-.11,.919,0),vec3(.184,.075,.117)));
  head=min(head,length(r-vec3(.063,1.,0))-.089);
 }else if(k==3){
  head=max(length((r-vec3(0,.859,0))*vec3(1.,.71,1.))-.18,(h-1.09));
  head=min(head,length(r-vec3(0,1.143,0))-.052);
 }else if(k>4){
  head=max(d-.131-.28*max(0.,h-.66),abs(h-.865)-.191);
  head=min(head,length(r-vec3(0,1.12,0))-.092);
  if(k==6){
   head=min(head,box(r-vec3(0,1.291,0),vec3(.028,.183,.041)));
   head=min(head,box(r-vec3(0,1.329,0),vec3(.103,.037,.041)));
  }
 }
 return min(min(base,col),min(rim,head));
}
vec3 board(vec2 p){
 vec3 ro=vec3(-3.9+2.*U,6.-1.4*U,6.68-1.7*U);
 vec3 rd=ray(ro,vec3(-.64,.27,-.61),p-vec2(.239,-.041),.831);
 float h=-ro.y/rd.y;
 vec3 L=normalize(vec3(.54,.84,-.62));
 float ao=1.;
 vec3 base=ro+rd*h;
 float nearest=h;
 vec3 pos,normal;int id=-1;
 for(int i=0;i<32;i++){
  vec4 piece=pieces[i];if(piece.z==0.)break;
  vec3 v=ro-vec3(piece.x,0,piece.y);
  vec2 rel=base.xz-piece.xy;
  ao*=1.-.79*exp(-dot(rel,rel)*4.9);
  ao*=1.-.48*gp(length(rel+.39*L.xz)-.08,.206);
  vec3 inv=1./rd;
  vec3 mid=(vec3(0,.74,0)-v)*inv,siz=vec3(.39,.751,.39)*abs(inv);
  vec3 st=mid-siz,en=mid+siz;
  float lo=max(st.x,max(st.y,st.z)),hi=min(min(en.x,en.y),min(nearest,en.z));
  if(lo>hi)continue;
  int k=int(piece.z);
  for(int j=0;j<38&&lo<hi;j++){
   vec3 x=v+rd*lo;float f=form(x,k);
   if(f<.0019){
    vec2 m=vec2(.002,0);
    normal=normalize(vec3(form(x+m.xyy,k)-form(x-m.xyy,k),form(x+m.yxy,k)-form(x-m.yxy,k),form(x+m.yyx,k)-form(x-m.yyx,k)));
    nearest=lo;id=i;pos=x;break;
   }
   lo+=f*.87;
  }
 }
 vec3 c=ink;
 if(id>=0){
  float spec=pow(max(dot(reflect(rd,normal),L),0.),42.);
  vec3 mat=pieces[id].w>0.?ivory:vec3(.082,.071,.064);
  c=mat*(.28+.73*max(dot(normal,L),0.))+.68*spec*ivory;
  c+=.34*ivory*pow(1.-abs(dot(rd,normal)),3.);
  c+=ivory*.146*gp(reflect(rd,normal).x+.63,.085);
  c*=.43+.57*S(0.,.25,pos.y);
 }else if(h>0.){
  vec2 st=base.xz;float m=max(abs(st.x),abs(st.y));
  float sqr=mod(floor(st.x)+floor(st.y),2.);
  float wood=fb(st*vec2(19.,1.)+fb(st*3.));
  if(m<=4.)c=ivory*(sqr*.618+.11)*ao*(.66+.51*wood);
  if(m>4.&&m<4.23)c=ivory*(.16+.42*gp(m-4.12,.02));
  c+=fire*.92*S(.64,.79,U)*gp(max(abs(st.x+1.5),abs(st.y-.5))-.464,.024);
 }
 c*=.24+.89*exp(-sq((p.x-.24+.26*p.y)/.583));
 return c;
}
vec3 substrate(vec2 p){
 vec3 c=pale==1?grainPaper(p):night(p);
 if(shot==3){
  vec2 st=(p-vec2(.312,-.014));st=rot(.146-.13*U)*st/(1.+st.y*.226);
  vec2 a=st/.0362+10.;vec2 v=fract(a)-.5;vec2 id=floor(a)-9.5;
  float d=length(v),e=max(abs(id.x),abs(id.y));
  if(e<10.){
   float phase=cos(floor(beat)*1.43)*.61+.19*sin(T*6.);
   float l=id.y-phase*id.x;
   float amp=(1.-S(0.,1.,e-10.+11.*S(.71,1.,U)))*S(.0,.18,U);
   float r=length(v+vec2(.131,.155));
   vec3 mat=mix(fire,ivory,S(-.2,.2,l));
   c+=amp*(mat*(gp(d-.317,.033)*.31+.54*gp(r,.182)+.37*gp(d-.141,.057))+.27*ivory*gp(d-.417,.026)+.14*gp(max(abs(v.x),abs(v.y))-.464,.015));
   c+=amp*fire*gp(l+v.y-phase*v.x,.094);
  }
  c+=ivory*.23*gp(max(abs(st.x),abs(st.y))-.377,.00097);
  c+=fire*S(.756,.812,U)*(1.-S(.828,.945,U))*gp(abs(st.x)-.162,.018)*gp(abs(st.y)-.162,.018);
 }
 if(shot==5){
  vec2 q=rot(-.105)*(p-vec2(.16,-.02));
  float z=q.x+U*2.-.125;
  c+=ivory*(gp(q.y,.0014)+gp(q.y-.232,.0009))*.68;
  float ticks=step(0.,q.y)*step(q.y,.024+.093*step(.94,fract(4.*z)))*band(z,80.,.08);
  c+=ivory*ticks*.67;
  c+=fire*gp(q.x,.0015)*step(abs(q.y),.28);
  c+=ivory*.056*noise(q*vec2(740.,13.));
  c*=1.-S(.74,1.,U);
  c+=fire*gp(length(q),.022)*S(.67,1.,U);
 }
 if(shot==8)c=board(p);
 if(shot==9){
  vec2 q=rot(.19-.31*U)*(p-vec2(.259,-.052));
  vec2 v=vec2(atan(q.y,q.x)/tau+.5,1./(.042+length(q)));
  vec2 tile=vec2(v.x*22.,v.y*2.1+U*8.2);
  vec2 z=fract(tile);
  vec2 idx=floor(tile);float id=hash(idx);
  vec2 textureUV=(floor(vec2(6.*id,4.*fract(id*37.)))+z)/vec2(6.,4.);
  vec3 pix=textureLod(contactSheet,textureUV,clamp(v.y*.76,0.,8.)).rgb;
  float f=S(.0,.019,min(min(z.x,z.y),min(1.-z.x,1.-z.y)));
  float lum=dot(pix,vec3(.289,.596,.115));
  c=mix(c,ivory*lum*(.51+.48*id),f*S(.064,.28,length(q))*(1.-S(.443,.584,length(q))));
 }
 if(shot==10){
  vec2 q=rot(.18*(1.-U))*(p-vec2(.259,-.03));
  q.y=abs(q.y)-.175;
  for(int j=0;j<18;j++){
   float z=fract(float(j)/18.+U*.66);
   float wid=.054+.37*z*z;
   c+=mix(ivory,fire,step(.79,z))*gp(max(abs(q.x)*.34,abs(q.y))-wid*.39,.0016)*.68*z;
  }
 }
 if(shot==18||shot==21||shot==22||shot==23)c+=vec3(.041,.046,.057);
 if(shot==20){
  vec2 q=p-vec2(.653,-.186);
  float r=length(q);
  c+=dust(p,357.,1.2)*.27;
  c+=ivory*(.15*gp(r,.24)+.061*fb(q*6.+t*.14));
  c+=fire*.129*S(.44,.8,U)*gp(q.x,.066)*gp(q.y,.314);
 }
 if(shot==19){c=ink+vec3(.057,.054,.046)*fb(vec2(2.*p.x,p.y*751.));}
 return c;
}
