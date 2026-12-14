// Nine overlapping blades, turned retaining ring, camera coating and a small pupil.
vec3 iris5(vec2 p,float opening,float phase){
  float r=length(p), a=atan(p.y,p.x);
  float size=.019+.445*opening;
  float arg=(a+.486*opening+phase)/tau;
  float blades=9.;
  float index=floor(arg*blades);
  float angle=(index+.5)*tau/blades-.486*opening-phase;
  vec2 q=rot(-angle)*p;
  float layer=fract(arg*blades);
  float seam=sin(tau/blades*layer)*r;
  float bevel=gauss(seam,.0017)+.57*gauss(seam-.006,.00096);
  float light=pow(.5+.5*cos(angle+2.12),3.);
  vec3 metal=mix(vec3(.054,.045,.038),vec3(.233,.173,.119),light);
  metal*=.57+.54*layer+.086*noise(1729.*q);
  metal+=bronze*(.013*band(r+q.x*.34,455.,.151)+(.128+light*.385)*bevel);
  float lip=q.x-size;
  vec3 dark=vec3(.013,.011,.01)+fire*.061*gauss(r,.073);
  vec3 c=mix(dark,metal,S(-.0004,.0004,lip));
  c+=bronze*gauss(lip,.002)*(.237+.315*light);
  if(r>.357&&r<.445)c=brassRing(a,r-.363,p,.85,phase);
  if(r>.445)c=base(p)+bronze*.142*gauss(r-.452,.003);
  c+=bronze*(gauss(r-.342,.0017)+.31*gauss(r-.337,.0009));
  c+=fire*(gauss(r-.036,.0029)*.37+gauss(r,.016)*.46)*(1.-opening);
  return c;
}
