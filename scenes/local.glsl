// The cafe's doorway resolves into a trio of ribbed brass doors.
vec3 archiveDoor(vec2 p,float j,float op){
  float w=.128;
  vec2 q=p-vec2(.296*j,0.);
  q.y*=1.+.048*abs(j);
  vec2 halfSize=vec2(w,.301);
  float d=rounded(q,halfSize,.008);
  float opening=ramp(58.029,58.801,T-.086*abs(j));
  vec3 c=vec3(.0);
  if(d>.046)return c;
  float pillar=gauss(d,.0016)+gauss(d-.008,.00084)+gauss(d+.007,.0014)+.48*gauss(d+.017,.001);
  float rib=gauss(d-.012,.006)*(.24+.22*band(d,318.,.14));
  float beam=gauss(q.x-.41*q.y-.139*sin(T*2.01),.082);
  float activity=gauss(T-58.297,.18)*(1.-abs(j)*.71);
  float glow=.251+.53*beam+activity;
  float h=.115*opening;
  float grain=noise(q*vec2(1174,2500));
  float gap=abs(q.x)-h;
  vec3 amber=vec3(1.31,1.017,.588);
  if(d<.0){
    c=vec3(.042,.037,.034)+bronze*.092*grain;
    vec2 tile=vec2(gap+.003,q.y+.298)*vec2(121.,94.);
    vec2 block=abs(fract(tile)-.5);
    float weight=hash(floor(tile)+j);
    float squares=1.-S(.26,.42,max(block.x,block.y));
    float stripe=gauss(mod(q.y+.221,.086),.002);
    float cartouche=rounded(q,vec2(.114,.071),.006);
    float power=.11+.48*weight+.196*sin(floor(tile.y)*.157+3.4*T);
    float shadow=gauss(block.x-.315,.051)+gauss(block.y-.306,.06);
    float cut=gauss(fract(tile.y)-.746,.063)*(1.-S(.247,.37,block.x));
    c+=bronze*(.29+.52*beam)*(power*squares+.154*stripe+.186*cut);
    c*=1.-.21*shadow;
    c*=1.-.56*gauss(cartouche-.005,.007)*(1.-opening);
    c=mix(c,vec3(.09,.054,.028)+bronze*(.061*grain+.094*beam),.96*(1.-S(.0,.008,cartouche))*(1.-opening));
    c+=bronze*gauss(cartouche,.0019)*(.261+.561*beam)*(1.-opening);
    c+=bronze*.317*gauss(gap,.001);
    float slit=1.-S(-.002,.001,gap);
    float rr=1.-S(.07,.28,abs(q.y));
    c=mix(c,amber*(.22+rr*.75+.071*weight),slit)*(.99-.34*abs(j)*opening);
    c+=fire*gauss(gap,.029)*(.071+.672*activity);
    c*=1.-.6*gauss(d,.022);
  }
  float bevel=.129*gauss(d-.005,.005)+.17*gauss(d+.006,.005);
  c+=bronze*((pillar+rib)*glow*1.31+bevel*(.32+.51*grain));
  c+=ivory*(.38*gauss(d+.003,.0006)+.097*gauss(d+.01,.0011))*(.356+beam);
  c+=fire*gauss(d,.014)*activity;
  return c*op;
}
vec3 hangar(vec2 p){
 float enter=ramp(55.927,56.865,T);
 float turn=ramp(56.264,57.497,T);
 float collapse=ramp(58.389,59.16,T);
 vec2 q=p-vec2(.241*enter,-.079*enter);
 float axis=mix(.838+2.54*ramp(55.407,55.918,T),1.,enter);
 q/=axis;
 q.y/=1.-.092*(1.-turn)*q.x;
 q/=1.-.063*(1.-turn)*q.y;
 vec3 c=base(p);
 c+=bronze*gauss(q.y-.318,.055)*.177*gauss(q.x,.481);
 float footprint=gauss(q.y-.334,.004)+.55*gauss(q.y-.351,.00086);
 c+=bronze*.37*footprint*gauss(q.x,.506);
 for(int j=-1;j<=1;j++){
    c+=archiveDoor(q,float(j),1.);
 }
 c+=dust(p,136.,.783)*.74;
 c+=fire*.18*gauss(T-58.485,.136)*gauss(length(q),.431);
 c+=bronze*gauss(q.x,.116)*gauss(q.y,.451)*(.213*(1.-enter));
 return c*(1.-.823*(1.-enter)*S(.248,.391,p.y));
}
vec3 notebook(vec2 p){
 float reveal=ramp(58.553,59.217,T);
 float move=ramp(59.156,61.489,T);
 float approach=ramp(61.172,61.593,T);
 vec2 centre=vec2(.228-.034*move,-.107);
 vec2 q=p-centre*(1.-approach);
 float size=mix(.659+.066*move,2.72,approach)*(.382+.618*reveal);
 q.y-=(.242+.416*(2.72-.725))*approach;
 q/=size;
 vec3 bg=base(p);
 vec2 s=q;
 s/=1.-(.122-.094*move)*s.x+.036*s.y;
 float body=rounded(s,vec2(.831,.436),.034);
 float edge=rounded(s,vec2(.797,.395),.009);
 float wave=gauss(s.x-.23*s.y-.61*sin(T*2.05),.25);
 vec3 c=bg;
 if(body<0.){
    float lip=gauss(body+.006,.0032)+.45*gauss(body+.011,.0009);
    c=ink+bronze*(.025*noise(568.*s)+lip*(.44+.43*wave));
    c+=bronze*.12*gauss(edge,.0033);
    if(edge<.0)c=pixel(s/vec2(1.608,.9045)+.5,.0)+ivory*.032*wave;
    float r=length(s-vec2(0.,-.416));
    c=mix(c,vec3(.011),1.-S(.01,.011,r));
    c+=bronze*.449*gauss(r-.009,.0017);
    c+=fire*.84*gauss(r,.0045);
 }
 // Perspective rows of the fold-out keyboard.
 float h=(q.y-.422+.023*q.x)/.176;
 if(h>=.0&&h<=1.){
    float x=q.x/(1.+.154*h);
    if(abs(x)<.829){
       vec2 key=vec2(x*10.4+step(.34,h)*.381,h*8.);
       float m=rounded(fract(key)-.5,vec2(.459,.414),.089);
       float metal=.113+.041*wave+.04*noise(1324.*q);
       c=bronze*metal*(1.-.43*h);
       if(abs(x)<.756&&h<.683&&h>.091)c+=bronze*(.372*gauss(m,.079)-.059*step(m,.0));
       if(h>.675&&abs(x)<.226)c+=bronze*.066;
       c+=bronze*gauss(h-.976,.037)*(.44+.45*wave);
    }
 }
 return c;
}
vec3 render(vec2 p){
 if(T<58.554)return hangar(p);
 float closing=ramp(61.172,61.593,T);
 if(T>61.596)return iris5((p+vec2(0.,.061))/.884,.0,.16);
 vec3 c=notebook(p);
 if(T<59.235)c=mix(hangar(p),c,ramp(58.565,59.123,T));
 if(closing>.0){
   vec2 pin=mix(vec2(.196,-.409),vec2(0.,-.061),closing);
   float rad=length(p-pin);
   float cover=1.-S(.013+1.085*closing,.027+1.085*closing,rad);
   c=mix(c,iris5((p-pin)/(.026+.858*closing),.0,.16),cover);
 }
 return c;
}
