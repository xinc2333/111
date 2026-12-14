
// One uninterrupted dolly from the sorting grid to the last move, 19.c4.
// This board is the final local position with the white c-pawn animated.
vec3 board(vec2 screen){
 vec3 eye,rd;
 chessCamera(screen,eye,rd);
 float distanceFloor=-eye.y/rd.y;
 vec3 floorPoint=eye+distanceFloor*rd;
 vec2 uv0=floorPoint.xz;
 vec3 light=normalize(vec3(.477,.823,-.57));
 float nearest=distanceFloor;
 float shade=1.;
 int found=-1;
 vec3 normal=vec3(0),hit;
 float move=ramp(15.91,16.316,T);
 float height=.39*sin(pi*move);
 vec2 pos0=uv0-vec2(-1.5,.5);
 float photosOn=S(16.59,17.012,T-.039*length(pos0));
 vec3 inv=1./rd;
 for(int i=0;i<32;i++){
  vec4 token=pieces[i];
  if(token.z==0.)break;
  bool moving=token.xy==vec2(-1.5,.5);
  float t0=T+token.x*.021-token.y*.024;
  float lift=(1.-ramp(15.305,15.865,t0))*-1.47-1.53*ramp(16.498,16.96,T-.009*length(token.xy));
  vec3 loc=vec3(token.x,lift,token.y);
  if(moving){loc.z+=2.*(1.-move);loc.y+=height;}
  vec2 delta=uv0-loc.xz;
  shade*=1.-.97*exp(-dot(delta,delta)*4.41)*S(-.2,0.,loc.y)*(1.-.65*max(0.,loc.y));
  shade*=1.-.53*gauss(seg(delta,vec2(0),-light.xz*(1.+(moving?height:0.))),.241)*S(-.79,-.08,loc.y);
  vec3 v=eye-loc;
  vec3 mid=(vec3(0,.738,0)-v)*inv,siz=vec3(.418,.745,.418)*abs(inv);
  vec3 lo=mid-siz,hi=mid+siz;
  float front=max(max(lo.x,lo.z),lo.y),back=min(nearest,min(hi.x,min(hi.y,hi.z)));
  if(front>back)continue;
  for(int j=0;j<39&&front<back;j++){
    vec3 r=v+rd*front;int k=int(token.z);
    float f=form(r,k);
    if(f<.00124){
      vec2 e=vec2(.0017,0.);
      normal=normalize(vec3(form(r+e.xyy,k)-form(r-e.xyy,k),form(r+e.yxy,k)-form(r-e.yxy,k),form(r+e.yyx,k)-form(r-e.yyx,k)));
      nearest=front;hit=r;found=i;break;
    }
    front+=.84*f;
  }
 }
 float edgeD=max(abs(uv0.x),abs(uv0.y));
 float grain=.52*noise(uv0*vec2(2.,155.))+.48*noise(uv0*vec2(1.2,38.)+fb(uv0*3.)*2.);
 vec3 boardColor=mix(vec3(.164,.099,.072),ivory*.93,mod(floor(uv0.x)+floor(uv0.y),2.))*(.88+.22*grain);
 vec2 seams=abs(fract(uv0)-.5);
 boardColor*=1.-.43*S(.49,.498,max(seams.x,seams.y));
 if(edgeD>4.)boardColor=vec3(.122,.078,.045)+bronze*(.08*grain+.74*gauss(edgeD-4.069,.011)+.4*gauss(edgeD-4.274,.014));
 if(edgeD>4.343)boardColor=vec3(.067,.056,.052)+.012*grain;
 vec2 land=abs(pos0);
 boardColor+=fire*gauss(max(land.x,land.y)-.477,.014)*S(16.124,16.318,T);
 boardColor+=ivory*.048*pow(max(0.,dot(reflect(rd,vec3(0,1,0)),light)),12.);
 vec3 col=boardColor*shade;
 if(found>=0){
    vec3 refl=reflect(rd,normal);
    vec3 wood=pieces[found].w>0.?vec3(1.,.924,.811):vec3(.097,.075,.063);
    float stripe=gauss(refl.x+.497,.091)*S(-.04,.28,refl.y);
    float spot=pow(max(dot(refl,light),0.),48.);
    float rim=pow(max(0.,1.-abs(dot(rd,normal))),3.);
    float texture0=noise(hit.xz*22.+hit.y*11.);
    float flank=gauss(refl.y-.04,.18)*(.48+.37*refl.x);
    col=wood*((.92+.1*texture0)*(.364+.678*max(0.,dot(normal,light))))+ivory*(.72*spot+stripe*.338+.36*rim)+bronze*flank*.209;
    col*=.54+.46*S(.015,.262,hit.y);
    col+=bronze*.069*gauss(hit.y-.145,.016);
 }
 col*=.147+.896*gauss(screen.x-.269+.271*screen.y,.488);
 if(photosOn>0.)col=mix(col,photo(albumCoord(screen),screen),photosOn);
 return col;
}
vec3 render(vec2 p){
 float show=ramp(15.346,15.669,T-.067*p.x+.036*p.y);
 if(show<=.0001)return letter(p);
 if(T>17.21)return album(p);
 vec3 c=board(p);
 if(T>16.93)c=mix(c,album(p),ramp(16.936,17.20,T));
 if(show<1.)c=mix(letter(p),c,show);
 return c;
}
