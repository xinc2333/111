
// A 16 by 16 convolution study. The ink and its samples share an analytic hand.
float seg(vec2 p,vec2 a,vec2 b){
 vec2 x=p-a,v=b-a;
 return length(x-v*clamp(dot(x,v)/dot(v,v),0.,1.));
}
float seven(vec2 p){
 p.x+=.022*sin(6.*p.y)+.065*p.y;
 float lw=.051+.013*cos(11.*p.x+4.*p.y);
 return min(min(seg(p,vec2(-.34,-.382),vec2(.315,-.411)),
                seg(p,vec2(.315,-.411),vec2(-.176,.429))),seg(p,vec2(-.135,.008),vec2(.177,-.005)))-lw;
}
float trace(vec2 p,float lw){
 return 1.-S(lw,lw+max(.00048,fwidth(p.x)),abs(p.x));
}
vec3 letter(vec2 p){
 float elapsed=T-14.155;
 float track=ramp(.081,.856,elapsed);
 vec2 loc=vec2(.276,-.02);
 vec2 q=rot(.095-.073*track)*(p-loc);
 q/=1.+.113*q.y;
 vec2 k=q/(.61+.147*track);
 float rough=noise(k*vec2(1128,549));
 vec3 red=vec3(.768,.194,.061);
 vec3 sheet=vec3(.997,.953,.84)*(.86+.057*fb(p*16.)+.074*rough+.052*gauss(p.x-.43,.6));
 float sd=rounded(q,vec2(.412,.406),.015);
 float frame=gauss(sd,.0017)+gauss(sd+.008,.0009);
 float ring=length(q-vec2(.384,-.226));
 float stamp=gauss(ring-.164,.0028)+gauss(ring-.132,.0014);
 stamp+=band(q.y+.019*sin(q.x*18.),38.,.056)*S(.401,.56,q.x)*(1.-S(.08,.11,abs(q.y+.222)));
 sheet=mix(sheet,red,clamp(.56*frame+.32*stamp,0.,.95)*(.48+.59*rough));
 vec2 tile=k*16.;
 vec2 id=floor(tile);
 float glyph=seven(k);
 float inkValue=1.-S(-.003,.003,glyph+.003*rough);
 float test=S(.016,.29,elapsed);
 float readout=(1.-S(.751,1.17,elapsed))*test;
 vec2 pos=(id+.5)/16.;
 float result=1.-S(-.031,.037,seven(pos));
 vec3 c=mix(sheet,ink,.94*inkValue);
 if(max(abs(k.x),abs(k.y))<.5){
  float cut=max(abs(fract(tile).x-.5),abs(fract(tile).y-.5));
  vec3 pix=mix(sheet*.96,red,result*(.74+.25*rough));
  pix=mix(pix,vec3(.49,.32,.2),.46*S(.469,.484,cut));
  c=mix(c,pix,readout*S(-.13,.07,track*1.32-.37-k.y));
  float win=rounded(k-vec2(-.125,mix(-.42,.43,track)),vec2(.092),.005);
  c=mix(c,red,gauss(win,.003)*readout);
  c+=vec3(.148,.046,.012)*gauss(win,.056)*readout;
 }
 float stripe=gauss(k.y+.57-1.12*track,.009)*readout*(1.-S(.45,.62,abs(k.x)));
 c+=bronze*stripe;
 // Pair adjacent samples into the squares of the next board.
 vec2 cell=k*8.;
 float sqr=mod(floor(cell.x)+floor(cell.y),2.);
 float develop=ramp(.83,1.436,elapsed+.11*k.y);
 if(max(abs(k.x),abs(k.y))<.50)c=mix(c,ivory*(.175+.64*sqr),develop*.93);
 return c;
}
