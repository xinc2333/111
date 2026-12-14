uniform sampler2D hamlet;
vec3 neighborhood(vec2 p){
 vec2 pos=vec2(p.x*.5625+.5,.5-p.y);
 vec4 raw=textureLod(hamlet,pos,0.);
 float focus=smoothstep(52.77,55.46,T);
 float blur=raw.a< -14.? .51:smoothstep(1.,12.-9.5*focus,abs(raw.a));
 vec3 c=textureLod(hamlet,pos,blur*2.6).rgb;
 c+=textureLod(hamlet,pos,4.).rgb*.063;
 float mask=1.-.94*(1.-ramp(53.97,55.628,T))*(1.-S(-.443,-.072,p.x));
 mask*=1.-.94*S(.229,.397,p.y);
 c=mix(base(p),c,mask);
 c+=dust(p,115.,1.)*.46;
 if(T>55.309){
    float through=raw.a< -14.?ramp(55.31,55.768,T):ramp(55.793,55.831,T);
    if(through>.0)c=mix(c,hangar(p),through);
 }
 return c;
}
float heart(vec2 p){
 p.y=-p.y+.562;p.x=abs(p.x);
 if(p.x+p.y>1.)return length(p-vec2(.25,.75))-.35355339;
 return sqrt(min(dot(p-vec2(0.,1.),p-vec2(0.,1.)),dot(p-.5*max(p.x+p.y,0.),p-.5*max(p.x+p.y,0.))))*sign(p.x-p.y);
}
vec3 render(vec2 p){
 vec3 c=neighborhood(p);
 if(T>51.71)return c;
 float rise=ramp(50.171,50.978,T);
 float sweep=ramp(50.528,51.035,T);
 vec2 pin=vec2(.362,.065);
 float away=ramp(50.909,51.674,T);
 vec2 center=mix(pin,vec2(.0,-.014),rise);
 center=mix(center,vec2(.217,-.124),away);
 float scale=.081+.26*ramp(50.154,50.647,T)+1.53*sweep;
 scale=mix(scale,.005,away);
 vec2 q=rot(.256*sin(pi*rise)-.242*sin(pi*away))*(p-center)/scale;
 q.y+=.042*q.x*q.x*sin(pi*rise);
 if(T<51.05){
    vec3 chat=groupchat(p);
    float peel=ramp(50.63,51.031,T);
    c=mix(chat,c,peel);
 }
 float d=rounded(q,vec2(.834,.547),.026);
 float show=ramp(50.141,50.478,T)*(1.-ramp(51.467,51.69,T));
 vec3 sheet=texturePaper(q*.382);
 float fold=abs(q.x)*.77+q.y-.11;
 float back=abs(q.x)*.79-q.y-.137;
 float n=noise(q*1129.);
 float cut=abs(q.x)-.789;
 sheet*=.99-.074*gauss(d,.03)+.024*n;
 sheet-=bronze*(.34*gauss(d+.032,.0018)+.21*gauss(d+.046,.0012));
 sheet*=1.-.43*gauss(fold-.023,.046)*step(.0,fold);
 sheet-=vec3(.25,.24,.22)*gauss(fold,.003);
 sheet+=ivory*.082*gauss(fold+.012,.022);
 sheet-=vec3(.21,.19,.156)*gauss(back,.004)*step(.0,fold);
 sheet*=1.-.167*gauss(back-.038,.067)*step(.0,fold)*step(.0,back);
 float r=length(q);
 float seal=1.-S(.157,.162,r+.002*sin(32.*atan(q.y,q.x)));
 vec3 red=vec3(.783,.075,.054);
 vec3 wax=red*(.87+.082*n-.31*q.y+.45*gauss(r-.146,.006)-.36*gauss(r-.121,.006));
 wax+=bronze*.44*gauss(r-.144,.004)*gauss(q.x+.079,.044);
 sheet=mix(sheet*.62,sheet,S(.145,.189,r));
 sheet=mix(sheet,wax,seal);
 c*=1.-.59*gauss(max(0.,d),.071)*show;
 c=mix(c,sheet,show*(1.-S(-.001,.002,d)));
 float amount=ramp(50.092,50.207,T)*(1.-ramp(51.364,51.611,T));
 float h=heart(q/vec2(.139,.147));
 return mix(c,mix(red,ivory,S(.0,.72,show)),amount*(1.-S(-.012,.012,h)));
}
