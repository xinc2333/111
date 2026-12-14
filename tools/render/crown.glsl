// City optics
uniform sampler2D punctum;
float sourceD(vec2 pos){
 vec2 st=(pos-vec2(2606.,2240.))/vec2(34.,78.);
 return (.5-textureLod(punctum,clamp(st,vec2(.001),vec2(.999)),.82).r)*38.+85.*length(max(abs(st-.5)-.49,0.));
}
vec3 mind15(vec2 p,float f){
 float easeout=1.-S(16220.,16362.,f);
 vec2 pos=vec2(2626.48,2285.)+rot(-.086*easeout)*p*(98.+12.*easeout);
 vec2 fibreUV=pos*.142;
 float whorl=noise(fibreUV*1.71)+noise(fibreUV*6.12)-1.;
 float grain=.49+.29*whorl+.24*(noise(fibreUV*vec2(13.,54.))-.5);
 float mask=textureLod(paper,(pos+.12*whorl)/pageSize,.08+3.41*S(.16,.71,abs(p.x))).r;
 float arc=sourceD(pos);
 float paper0=S(-.197,.201,arc-.197*whorl);
 mask=mix(mask,paper0,1.-S(12.8,16.1,abs(pos.x-2626.)));
 float dp=length(pos-dotPx);
 // Lift the point off the original sheet as a single travelling ember.
 float depart=S(16373.,16403.,f);
 mask=mix(mask,1.,depart*(1.-S(6.2,8.9,dp)));
 float light=.082+.913*glow(p.y+.079*p.x+.014,.485)*glow(p.x+.027,.577);
 light*=.918+.041*noise(pos*.024)+.029*noise(pos*.063);
 vec3 page=mix(vec3(.069,.059,.049)+.047*grain,vec3(.962,.897,.792)*(.841+.184*grain),mask);
 vec3 spot=vec3(.36,.158,.054)*glow(dp,5.7)+vec3(.517,.137,.039)*glow(dp,2.98);
 vec3 warm=(page+spot*(1.-depart))*light;
 warm+=bone*glow(p.x+.23,.109)*.043;
 return warm;
}

// A second exposure of the same journal. All words on the paper, including
// the first sentence, come straight from the page texture used in the prologue.
vec3 fromArchive(vec2 p,float f){
 float move=S(16165.,16228.,f);
 float settle=S(16186.,16222.,f);
 float push=S(16264.,16362.,f);
 float logZoom=2.55*push;
 float zoom=exp(logZoom);
 // The centre of the glass never crosses the type as the focus settles.
 vec2 centre=mix(vec2(1.37,-.127),vec2(.154,.021),move);
 vec2 axis=vec2(.154,.021);
 vec2 anchor=mix(vec2(1588.,1816.),vec2(2258.,2283.5),move);
 float radius=.456;
 float angle=mix(.109,.074,move)*(1.-push);
 float scan=mix(2054.,1918.,move);
 vec2 target=vec2(2626.48,2285.);
 vec2 hit=rot(-angle)*(target-anchor)/(scan*.642);
 vec2 low=hit;
 for(int j=0;j<6;j++)
   low=hit*(1.+(rot(angle)*low).y*.122)/(1.-.09*min(1.,sq(length(low)/radius)));
 low.y/=1.042;
 vec2 aim=centre+low;
 vec2 w=aim+(p-aim*(1.-S(16267.,16341.,f)))/zoom;
 vec2 z=(w-centre)*vec2(1.,1.042);
 float d=length(z)-radius;
 float a=atan(z.y,z.x);
 float outside=S(-.006,.004,d);
 vec2 local=rot(angle)*z;
 vec2 plane=rot(angle)*((w-axis)*vec2(1.,1.042));
 vec2 pos=anchor+scan*mix(local*.642*(1.-.09*min(1.,sq(length(z)/radius)))/(1.+local.y*.122)+
            rot(angle)*(centre-axis),plane/(1.+plane.y*.122),outside);
 // Close up on raw paper fibres with a continuous handoff to the macro lens.
 float registration=S(16306.,16352.,f);
 vec2 finalPos=target+rot(-.086*(1.-S(16220.,16362.,f)))*p*(98.+12.*(1.-S(16220.,16362.,f)));
 pos=mix(pos,finalPos,registration);
 vec2 fibreUV=pos*.142;
 float whorl=noise(fibreUV*1.71)+noise(fibreUV*6.12)-1.;
 float blur=.12+2.96*S(.052,.37,abs(local.y-.002))*settle*(1.-push)
            +outside*(.41+1.74*move)+.38*glow(f-16190.,8.);
 float aperture=S(16269.,16319.,f);
 float shoulder=length((pos-target)*vec2(.83,1.27));
 blur+=aperture*3.6*S(39.,207.-124.*aperture,shoulder);
 // As the scanner grain grows visible, let the depth of field fall off
 // either side of the punctuation, including the adjoining k and quote.
 float macro=S(16278.,16313.,f);
 float column=abs(pos.x-target.x);
 blur+=macro*2.35*S(12.8,22.,column)*(1.-S(2.,3.7,blur));
 float glyph=textureLod(paper,(pos+whorl*.12*push)/pageSize,blur).r;
 // Same scan-derived ink boundary and fibre offsets as the locked plate.
 // Resolve the actual outline before a raster pixel reaches two pixels.
 if(macro>0. && column<16.5 && abs(pos.y-target.y)<38.){
   float focus=mix(.81,.20,S(16283.,16338.,f));
   float contour=S(-focus,focus,sourceD(pos)-.197*whorl);
   glyph=mix(glyph,contour,macro*(1.-S(12.8,16.1,column))*
             (1.-S(31.,38.,abs(pos.y-target.y))));
 }
 float grain=.33*fb(fibreUV*.41)+.24*noise(fibreUV*2.7)+.43*noise(fibreUV*vec2(6.,11.));
 float slant=.017+plane.y+plane.x*.184;
 float light=.087+.889*gauss(slant,.424)*gauss(w.x-.204,.817);
 light*=.91+.082*noise(pos*.011)+.032*noise(pos*.031);
 vec3 page=mix(ink+.067*grain,vec3(1.012,.929,.787)*(.902+.182*grain),glyph);
 float shadow=1.-.89*gp(length(z-vec2(.044,.092))-radius-.052,.063);
 vec3 c=page*light*mix(1.04,mix(1.,.44*shadow,move),outside);
 float reflection=pow(max(0.,cos(a+2.21)),9.);
 if(d<0.){
   c+=ivory*(.163*reflection*gp(d+.019,.018)+.091*gp(d,.032));
   c+=br*.126*gauss(local.y-.41*local.x+.298-.002*(f-16204.),.059);
   c*=1.-.42*gp(d,.008);
 }else if(d<.073)c=brassRing(a,d,z,1.,.012);
 c+=orange*glow(length(pos-dotPx),5.21)*.31*S(16243.,16306.,f);
 // Follow the question mark with the same moving pool of light as the opening.
 float falloff=length((p-aim*(1.-S(16267.,16341.,f)))*vec2(.92,1.31));
 c*=mix(1.,.17+.83*glow(falloff,.638),aperture);
 return c;
}
// One empty message field, built from the contour of the paper. There is
// no final sender, identity label, pre-filled answer or new line of type.
vec3 lastInput(vec2 p,float f){
 // The camera is already retreating a fraction when the music ends.
 // Its lift feeds the folding edge without a hold or a reset in velocity.
 float timed=sat((f-16339.)/148.);
 float shrink=timed*timed*timed*(10.+timed*(6.*timed-15.));
 vec2 px=p*1080.;
 float swing=sin(pi*shrink);
 vec2 ext=mix(vec2(978.,546.),vec2(518.,62.),shrink);
 ext.x+=43.*swing;
 float r=mix(14.,62.,S(.0,.88,shrink))+22.*swing;
 float d=rounded(px,ext,r);
 vec3 desk=vec3(.034,.030,.026)+br*(.019+.033*swing)*glow(d,93.);
 vec3 fill=vec3(.082,.071,.061)+br*.011*glow(px.y+44.,48.);
 float inkOut=S(16367.,16470.,f);
 float scale=ext.y/546.;
 float roll=.043*swing;
 vec2 centre=vec2(22.,-17.)*swing;
 vec2 reduced=rot(-roll)*(px-centre)/(1080.*scale);
 vec3 glass=mix(mind15(reduced,f),fill,inkOut);
 float line=(1.-S(.36,1.37,abs(d)))*S(16372.,16455.,f);
 vec3 c=mix(desk,glass,1.-S(-1.,1.,d));
 c=mix(c,br*.82+bone*.12,line);
 // Track the actual punctuation through the reduction of the page.
 // A single point leaves the print, then draws the send control.
 float u=S(16392.,16474.,f);
 float easeout=1.-S(16220.,16362.,f);
 vec2 start=centre+rot(roll+.086*easeout)*vec2(0.,24.57)*(1080.*scale/(98.+12.*easeout));
 vec2 hub=mix(start,vec2(455.,0.),u)+vec2(6.,-30.)*sin(pi*u);
 float light=S(16362.,16403.,f);
 float radius=mix(43.*scale,37.6,u)-14.*sin(pi*u);
 vec2 b=px-hub;
 float rad=length(b);
 vec3 bead=mix(vec3(.23,.075,.031),vec3(.92,.508,.191),S(16365.,16457.,f));
 float heat=sin(pi*light)+sin(pi*u);
 bead+=orange*.39*heat*glow(rad,radius*.81);
 c+=orange*(.10*light+.19*heat)*glow(rad,radius*1.84)*(.11+heat);
 c=mix(c,bead,light*(1.-S(radius-1.,radius+.7,rad)));
 float live=S(16436.,16477.,f);
 float caret=.26+.74*(.5+.5*cos((f-16489.)*.154));
 vec2 a=px-vec2(-ext.x+61.,0.);
 c+=live*caret*(orange*rule(a.x,1.38)*rule(a.y,21.*live)+br*.12*glow(a.x,11.)*glow(a.y,29.));
 float shaft=rule(b.x,2.)*rule(b.y,16.);
 float head=rule(abs(b.x)-b.y-15.,2.62)*(1.-S(13.,15.,abs(b.x)))*step(-16.5,b.y);
 c=mix(c,desk,max(shaft,head)*S(16456.,16478.,f));
 return c;
}
vec3 render(vec2 p){
 float F=frame();
 if(F>=16362.)return lastInput(p,F);
 if(F<=16140.)return district(p,F);
 vec3 page=fromArchive(p,F);
 if(F>16333.)return mix(page,lastInput(p,F),S(16333.,16362.,F));
 if(F>=16194.)return page;
 float read=S(16140.,16194.,F);
 vec3 city=district(p,F);
 // The ochre pool of light rolling over the paper subsumes the skyline.
 float window=glow(length((p-vec2(.13,.04))*vec2(.88,1.)),.56);
 float u=read+(.67*window-.35)*4.*read*(1.-read);
 return mix(city,page,clamp(u,.0,1.));
}
