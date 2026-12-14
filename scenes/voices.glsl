// Lock both the caret and the mark to the two coordinates in the previous shot.
// The title is outside the opening aperture; it is drawn on the same layer.
vec3 unfold(vec2 p,vec3 bg){
    float g=S(27.111,27.992,T);
    vec2 q=p-vec2(0.,mix(.03055556,-.067,g));
    vec2 halfSize=mix(vec2(.524074,.05787),vec2(.804,.3715),g);
    float d=rounded(q,halfSize,mix(.0352,.011,g));
    vec3 screen=pixel(q/vec2(1.608,.9045)+.5,0.);
    float spec=gauss(q.x-.34*q.y-.59*sin(1.775*T),.208);
    float lip=rounded(q,halfSize+.019*g,.034-.011*g);
    vec3 rim=ink+bronze*(.111+.21*spec+.68*gauss(lip+.002,.0019)+.24*gauss(d-.003,.0011));
    vec3 c=mix(bg,rim,g*(1.-S(-.0005,.0005,lip)));
    float mark=(1.-S(.091,.136,abs(q.y+.228)))*(1.-S(.302,.34,abs(q.x)))*(1.-S(.78,.85,g));
    c=mix(c,screen,1.-S(-.0008,.0008,d));
    if(mark>.001){
        float weight=S(.34,.72,max(screen.r,screen.b));
        c=mix(c,max(c,screen),mark*weight);
    }
    if(g>.936)return mix(c,display(p,1.,0.,0.,vec2(0.,-.067),1.,false,bg),ramp(.936,1.,g));
    return c;
}
vec3 seats(vec2 p,vec3 bg){
    float grid=ramp(31.348,31.968,T);
    float fly=ramp(31.699,32.854,T);
    float shape=ramp(32.251,32.832,T);
    float portrait=ramp(31.75,32.237,T);
    // Keep the near rows readable until they pass behind the frosted glass.
    // Most of the acceleration belongs to the much dimmer distant crowd.
    float number=1.+3.38*grid+13.*fly*fly+125.*pow(fly,6.);
    vec2 stepSize=mix(vec2(1.649,.797),vec2(1.,1.035),portrait);
    vec2 offset=mix(vec2(0.,-.067),vec2(.0,-.064),fly);
    vec2 q=p-offset;
    vec2 ua=mix(vec2(0.),vec2(-.2697,-.304),portrait*(1.-fly));
    vec2 tile=(q*number-ua)/stepSize;
    vec2 id=round(tile);
    vec2 f=tile-id;
    vec2 cp=offset+(stepSize*id+ua)/number;
    float rand=hash(id+vec2(102.,4.));
    float tint=hash(id*vec2(7.,11.));
    float edge=rounded(f,vec2(.48),.036);
    float mask=1.-S(-.002,.001,edge);
    float glow=gauss(edge,.004);
    vec2 coord=f*stepSize/vec2(1.608,.9045)+.5;
    vec3 chat=pixel(coord,clamp(log2(number),0.,4.));
    if(T>32.243)chat=ink;
    vec3 c=mix(bg,chat*(1.-.22*grid*rand),mask);
    c+=bronze*glow*.23;
    float boundary=1.-S(.278,.405,p.y);
    if(portrait<.0001)return mix(bg,c,boundary);
    vec2 face=f;
    float scale=.408+.592*ramp(31.888,32.546,T);
    face/=scale;
    float h=length((face-vec2(0.,-.19))*vec2(1.,.936))-.157;
    float body=max(length((face-vec2(0.,.311))*vec2(.814,1.))-.249,face.y-.331);
    float aa=mix(.017,.057,fly);
    float person=1.-S(-aa,aa,min(h,body));
    float tag=rounded(face,vec2(.441),.097);
    vec3 cloth=mix(vec3(.531,.38,.647),vec3(.036,.619,.511),rand);
    if(tint>.57)cloth=mix(vec3(.928,.263,.069),bronze,rand);
    float distanceFog=ramp(31.944,32.343,T);
    float grazing=.5+.5*cos(5.22*face.x+1.94*face.y+.84*rand);
    vec3 ceramic=mix(cloth,.126*bronze+.17*cloth,.39+.6*distanceFog);
    vec3 avatar=mix(bg,ceramic*(.75+.42*grazing),1.-S(-aa,aa,tag));
    avatar=mix(avatar,ivory*(.98-.45*distanceFog),person);
    avatar+=bronze*(.074+.066*grazing)*gauss(tag,.018);
    float ground=distanceFog*(.793-.32*gauss(length(q),.215));
    float streak=gauss(.84*q.x-.41*q.y-3.96*(T-32.288),.212);
    avatar=mix(avatar,bg+bronze*(.039+.147*streak)+ceramic*.207,ground);
    avatar+=ivory*.238*streak*person*ground;
    vec3 luminous=mix(vec3(1.25,.319,.08),vec3(1.21,.85,.44),tint);
    luminous=mix(luminous,ivory,S(.56,.938,rand));
    float digit=0.;
    if(T>=32.25){
       digit=textureLod(panel,vec2(cp.x*.5625+.5,.5-cp.y),1.58).r;
    }
    float wind=gauss(cp.x-1.09*(T-33.307),.168);
    float dur=.152+.13*rand+.08*cos(T*5.39+rand*61.);
    vec3 letter=luminous*(.44+.81*person)*(.86+.198*rand+.57*wind);
    vec3 crowd=mix(bg+luminous*person*dur*.19,letter,S(.045,.871,digit));
    c=mix(c,mix(avatar,crowd,shape),portrait);
    float border=1.-.86*shape*S(.143,.265,abs(q.y));
    return mix(bg,c,boundary*border);
}
vec3 render(vec2 p){
   vec3 bg=mix(city(p),base(p),ramp(31.386,32.421,T));
   if(T<27.993)return unfold(p,bg);
   if(T>=31.532){
       return seats(p,bg);
   }
   float tilt=ramp(27.994,28.71,T);
   float dolly=ramp(28.213,29.067,T);
   float action=ramp(29.041,29.82,T);
   float meet=ramp(29.344,31.051,T);
   float home=ramp(30.901,31.401,T);
   float z=1.+(.319*dolly+.556*meet)*(1.-home);
   vec2 loc=vec2(.0,-.067)+vec2(.151*dolly+.106*meet,-.154*dolly+.491*action+.043*meet)*(1.-home);
   float angle=(.039+.024*sin((T-27.048)*1.13))*tilt;
   vec3 c=display(p,z,.034*tilt*(1.-home),angle*(1.-home),loc,1.,false,bg);
   if(T>31.31)c=mix(c,seats(p,bg),ramp(31.325,31.514,T));
   return c;
}
