// The camera samples a displaced surface at each shutter time. Motion vectors are
// projected from the same world vertices twice, including the rotating impellers.
uniform sampler2D machine,travel,steam,atmosphere;
uniform float centre,optical,altitude;
uniform mat3 viewAxes;
vec3 district(vec2 p,float F){
 vec2 uv=p*vec2(.5625,-1.)+.5;
 vec2 v=textureLod(travel,uv,0.).rg;
 uv-=clamp(v,vec2(-.13),vec2(.13))*(F-centre);
 float defocus=0.;
 #ifdef THROUGH_GATE
 // Pull focus from the nearby arc to the lattice as the outer rim crosses the lens.
 defocus=1.84*(1.-S(15064.,15077.,F));
 #endif
 vec4 raw=textureLod(machine,uv,defocus);
 vec3 s=textureLod(machine,uv,2.1).rgb;
 vec3 m=textureLod(machine,uv,4.4).rgb;
 vec3 l=textureLod(machine,uv,6.8).rgb;
 vec3 glow0=max(s-.51,vec3(0.))*.34+max(m-.263,vec3(0.))*.416+max(l-.17,vec3(0.))*.36;
 vec3 c=raw.rgb;
 vec4 air=textureLod(atmosphere,uv,0.);
 vec3 ray0=normalize(vec3(p.x,-p.y,optical)*viewAxes);
 // Register atmosphere against world distance and altitude, never screen Y.
 float rise=S(15924.,16047.,F);
 float dist=raw.a;
 float h=altitude+dist*ray0.z;
 float range0=length(ray0.xy*dist);
 float local=exp(-max(0.,h)*.051);
 float focalDistance=mix(33.,149.,rise);
 float behind=S(.58,1.65,dist/focalDistance);
 float farSky=S(279.,540.,range0);
 float sky=S(860.,1140.,dist);
 float mountain=S(194.,302.,range0);
 vec3 sunlight=normalize(vec3(-.206,.978,.142));
 float radial=distance(ray0,sunlight);
 float silver=glow(ray0.z-.12,.26);
 float forward=glow(radial,.59);
 vec3 dust=vec3(1.,.284,.043);
 vec3 flameSky=vec3(1.,.439,.096);
 vec3 apricot=vec3(1.,.639,.242);
 // Let small work lights remain warm white against darker copper skin.
 float luma=dot(c,vec3(.26,.61,.13));
 vec3 warm=c*vec3(1.24,.67,.41);
 warm=mix(warm,vec3(1.22,.373,.066)*luma,.21);
 // Reduce chroma under the workshop roofs and preserve luminous copper edges.
 float carbon=(1.-S(.095,.414,luma))*(1.-S(36.,123.,dist));
 warm=mix(warm,luma*vec3(1.13,.887,.749),.59*carbon);
 float beacon=S(.54,1.16,luma);
 c=mix(warm,c*vec3(1.15,.913,.741),beacon);
 // The deck light meter opens up as the lens dives below the tower line.
 float deck=S(15188.,15276.,F)*(1.-S(15847.,15957.,F));
 float slant=S(.01,.83,-ray0.z);
 vec3 scene=(.88-.26*rise+.21*deck+.17*deck*slant)*c;
 float reach=S(6.,39.,dist)*(1.-S(42.,126.,dist));
 scene+=vec3(1.,.378,.107)*(.031+.047*slant)*reach*deck;
 float fog0=(.036*behind+.15*local*behind+.19*air.a)*(.51+.51*forward);
 float scaleDistance=mix(55.,190.,rise);
 float plain=S(.6,1.5,dist/scaleDistance)*rise;
 float bank=S(1.04,1.66,dist/scaleDistance)*rise;
 // Layered banks above the cooling basin obscure the lower part of
 // background towers, leaving the observation deck silhouetted.
 float density=clamp(fog0+.235*plain+.53*bank,0.,.85);
 vec3 airlight=mix(dust,flameSky,forward*.74);
 float south=S(.26,.91,-ray0.y);
 float islands=S(48.,134.,dist)*(1.-S(203.,269.,dist))*south;
 float lamina=glow(h-3.8,.8+dist*.048);
 float cityAir=.069+.24*lamina+.14*air.a;
 scene=mix(scene,dust*(.64+.16*lamina),islands*cityAir);
 scene=mix(scene,airlight*(.53+.39*forward+.17*air.a),density);

 vec3 ridge=mix(vec3(.12,.037,.019),dust,.21+.51*farSky);
 ridge+=dust*(.15*forward+.51*luma+.19*air.a);
 ridge=mix(ridge,flameSky,clamp((farSky*.49+.29*sunlight.z)*forward,.0,.68));
 scene=mix(scene,ridge,mountain*(1.-rise*.61*(1.-bank)));
 vec3 aether=mix(vec3(.37,.074,.028),vec3(.964,.264,.031),S(.215,.768,air.r));
 aether=mix(aether,flameSky*1.22,S(.68,1.112,air.r));
 aether+=vec3(1.,.432,.08)*(.187*silver+.12*forward);
 aether=mix(aether,apricot*1.09,glow(radial,.22)*.54);
 aether+=apricot*(.091*glow(radial,.088)+.126*glow(radial,.049));
 aether+=apricot*(1.-S(.019,.053,radial))*.342;
 c=mix(scene,aether,sky);
 vec4 mist=textureLod(steam,uv,0.);
 vec3 smoke=mist.rgb/max(mist.a,.0001);
 vec3 cloud=smoke*vec3(1.06,.951,.837);
 c=mix(c,cloud,mist.a*.904);
 c+=glow0*vec3(1.12,.701,.51)*(1.-.73*mist.a)*(1.-.6*bank);
 // Airborne dust scatters the low sun over the ridge and lens.
 c+=vec3(1.,.408,.096)*(.183*glow(radial,.33)+.056*glow(radial,.64))*(behind*.985+.015);
 c+=.047*l;
 c*=1.-.19*rise*(1.-S(.38,.94,dist/scaleDistance))*(1.-S(.12,.44,luma));
 c*=1.086-.32*dot(p,p);
 // Gently toe the floor to preserve silhouette separation.
 float y=dot(c,vec3(.271,.613,.116));
 c*=.651+.351*S(.067,.37,y);
 return c;
}
