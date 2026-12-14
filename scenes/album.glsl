
// The chessboard squares and the contact sheet use the same lattice and origin.
uniform sampler2D photos;
vec2 frameCentre(float now){return vec2(.276,-.02)+vec2(-.045,.002)*ramp(15.932,16.537,now);}
float angleRoll(float now){return .022-.101*ramp(15.31,16.3,now)+.179*ramp(16.421,17.883,now)-.1*ramp(17.91,19.425,now);}
void chessCamera(vec2 p,out vec3 eye,out vec3 rd){
 float pitch=1.5707-.95*ramp(15.514,16.038,T)+.95*ramp(16.416,17.324,T);
 float yaw=-.647*ramp(15.49,16.268,T)+.647*ramp(16.52,17.324,T);
 vec3 centre=mix(vec3(0.),vec3(-1.583,.21,1.297),ramp(15.522,16.135,T));
 centre=mix(centre,vec3(-1.50,0,.50),ramp(16.234,16.916,T));
 float d=10.7108-6.19*ramp(15.53,16.286,T)+4.98*ramp(16.43,17.324,T);
 eye=centre+vec3(sin(yaw)*cos(pitch),sin(pitch),cos(yaw)*cos(pitch))*d;
 vec2 x=rot(angleRoll(T))*(p-frameCentre(T));
 rd=ray(eye,centre,x,1.);
}
vec2 albumCoord(vec2 p){
 vec3 eye,rd;
 chessCamera(p,eye,rd);
 vec2 ground=eye.xz-eye.y*rd.xz/rd.y;
 vec2 st=ground-vec2(-1.5,.5);
 float rows=exp(1.086*ramp(17.12,17.929,T)-3.023*ramp(17.831,18.977,T));
 st.x/=1.+.408*ramp(17.049,18.258,T);
 st.y/=1.+.029*ramp(17.5,18.842,T);
 return st*rows;
}
vec3 photo(vec2 coords,vec2 p){
 vec2 id=floor(coords+.5);
 vec2 q=coords-id,ab=abs(q);
 float h=hash(id);
 // A skewed index covers every negative before the next copy of a sheet.
 // Vary the crop about the centre without turning the photograph upside down.
 vec2 block=floor(id/vec2(3.,2.));
 vec2 index=mod(id,vec2(3.,2.));
 float shift=floor(hash(block+19.)*6.);
 float reverse=hash(block+41.)<.5?1.:-1.;
 float category=mod(reverse*(index.x+3.*index.y)+shift,6.);
 float variety=mod(hash(id*1.71+4.)*4.+1.,4.);
 float tile=category+6.*floor(variety);
 if(id==vec2(0.)) tile=13.;
 vec2 ij=vec2(mod(tile,6.),floor(tile/6.));
 float crop=.637+.335*hash(id+52.);
 vec2 margin=(vec2(hash(id+81.),hash(id+115.))-.5)*(.98-crop);
 vec2 cropUV=(id==vec2(0))?q:(q*crop+margin);
 vec2 uv=(cropUV+.5+ij)/vec2(6.,4.);
 float width=length(fwidth(coords))*264.;
 float pulseIn=gauss(length(id)-(T-16.628)*11.,.88);
 vec3 pic=textureLod(photos,uv,max(0.,log2(max(.1,width)))).rgb;
 float lum=dot(pic,vec3(.29,.53,.18));
 vec3 printColor=mix(ink,ivory,lum);
 printColor=mix(printColor,pic*vec3(1.077,.999,.882),.67);
 float r=max(ab.x,ab.y);
 vec3 col=ink+vec3(.047,.036,.029);
 if(r<.461)col=ivory*.76;
 if(r<.439){
   float exposure=.93+.078*sin(h*271.+T*1.65)+pulseIn*.25;
   col=printColor*(exposure*.97+.074*(noise(uv*1952.)-.5));
 }
 if(r>.439&&r<.448)col*=.71;
 col+=bronze*.49*pulseIn*gauss(r-.467,.023);
 if(ab.y>.47){
   float pins=band(q.x,12.,.187);
   col+=bronze*(.097+.15*h)*pins*gauss(ab.y-.48,.009);
 }
 float bright=.55+.51*gauss(p.x-.226,.538);
 return col*bright;
}
vec3 album(vec2 p){
 vec2 st=albumCoord(p);
 vec3 art=photo(st,p);
 if(T<17.093)return art;
 float gate=ramp(17.341,18.058,T)*(1.-S(18.50,18.722,T));
 // Archive labels are printed into the borders as the archive expands.
 vec2 nearId=floor(st+.5);
 vec2 z=st-nearId;
 float tick=step(abs(z.x),.435)*step(.291,z.y)*step(z.y,.415);
 float id=hash(nearId+9.);
 if(id>.482&&nearId!=vec2(0)){
    art=mix(art,bronze*.98,tick*gate*.87);
    float bars=step(.47,hash(nearId+floor(z.x*89.)));
    art*=1.-gate*tick*step(.308,z.y)*step(z.y,.398)*bars*.82;
 }
 art*=1.-S(.05,.662,-p.x)*.957;
 art*=.64+.36*gauss(p.y,.459);
 return art;
}
