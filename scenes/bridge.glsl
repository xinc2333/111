
// From the contact sheet to Game 2 of the match. The position is read from
// assets/go.sgf by prepare.py. It is never shuffled for composition.
uniform vec2 stones[38];
uniform vec2 shift;
vec3 study(vec2 p){
 vec2 st=albumCoord(p);
 vec3 c=album(p);
 float shutter=ramp(18.55,19.18,T);
 float depth=.104*sin(pi*shutter);
 float side=max(abs(st.x),abs(st.y));
 c*=1.-.93*shutter*S(.425,.497,side);
 vec2 uv=vec2(1.5,2.5)+st;
 uv/=vec2(6.,4.);
 if(side<.448&&shutter>.0){
    for(int j=0;j<3;j++){
        float k=float(j);
        vec2 u=uv+vec2(.009,-.016)*depth*k;
        vec2 off=(1.+k*1.77)/vec2(1920,960);
        vec3 dx=textureLod(photos,u+vec2(off.x,0),k*.53).rgb-textureLod(photos,u-vec2(off.x,0),k*.53).rgb;
        vec3 dy=textureLod(photos,u+vec2(0,off.y),k*.53).rgb-textureLod(photos,u-vec2(0,off.y),k*.53).rgb;
        float edge=clamp(sqrt(dot(dx,dx)+dot(dy,dy))*1.87,0.,1.);
        float sweep=st.x-shutter*1.67+.56+.133*k;
        vec3 coat=mix(vec3(.064,.053,.048),mix(fire,ivory,.32*k),edge);
        c=mix(c,coat,(1.-S(-.036,.018,sweep))*(j==0?1.:.34));
        c+=bronze*gauss(sweep,.0028);
    }
    vec2 z=st*vec2(1.4,1.);
    float radius=.251-.158*ramp(18.987,19.458,T);
    float dist=length(z);
    float ang=atan(z.y,z.x)/tau-.18*T;
    c+=bronze*gauss(dist-radius,.0015)*shutter;
    c+=bronze*.51*band(ang,90.,.102)*gauss(dist-radius-.009,.005)*shutter;
    c+=bronze*.15*gauss(dist-radius,.032)*shutter;
 }
 return c;
}
vec3 game(vec2 screen,vec2 lens){
 float drop=21.34048;
 float pull=ramp(22.732,23.507,T);
 float first=ramp(19.465,20.449,T);
 float approach=ramp(20.33,21.368,T);
 float drift=ramp(21.402,22.733,T);
 float pitch=mix(1.57069,.853,first)-.427*approach+.116*drift;
 pitch=mix(pitch,1.57069,pull);
 float yaw=(.37*first-.798*approach+.13*drift)*(1.-pull);
 vec3 at=mix(vec3(4.,.20,-6.),vec3(5.,.05,-4.),first);
 at=mix(at,vec3(4.89,.088,-.041),approach);
 at=mix(at,vec3(0.),pull);
 float range=mix(2.61,9.46,first)-5.91*approach+.795*drift;
 range=mix(range,24.18,pull);
 vec3 eye=at+range*vec3(cos(pitch)*sin(yaw),sin(pitch),cos(pitch)*cos(yaw));
 vec2 focalPt=mix(vec2(.231,-.018),vec2(.258,-.002),first);
 focalPt=mix(focalPt,vec2(.221,-.016),pull);
 vec2 coord=screen-focalPt;
 vec3 rd=ray(eye,at,coord,1.);
 vec3 focus=eye+rd*(range/dot(rd,normalize(at-eye)));
 eye.xz+=lens*(.018+.064*approach)*(1.-pull);
 rd=normalize(focus-eye);
 float dist=-eye.y/rd.y;
 vec3 base=eye+rd*dist;
 vec3 normal=vec3(0.,1.,0.);
 vec3 sun=normalize(vec3(-.92,.79,-.82));
 float hit=dist>0.?dist:1234.;
 vec3 weight=vec3(1.,1.94,1.);
 vec3 line=rd*weight;
 float occlusion=1.;
 float shadow=1.;
 int obj=-1;
 for(int i=0;i<38;i++){
    float age=i<36?2.:T-(i==36?drop:22.77760);
    if(age<-.156)break;
    float height=.182+1.796*sq(1.-S(-.156,0.,age));
    vec3 centre=vec3(stones[i].x,height,stones[i].y);
    vec2 dp=base.xz-centre.xz;
    occlusion*=1.-.84*exp(-5.47*dot(dp,dp))*S(-.19,-.018,age);
    shadow*=1.-.704*(1.-S(.363,.691,length(dp+centre.y*sun.xz/sun.y)))*S(-.159,-.028,age);
    vec3 org=weight*(eye-centre);
    float pd=dot(line,org);
    float det=pd*pd-dot(line,line)*(dot(org,org)-.468*.468);
    if(det>0.){
      float z=(-pd-sqrt(det))/dot(line,line);
      if(z>0.&&z<hit){
          obj=i;hit=z;
          normal=normalize((org+z*line)*weight);
      }
    }
 }
 vec2 x=base.xz;
 float grain=fb(x*vec2(1.35,.31));
 float fiber=.086*noise(x*vec2(95,2.2)+grain*4.)+.12*noise(x*vec2(32,.61)+grain*2.);
 vec3 wood=vec3(1.013,.791,.503)*(.65+.323*grain+fiber);
 vec2 grid=abs(fract(x+.5)-.5);
 float width=1.-S(.008,.012+min(.021,length(fwidth(x))*.5),min(grid.x,grid.y));
 float extent=max(abs(x.x),abs(x.y));
 if(extent<=9.009)wood=mix(wood,ink,width*.949);
 if(length(mod(x+3.,6.)-3.)<.092&&extent<9.)wood=ink;
 if(extent>9.82||dist<0.)wood=vec3(.069,.059,.052)+bronze*.31*gauss(extent-9.872,.04);
 vec3 c=wood*occlusion*shadow;
 float circleD=length(x-vec2(5.,0.));
 float since=T-drop;
 if(since>=0.){
    c+=fire*gauss(circleD-.26-since*4.46,.024+.012*since)*.89*(1.-S(.36,1.22,since));
    c+=bronze*gauss(circleD-.264-since*3.872,.017)*.62*(1.-S(.19,.81,since));
    c+=fire*.23*gauss(circleD,.64)*gauss(since,.29);
 }
 if(obj>=0){
    vec3 h=eye+rd*hit;
    vec3 r=reflect(rd,normal);
    float key=max(0.,dot(normal,sun));
    float spec=.55*gauss(r.x+.37,.255)*S(.26,.53,r.y)*S(.22,.58,-r.z);
    spec*=.63+.37*S(.006,.041,abs(r.x+.36));
    float edge=pow(max(0.,1.-dot(normal,-rd)),3.);
    bool dark=obj%2==0;
    vec3 shell=dark?vec3(.058,.046,.044):ivory;
    float nacre=.969+.032*sin(98.*h.z+noise(h.xz*3.)*35.);
    c=shell*nacre*(.51+.58*key)+ivory*spec;
    c+=bronze*.106*gauss(r.y-.47,.083)*S(.048,.42,r.x);
    c+=ivory*(.165*edge+.126*S(.37,.91,r.y)+.25*pow(max(dot(r,sun),0.),46.));
    c*=.625+.375*S(.007,.201,h.y);
    if(obj==36){
        float index=length(h.xz-vec2(5,0));
        c+=fire*S(-.02,.126,since)*(.934*gauss(index-.082,.009)+.17*gauss(index,.128));
    }
 }
 float beam=.15+.86*gauss(coord.x+.65*coord.y-.072,.572);
 c*=mix(beam,.93,pull*.76);
 float convert=S(23.097,23.548,T-.107*length(coord));
 if(convert>.0){
    vec2 n=coord*24.18;
    vec2 cell=round(n);
    float radius=length(n-cell);
    vec3 back=vec3(.056,.046,.041)+ivory*.048*gauss(length(coord),.443);
    if(max(abs(n.x),abs(n.y))<9.504){
        vec2 pos=abs(n-cell);
        float r=hash(cell);
        float ring=gauss(radius-.284,.017);
        float fine=gauss(max(pos.x,pos.y)-.49,.011);
        float presence=.08+.84*pow(.5+.5*cos(.109*cell.x*cell.y+T*3.17),6.);
        vec3 tone=mix(bronze,ivory,step(.57,r));
        if(cell.y==0.||cell.x==5.)tone=fire;
        back+=tone*((.11+presence*.68)*(1.-S(.263,.283,max(pos.x,pos.y)))+.184*ring+.138*fine);
        back+=fire*.121*gauss(length(cell-vec2(5,0)),2.83);
    }
    c=mix(c,back,convert);
 }
 return c;
}
vec3 city(vec2 p){
 float f= S(24.906,25.92,T);
 vec3 night=vec3(.045,.038,.036)+dust(p,5.,.52)*.43;
 vec3 street=night+bronze*.09*gauss(.156-p.y,.277);
 for(int j=0;j<3;j++){
   vec2 q=(p+vec2(.3,.294)+vec2((26.72-T)*.011,.0))*(11.8-float(j)*3.10);
   float id=floor(q.x)+float(j*12);
   float height=.033+sq(hash(vec2(id,4.)))*2.24;
   float top=.53+height+.58*float(j)+2.61*gauss(p.x,.484);
   float drift=fract(q.x);
   if(drift>.18&&drift<.711)top-=.046+.057*hash(vec2(id,5.));
   float needle=gauss(drift-.428,.009)*S(top-.183,top-.106,q.y);
   street+=bronze*.124*needle;
   street+=fire*gauss(drift-.428,.016)*gauss(q.y-top+.125,.012)*(.83+.4*sin(T*3.14+id));
   if(q.y<top)continue;
   float light=hash(vec2(id,23.));
   float rel=fract(q.x);
   vec2 blocks=vec2(rel*(5.+floor(7.*light)),(q.y-top)*16.);
   float rnd=hash(floor(blocks)+id);
   float lamp=step(.686,rnd)*S(25.159,26.368,T-.213*cos(id))*(.52+sin(id)*.21)*(.83+.28*sin(rnd*87.));
   float d=rounded(fract(blocks)-.5,vec2(.29,.272),.069);
   vec3 concrete=ink+bronze*(.086+.029*light)*(.92-float(j)*.26);
   concrete+=mix(bronze,ivory,rnd*.56)*(lamp+.065)*(1.-S(-.021,.093,d));
   concrete+=bronze*lamp*.41*gauss(d,.36);
   concrete+=bronze*(.123*gauss(rel-.02,.013)+.066*gauss(.15+q.y-top,.138));
   if(rel<.944)street=concrete;
 }
 street+=bronze*.031*gauss(p.y-.047,.31)+dust(p,31.,.39)*.22;
 street*=1.-.82*S(.262,.446,p.y);
 return mix(night,street,f*(.8-.745*gauss(p.x,.567)*gauss(p.y,.34)));
}
vec3 render(vec2 p){
 if(T<19.283)return study(p);
 if(T>=24.412)return city(p);
 float phase=tau*(hash(gl_FragCoord.xy)*.089+shift.x*1./max(1e-7,abs(dFdx(p.x))));
 vec3 c=vec3(0.);
 int ns=(T>19.923&&T<23.415)?5:1;
 for(int j=0;j<ns;j++){
    float angle=phase+float(j)*2.39996323;
    vec2 sampleOffset=vec2(cos(angle),sin(angle))*sqrt((.5+float(j))/float(ns));
    c+=game(p,sampleOffset)/float(ns);
 }
 if(T<19.973){
   vec3 plate=study(p);
   vec2 v=p-vec2(.231,-.018);
   float radius=.063+.997*ramp(19.28,19.986,T);
   float d=length(v);
   float open=1.-S(radius-.027,radius+.012,d);
   float wake=S(19.28,19.421,T);
   c=mix(plate,c,open*wake);
   float outside=S(19.726,19.972,T);
   c+=bronze*gauss(radius-d,.0027)*wake*(1.-outside);
   c+=bronze*band(atan(v.y,v.x)/tau,128.,.092)*gauss(radius+.01-d,.005)*wake*(1.-outside);
 }
 if(T>23.986)c=mix(c,city(p),ramp(23.986,24.366,T));
 return c;
}
