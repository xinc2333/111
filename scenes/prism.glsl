vec3 prism(vec2 p){
 float bloom=ramp(61.963,62.43,T);
 float slide=ramp(62.421,63.046,T);
 vec2 pin=mix(vec2(0.,-.061),vec2(-.742,-.097),slide);
 vec2 q=(p-pin)/mix(.012+.309*bloom,.055,slide);
 q=rot(-1.173*(1.-bloom)+.45*sin(pi*slide))*q;
 vec2 s=abs(q);
 float d=1.-length(vec2(1.)-min(s,1.));
 d=max(d,max(s.x,s.y)-1.);
 float v=atan(q.y,q.x);
 float r=length(q);
 float facet=abs(cos(2.*v+.137*(T-62.5)));
 vec3 steel=mix(vec3(.158,.424,1.24),vec3(.679,.858,1.183),S(-.764,.697,-q.x-q.y));
 steel=mix(steel,vec3(.891,.356,.188),S(.49,.98,-q.x-q.y));
 float spec=gauss(q.y-.71*q.x+.43*cos(T*3.),.136);
 float plane=.861+.16*facet+.163*q.y+.34*spec;
 vec3 c=steel*plane*(1.-S(.0,.011,d));
 c+=vec3(.49,.715,1.06)*gauss(d,.035)*1.175;
 c+=vec3(.248,.472,.887)*(.26*gauss(d,.117)+.206*gauss(r,.83));
 c+=ivory*(.873*gauss(r,.173)+.13*gauss(d+.041,.012));
 float glare=gauss(T-62.238,.189);
 c+=vec3(.272,.542,1.118)*glare*gauss(q.y,.024)*gauss(q.x,2.3);
 return c*bloom;
}
vec3 drawingBoard(vec2 p){
 float push=ramp(62.512,63.131,T);
 vec2 o=vec2(.307+1.178*(1.-push),-.072);
 vec2 z=p-o;
 vec3 c=base(p);
 for(int i=3;i>=0;i--){
    float j=float(i);
    vec2 q=rot(-.024+.016*j+.019*sin(T*1.336)+.411*(1.-push))*(z-vec2(.006*j,.006*j));
    q/=1.+q.x*.042;
    float edge=rounded(q,vec2(.466,.362),.006);
    c*=1.-.481*gauss(max(edge,.0),.018);
    if(edge<.0){
       vec3 stock=texturePaper(p)*(.994-.077*j);
       c=stock*(1.-.19*gauss(edge,.008));
       if(i==0){
          vec2 uv=q/vec2(1.212,.721)+.5;
          vec3 art=pixel(uv,.197);
          c*=art;
          c-=bronze*.21*gauss(edge+.019,.00092);
          c+=ivory*.062*gauss(q.x+.46,.006);
       }
    }
 }
 return c;
}
vec3 render(vec2 p){
 float blast=ramp(61.973,62.525,T);
 vec3 c=drawingBoard(p);
 if(T<62.641){
    vec2 q=(p+vec2(0.,.061))/(.884+.92*blast);
    vec3 lens=iris5(q,blast,.16+.36*blast);
    c=mix(lens,c,blast);
    c+=vec3(.42,.601,1.)*gauss(T-62.207,.11)*gauss(length(q),.441)*1.06;
 }
 return c+prism(p);
}
