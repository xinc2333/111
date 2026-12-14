// The same engraved leaves, first in perspective and finally wrapped into the pupil.
uniform sampler2DArray words;
uniform sampler2D lineTable;
uniform vec4 clockLaw;
const float spreadX=435.;
const float ringPx=108.;
const vec2 halfPane=vec2(408.,405.);
const vec3 chatGold=vec3(.776,.577,.313);
const vec3 coal=vec3(.041,.036,.031);

float glyph(vec2 v,int layer,float lod){
 vec2 st=v/vec2(576.,80.)+.5;
 if(max(abs(st.x-.5),abs(st.y-.5))>.498)return 0.;
 return textureLod(words,vec3(st,float(layer)),lod).r;
}
vec3 room(vec2 pixel,float F){
 vec2 w=pixel/1080.;
 float lamp=glow(w.x+.19,.72)*glow(w.y+.338,.28);
 vec3 c=coal+chatGold*(.011+.042*lamp);
 float curl=S(14926.,14972.,F);
 c+=orange*.049*glow(w.x,.126)*glow(w.y,.43)*(1.-curl);
 // Only raking glints beyond the edges. Nothing else on the desk.
 c+=chatGold*.054*glow(abs(w.x)-.769,.052)*glow(w.y+.328,.234)*(1.-curl);
 return c;
}

vec3 messages(vec3 c,vec2 v,int side,float F,float lod){
 if(abs(v.y+8.)>269. || F<14365.)return c;
 // Inverse of chat.onset. A constant row gap lets the time lag shrink
 // naturally while both panes follow the same exponential velocity.
 float travel=clockLaw.z*(exp((F-clockLaw.x)*clockLaw.y)-1.)-clockLaw.w*float(side);
 // Integrate smoothstep across the first half-row so the speed rises
 // continuously from rest without overshooting the exponential.
 float u=sat((travel+.25)*2.);
 float rows=max(0.,travel-.25)+.5*u*u*u*(1.-.5*u);
 float rapid=S(9.,64.,rows);
 float pitch=84.;
 float row=(v.y+218.)/pitch+rows;
 int idx=int(floor(row+.5));
 int count=textureSize(lineTable,0).x;
 if(idx<0 || idx>=count)return c;
 bool sent=(idx%2==0);
 float signX=sent?1.:-1.;
 vec3 record=texelFetch(lineTable,ivec2(idx,side),0).xyz;
 float age=F-record.y;
 float arrival=accel(0.,min(23.,record.z*.97),age);
 float width=record.x+52.;
 // Fade the complete top bubble before the moving type meets the header.
 float rowCentre=pitch*(float(idx)-rows)-210.;
 float visibility=(1.-S(211.,250.,abs(rowCentre)))*(1.-S(242.,268.,abs(v.y+8.)));
 if(age<0. && !sent && idx<=5){
    // Fragments of an unsent reply, paused ever so slightly at the breath.
    vec2 offset=vec2(v.x+313.,pitch*(row-float(idx)));
    float pause=record.y-texelFetch(lineTable,ivec2(idx-1,side),0).y;
    float typing=min(23.,pause*.64);
    float showing=S(-typing,-.61*typing,age)*(1.-S(-6.,0.,age));
    for(int j=0;j<3;++j){
       float phase=.5+.5*cos(age*.33-float(j)*.98);
       float r=length(offset-vec2((float(j)-1.)*14.,3.-phase*6.));
       c+=mix(chatGold,bone,phase)*showing*(.32+.6*phase)*(1.-S(2.12,3.13,r));
    }
    return c;
 }
 if(age<=0.)return c;
 vec2 d=vec2(v.x-signX*(356.-width*.5),pitch*(row-float(idx))-7.*(1.-arrival));
 d.x-=signX*13.*(1.-arrival);
 if(abs(d.x)>width*.5+2.)return c;
 vec2 edge=d*vec2(signX,1.);
 float bubble=rounded(d,vec2(width*.5,33.),edge.x>0. && d.y>0.?5.:20.);
 float fill=1.-S(-.5,.5,bubble);
 vec3 bg=sent?vec3(.216,.115,.063):vec3(.121,.110,.092);
 vec3 rim=sent?vec3(.625,.309,.118):vec3(.228,.202,.161);
 vec3 mark=sent?vec3(.944,.824,.654):bone;
 // Dark, low-reflectance glass preserves the gaps between alternating lines.
 vec3 surface=mix(bg,rim,rule(bubble+.5,.5)*(.78-.46*rapid));
 float reveal=sent || idx>5?1.:1.-S(-26.,1.,d.x+.5*record.x-
                 (record.x+26.)*S(0.,min(22.,record.z*.60),age));
 float lettering=glyph(d,5+side*count+idx,lod)*reveal;
 surface=mix(surface,mark,lettering*(1.-rapid*.22));
 return mix(c,surface,fill*arrival*visibility);
}

vec3 front(vec2 v,int side,float F,float lod,float glint){
 vec3 c=vec3(.069,.061,.052);
 c+=chatGold*(.018*glint+.017*glow(v.y+325.,86.)+.024*glow(v.x+380.,72.)*glow(v.y+340.,119.));
 float incognito=S(14337.,14348.,F);
 float showing=S(14248.,14263.,F)*(1.-S(14294.,14302.,F))+incognito;
 float dock=S(14341.,14368.,F);
 vec2 id=v-mix(vec2(0.,-44.),vec2(-333.,-339.),dock);
 float mag=mix(3.61,1.08,dock);
 int layer=side+(F>14320.?2:0);
 float idInk=glyph(id/mag,layer,lod-log2(mag));
 c=mix(c,bone,showing*idInk);
 float controls=S(14259.,14269.,F);
 float rail=1.-S(14331.,14343.,F)+S(14365.,14374.,F);
 float headerY=v.y+339.;
 float pin=length(v-vec2(-290.,-324.));
 c+=orange*(.815*(1.-S(3.1,4.1,pin))+.196*glow(pin,8.2))*S(14366.,14374.,F);
 c+=chatGold*.45*rule(v.y+277.,.5)*(1.-S(354.,356.,abs(v.x)))*controls*rail;
 for(int i=0;i<3;++i){
    float r=length(vec2(v.x-324.-float(i)*14.,headerY));
    c+=bone*.72*(1.-S(2.,3.,r))*controls;
 }
 vec2 a=v-vec2(0.,324.);
 float slot=rounded(a,vec2(351.,38.),35.);
 c+=chatGold*.46*rule(slot,.5)*controls;
 c+=bone*.023*(1.-S(-.5,.5,slot))*controls;
 float blink=.61+.39*cos(.168*F+.34*float(side)+.0017*sq(max(0.,F-clockLaw.x)));
 c+=orange*blink*rule(a.x+317.,1.)*rule(a.y,16.)*controls;
 vec2 send=a-vec2(309.,0.);
 c+=chatGold*rule(length(send)-23.,.5)*.93*controls;
 c+=bone*(rule(send.x,.96)*rule(send.y,10.)+rule(abs(send.x)-send.y-10.,1.12)*(1.-S(9.,10.,abs(send.x))))*.85*controls;
 return messages(c,v,side,F,lod);
}
vec3 reversePane(vec2 v,float lod,float glint){
 vec3 gear=textureLod(lathe,v/785.+.5,lod).rgb;
 float r=length(v);
 float wave=atan(v.y,v.x);
 vec3 foil=chatGold*(.41+.56*glint);
 vec3 c=coal+foil*(.054+.074*gear.g+.64*gear.r+.15*gear.b);
 c+=foil*(.71*rule(r-326.,.5)+.36*rule(r-320.,.5));
 c+=foil*rule(r-305.,8.)*band(wave/tau,180.,.09);
 c+=orange*(1.-S(3.,4.,r)+.18*glow(r,14.));
 return c;
}

// Analytically bend each window round the same optical axis. The centre
// lines of the two panes end on opposite halves of one circumference.
vec2 windGlass(vec2 pixel,float signX,float u,out float lod){
 float breadth=mix(1.,.012,pow(u,.78));
 float offset=mix(spreadX,ringPx,u);
 float height=mix(405.,ringPx*pi*.5,u)-38.*sin(pi*u);
 float radius=height/(pi*.5*max(.003,u));
 vec2 xy=vec2(pixel.x*signX-offset+radius,pixel.y+34.*(1.-u));
 float x=length(xy)-radius;
 float y=atan(xy.y,xy.x)*radius;
 lod=2.+log2(1./breadth);
 return vec2(signX*x/breadth,y*405./height);
}
vec4 windowAt(vec2 pixel,int side,float F,out float depth){
 float signX=side==0?-1.:1.;
 float opening=S(14216.,14273.,F);
 float angle=pi*(S(14287.,14322.,F)+S(14318.,14358.,F));
 float tip=sin(angle);
 float yaw=(angle+.28*tip)*signX+.495*tip;
 vec2 center=vec2(signX*spreadX*opening*cos(angle),-34.*opening+signX*tip*26.);
 float pitch=.086*sin(1.5*angle)*signX*(1.-c3(14332.,14356.,F));
 float roll=.065*tip*signX;
 float shrink=1.-.264*S(14287.,14304.,F)*(1.-S(14341.,14358.,F));
 float stack=S(14301.,14317.,F)*(1.-S(14321.,14340.,F));
 center=mix(center,vec2(0.,-34.),stack);
 yaw=mix(yaw,signX*pi,stack);
 pitch*=1.-stack;
 roll*=1.-stack;
 vec2 v;
 float lod;
 bool face=true;
 float curl=S(14930.,14979.,F);
 if(curl>0.){
    depth=1.;
    float turn=2.42*sq(sat((F-14950.)/29.));
    v=windGlass(rot(-turn)*pixel,signX,curl,lod);
 }else{
    // Intersect with two independently pitched, rolled and yawed sheets.
    float ca=cos(yaw),sa=sin(yaw),cb=cos(pitch),sb=sin(pitch);
    vec3 U=vec3(ca,0.,sa),V=vec3(sa*sb,cb,-ca*sb);
    // Leave clearance for the furthest corner on each rotated leaf.
    // The two backs are coincident on screen when the rails exchange.
    float reach=dot(abs(rot(roll)*vec2(U.z,V.z)),halfPane)*shrink;
    float depthZ=signX*sign(tip)*(reach+12.)*max(stack,S(0.,.018,abs(tip)));
    vec3 N=cross(U,V);
    vec3 C=vec3(center,depthZ);
    vec3 ray0=vec3(pixel,2320.);
    float k=dot(N,C+vec3(0.,0.,2320.))/dot(N,ray0);
    depth=k;
    if(k<.14||k>2.8)return vec4(0.);
    vec3 X=ray0*k-vec3(0.,0.,2320.)-C;
    v=rot(roll)*vec2(dot(X,U),dot(X,V))/shrink;
    lod=clamp(1.94+log2(max(.03,k)/max(.15,abs(ca))),0.,6.);
    face=ca>=0.;
 }
 vec2 size=halfPane*vec2(max(.003,opening),.07+.93*pow(opening,.61));
 float edgeD=rounded(v,size,min(23.,size.x*.35));
 if(edgeD>38.)return vec4(0.);
 float glint=.26+.74*sq(cos(v.x*.003+v.y*.005+angle*.64+.007*F));
 vec4 c=vec4(0.,0.,0.,.66*glow(max(edgeD,0.),18.)*S(14223.,14248.,F));
 if(edgeD>1.)return c;
 vec3 plated=face?front(v,side,F,lod,glint):reversePane(v,lod,glint);
 if(curl>0.){
    float bright=S(.17,.93,curl);
    // Both leaves carry the same travelling highlight. No colour encodes identity.
    float signal=glow(v.y-1250.*(curl-.5),159.);
    vec3 thread=mix(mix(bone,chatGold,.52),orange,.74*signal+.25*S(.68,1.,curl));
    plated+=thread*bright*(.131+.14*glint+glow(v.x,77.)*.41);
    plated+=thread*.63*bright*glow(fract(v.x*.028+sin(.011*v.y)*.07)-.5,.078);
 }
 float etched=rule(edgeD+.58,.5);
 vec3 edgeColor=chatGold*(.34+.51*glint);
 plated=mix(plated,edgeColor,etched);
 plated+=chatGold*(.019+.173*glint)*glow(edgeD+2.4,2.2);
 return mix(c,vec4(plated,1.),(1.-S(-.54,.54,edgeD))*S(14223.,14248.,F));
}

float apertureRadius(float F){
 return (ringPx/1080.)*exp2(4.18*S(15030.,15080.,F));
}

vec3 spinner(vec3 ground,vec2 p,float F){
 float phase=F-14968.;
 float radius=apertureRadius(F)+(spreadX-ringPx)*(1.-S(14930.,14979.,F))/1080.;
 vec2 point=p/radius;
 float r=length(point);
 float theta=atan(point.y,point.x);
 float head=phase*.134-.91+.11*sin(.18*phase);
 float trail=fract((head-theta)/tau);
 // A progressive tapered tail ending at a round, incandescent cap.
 float strength=sq(1.-trail);
 float weight=.011+.034*sqrt(strength);
 float cap=length(point-vec2(cos(head),sin(head)));
 float aa=.43/(1080.*radius);
 float stroke=1.-S(weight-aa,weight+aa,abs(r-1.));
 vec3 c=ground;
 // A reflection in the recessed lip follows the lit arc into the opening.
 float parallax=.022*cos(theta-head+.44);
 float lip=r-.925+parallax;
 c+=chatGold*(.127*glow(lip,.008)+.052*glow(lip,.06))*(.3+.7*strength);
 c+=orange*(.034*glow(lip,.33)+.045*glow(r-.796,.17))*(.5+.5*cos(theta-head));
 c+=chatGold*(.134*glow(r-1.,.014)+.029*glow(r-1.,.192));
 c+=orange*(.141*glow(r-1.,.108)+.054*glow(r-1.,.286))*strength;
 c+=mix(chatGold,orange,1.-trail)*strength*stroke;
 c+=orange*.39*glow(cap,.141)+br*.074*glow(cap,.592);
 c=mix(c,vec3(1.,.777,.471),1.-S(.045-aa,.045+aa,cap));
 float wordsIn=S(14970.,14983.,F)*(1.-S(15018.,15035.,F));
 if(wordsIn>0.){
    vec2 pos=vec2(0.,177.+11.*(1.-wordsIn));
    c=mix(c,bone*.92,wordsIn*glyph((p*1080.-pos)*1.08,4,2.));
 }
 return c;
}

vec3 render(vec2 p){
 float F=frame();
 vec2 px=p*1080.;
 vec3 ground=room(px,F);
 vec3 c=ground;
 if(F<14979.){
    float z0,z1;
    vec4 a=windowAt(px,0,F,z0);
    vec4 b=windowAt(px,1,F,z1);
    vec4 nearPane=z0<z1?a:b,farPane=z0<z1?b:a;
    c=nearPane.rgb+(1.-nearPane.a)*(farPane.rgb+(1.-farPane.a)*ground);
 }
 if(F<14268.){
    c=mix(vec3(.062,.054,.044),c,S(14215.,14238.,F));
    c=threshold15(c,p,F);
 }
 if(F>14948.){
    c=mix(c,spinner(ground,p,F),S(14960.,14979.,F));
 }
 return c;
}
