
// Terrestrial night seen at a grazing angle. The lit coastlines are procedural.
vec3 horizon(vec2 p,vec3 back,float k){
  vec2 v=p-vec2(0.,1.957+.66*(1.-k));
  float h=length(v)-1.931;
  float rim=gauss(h,.0025)+.35*gauss(h,.015)+.108*gauss(h,.094);
  if(h<0.){
    vec2 uv=vec2(atan(v.x,-v.y)*2.8-.053*(T-59.),sqrt(-h))*1.82;
    float z=noise(uv*3.1)+noise(uv*7.3)*.42+noise(uv*21.7)*.32;
    float coast=gauss(z-.844,.146)+.23;
    vec2 loc=uv*170.;
    float pop=pow(hash(floor(loc)),3.)*coast*noise(uv*41.);
    float tile=gauss(length(fract(loc)-.5),.25);
    float city=pop*(.13+tile*2.7)+coast*.057*noise(uv*91.);
    vec3 grid=bronze*.193*(band(uv.x,6.,.008)+band(uv.y,6.,.008));
    back=mix(back,base(p)*.47+grid+vec3(1.56,.718,.229)*city+vec3(.019,.023,.035)*z,k);
  }
  return back+bronze*(.46+.54*gauss(p.x,.52))*rim*k;
}
vec3 render(vec2 p){
  if(T<58.753)return hangar(p);
  vec2 ctr=vec2(0.,-.061);
  if(T>=61.435)return iris5((p-ctr)/.884,.0,.16);
  float recede=ramp(58.753,59.985,T);
  float closeUp=ramp(60.938,61.435,T);
  float scale=mix(1.,.401,recede)*(1.-.968*closeUp);
  vec2 pin=mix(mix(vec2(.241,-.079),vec2(.0,-.241),recede),ctr,closeUp);
  vec2 q=p-pin;
  vec3 c=base(p)+dust(p,136.,.783)*.74;
  if(closeUp<.98 && max(abs(q.x),abs(q.y))<scale*1.19)
    c=mix(c,hangar(q/scale+vec2(.241,-.079)),(1.-S(.746,1.186,length(q/scale)))*(.999-.7*closeUp));
  float strobe=gauss(T-60.626,.084);
  c+=fire*(.157+strobe*.38)*gauss(length(q),.24);
  c+=bronze*(.183+.614*strobe)*gauss(q.y,.006)*gauss(q.x,.407);
  c=horizon(p,c,recede*(1.-.912*S(.281,.389,p.y))*(1.-ramp(60.997,61.424,T)));
  if(closeUp>0.){
    float spread=ramp(61.023,61.435,T);
    vec2 lens=q/(.027+.857*spread);
    // The horizon falls away behind the retaining ring. Keep the room
    // visible all the way up to its real bevel, without a circular wipe.
    float mask=1.-S(.446,.465,length(lens));
    vec3 iris=iris5(lens,.41*(1.-spread),.16-.785*(1.-spread));
    c=mix(c,iris,max(mask,ramp(.68,1.,spread)));
    c+=bronze*gauss(abs(q.x)+.023*abs(q.y),.006)*gauss(q.y,.103)*sin(3.14159*closeUp);
  }
  return c;
}
