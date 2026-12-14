
// The shutter opens on the glint inside the historical Gemini wordmark.
uniform sampler2D hands,wordmark,sheets;
vec3 logotype(vec2 p){
 float bloom=ramp(61.956,62.394,T);
 float pull=ramp(62.248,62.994,T),dock=ramp(63.127,63.903,T);
 vec2 axis=vec2(.686555,.20159);
 float width=mix(.083+3.965*bloom,1.033,pull);
 width=mix(width,.526,dock);
 vec2 size=width*vec2(1.,127./344.);
 vec2 center=mix(vec2(0.,-.061)+(.5-axis)*size,vec2(0.,-.104),pull);
 center=mix(center,vec2(-.531,-.235),dock);
 vec2 uv=(p-center)/size+.5;
 float dist=length((uv-axis)*vec2(1.,127./344.));
 vec2 glint=abs((uv-axis)*vec2(1.,127./344.));
 float reveal=ramp(.565,.973,pull);
 float mask=1.-S(.076+.95*reveal,.079+1.02*reveal,glint.x+glint.y);
 mask*=step(.0,min(min(uv.x,1.-uv.x),min(uv.y,1.-uv.y)));
 vec4 sample1=texture(wordmark,uv);
 vec3 colour=sample1.rgb*sample1.a*mask;
 vec2 d=p-center-(axis-.5)*size;
 float sparkle=gauss(T-62.316,.223);
 colour+=vec3(.33,.641,1.12)*sparkle*(.72*gauss(d.y,.004)*gauss(d.x,.63)+.39*gauss(d.x,.016)*gauss(d.y,.47)+.4*gauss(length(d),.33));
 colour+=vec3(.31,.382,.796)*(.103*gauss(length(d),.133)+.054*gauss(length(p-center),.44))*(1.-dock*.634);
 colour+=ivory*gauss(dist,.017)*sparkle;
 return colour*bloom*(1.-ramp(66.916,67.613,T));
}
// Turned brass film transport, film edge numbers are rendered by the title pass.
vec3 sprocket(vec2 v,float ang){
  float r=length(v),a=atan(v.y,v.x);
  vec3 c=vec3(.045,.038,.031)+bronze*.045*max(.0,cos(a+2.3));
  if(r>.032&&r<.105)c+=brassRing(a+ang,r-.032,v,.36,ang);
  float thread=.0014*cos(38.*(a+ang));
  c+=bronze*(gauss(r-.108+thread,.0028)*.65+gauss(r-.027,.0019)*.786);
  c+=bronze*(.123+.241*gauss(a+2.451,.791))*(1.-S(.0,.025,r));
  c-=vec3(.132)*gauss((rot(ang)*v).y,.002)*gauss(r,.022);
  c*=1.-.667*S(.095,.115,r);
  return c;
}
vec3 negative5(vec2 p,vec3 bg){
  float entry=ramp(63.048,63.927,T);
  if(entry<=.0)return bg;
  float move1=ramp(64.329,64.527,T);
  float move2=ramp(65.048,65.243,T);
  float stop=ramp(66.787,67.33,T);
  float back=ramp(67.033,67.954,T);
  float news=ramp(69.81,70.387,T);
  float phase=move1+move2;
  float spin=phase+entry*1.43-.84*back;
  vec2 center=mix(vec2(.325,-.066),vec2(0.,-.183),back);
  center.x+=1.546*(1.-entry);
  center.y+=.08*sin(pi*entry)-.727*news;
  float turn=-.073*(1.-back)+.034*sin(pi*stop)+.22*(1.-entry)+.07*news;
  vec2 z=rot(turn)*(p-center);
  float height=mix(.579+.017*sin(3.61*T),.344,back)*(1.-.233*news);
  z/=height;
  z/=1.+.035*z.x*(1.-back);
  z.y+=.042*(z.x*z.x)*(.283-back)+.172*sin(2.*z.x+T*4.)*sin(pi*back);
  z.x*=1.-.041*sin(2.*z.y+T*5.)*sin(pi*back);
  float index=mix(phase,1.,back);
  float tx=z.x+1.064*index;
  float col=floor(tx/1.064+.5);
  vec2 q=vec2(tx-col*1.064,z.y);
  float y=abs(z.y);
  float a=abs(z.x);
  float film=rounded(vec2(z.x,z.y),vec2(.576+1.113*back,.639),.029);
  float jitter=noise(floor(p*vec2(1762.,1871.)));
  float shine=.16+.69*gauss(z.x+.718*cos(3.63*T),.377);
  vec3 metal=vec3(.078,.06,.04)+bronze*(.196+.316*shine);
  vec3 c=bg+bronze*.18*gauss(max(film,.0),.099)*entry;
  // The rails separate as the view changes from the demonstration to its inputs.
  if(film<.017&&film>.0)c=metal*(1.-.39*gauss(film-.008,.002));
  vec2 side=vec2(abs(z.x)-.553,abs(z.y)-.535);
  if(length(side)<.114&&side.x>-.108){
     c=mix(c,sprocket(side,spin*4.67),1.-back);
  }
  if(film>.0)return c;
  float perforation=rounded(vec2(mod(tx+.0665,.133)-.0665,y-.572),vec2(.039,.028),.009);
  float edge=rounded(q,vec2(.497,.497),.019);
  vec3 emulsion=vec3(.037,.028,.028)+.041*bronze*jitter;
  emulsion+=bronze*(.11*gauss(y-.613,.002)+.63*gauss(y-.635,.0024)+.27*gauss(y-.518,.00175));
  emulsion+=bronze*.37*gauss(perforation,.0034);
  emulsion+=bronze*.28*gauss(edge-.007,.00168);
  emulsion+=bronze*.089*gauss(fract(732.*tx)-.02,.007);
  if(perforation<.0)emulsion=mix(vec3(.025,.017,.014),bronze,.642*shine)*(1.-.794*gauss(perforation,.006));
  if(edge<=.0&&col>=0.&&col<3.){
     // Unmodified three-picture input, from the 6 December Google technical note.
     vec2 photo=q+.5;
     vec2 uv=vec2((col*520.+1.+498.*photo.x)/1540.,.002+.996*photo.y);
     vec3 art=textureLod(hands,uv,.165+.604*back).rgb;
     float bw=dot(art,vec3(.29,.58,.13));
     art=mix(art,vec3(bw)*vec3(1.056,.977,.857),.148+.34*stop);
     float hot=gauss(T-64.453,.067)+gauss(T-65.17,.067)+gauss(T-67.01,.061);
     art*=.987+.026*jitter+.154*hot-.217*dot(q,q);
     art*=1.-.47*gauss(edge,.009);
     emulsion=art+.134*bronze*gauss(q.x+.227*q.y+.567*cos(T*3.4),.051);
  }
  emulsion*=1.-.93*(1.-back)*S(.473,.563,a);
  c=mix(emulsion,c,S(-.06,.018,film));
  return c;
}
vec3 clipping(vec2 p,vec3 c){
 float in1=ramp(69.851,70.425,T);
 float out1=ramp(72.095,72.837,T);
 if(in1<=0.||out1>=1.)return c;
 float angle=.042+.146*(1.-in1)+.031*sin(3.17*T)-.817*out1;
 vec2 center=vec2(.011+.643*out1,-.071+1.071*(1.-in1)-.716*out1);
 vec2 z=rot(angle)*(p-center);
 z/=1.+.055*z.x;
 z.y+=.031*z.x*z.x+.104*sin(7.*z.x+T)*out1;
 float punch=gauss(T-70.542,.107);
 vec2 sz=vec2(1.362-.172*out1,.692-.4*out1)*(1.+.038*punch+.038*ramp(70.6,72.16,T));
 float edge=rounded(z,sz*.5,.004);
 edge+=.0025*(noise(z*832.)-.5);
 c*=1.-.751*gauss(max(.0,edge),.057);
 if(edge>.0)return c;
 vec2 uv=z/sz+.5;
 vec3 art=pixel(uv,.017);
 vec3 paper5=art*texturePaper(z*1.33);
 float ridge=abs(z.x+.021*sin(z.y*4.)-.296);
 paper5*=.981-.125*gauss(edge,.011)-.144*gauss(ridge,.007)+.076*gauss(ridge-.011,.009);
 return paper5*(1.-.057*cos(11.*z.x+1.273)+.067*sin(3.9*z.x+T*3.11));
}
vec3 render(vec2 p){
 float expand=ramp(61.968,62.592,T);
 float page=ramp(70.946,71.69,T);
 vec3 c=base(p);
 if(T<67.614)c+=logotype(p);
 if(T<62.61){
    vec2 q=(p+vec2(.0,.061))/(.884+.92*expand);
    c=mix(iris5(q,expand,.16+.36*expand),c,expand);
 }
 if(T>63.04&&T<70.428)c=negative5(p,c);
 c+=bronze*.143*gauss(T-67.23,.093)*gauss(p.y+.04,.21);
 if(page>.0)c=mix(c,texture(sheets,vec2(.5+.5625*p.x,.5-p.y)).rgb,page);
 if(T>69.85)c=clipping(p,c);
 return c;
}
