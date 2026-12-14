
// Camera test. An astronomical plate dissolves into an etched stream function.
// Advection around a pair of soft vortex cores rolls the same lines into spirals.
vec2 displace(vec2 z,vec2 core,float w,float sigma){
 vec2 d=z-core;
 float r2=dot(d,d);
 float a=w*(1.-exp(-r2/sigma))/max(.00001,r2);
 return core+rot(a)*d;
}
vec3 studyPlate(vec2 p){
 vec2 z=p-vec2(.234,-.038);
 float a=atan(z.y,z.x),r=length(z);
 float u=ramp(178.864,181.514,T);
 vec3 c=night(p);
 float glow=gauss(z.x,.398);
 c+=bronze*glow*(.053+.1*fb(p*5.+T*.021));
 float ticks=band(a/tau+.006*T,360.,.068)*gauss(r-.372,.005)
      +band(a/tau+.006*T,36.,.094)*gauss(r-.368,.012);
 float chart=gauss(r-.354,.00065)+gauss(r-.393,.0009)+gauss(r-.398,.00045)+ticks;
 vec2 k=abs(fract(z*11.+.5)-.5);
 chart+=.18*(gauss(k.x,.006)+gauss(k.y,.006))*(1.-S(.33,.36,r));
 c+=bronze*chart*.42;
 c+=fire*u*(.56*gauss(z.x,.00057)+.119*gauss(z.x,.018)+.06*gauss(z.x,.14));
 return c;
}
vec3 forced(vec2 p){
 float dt=T-182.02;
 float rise=ramp(182.,183.47,T);
 float press=ramp(185.84,188.04,T);
 vec2 z=p-vec2(.234,-.038);
 z=rot(-.213*dt)*z/(.87+.52*rise+.44*press);
 vec2 q=z;
 float vel=.023+.0191*dt;
 float r=length(z);
 q=displace(q,vec2(.133,.018),vel,.013);
 q=displace(q,vec2(-.116,.017),-.84*vel,.009);
 q=displace(q,vec2(.003,-.007),.146*vel,.00174);
 float seed=fb(q*6.+vec2(0,dt*.029));
 float v=q.y+seed*.032+.041*sin(11.*q.x+dt*.56);
 float contour=v*85.;
 float fineness=min(1.,.174/max(.001,fwidth(contour)));
 float strand=pow(.49+.49*cos(contour*tau),12.)*fineness;
 float silk=pow(.49+.49*cos(contour*tau*.25),15.)*min(1.,4.*fineness);
 float glint=.4+.6*noise(q*vec2(42.,192.)-vec2(.74*dt,0.));
 vec3 c=night(p);
 vec3 color=mix(vec3(.89,.701,.426),fire,S(-.074,.093,v));
 vec3 dye=color*((.046+seed*.16)*glint+(.64*strand+.51*silk)*glint);
 dye+=ivory*pow(.5+.5*cos(v*44.-.7*dt),12.)*(.093+.52*strand);
 dye+=fire*(.53+.46*seed)*gauss(v,.014)*(.4+glint);
 float field=gauss(r,.306);
 float mask=S(-.326,.015,p.x);
 return c+dye*field*mask;
}
vec3 floorPlan(vec2 p){
 float m=ramp(192.422,193.94,T);
 vec2 z=p-vec2(.235,-.039);
 vec3 c=night(p);
 float r=length(z);
 c+=bronze*(.087+.04*noise(z*800.))*gauss(r,.463);
 vec2 tile=abs(fract(z*25.+.5)-.5);
 c+=bronze*.11*gauss(min(tile.x,tile.y),.019)*gauss(r,.514)*(1.-m);
 c+=fire*.32*gauss(z.x,.181)*gauss(z.y+.061,.208)*m;
 return c;
}
vec3 render(vec2 p){
 if(T<177.46)return mix(pane(p),studyPlate(p),ramp(176.581,177.232,T-.25*length(p-vec2(.234,-.038))));
 if(T<182.05)return studyPlate(p);
 if(T<182.99)return mix(studyPlate(p),forced(p),ramp(182.056,182.64,T-.57*length(p-vec2(.234,-.038))));
 if(T<187.348)return forced(p);
 if(T<188.692)return mix(forced(p),floorPlan(p),ramp(187.462,188.448,T+.3*p.y));
 return floorPlan(p);
}
