uniform vec3 vantage;
// The camera samples a displaced surface at each shutter time. Motion vectors are
// projected from the same world vertices twice, including the rotating impellers.
uniform sampler2D machine,travel,steam,atmosphere;
uniform float centre,optical,altitude;
uniform mat3 viewAxes;
vec3 district(vec2 p,float F){
 vec2 uv=p*vec2(.5625,-1.)+.5;
 vec2 v=textureLod(travel,uv,0.).rg;
 uv-=clamp(v,vec2(-.13),vec2(.13))*(F-centre);
 float defocus=4.6*S(16093.,16188.,F);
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
 float rise=S(15938.,16065.,F);
 float dist=raw.a;
 float h=altitude+dist*ray0.z;
 float range0=length(ray0.xy*dist);
 float sky=S(860.,1145.,dist);
 float ridge=S(208.,305.,range0);
 float farSky=S(280.,538.,range0);
 float haze=S(24.,120.,dist)*(1.-S(35.,70.,h));
 float bank=S(134.,263.,dist);
 float y0=dot(c,vec3(.26,.61,.13));
 float deck=S(15192.,15285.,F)*(1.-S(15825.,15915.,F));
 float ground=glow(h-3.,16.);
 vec3 steelAir=vec3(.073,.145,.246);
 vec3 lake=vec3(.203,.329,.457);
 vec3 pearl=vec3(.67,.747,.786);
 vec3 dawn=vec3(1.,.706,.387);
 vec3 whiteGold=vec3(1.,.868,.624);
 vec3 scene=(.97+.092*deck-.11*rise)*c;
 float fog0=.043*haze+.17*bank+.048*ground*haze+.086*air.a;
 scene=mix(scene,mix(steelAir,lake,.36+.51*bank),min(.81,fog0));

 vec3 ceiling=vec3(.031,.051,.086);
 c=mix(scene,ceiling,max(sky,ridge));
 vec4 mist=textureLod(steam,uv,0.);
 c=c*(1.-mist.a)+mist.rgb;
 c+=glow0*vec3(.88,.81,.74)*(.86-.49*bank)*(1.-.73*mist.a);
 c+=l*.033;
 // World-locked diffraction and a veil around the central lens only. No second
 // sun competes with the instrument. Neighbouring machinery masks the veil.
 if(F>15846.){
    vec3 toLight=vec3(0.,0.,37.7)-vantage;
    float d=length(toLight);
    vec3 projected=viewAxes*toLight;
    vec2 q=(p*vec2(1.,-1.)*projected.z/optical-projected.xy)/4.42;
    float r=length(q);
    float angle=atan(q.y,q.x);
    float inFront=S(.08,.68,projected.z/d);
    float depthGate=S(.57,.96,dist/d);
    float awake=S(15876.,15947.,F)*(1.-S(16125.,16191.,F));
    float power=awake*inFront;
    float star=pow(.5+.5*cos(32.*angle),9.)+.48*pow(.5+.5*cos(56.*angle),14.);
    float rays=star*glow(r-1.71,1.39)*S(1.12,1.86,r);
    float halo=.36*glow(r-1.,.23)+.16*glow(r-1.,1.27)+.066*glow(r,4.8);
    float column=glow(q.x,.149)*glow(q.y,4.6);
    float streak=glow(q.y,.046)*glow(q.x,2.65);
    vec3 veil=dawn*(halo+.21*rays)+whiteGold*(column*.27+.28*streak);
    veil+=whiteGold*.21*glow(r,.45);
    c+=power*veil*(.14+.86*depthGate);
    c+=power*depthGate*glow(r-1.5,4.6)*vec3(.162,.083,.039)*(.38+.62*sky);
 }
 // Pinpoint at the heart of the loom. Stop the flare on the near iris.
 if(F<15343.){
    vec3 source=vec3(0.,-22.75,29.15)-vantage;
    vec3 localRay=viewAxes*source;
    vec2 iris=(p*vec2(1.,-1.)*localRay.z/optical-localRay.xy);
    float r=length(iris);
    float live=(1.-S(15241.,15328.,F))*S(.67,.89,dist/length(source));
    vec3 gold=vec3(1.,.445,.118);
    vec3 corona=gold*(.066*glow(r,6.4)+.23*glow(r,1.22)+.69*glow(r,.41));
    corona+=vec3(1.,.92,.74)*1.34*glow(r,.156);
    corona+=gold*.39*glow(iris.y,.037)*glow(iris.x,3.2);
    c+=live*corona;
 }
 // Blonde metal, umber highlights and neutral charcoal. Let cool light
 // survive only on the darker steel under the wheel and in distant haze.
 float lum=dot(c,vec3(.27,.63,.10));
 float frost=S(.0,.136,c.b-c.r);
 float balance=.57-.36*S(15715.,15810.,F);
 vec3 umber=lum*vec3(1.14,.954,.786);
 c=mix(c,umber,.23+frost*balance);
 c+=vec3(.050,.021,.006)*S(.02,.22,lum);
 c*=vec3(1.058,.996,.931);
 float distant=S(44.,166.,dist)*S(15879.,16040.,F);
 c+=vec3(.012,.033,.072)*distant*(1.-S(.14,.58,lum));


 // Preserve quiet edges and deep blacks under the arcade.
 c*=1.043-.26*dot(p,p);
 float y=dot(c,vec3(.271,.613,.116));
 c*=.69+.31*S(.038,.31,y);
 return c;
}
