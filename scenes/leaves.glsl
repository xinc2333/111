
// The brass latch's empty slot becomes a leaf of laid paper. The upper leaf
// curls about a moving cylinder, with different illumination on the reverse.
vec3 pageStack(vec2 p){
 vec3 stock=texturePaper(p);
 vec3 c=stock*(.82+.126*gauss(p.x+.477,.643));
 vec2 q=p-vec2(.312,-.039);
 float running=ramp(47.621,48.475,T);
 float turn=ramp(46.217,46.86,T+.147*q.y);
 float edge=.448-.954*turn;
 vec2 curl=vec2(q.x-edge,q.y);
 for(int i=6;i>=0;i--){
    float j=float(i);
    vec2 z=rot((.004+.0043*running)*j)*(q-vec2(-.008*j,.007*j));
    float d=rounded(z,vec2(.383,.391),.002);
    c*=1.-.153*gauss(max(.0,d),.005+.009*j);
    if(d<0.){
      float ruling=gauss(abs(z.x)-.354,.00084)+gauss(abs(z.y)-.365,.00074);
      float hole=length(vec2(z.x+.362,abs(fract((z.y+.034)*6.)-.5)/6.));
      float margin=gauss(z.x+.347,.00086);
      float floorLine=gauss(z.y-.336,.0007)+gauss(z.y+.34,.00086);
      vec2 gl=vec2(abs(z.x)-.34,abs(z.y)-.354);
      float floret=scratch(abs(gl.x)+abs(gl.y)-.007,.00045);
      float light=.973-.027*j+.028*cos(4.*q.x+T);
      c=stock*light-.284*bronze*(ruling+floorLine*.77+.84*floret);
      c-=vec3(.072,.196,.172)*margin;
      float textureGrain=noise(p*2140.);
      c+=ivory*(textureGrain-.5)*.056;
      if(i==0){
         c*=1.-.16*gauss(d,.005);
         c*=1.-.27*gauss(curl.x+.041,.044)*sin(turn*pi);
         float roll=gauss(curl.x-.033,.056);
         c=mix(c,stock*(1.09-.62*gauss(curl.x,.015)),roll);
         float draft=S(.0,.053,curl.x);
         float crossHatch=max(scratch(fract(q.x*32.+.5)-.5,.005),scratch(fract(q.y*32.+.5)-.5,.005));
         c-=vec3(.08,.047,.023)*draft*(1.-running)*crossHatch;
         if(draft<.99){
            vec2 xy=z-vec2(.0,-.003);
            float r=length(xy),a=atan(xy.y,xy.x)/tau;
            float lock=gauss(r-.258,.00087)+gauss(r-.267,.00133)+gauss(r-.276,.00061);
            float beam=gauss(r-.213,.00087)+.53*gauss(r-.181,.0006);
            float arc=band(a+.002,120.,.09)*gauss(r-.248,.009);
            float grey=scratch(r-.235,.0002);
            c-=bronze*(1.-draft)*(.386*lock+.23*beam+.66*arc+.22*grey);
         }
      }
    }
 }
 c=mix(c,stock*.964,.968*S(.319,.389,p.y));
 float shade=gauss(p.x+.164,.029)*.13+gauss(p.x+.157,.004)*.052;
 c*=1.-shade;
 c+=ivory*gauss(p.x+.198,.02)*.052;
 return c;
}
vec3 afterhours(vec2 p){
 float n=fb(p*4.51+.084*T);
 vec3 c=base(p)*.73+bronze*n*.104*gauss(p.y,.327);
 vec2 q=p-vec2(.024,.031);
 q.y*=1.98;
 q=rot(.647)*q;
 vec2 grid=fract(q*4.4+.5)-.5;
 float lane=gauss(grid.x,.039)+gauss(grid.y,.039);
 c+=bronze*.093*lane*gauss(length(p),.613);
 return c;
}
vec3 render(vec2 p){
 if(T>=49.943)return afterhours(p);
 float open=ramp(44.328,44.942,T);
 float d=rounded(p-vec2(.051*(1.-open),.018),vec2(.608+.542*open,.049+.674*open),.025);
 vec3 c=base(p);
 vec3 leaf=pageStack(p);
 vec2 u=p-vec2(.291,-.026);
 float shut=ramp(49.203,49.871,T-.174*p.y+.063*p.x);
 if(T>49.124){
    vec3 night=afterhours(p);
    float edge=.941-1.976*shut-p.x;
    float crop=S(-.032,.006,edge);
    leaf=mix(night,leaf*(1.-.54*gauss(edge,.028)+.14*gauss(edge-.042,.034)),crop);
 }
 float grey=S(.001,.262,open);
 float shade=gauss(d,.026);
 c=mix(c,leaf,S(-.002,.006,-d)*grey);
 c+=ivory*shade*.16*grey*(1.-open);
 return c;
}
