// A fan of illuminated page edges. Work in unprojected book coordinates.
// The spine opens on the downbeat. Individual signatures catch the raking light.
vec3 signatures(vec2 p){
 float enter=ramp(43.875,44.442,T);
 float unfurl=S(44.329,45.514,T);
 float move=S(46.113,47.087,T);
 vec2 z=p-vec2(.368*move,-.064);
 z/=1.+.274*(1.-unfurl)*z.x+.143*z.y;
 z.y*=1.0+.71*(1.-unfurl);
 z=rot(.104*cos(.88*T)+.411*(1.-unfurl))*z;
 float r=length(z);
 float a=atan(z.y,z.x)/tau+.5;
 float theta=a-.065*log(.079+r)+.301*(1.-unfurl)-.031*(T-44.);
 float radiance=0.;
 vec3 c=base(p);
 for(int i=2;i>=0;i--){
   float k=float(i);
   float page=(theta+.091*k+.023*k*r+.014*k*T)*144.;
   float id=floor(page);
   float n=hash(vec2(mod(id,144.),k));
   float dogear=fract(page);
   float edge=gauss(dogear-.156,.091);
   float front=.44+.277*unfurl-.096*k+.018*cos(id*tau/12.)+.033*n-.133*dogear;
   float lit=.326+.674*pow(.5+.5*cos((id/144.)*tau*5.+1.276*T),6.);
   float xi=r-front;
   float body=S(-.284,-.04,xi)*(1.-S(-.002,.002,xi));
   float ribs=band(r+dogear*.021,176.,.229);
   float ridge=.24*gauss(xi,.002)+.095*gauss(xi+.022,.001)+.079*gauss(xi+.029,.001);
   vec3 stock=mix(vec3(.76,.228,.072),bronze,n*n);
   float roll=pow(max(0.,cos(1.31*dogear)),2.);
   float shine=gauss(xi+.085,.042)*(.196+.704*ribs);
   float sweep=gauss(r-.88*enter,.112);
   vec3 fiber=stock*(.24+.755*n)*lit*(.71*roll+.217*shine+edge+.086*ribs);
   fiber+=fire*(.15+.24*roll)*sweep;
   c=mix(c,fiber,body*.806);
   c+=bronze*ridge*lit;
   radiance+=ridge;
 }
 float halo=gauss(r-.62,.173);
 float flash=gauss(T-44.747,.182);
 float streak=.048*gauss(r-.845*enter,.152);
 c+=fire*(.134*halo+.056*radiance+streak+.29*flash*gauss(r,.38));
 c+=dust(p+z*.16,48.,1.31)*1.9;
 return mix(base(p),c,enter*(1.-.88*move)*(1.-S(.25,.428,p.y)));
}
// The source is the very same 1950 printed page as in the opening.
// The brass reader targets the right half of the first sentence, in scan pixels.
vec3 loupe(vec3 scene,vec2 p,float zoom){
 vec2 q=p-vec2(.365,-.079);
 float span=.415*zoom;
 float radius=.079*zoom;
 float d=rounded(q,vec2(span,radius),.041*zoom);
 float glass=1.-S(-.0003,.0003,d);
 float velvet=gauss(max(d,.0),.031);
 scene*=1.-.48*zoom*velvet;
 float glint=gauss(q.x-.2*q.y-.37*sin((T-48.74)*1.844),.048);
 float small=1.-S(.001,.029,abs(d));
 float l=.484+.27*sin(14.*q.x+57.*q.y)+.108*noise(q*1750.)+.47*glint;
 float rail=gauss(d,.0022)+.319*gauss(d-.005,.0007)+.166*gauss(d-.011,.0016);
 scene+=bronze*l*rail*zoom;
 if(glass>0.){
   vec2 v=q/zoom;
   float rim=gauss(d,.008);
   vec2 source=vec2(2255.,2285.)+v*(1147.+84.*rim);
   float printValue=textureLod(paper,source/pageSize,.079+1.46*rim).r;
   // Isolate a single quoted line, leaving the original glyphs intact.
   float line=S(1801.,1819.,source.x)*(1.-S(35.,45.,abs(source.y-2284.)));
   printValue=mix(1.,printValue,line);
   float underline=1.-S(-.024,.0,v.x+.43-.893*ramp(48.182,49.127,T));
   float under=gauss(v.y-.041,.00109)*underline*(1.-S(.372,.391,abs(v.x)));
   vec3 magnified=texturePaper(p)*(.12+.921*printValue);
   magnified=mix(magnified,vec3(.918,.231,.036),under);
   magnified*=1.-.42*rim;
   magnified+=ivory*(.112*glint+.068*small);
   float beatEnd=ramp(49.094,50.122,T);
   vec2 focus=v-(dotPx-vec2(2255.,2285.))/1147.;
   float hole=length(focus);
   float glimmer=gauss(hole-.089*(1.-beatEnd)-.010,.0011);
   magnified-=vec3(.21,.49,.49)*sin(beatEnd*pi)*glimmer;
   magnified=mix(magnified,fire,S(.32,.91,beatEnd)*gauss(hole,.0063));
   scene=mix(scene,magnified,glass*zoom);
 }
 return scene;
}
vec3 document(vec3 c, vec2 p,float open){
 vec2 pivot=vec2(.351+.036*(T-48.)*.16,-.053);
 vec2 l=p-pivot;
 vec3 stock=texturePaper(p);
 float zoom=ramp(47.564,48.464,T);
 float outer=0.;
 for(int i=9;i>=0;i--){
    float j=float(i);
    float stage=ramp(46.132+.041*(9.-j),47.321+.012*(9.-j),T);
    vec2 q=l-vec2(1.21*(1.-stage)+j*.007,.173*(1.-stage)-.0017*j);
    q=rot(.518*(1.-stage)+.072-.061*zoom+.0065*j+.014*sin(T-.26*j))*q;
    q/=1.+.23*(1.-stage)*q.x+.08*q.y;
    float curl=.106*(1.-stage)*cos(6.*q.y+j*.064);
    q.x+=curl;
    float d=rounded(q,vec2(.311,.398),.002);
    c*=1.-.33*gauss(max(.0,d),.019);
    if(d<.0){
       vec2 article=(q/vec2(.622,.915)+vec2(.5,.495));
       float line=gauss(q.x+.298,.001);
       float roll=1.-.24*gauss(q.x+.311,.029)+.09*gauss(q.x+.261,.023);
       float highlight=ramp(47.091,47.813,T);
       float y=article.y*pageSize.y-2284.;
       float x=article.x*pageSize.x-2254.;
       float read=ramp(-20.,20.,440.+x)*(1.-S(-70.,1.,x+500.-991.*highlight))*(1.-S(40.,48.,abs(y)));
       float fog=.25+1.4*zoom+.99*S(.124,.361,abs(q.y));
       float articleInk=textureLod(paper,article,fog).r;
       vec3 tone=mix(stock,vec3(1.14,.596,.19),read*.88);
       c=tone*(.93+.04*cos(q.x*11.))*(.224+.776*articleInk)*roll*(1.-.067*j);
       c*=1.-.113*line-.298*gauss(d,.003);
       c+=bronze*.271*gauss(d,.0013);
       c*=1.-.487*zoom;
    }
 }
 if(zoom>.001)c=loupe(c,p,zoom);
 return c;
}
vec3 render(vec2 p){
 float move=S(46.113,47.087,T);
 vec3 c=signatures(p);
 if(T>46.117)c=document(c,p,move);
 return c;
}
