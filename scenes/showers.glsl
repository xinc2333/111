
// Millimetre-scale disturbance in the film plane, evaluated before perspective.
uniform float song;
uniform sampler2D tween;
uniform float phase;
float jet(float x,float w){return exp(-x*x/(w*w));}
float streak(vec2 px,float clock,float scale){
    vec2 p=px/scale;
    p.x+=.071*p.y;
    p.y-=clock*1277.;
    vec2 tile=vec2(47.,178.);
    vec2 id=floor(p/tile);
    vec2 q=mod(p,tile)-(vec2(rand(id),rand(id.yx+17.))*.84+.08)*tile;
    float r=rand(id+33.);
    return jet(q.x,.77)*jet(q.y,(7.5+7.*r))*S(.36,.97,r);
}
vec2 splash(vec2 p,vec2 origin,float age,float power,out float light){
   light=0.;
   if(age<.0||age>1.47)return vec2(0.);
   vec2 v=(p-origin)*vec2(1.,4.777);
   float radius=length(v);
   vec2 dir=v/max(.1,radius);
   float a=atan(v.y,v.x);
   float r=power*(22.+264.*pow(age,.779));
   float crest=radius-r+pow(age,.264)*3.6*sin(a*17.+.84);
   float fall=S(.0,.046,age)*(1.-S(.24,1.396,age));
   float ripple=jet(crest,.17*r+13.)+.46*jet(crest+.38*r,.141*r);
   float phaseR=.284*crest-4.87*age;
   float normal=sin(phaseR)*ripple;
   float fres=pow(max(.0,normal),3.);
   light=(.171*fres+.92*jet(crest,2.8)+.39*jet(crest+23.,2.7))*fall;
   light*=.61+.41*sin(a*6.35+1.1)+.19*sin(19.6*a+age*.86);
   float tip=rand(floor(vec2(a*19.,origin.y)));
   float crown=jet(radius-(.729+tip*.31)*r,1.8)*pow(tip,2.)*S(.0,.058,age)*(1.-S(.08,.31,age));
   light+=1.16*crown;
   return vec2(dir.x*.007,dir.y*.016)*fall*normal*power;
}
vec3 crossing(vec2 uv,float stock){
    vec2 p=uv*vec2(1920.,1080.);
    float s=song;
    float l1=0.,l2,l3=0.;
#ifdef SINGLE_TOUCH
    vec2 offset=vec2(0.);
#else
    vec2 offset=splash(p,vec2(796.+62.*(s-80.599),954.+58.*(s-80.599)),s-80.599,.788,l1);
#endif
    offset+=splash(p,vec2(902.+41.*(s-81.7),944.+40.*(s-81.7)),s-81.7,1.15,l2);
#ifndef SINGLE_TOUCH
    vec2 at=vec2(1157.,1001.);
    offset+=splash(p,at,s-82.196,.695,l3);
#endif
    vec2 q=clamp(uv+offset,.0005,.9995);
    vec3 col=mix(texture(movie,q).rgb,texture(tween,q).rgb,phase);
    float rain=streak(p,s,.643)+streak(p+765.,s*1.112,1.27);
    col+=vec3(.91,.803,.65)*(l1+l2+1.25*l3+.373*rain);
#ifndef SINGLE_TOUCH
    // A single near drop catches the reflected sign. Its last glint crosses
    // the bottom frame line exactly as the optical soundtrack is exposed.
    float clock=clamp((s-81.339)/.857,.0,1.);
    vec2 f=p-at+vec2(-68.*(1.-clock),1058.*(1.-clock*clock));
    float activeDrop=S(81.39,81.59,s)*(1.-S(82.187,82.213,s));
    col+=vec3(1.1,.81,.42)*activeDrop*(1.13*jet(f.x,3.8)*jet(f.y,14.)+.32*jet(length(f),26.));
#endif
    // Ballistic droplets next to the forward boot.
    float dt=s-81.7;
    if(dt>.0 && dt<.619 && p.y>738.){
        for(int i=0;i<32;i++){
            float a=rand(vec2(i,1.53));
            float b=rand(vec2(i,.152));
            float h=rand(vec2(i,7.4));
            float time=dt-.119*b;
            vec2 speed=vec2((i%2==1?-1.:1.)*(79.+354.*b),-159.-428.*a);
            vec2 delta=p-vec2(902.+(a-.46)*73.,944.+16.*b)-speed*time-vec2(0.,1106.*time*time);
            float ystep=1.-S(.03,.14,time+speed.y/1106.);
            vec2 axis=normalize(speed+vec2(0.,2212.*time));
            float high=jet(dot(delta,axis),1.76+2.53*h)*jet(dot(delta,axis.yx*vec2(1.,-1.)),.87+1.4*h);
            col+=vec3(1.28,1.11,.92)*high*ystep*S(.0,.029,time);
        }
    }
    return col;
}
