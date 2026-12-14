uniform sampler2D page9,band9,proofSheet;
const vec3 e9=vec3(1.15,.427,.143);
const vec3 ind9=vec3(.162,.391,.717);
float aa9(float d){return 1.-S(-.76,.76,d);}
// The screen is a three-layer optical plate. The penumbra under the rear
// housing, bezel and double reflection move at different rates from the LCD.
vec3 ink9(vec2 p,vec3 bg){
    vec2 uv=vec2(p.x/1920.,1.-p.y/1080.);
    float blur=.19+1.26*S(469.,900.,abs(p.x-941.))*gauss(T-125.2,8.);
    vec2 du=vec2(blur/1920.,0.),dv=vec2(0.,blur/1080.);
    vec4 stroke=.48*texture(page9,uv)+.13*(texture(page9,uv+du)+texture(page9,uv-du)+texture(page9,uv+dv)+texture(page9,uv-dv));
    return bg*(1.-stroke.a)+stroke.rgb;
}
vec3 backdrop9(vec2 xy){
    vec2 p=xy/1080.;
    float f=noise(p*6.+T*.04);
    vec3 c=vec3(.018,.016,.014)+dust(xy/1556.,55.,.4)*.134;
    float h=ramp(121.93,122.62,T);
    c+=h*(dust(p,23.,.34)*.21+vec3(.104,.051,.019)*(.27+.73*f)*gauss(p.x-1.33,.682)*gauss(p.y-.46,.497));
    // Desktop in shallow focus. Separate bands in the grain follow the move.
    float desk=ramp(121.94,122.41,T)*(1.-ramp(137.,138.12,T));
    if(desk>.0){
        vec2 v=rot(.052+.023*sin(.67*T))*(xy-vec2(154.*sin(.7*T),89.*cos(T*.52)));
        float g=fb(v*vec2(.00196,.027)+.133*noise(.005*v));
        float stria=fb(v*vec2(.0038,.138)+vec2(g*.53,.46*g));
        vec3 wood=vec3(.187,.103,.046)*(.54*g+.42*stria+.04);
        wood*=.36+gauss(v.x+v.y*.49-1452.,407.)+.35*gauss(v.y-803.,217.);
        c+=wood*desk;
        c+=bronze*.091*gauss(v.x+v.y*.53-455.,121.)*desk;
    }
    return c;
}
vec3 monitor9(vec2 xy,vec3 bg){
    float launch=ramp(121.93,122.28,T);
    float app=ramp(123.584,124.02,T);
    float push=ramp(124.532,125.263,T);
    float drop=ramp(126.937,127.638,T);
    float blank=ramp(127.604,127.793,T);
    float away=ramp(130.727,131.476,T);
    float invitation=ramp(129.327,130.027,T);
    vec2 mid=vec2(960.,490.);
    vec2 q=xy-mid-vec2(275.*drop+530.*away,13.*drop+22.*away);
    float turn=.026*sin(T*1.79)*app*(1.-push)+.019*blank-.031*invitation-.042*drop;
    float warp=(.069*launch-.087*app+.033*push+.068*blank-.043*invitation)*(1.-away);
    float size=1.+.026*app+.027*push-.303*drop+.016*invitation;
    q=rot(turn)*q/(size+q.x*.0009*warp);
    q.y+=sin(2.08*T)*launch*3.4+5.*push;
    float hei=386.;
    float d=rounded(q,vec2(807.,hei),31.);
    float vis=launch*(1.-away);
    float illum=gauss(q.x+379.-T*96.+11835.,350.);
    float h=gauss(q.y-222.,129.)*gauss(q.x+43.,766.);
    vec3 c=bg;
    float casing=rounded(q-vec2(-2.,19.),vec2(837.,419.),62.);
    c*=1.-.81*gauss(max(0.,casing-22.),76.)*vis;
    float face=rounded(q,vec2(835.,415.),59.);
    float trim=face+3.;
    float bounce=gauss(q.x+.71*q.y-674.+124.*sin(T*.89),63.)+.89*gauss(q.x+.71*q.y+811.,137.);
    float milled=.416*gauss(trim,2.6)+.461*gauss(trim+5.,.88)+.129*gauss(trim+9.,1.61);
    vec3 metal=vec3(.07,.057,.043)+bronze*(.068+.38*gauss(casing+7.,2.5)+.144*gauss(casing+11.,.75))*(.21+bounce);
    metal+=.021*(noise(q*vec2(.13,1.61))-.5);
    c=mix(c,metal,vis*aa9(casing));
    c=mix(c,vec3(.026,.024,.024)+bronze*milled*(.25+1.13*bounce),vis*aa9(face));
    c+=ivory*gauss(face+3.,1.13)*bounce*vis*.57;
    c+=e9*gauss(d,91.)*.077*vis*(.33+.67*illum);
    c+=ind9*.061*gauss(q.x-637.,351.)*gauss(q.y+353.,268.)*vis;
    vec3 screen=vec3(.052,.052,.061)+vec3(.045,.034,.026)*h;
    screen+=vec3(.067,.058,.052)*(1.-S(-295.,-292.,q.y));
    screen+=bronze*.221*gauss(q.y+293.,1.);
    screen+=vec3(.022,.025,.031)*gauss(q.y+373.,139.)*(.37+.59*illum);
    vec3 stock=vec3(.842,.813,.754)+.036*(noise(q*.32)-.5)-.091*gauss(q.y-327.,193.);
    stock-=vec3(.047,.026,.0)*gauss(q.x+522.,261.);
    screen=mix(screen,stock,blank);
    screen*=1.-.233*gauss(d,5.2);
    float light=ramp(121.982,122.356,T)*(1.-away);
    c=mix(c,screen,aa9(d)*vis);
    c=mix(c,ink9(q+mid,c),aa9(d)*(1.-away));
    c*=1.-.021*light*aa9(d)*sin(q.y*2.34);
    // Soft reflection of window panes on the multilayer cover glass.
    float stripe=q.x+.59*q.y-734.+155.*sin(.81*T);
    float casement=(.087*gauss(stripe,136.)+.033*gauss(stripe+291.,69.))*(1.-.83*gauss(stripe+37.,12.));
    casement*=1.-.82*gauss(q.y-57.,18.);
    float room=gauss(q.x+654.+123.*cos(T),171.)*gauss(q.y+231.,93.);
    c+=light*aa9(face+8.)*(ivory*casement+bronze*.146*room+vec3(.07,.09,.107)*gauss(stripe+1378.,123.)*gauss(q.y,493.));
    c+=vec3(.835,.805,.722)*vis*(gauss(d+.52,1.24)*(.132+.22*illum)+gauss(d-4.,1.2)*.087);
    return c;
}
// Solid extruded ruler strips, viewed down the polished edges.
vec3 bench9(vec2 xy,vec3 bg){
    float enter=ramp(130.978,131.708,T);
    float van=ramp(134.264,134.953,T);
    float wipe=ramp(131.141,131.818,T);
    vec2 q=xy-vec2(784.,482.);
    q=rot(.0-.052*wipe+.113*van)*q;
    q.x/=1.+q.x*.000102;
    float x=q.x+81.*van;
    float lens=.63+.37*wipe;
    vec3 c=bg+e9*.088*gauss(x-486.,543.)*gauss(q.y,603.);
    float key=gauss(x-159.-T*79.+10489.,249.);
    c+=e9*.028*(band(q.x/1080.,20.,.017)+band(q.y/1080.,20.,.017))*gauss(x-592.,725.);
    float window9=gauss(q.y+109.,319.)*S(-84.,72.,x)*gauss(x-492.,616.);
    c+=bronze*(.039*band(x/960.,16.,.021)+.017*band(x/960.,160.,.044))*window9;
    float curve9=60.*exp2(clamp((q.y+289.)/144.,-.6,4.1));
    float dis9=(x-curve9)/sqrt(1.+sq(curve9*.004814));
    c+=bronze*(.339*gauss(dis9,1.11)+.111*gauss(dis9,15.))*ramp(131.8,133.83,T)*gauss(q.y,294.);
    float patina=fb(q*vec2(.0034,.025));
    float sheen=gauss(q.x+.374*q.y-423.+194.*sin(T*1.47),146.);
    vec2 table=q-vec2(491.,1.);
    float rim=rounded(table,vec2(564.,373.),26.);
    c+=bronze*.053*patina*gauss(rim+71.,164.);
    c+=bronze*(.31*gauss(rim,1.18)+.19*gauss(rim-5.,1.56))*(.27+sheen);
    c+=ivory*.046*sheen*aa9(rim);
    float root=gauss(x,1.3)+gauss(x,11.)*.31;
    c+=bronze*.55*root*gauss(q.y,383.)*wipe;
    for(int j=0;j<5;j++){
        float a=float(j);
        float rise=ramp(131.352+a*.523,131.929+a*.523,T);
        float on=ramp(131.009+a*.484,131.317+a*.484,T);
        float len=60.*exp2(a)*(.323+.677*rise);
        float scale=1.+a*.032;
        float v=(q.y-(-289.+a*144.)*lens);
        float u=x-v*.125+27.*(1.-rise);
        if(a==4.){
            len+=van*361.;
            u+=van*349.;
            v=mix(v,(xy.y-757.)/(1.+van*1.11),van);
        }
        float m=31.+a*3.;
        float d=rounded(vec2(u-len*.5,v),vec2(len*.5,m),4.);
        float edgeGlow=gauss(d,3.74);
        float shade=.44+.37*key+.091*cos(u*.034);
        float spec=gauss(u-len+38.+v*.056,17.);
        vec3 face=vec3(.945,.498,.133)*shade+.047*(noise(vec2(u*.062,v*2.))-.5);
        face=mix(face,e9,.59*step(3.5,a))+.22*bronze*spec;
        face+=ivory*(.365*gauss(v+m-2.,2.1)+.23*gauss(v-m+4.,1.7));
        float ticks=band((u-1.5)/60.,10.,.183)*S(m-12.,m-11.,v)+band((u-1.)/60.,2.,.033)*S(m-21.,m-20.,v);
        face*=1.-.66*sat(ticks);
        face+=ivory*.02*band(v,0.5,.24);
        float dots=abs(mod(u,60.)-30.);
        face=mix(face,vec3(.069,.037,.016),aa9(length(vec2(dots,v+5.))-8.3));
        face+=ivory*gauss(length(vec2(dots,v+4.))-9.,1.06)*.51;
        float line=gauss(mod(u+3.,60.)-3.,1.1);
        face*=1.-.52*line;
        c*=1.-.82*gauss(max(d-9.,0.),15.)*on;
        c=mix(c,face*.32,aa9(rounded(vec2(u-len*.5-4.,v-9.),vec2(len*.5,m),4.))*on);
        c=mix(c,face,aa9(d)*on);
        c+=bronze*.23*edgeGlow*on;
        c+=fire*(.24*gauss(d,27.)+.27*edgeGlow)*on*spec;
        c+=ivory*gauss(u-len,3.)*gauss(v,m)*rise*.66;
    }
    c+=bronze*(.34*gauss(xy.y-595.,1.7)+.2*gauss(xy.y-595.,13.))*gauss(xy.x-960.,819.)*sin(pi*enter);
    return c;
}
