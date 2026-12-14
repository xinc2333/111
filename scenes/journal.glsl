// Coordinates are in the 3226 x 4962 archival scan. The punctuation centre
// is the actual ink centroid, used as a fixed point during the dolly.
uniform vec2 pulse;
const vec2 dotPx=vec2(2626.48,2309.57);
const vec2 pageSize=vec2(3226,4962);
const vec3 bronze=vec3(1.02,.69,.382);
float ramp(float x){x=sat(x);return x<.5?4.*x*x*x:1.-4.*(1.-x)*(1.-x)*(1.-x);}
float ramp(float a,float b,float x){return ramp((x-a)/(b-a));}
float gauss(float x,float w){return exp(-sq(x/w));}
float mound(float x,float w){return 1./(1.+sq(x/w));}
float rounded(vec2 pt,vec2 size,float r){
 vec2 h=abs(pt)-size+r;
 return min(max(h.x,h.y),0.)+length(max(h,0.))-r;
}
// Knurled blackened brass with a cut bevel and worn machined graduations.
vec3 brassRing(float a,float d,vec2 z,float thick,float inset){
 float phi=a+.071*T+.039*sin(3.*T);
 float key=pow(max(cos(phi+2.26),0.),8.);
 float bounce=pow(max(cos(phi-.53),0.),14.);
 float glint=pow(max(cos(a+2.48-.46*sin(1.86*T)),0.),95.);
 float sheen=.17+.08*cos(a*4.)+key*1.57+.75*bounce+glint*.72;
 float marks=band((a+inset)/tau,240.,.071);
 float fifth=band((a+inset)/tau,48.,.14);
 float tenth=band((a+inset)/tau,24.,.15);
 float shift=gauss(d-.009,.0011)+gauss(d-.013,.00095)*.72;
 float facet=.31*gauss(d-.006,.0037)+.11*gauss(d-.049,.0023)+
              .3*gauss(d-.058,.003)+.6*gauss(d-.069,.0013)+shift;
 float axial=.026+.044*max(0.,cos(2250.*d+.08*sin(5.*a)))+facet;
 float turned=band(a/tau,420.,.22)*smoothstep(.053,.057,d)*(1.-smoothstep(.065,.066,d));
 vec3 c=ink+bronze*sheen*(axial+turned*.27)+vec3(.029,.024,.021);
 c+=ivory*.048*(.37+sheen)*gauss(d-.027,.012);
 c+=ivory*(.44+.23*sheen)*marks*smoothstep(.021,.022,d)*(1.-smoothstep(.033,.034,d-.009*fifth-.007*tenth));
 c+=bronze*.45*gauss(d-.018,.00055)+ivory*.34*sheen*gauss(d-.052,.00057);
 c+=fire*gauss(a+2.47+.046*inset,.0039)*step(d,.052);
 c*=.89+.093*noise(z*1712.)+.092*noise(vec2(a*37.,d*1194.));
 return c*thick;
}

// Each socket has a recessed glass window. The dolly recedes from a single
// photocell into the 20 x 20 plane; the oblique view resolves parallax.
vec3 mosaic(vec2 screen,vec2 target,float dt){
 float travel=ramp(-.22,1.56,dt);
 float turn=S(-.12,1.45,dt);
 vec2 pivot=mix(target,vec2(.268,-.066),turn);
 vec2 p=(screen-pivot)/(.415*exp(-travel*2.36));
 p=rot(-.12*turn)*p;
 float theta=.53*turn;
 float slope=max(.33,cos(theta)+p.y*sin(theta)*.024);
 vec2 at=vec2(p.x*cos(theta),p.y)/slope;
 // Square copper tracks, edge of chassis and fastening screws.
 vec2 id=floor(at+.5);
 vec2 q=at-id;
 vec2 h=abs(q);
 float boundary=rounded(at-vec2(.5),vec2(10.28),.22);
 float cellR=length(id);
 vec3 bg=vec3(.053,.047,.042)+bronze*.056*gauss(boundary,.64);
 if(boundary>.01){
   float edgeLight=.27+.26*sin(.41*at.x+at.y*.123+dt);
   float metal=gauss(boundary-.127,.083)*(.26+edgeLight)+gauss(boundary-.32,.028)*.56;
   vec3 rail=bronze*metal+vec3(.021,.019,.017);
   float width=max(.0,at.y*.037+.15);
   float slice=max(0.,boundary-.43);
   float etch=.17*gauss(fract(slice*11.)-.21,.17);
   if(boundary>.43)rail=bronze*(.13+etch)*.61;
   return mix(bg,rail,1.-S(.44+width,.53+width,boundary));
 }
 vec3 body=vec3(.055,.049,.043)+bronze*.126*gauss(boundary+.11,.061);
 float random=hash(id+91.);
 float r=length(q);
 float bevel=rounded(q,vec2(.459),.066);
 float rim=.58+.31*cos(atan(q.y,q.x)+2.26)+.19*sin(10.*q.y+random);
 float spec=.85*gauss(at.y*.11+at.x*.081-.9+turn,.44)+.13;
 body+=bronze*(.028+.022*random+.36*gauss(bevel,.012)+.078*gauss(bevel+.023,.013))*rim*spec;
 body*=.72+.28*S(-.011,.045,-bevel);
 float screw=length(h-.37);
 body+=bronze*(.34*gauss(screw-.037,.01)+.1*gauss(screw,.031))*spec;
 body+=vec3(.1,.09,.071)*gauss(min(h.x,h.y)-.049,.006)*step(.38,max(h.x,h.y));
 vec2 inset=q+vec2(.008,-.024)*turn-.0016*at*turn;
 float z=length(inset),az=atan(inset.y,inset.x);
 float central=1.-step(.5,cellR);
 float lead=gauss(cellR-max(dt,0.)*14.,.81)*S(-.025,.079,dt);
 // Sample the printed question itself on a physical 20 x 20 grid.
 vec2 probe=vec2(2625.,2285.)+vec2(2.52,3.64)*(id-vec2(.37,.56));
 float negative=1.-textureLod(paper,probe/pageSize,1.79).r;
 float exposure=S(.115,.78,negative)*S(.39,.88,dt)*S(-.12,.094,dt-cellR*.062);
 float flux=central*(.58+.58*gauss(dt-.021,.091))*(1.-S(.4,.85,dt))+
              .77*lead*(1.-central)+exposure*(1.03+.12*random)+.031*random;
 vec3 col=body;
 if(r<.396){
   float side=.19+.96*max(0.,cos(az+2.4))+.43*max(0.,cos(az-.7));
   float mounting=.47*gauss(r-.389,.006)+.25*gauss(r-.355,.017)+.42*gauss(r-.321,.004);
   col=vec3(.062,.058,.054)+mix(bronze,ivory,.41)*mounting*side*(.4+spec);
   col+=bronze*band(az/tau,80.,.19)*gauss(r-.368,.011)*.24*rim;
   col+=bronze*.66*gauss(z-.302,.005)*side;
   if(z<.291){
     float cap=sqrt(max(0.,1.-sq(z/.299)));
     vec3 n=normalize(vec3(inset/.299,cap));
     vec3 refl=reflect(normalize(vec3(.015*at.x,.45*turn+.012*at.y,-1.)),n);
     float window=gauss(refl.y+.62-.31*refl.x,.106)*gauss(refl.x+.38,.54);
     float lamp=gauss(length(refl.xy-vec2(-.38,-.72)),.086);
     float wire=gauss(abs(inset.y+.017)-.1,.005)*(1.-S(.201,.245,z));
     float core=gauss(z,.189);
     col=vec3(.031,.027,.026)+bronze*(wire*.16+.083*(1.-cap));
     col+=fire*flux*(core*.71+.38*gauss(z-.208,.012)+.58*gauss(z,.117));
     col+=ivory*(window*.28+lamp*.75)*(.88+.12*random)+bronze*(.17*gauss(z-.277,.007)*side);
     col+=ivory*flux*gauss(z,.079)*.29;
   }
 }
 col+=fire*(.23*flux*gauss(z,.36)*(1.-S(.32,.51,z))+.114*gauss(length(at),2.)*lead);
 col*=.98+.034*noise(at*136.);
 float vignette=.38+.62*gauss(screen.x-.21,.68);
 vec3 lip=vec3(.114,.09,.062)+bronze*.54*gauss(boundary+.13,.037);
 return mix(col,lip,S(-.28,-.25,boundary))*vignette+fire*.12*gauss(length(at),1.43)*(1.-S(.5,.92,dt));
}

vec3 render(vec2 p){
 float b=(T-pulse.x)/pulse.y;
 float dt=T-pulse.x-8.*pulse.y;
 float enter=ramp(-.05,2.31,b);
 float turnPage=ramp(-3.58,.37,b);
 float forward=ramp(5.41,8.04,b);
 float focus=ramp(.63,2.13,b);
 float magnify=exp(3.686*forward);
 float arrival=S(7.16,7.961,b);
 vec2 dest=vec2(.172,.018);
 if(dt>=.011){
   float shade=(1.-S(-.24,.063,p.x))*(1.-S(-.29,-.104,p.y));
   return mosaic(p,dest,dt)*(1.-.84*shade*(1.-S(.41,.91,dt)));
 }
 // Camera and brass loupe translate independently over the page. The paper
 // coordinates on either side of the meniscus differ by real magnification.
 vec2 axis=vec2(.242-.012*focus,.026+.008*sin(T*.84));
 vec2 centre=axis+vec2(1.387,-.113)*(1.-enter)+vec2(-.003,.006)*sin(T*2.14)*enter;
 float radius=.438+.018*focus;
 float theta=.093+.018*turnPage-.037*focus;
 vec2 anchor=mix(vec2(1573.,911.),vec2(1588.,1986.),turnPage);
 anchor=mix(anchor,vec2(2257.,2284.)+vec2(4.,-.9)*(T-2.44),ramp(-.07,2.13,b));
 float scan=mix(2150.,1918.,turnPage);
 vec2 H=rot(-theta)*(dotPx-anchor)/(scan*.642);
 // The offset under the centre of the lens is the solution of the radial
 // distortion equation. Invert by fixed point iteration for the macro move.
 vec2 hit=H;
 for(int j=0;j<5;j++){
   hit=H*(1.+(rot(theta)*hit).y*.122)/(1.-.09*min(1.,sq(length(hit)/radius)));
 }
 hit.y/=1.042;
 vec2 aim=centre+hit;
 vec2 point=mix(aim,dest,ramp(5.48,7.88,b));
 vec2 w=aim+(p-point)/magnify;
 vec2 z=(w-centre)*vec2(1.,1.042);
 float d=length(z)-radius;
 float a=atan(z.y,z.x);
 float outside=S(-.006,.004,d);
 vec2 local=rot(theta)*z;
 vec2 plane=rot(theta)*((w-axis)*vec2(1.,1.042));
 vec2 pos=anchor+scan*mix(local*.642*(1.-.09*min(1.,sq(length(z)/radius)))/(1.+local.y*.122)+
            rot(theta)*(centre-axis),plane/(1.+plane.y*.122),outside);
 // Small residual correction is invisible while reading. It makes the 11px
 // dot land within a fraction of a source pixel on the first socket.
 pos-=rot(theta)*(centre-axis)*scan*S(5.21,6.39,b)*(1.-outside);
 vec2 fibreUV=pos*.142;
 float whorl=noise(fibreUV*1.71)+noise(fibreUV*6.12)-1.;
 float fadeGrain=S(1.2,12.,magnify);
 vec2 address=pos+.21*whorl*fadeGrain;
 float paperFog=abs(plane.y-.004);
 float distanceFocus=mix(paperFog,abs(local.y-.005),enter*(1.-outside));
 float blur=.18+3.47*S(.046,.42,distanceFocus)+outside*(.09+1.67*enter)
              +1.11*gauss(T-1.504,.123)-.47*focus;
 float glyph=textureLod(paper,address/pageSize,max(0.,blur)).r;
 float dp=length(pos-dotPx);
 float macro=S(3.2,22.,magnify);
 glyph=mix(glyph,S(5.1,5.92,dp+.45*whorl),macro*(1.-S(7.,10.,dp)));
 float grain=.33*fb(fibreUV*.41)+.24*noise(fibreUV*2.7)+.43*noise(fibreUV*vec2(6.,11.));
 grain=mix(grain,.49+.31*whorl+.37*(noise(fibreUV*vec2(13.,54.))-.5),fadeGrain);
 float slant=.017+plane.y+plane.x*.184;
 float light=.087+.889*gauss(slant,.352+.081*turnPage)*gauss(w.x-.29,.782);
 light*=.91+.082*noise(pos*.011)+.032*noise(pos*.031);
 vec3 page=mix(ink+.067*grain,vec3(1.012,.929,.787)*(.902+.182*grain),glyph);
 float shadow=1.-.89*gp(length(z-vec2(.044,.092))-radius-.052,.063);
 vec3 c=page*light*mix(1.04,mix(1.,.44*shadow,enter),outside);
 float reflection=pow(max(0.,cos(a+2.21)),9.);
 if(d<0.){
   c+=ivory*(.163*reflection*gp(d+.019,.018)+.091*gp(d,.032));
   c+=vec3(.73,.8,.88)*.15*gauss(local.y-.41*local.x+.441-.052*T,.053);
   c*=1.-.42*gp(d,.008);
 } else if(d<.073){
   c=brassRing(a,d,z,1.,.009*T);
 }
 float amber=S(4.21,7.55,b);
 c+=fire*amber*(gauss(dp,8.)*.29+gauss(dp,4.67)*.68+gauss(dp,2.)*.35);
 c+=dust(p,4.,.64)*light*.23;
 // Keep the quote readable at the original upper-left anchor.
 c*=1.-.88*gauss(p.x+.63,.49)*gauss(p.y+.34,.302)*S(.21,.65,T)*(1.-S(3.62,3.98,T));
 c*=1.-.64*(1.-S(-.39,-.12,p.x))*(1.-S(-.24,-.047,p.y))*S(3.22,3.488,T)*(1.-S(3.74,3.98,T));
 c*=.013+.987*S(.016,1.04,T);
 c*=1.-.69*S(6.88,7.93,b)*(1.-gauss(dp,6.));
 if(b>6.97){
   vec3 lens=mosaic(p,point,dt);
   float mt=arrival+(1.-arrival)*S(7.,7.66,b)*gauss(dp,4.3);
   c=mix(c,lens,mt);
 }
 c*=1.-.84*gauss((p.x+.59)*1.72,.62)*S(.21,.496,p.y)*S(5.,6.5,b)*(1.-arrival);
 return c;
}
