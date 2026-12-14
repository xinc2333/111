
// Camera test. Tungsten backlight and engraved enamel.
float radial(vec2 q){return atan(q.y,q.x)/tau;}
float etching(float d,float w){return 1.-S(w,w+max(.00038,.68*fwidth(d)),abs(d));}
vec3 night(vec2 p){
 float d=length((p-vec2(.23,-.08))*vec2(1.,1.26));
 vec3 c=ink+.012+vec3(.099,.076,.054)*(.33+.67*fb(p*3.+T*.031))*gauss(d,.618);
 return c+dust(p,8.,.48)*.46;
}
vec3 copper(vec2 p){
 float brushed=noise(p*vec2(103.,1866.))*.18+noise(p*1462.)*.071;
 return bronze*(.33+brushed+.54*gauss(p.x+.14*p.y+.21,.37)+.44*gauss(p.x-.3*p.y-.4,.17));
}
vec3 parchment(vec2 p){
 float f=fb(p*21.);
 float fibre=.064*noise(p*vec2(361.,1528.)+f)+.052*noise(p*vec2(1880.,145.)+f);
 return ivory*(.79+.116*f+fibre+.094*gauss(p.x-.09,.72)-.1*dot(p,p));
}
vec3 lamp(vec2 q,vec3 hue,float light){
 float d=length(q),a=atan(q.y,q.x);
 float s=pow(max(0.,cos(a+2.29)),5.);
 vec3 c=ink*(1.62-.47*q.y)+bronze*(.06+.84*s)*gauss(d-.91,.075);
 c+=hue*light*(.48+.57*gauss(d,.56)+.25*gauss(d-.63,.044))*(1.-S(.59,.77,d));
 c+=ivory*(gauss(length(q+vec2(.31,.36)),.091)+.39*s*gauss(d-.61,.064));
 return c;
}
vec3 pane(vec2 p){
 vec2 v=p-vec2(.234,-.038);
 float zoom=ramp(175.676,176.59,T);
 vec3 c=night(p);
 vec2 q=v*(20.8-11.7*zoom);
 vec2 id=round(q),local=q-id;
 float rnd=hash(id+19.);
 float init=ramp(174.52,175.84,T-.41*rnd);
 float d=rounded(local,vec2(.463),.057);
 float n=length(v);
 float g=init*(1.-S(.41,.64,n));
 float pulse=.46+.5*cos(T*3.81+31.*rnd);
 float radiance=(.116+.58*pulse)*S(.34,.83,rnd);
 vec3 circuit=ink+.023+bronze*(.23+.23*noise(q*25.))*gauss(d,.009);
 if(length(local)<.285)circuit=lamp(local/.285,mix(bronze,fire,step(.66,rnd)),radiance);
 circuit+=bronze*radiance*.163*gauss(length(local),.5);
 return mix(c,circuit,g);
}
