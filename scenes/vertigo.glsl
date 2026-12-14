uniform sampler2D puppet,collectible;
vec3 background10(vec2 xy){
    return vec3(.018,.016,.014)+dust(xy/1556.,55.,.4)*.134;
}
vec3 cornea(vec2 xy){
    float enter=ramp(159.33,159.855,T);
    float eye=ramp(159.833,160.053,T);
    float advance=ramp(160.012,160.379,T);
    vec2 pivot=mix(vec2(758.,707.),vec2(783.,493.),enter);
    vec2 p=(xy-pivot)/(1.+.13*enter+2.49*advance);
    vec2 m=rot(-.091)*p;
    float d=length(m),a=atan(m.y,m.x);
    float open10=(.19+.81*eye)*enter;
    float arc=1.-sq((m.x+18.)/509.);
    float gap=201.*open10*arc;
    float edge10=abs(m.y-.075*m.x-16.+59.*(1.-eye))-gap;
    vec3 shade=vec3(.091,.041,.024)+vec3(.24,.091,.021)*gauss(edge10-11.,80.)*max(0.,arc);
    float iris=d/197.;
    float fibers=noise(vec2(67.*a,iris*4.))+noise(vec2(152.*a,iris*7.))*.52;
    float ring=gauss(iris-.622,.25);
    vec3 body=vec3(.257,.103,.048)+bronze*.63*gauss(iris-1.52,.563);
    vec3 irisCol=(vec3(.71,.246,.052)*(.27+ring*(.32+fibers))+.61*bronze*gauss(iris-.55,.134)*fibers)*(.5+.55*eye);
    float pupil=.548-.194*eye+.22*advance;
    irisCol=mix(ink*.24,irisCol,S(pupil-.024,pupil+.012,iris));
    irisCol*=1.-.85*S(.869,1.03,iris);
    body=mix(irisCol,body,S(.971,1.01,iris));
    body*=.29+.75*S(0.,68.,-edge10);
    body+=ivory*gauss(edge10+5.,2.1)*.424;
    float spec=rounded(m-vec2(88.,-75.),vec2(63.,41.),11.);
    body+=vec3(.796,.87,1.11)*(.67*(1.-S(0.,3.6,spec))+.264*gauss(spec,41.))*S(.13,.71,eye);
    body+=ivory*gauss(length(m-vec2(9.,-37.)),15.)*.9;
    vec3 c=mix(shade,body,1.-S(-2.,3.,edge10));
    float lens=length((m+vec2(2.,23.))*vec2(.846,1.))-384.;
    c+=bronze*(gauss(lens,5.)*.94+gauss(lens+12.,1.39))*(.31+.71*gauss(m.y+159.,221.));
    c+=bronze*.227*gauss(m.x+m.y*.44-131.,117.)*S(34.,-23.,lens);
    c=mix(background10(xy),c,enter*gauss(d,860.));
    return c;
}
float cap10(vec2 p,vec2 o,vec2 size){
    return length((p-o)/size);
}
// Multiple scrolling layers of turbulent cells in backlit cloud silhouettes.
vec3 plume10(vec2 xy){
    float age=T-160.344;
    float rush=ramp(160.404,161.922,T);
    float rise=.079+.873*pow(max(.0,rush),.51)+.047*ramp(161.58,162.97,T);
    vec2 p=vec2((xy.x-1335.)/561.,(803.-xy.y)/578.);
    p.x+=.069*sin(p.y*3.+age*.73);
    p/=vec2(.451+.551*rise,rise);
    float n=fb(p*vec2(3.76,4.)+vec2(0.,-age*.308));
    vec2 q=p+(n-.462)*vec2(.302,.19);
    float m=fb(q*vec2(6.,8.)-vec2(.116*age,.83*age));
    float k=fb(q*14.+vec2(n,-1.21*age));
    float billow=.56*n+.49*m+.196*k;
    float stem=abs(q.x+.041*sin(q.y*5.42))-.057-.094*q.y-.092*billow;
    stem=max(stem,max(-p.y,p.y-.904));
    float cap=cap10(q,vec2(.02,.824),vec2(.706,.242));
    cap=min(cap,cap10(q,vec2(.044,1.01),vec2(.529,.288)));
    cap=min(cap,cap10(q,vec2(-.421,.864),vec2(.294,.186)));
    cap=min(cap,cap10(q,vec2(.572,.839),vec2(.278,.166)));
    float edge10=min(stem,(cap-1.)*.296)-.104*(m-.57)-.026*(k-.45);
    float horizon=gauss(p.y-.08,.21)*gauss(p.x,.79);
    float high=gauss(p.y-.96,.71)*gauss(p.x,.82);
    float light=gauss(p.y-.525,.331)*gauss(p.x,.48);
    vec3 c=vec3(.093,.044,.058)+vec3(.19,.081,.036)*n;
    c+=vec3(.914,.273,.032)*(horizon+high*.71+light*.86);
    c+=vec3(.841,.266,.058)*gauss(edge10,.107);
    c+=bronze*gauss(p.y-.172,.046)*gauss(q.x,1.072);
    float texture10=clamp((billow-.386)*1.864,0.,1.);
    float crease=gauss(edge10,.054);
    vec3 body=vec3(.088,.032,.014)+vec3(.953,.247,.017)*texture10;
    body+=vec3(.86,.732,.341)*sq(texture10)*(.72+.87*crease)+vec3(.877,.293,.07)*crease;
    body+=ivory*gauss(edge10,.013)*(.37+.63*k);
    c=mix(c,body,1.-S(-.013,.01,edge10));
    float low=gauss(p.y-.344,.247);
    float mid=1.-S(-.028,.02,stem);
    c*=1.-.43*low;
    c+=vec3(1.04,.354,.059)*light*(.229+.53*mid)+bronze*horizon*.94;
    c+=vec3(.63,.21,.06)*gauss(edge10,.036)*low;
    c+=bronze*.27*gauss(p.y-.477,.021)*gauss(p.x,.452);
    c+=vec3(1.,.541,.096)*gauss(p.y-.678,.017)*gauss(p.x,.827);
    float h=gauss(p.y-.682,.081)*gauss(p.x,.825);
    c+=bronze*.39*h;
    float rays=noise(vec2(atan(p.y-.223,p.x)*111.,.58*age));
    c+=bronze*rays*.223*gauss(p.y-.617,.724);
    return c;
}
vec3 room10(vec2 xy,bool late){
    float hit=ramp(160.314,160.98,T);
    float lag=ramp(160.456,162.425,T);
    float l=late?1.:lag;
    float shake=.246*gauss(T-160.754,.383);
    vec2 m=rot(.085*(1.-hit)+.021*sin(39.*T)*shake)*(xy-vec2(960.,540.));
    m+=vec2(sin(69.*T),cos(52.*T))*9.*shake;
    m=m/(1.347-.355*l)+vec2(960.,539.);
    float night=fb(m*.003+vec2(T*.128,0.));
    vec3 c=late?mix(vec3(.042,.063,.106),vec3(.236,.255,.335),night):.658*plume10(m);
    for(int i=0;i<3;i++){
        float j=float(i);
        float x=(m.x+28.*lag*j)/(31.+31.*j);
        float rand=hash(vec2(floor(x),j+23.));
        float y=m.y-(734.+41.*j)+(i==1?146.:92.)*rand;
        float building=S(-1.,.5,y);
        vec3 fac=vec3(.074,.037,.043)*(.8+rand);
        float win=step(.673,hash(floor(m/vec2(14.,24.))+j));
        fac+=win*bronze*gauss(fract(m.x/14.)-.5,.233)*gauss(fract(m.y/24.)-.5,.245)*.48;
        fac+=vec3(.93,.321,.022)*gauss(y,3.)*(late?.1:.7);
        c=mix(c,fac,building*(.51+.2*j));
    }
    if(!late)c+=fire*gauss(m.y-711.,55.)*.21+ivory*gauss(m.y-713.,8.)*.22;
    float winbar=min(abs(m.x-883.),abs(m.x-1803.));
    float bar=min(winbar,abs(m.y-808.));
    c=mix(c,vec3(.074,.046,.03),1.-S(7.,10.,bar));
    c+=bronze*.35*gauss(bar-9.,2.4);
    float floorY=m.y-840.;
    vec3 floorC=vec3(.044,.026,.014)+c*.16*gauss(floorY,131.);
    floorC*=1.-.83*gauss(m.x-700.,383.)*gauss(floorY-18.,29.);
    c=mix(c,floorC,S(-2.,2.,floorY));
    float side=late?.56:1.;
    c*=.33+.71*gauss(m.x-1344.,803.)+.082*night;
    if(!late){
        // Desk, pedestal, display and cable silhouettes
        vec2 u=m-vec2(1477.+169.*lag,719.-35.*lag);
        float ledge=max(-u.x,u.y-20.);
        ledge=max(ledge,-u.y);
        float leg=rounded(u-vec2(64.,153.),vec2(17.,137.),2.);
        float monitor=rounded(rot(-.124)*(u-vec2(109.,-184.)),vec2(15.,139.),8.);
        float col=min(min(ledge,leg),min(monitor,rounded(u-vec2(187.,-73.),vec2(12.,77.),5.)));
        col=min(col,rounded(u-vec2(153.,-139.),vec2(43.,10.),4.));
        c=mix(c,vec3(.038,.024,.032),1.-S(.0,1.74,col));
        c+=bronze*.37*gauss(col,2.1);
    }
    if(late){
        c+=vec3(.054,.087,.162)*gauss(m.x-1486.,554.);
        vec2 u=xy-vec2(1615.,452.);
        float doc=ramp(165.836,166.116,T);
        float desk=max(abs(u.y-193.)-10.,-259.-u.x);
        float leg=rounded(u-vec2(-226.,304.),vec2(15.,109.),1.);
        float base=rounded(u-vec2(0.,176.),vec2(99.,7.),6.);
        float neck=rounded(u-vec2(0.,140.),vec2(18.,33.),3.);
        float frame=rounded(u,vec2(212.,132.),11.);
        float body=min(min(min(desk,leg),min(base,neck)),frame);
        c=mix(c,vec3(.018,.025,.042),1.-S(-2.,2.,body));
        c+=vec3(.281,.427,.625)*gauss(body,2.8);
        c+=vec3(.029,.067,.151)*(1.-S(-1.,1.,frame+14.))*(.12+.94*doc);
        c+=vec3(.021,.039,.078)*gauss(u.x+113.,154.)*gauss(u.y-26.,81.);
    }
    vec4 actor=texture(puppet,vec2(xy.x/1920.,1.-xy.y/1080.));
    vec3 col=actor.rgb;
    // Small-scale glass spill, contact darkening and reflected wheels.
    float baseY=878.+.078*(xy.x-542.)+287.*(1.-lag);
    vec2 refl=vec2(xy.x/1920.,1.-(2.*baseY-xy.y)/1080.);
    vec4 silhouette=texture(puppet,refl);
    c+=silhouette.rgb*.241*gauss(xy.y-baseY,111.)*S(1.,12.,xy.y-baseY);
    c*=1.-.537*gauss(xy.x-667.,418.)*gauss(xy.y-baseY+4.,39.);
    c+=ivory*.086*gauss(m.x+m.y*.169-126.,52.)*gauss(m.y-231.,244.);
    c+=bronze*.057*noise(m*.022)*gauss(m.x-683.,126.);

    c=c*(1.-actor.a)+col;
    if(!late){
        c+=bronze*.081*gauss(m.y-419.,119.)*gauss(m.x-891.,222.);
        c+=fire*.103*gauss(m.x-1378.,323.)*gauss(m.y-415.,284.);
        for(int i=0;i<3;i++){
            vec2 v=m/vec2(138.,88.)+vec2(-.2,1.)*T*(1.7+i*1.5);
            float seed=hash(floor(v)+112.*float(i));
            vec2 point=fract(v)-(.25+seed*.51);
            c+=bronze*.516*step(.783,seed)*gauss(point.x,.009+.012*seed)*gauss(point.y,.067);
        }
    }
    return c;
}
