
// The indicator lamps leave the original plate, keeping their positions until
// the etched sheet has rolled parallel to the camera.
vec2 lamp(int n,float dt){
 vec2 a=n==0?vec2(-2.,-5.):n==1?vec2(4.,-4.):n==2?vec2(0.,2.):vec2(1.,7.);
 float turn=1.-ramp(1.77,3.38,dt);
 return mix(vec2(.172,.018),vec2(.268,-.066),turn)+rot(.12*turn)*
    (a*vec2(1.,cos(.53*turn))/(1.-a.y*sin(.53*turn)*.024))*.415*exp(-ramp(-.22,1.56,dt)*2.36);
}
float hairline(float d,float width){
 float aa=max(fwidth(d),.00036);
 return 1.-S(max(0.,width-.35*aa),width+.66*aa,abs(d));
}
vec3 porcelain(vec2 p,float r,vec3 hue,float burn){
 vec2 q=p/r;
 float d=length(q);
 vec3 normal=vec3(q,sqrt(max(0.,1.-d*d)));
 vec3 lampDir=normalize(vec3(-.42,-.68,.69));
 float shade=clamp(dot(lampDir,normal),-1.,1.);
 vec3 glass=hue*(.66+.39*shade)+ivory*(.038+pow(max(0.,shade),44.)*.52);
 glass+=bronze*(.55*gauss(d-.887,.038)+.11*gauss(d-.702,.023));
 glass+=ivory*.47*gauss(q.y+.61-q.x*.26,.039)*gauss(q.x+.16,.44);
 glass=mix(glass,ink+bronze*(.54+.42*shade),S(.9,.94,d));
 return glass+burn*gauss(d,.76)*fire*.71;
}
vec3 vellum(vec2 p){
 float fleck=fb(p*39.)*.075+noise(p*728.)*.034+noise(p*vec2(2011,1311))*.025;
 return vec3(1.,.943,.83)*(.854+fleck+.053*gauss(length(p-vec2(.13,-.1)),.64));
}
float lines(vec2 q,float unit){
 vec2 a=abs(fract(q/unit+.5)-.5);
 return min(a.x,a.y)*unit;
}
vec3 specimen(vec2 p,float dt){
 float life=ramp(5.99,7.58,T);
 float sheet=ramp(6.43,7.24,T);
 vec2 ctr=mix(vec2(.189,.015),vec2(.262,-.014),life);
 float edge=.232;
 float fadePaper=S(9.59,10.15,T+.39*p.x-.14*p.y);
 vec2 focus=p-ctr;
 vec3 paperInk=vec3(.26,.167,.092);
 vec3 surface=vec3(0);
 float try1=ramp(7.74,8.498,T);
 float try2=ramp(8.765,9.274,T);
 vec2 normal=rot(-.461+try1*1.247+pi*try2)*vec2(1,0);
 float intercept=.15*try1;
 float signedDist=dot(focus,normal)-intercept;
 float lin=S(7.41,7.88,T);
 vec2 st=rot(-.048*(1.-life))*focus;
 float polar=length(st),angle=atan(st.y,st.x);
 vec3 paperColor=vellum(p);
 float grid=hairline(lines(st,edge*.125),.00028)*.119+hairline(lines(st,edge),.00066)*.20;
 float chart=(1.-S(.395,.458,polar));
 paperColor=mix(paperColor,paperInk,grid*chart);
 paperColor-=vec3(.15,.23,.28)*lin*chart*S(-.005,.003,signedDist)*.63;
 float outside=hairline(polar-.392,.0007)+hairline(polar-.411,.00082);
 float ticks=band(angle/tau,180.,.092)*S(.391,.394,polar)*(1.-S(.4,.402,polar));
 ticks+=band(angle/tau,36.,.039)*S(.384,.387,polar)*(1.-S(.406,.409,polar));
 float arch=outside*.47+ticks*.74;
 arch+=.49*band(angle/tau,12.,.016)*S(.371,.388,polar)*(1.-S(.408,.416,polar));
 paperColor=mix(paperColor,paperInk,clamp(arch,0.,1.));
 float ruler=hairline(signedDist,.0026)*lin*(1.-S(.381,.409,polar));
 paperColor=mix(paperColor,vec3(.779,.176,.041),ruler);
 paperColor=mix(paperColor,ink,lin*hairline(signedDist-.008,.0004)*chart*.71);
 float endDist=length(vec2(signedDist,abs(dot(focus,vec2(-normal.y,normal.x)))-sqrt(sq(.392)-sq(intercept))));
 paperColor=mix(paperColor,bronze,lin*gauss(endDist,.008));
 // The sheet develops outwards from the four sockets.
 float form=S(.02,.95,sheet*1.42-.16*abs(p.x)-.17*polar);
 if(form<1.){
   surface=mosaic(p,vec2(.172,.018),dt);
   surface*=1.-.56*S(5.89,6.94,T+focus.y*.45);
 }
 vec3 c=mix(surface,paperColor,form);
 float cool=ramp(10.04,11.57,T);
 vec3 winter=mix(vec3(.122,.098,.074),vec3(.035,.032,.032),cool);
 vec2 g=st*vec2(1.,1.+.23*cool);
 vec2 cell=round(g/(edge/8.));
 float snow=hash(cell);
 float cold=1.-S(10.02,11.69,T+st.x*1.22+.53*snow);
 float lampD=length(fract(g/(edge/8.)+.5)-.5);
 winter+=mix(bronze,ivory,.76)*(.26*gauss(lampD-.32,.048)+.077*gauss(lampD,.137))*cold*chart;
 winter+=bronze*(arch*.29+grid*.6)*(.97-.81*cool);
 winter+=ivory*(.058*fb(st*8.+.064*T)+.069*noise(st*488.))*gauss(polar,.48);
 float crystal=fb(4.*st+vec2(2.,.06*T));
 float flake=pow(abs(crystal-.5)*1.84,3.);
 winter+=vec3(.72,.78,.79)*flake*.35*S(10.02,10.95,T)*gauss(polar-.43,.28);
 winter+=dust(p,4.,1.55)*(.53+.39*cool);
 c=mix(c,winter,fadePaper);
 float darken=ramp(11.26,12.55,T);
 c=mix(c,vec3(.041,.037,.033)+.021*fb(p*7.)+dust(p,4.,.82)*.28,darken);
 for(int j=0;j<4;j++){
   float xx=(j==0||j==2)?-1.:1.,yy=j<2?-1.:1.;
   bool red=(xx==yy);
   float emerge=ramp(5.79+.037*j,6.74+.063*j,T);
   vec2 target=edge*vec2(xx,yy);
   vec2 pos=mix(lamp(j,dt),ctr+target,emerge)+sin(pi*emerge)*rot(.42)*vec2(.048*yy,-.097*xx);
   float dormant=S(10.04+.32*j,10.83+.32*j,T);
   float die=j==3?0.:dormant;
   float radius=mix(.009,.052,emerge)*(1.-.64*dormant)*(1.-.66*die);
   float od=length(p-pos);
   float visible=S(5.721+.047*j,5.937+.047*j,T)*(1.-die);
   float miss=0.;
   // A positive normal selects one amber corner. The other amber is misclassified.
   if(red)miss=try1*(1.-S(-.04,.04,dot(target,normal)-intercept))*(.41+.59*sq(cos(8.72*T)));
   miss*=1.-S(9.82,10.4,T);
   // The white pair keeps its identity in the negative. The metal collar
   // is inlaid with a single notch on amber and two on the porcelain pair.
   vec3 metal=red?vec3(1.2,.289,.062):ivory;
   float shade=gauss(length(p-pos-radius*vec2(.29,.39)),radius*1.31);
   c*=1.-.52*visible*shade;
   c*=1.-.38*visible*gauss(od-radius*.95,radius*.175);
   c=mix(c,porcelain(p-pos,radius,metal,dormant),visible*(1.-S(.98,1.02,od/radius)));
   vec2 dial=(p-pos)/radius;
   float da=atan(dial.x,-dial.y),edgeR=od/radius;
   float key=.5-.31*dial.x-.27*dial.y;
   float engrave=gauss(abs(da)-(red?0.:.107),.035);
   vec3 knurl=ink*.72+bronze*(.25+.58*key+.125*cos(86.*da));
   knurl+=ivory*gauss(edgeR-1.096,.020)*key;
   knurl*=1.-.88*engrave;
   c=mix(c,knurl,visible*emerge*S(.954,.978,edgeR)*(1.-S(1.113,1.143,edgeR)));
   c+=fire*visible*(dormant*.44+.18*(1.-emerge))*gauss(od,.068);
   c=mix(c,vec3(.758,.167,.032),hairline(od-.066-.004*miss,.0016)*miss);
   c+=fire*miss*gp(od-.073,.019)*.263;
 }
 return c;
}
// Orthographic intersection with a rotating saddle z = k*x*y. Solve for
// both roots so the near and far sheets survive the turn edge-on.
vec3 surface(vec2 p){
 float trans=ramp(12.624,13.456,T);
 float unfold=ramp(13.829,14.291,T);
 float tilt=trans*(1.-unfold);
 float th=1.304*tilt,cs=cos(th),sn=sin(th);
 float a=-.36*tilt+.14*tilt*S(13.27,14.1,T),ca=cos(a),sa=sin(a);
 float bend=.965*ramp(12.924,13.441,T)*(1.-unfold);
 vec2 q=(p-vec2(.262,-.014))/.232;
 vec3 c=vec3(.041,.037,.033)+.021*fb(p*7.)+dust(p,4.,.82)*.28;
 // Solve y' = cos(theta) v - sin(theta) k (u cos a + v sin a)(-u sin a + v cos a).
 float m=sn*bend;
 float A0=-m*sa*ca,B0=cs-m*cos(a*2.)*q.x,C0=m*sa*ca*q.x*q.x-q.y;
 float det=B0*B0-4.*A0*C0;
 float wave=1.91*S(12.46,12.97,T)+3.1*S(12.79,13.63,T);
 float env=S(12.009,12.526,T);
 for(int rr=0;rr<2;rr++){
   float v=abs(A0)>.00001?(-B0+(rr==0?-1.:1.)*sqrt(max(0.,det)))/(2.*A0):-C0/B0;
   vec2 st=rot(-a)*vec2(q.x,v);
   float extent=max(abs(st.x),abs(st.y));
   float ring=length(st-vec2(1.));
   float radius=wave-ring;
   vec2 fr=abs(fract(st*11.+.5)-.5);
   float mesh=(1.-S(.009,.05+min(.14,abs(fwidth(v))*.42),min(fr.x,fr.y)));

   if((rr==0&&abs(A0)<.00001)||det<=0.||extent>1.224)continue;
   float level=st.x*st.y;
   vec3 dye=mix(ivory,vec3(1.12,.379,.112),S(-.56,.62,level));
   float beam=.62*gauss(radius,.131);
   float w=env*(.08+.54*S(-.09,.58,radius)+beam);
   vec3 k=dye*(.083+.087*abs(level)+.088*beam)+dye*(mesh*.826+gauss(extent-1.207,.004)*.79+beam*.42);
   c=mix(c,k,clamp(w,0.,1.));
 }
 float gap=abs(q.y);
 float span=1.-S(1.51,1.76,abs(q.x));
 float cut=S(.31,.92,tilt)*span;
 float slab=abs(q.y+.029*q.x)-.088*tilt;
 c+=bronze*cut*(.084*(1.-S(-.015,.004,slab))+.42*gauss(slab,.008));
 c+=vec3(.93,.593,.384)*gauss(gap,.008)*cut;
 for(int j=0;j<4;j++){
   vec2 pt=vec2(j%2==0?-1.:1.,j<2?-1.:1.);
   vec2 r=rot(a)*pt;
   vec2 anchor=vec2(r.x,cs*r.y-sn*bend*pt.x*pt.y);
   float alive=j==3?1.:S(-.17,.04,wave-length(pt-1.));
   float dist=length(q-anchor);
   vec3 hue=pt.x==pt.y?vec3(1.44,.339,.062):ivory;
   float rad=.081+.044*tilt;
   c+=hue*alive*(.43*gauss(dist,.29)+.49*gauss(dist,.134));
   c=mix(c,porcelain(q-anchor,rad,hue,float(j==3)*(1.-trans)),alive*(1.-S(rad-.01,rad,dist)));
 }
 return c;
}
vec3 render(vec2 p){
 float f=ramp(11.59,12.411,T);
 if(f<=0.)return specimen(p,T-pulse.x-pulse.y*8.);
 vec3 c=surface(p);
 if(f<1.)c=mix(specimen(p,T-pulse.x-pulse.y*8.),c,f);
 if(T>14.018)c=mix(c,letter(p),ramp(14.02,14.332,T+.08*(p.x-.24)));
 return c;
}
