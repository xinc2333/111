// !meter
    // A low-relief, brass-framed doubling scale beneath the moving rulers.
    // Etch just one interval per lattice point. Every bar occupies 2^n cells.
    vec2 local=table;
    float lift=1.-van;
    float contact=rounded(local-vec2(6.,12.),vec2(567.,375.),27.);
    float skim=gauss(local.x+.274*local.y-306.+127.*cos(T*1.46),195.);
    float lip=gauss(rim+2.,1.07)+.56*gauss(rim+7.,1.18);
    float grain9=noise(local*vec2(.016,.689));
    vec3 frame9=bronze*(.134+.097*patina+.18*skim+.043*grain9);
    frame9+=ivory*(lip*(.143+.41*skim)+.064*gauss(contact+2.,1.31));
    float die=rounded(local,vec2(549.,357.),17.);
    c*=1.-.73*gauss(max(0.,contact-7.),32.)*lift;
    c=mix(c,frame9,lift*aa9(contact));
    vec3 velvet=vec3(.035,.042,.041)+vec3(.017,.043,.042)*patina;
    velvet+=bronze*(.031*grain9+.046*skim+.048*key);
    float rul=gauss(mod(x+30.,60.)-30.,.71)*.063+gauss(mod(q.y+73.,144.)-72.,.91)*.079;
    velvet+=ivory*rul*S(-13.,-11.,x)*(1.-S(977.,991.,x));
    float curve=gauss(dis9,1.38)+.23*gauss(dis9,6.8);
    velvet+=bronze*(.44*curve)*ramp(131.8,133.83,T)*gauss(q.y,327.);
    velvet*=1.-.62*gauss(die+5.,9.);
    c=mix(c,velvet,lift*aa9(die));
    c+=bronze*(.48+.34*skim)*gauss(die+2.,.98)*lift;
    c=mix(c,imStud(c,abs(local)-vec2(541.,348.),6.5,.73),lift);
    float step9=gauss(mod(q.y+15.,12.)-6.,1.13);
    c+=bronze*.461*step9*S(-35.,-34.,x)*(1.-S(-23.,-22.,x))*lift*aa9(die+21.);
// !scale
        float stripe9=gauss(v+m-6.,3.)+.48*gauss(v+m-14.,5.);
        float tangential=.75+.32*gauss(v+9.,26.)+.063*noise(vec2(u*.031,v*.674));
        face*=vec3(1.,1.067,1.212)*tangential;
        face+=ivory*(.188*stripe9+.105*skim+.039*noise(vec2(u*.024,v*1.216)));
        face*=1.-.29*gauss(d+3.,2.);
        face=imStud(face,vec2(mod(u,60.)-30.,v+5.),8.67,.071*a+.23*floor(u/60.));
// !film
    // Underlit gate, metal aperture lip and perforations through real stock.
    float grain=imPaper(q*1.24);
    float specular=gauss(q.x+.22*q.y-781.+367.*cos(1.41*dt),121.);
    float caustic=gauss(q.x+.29*q.y+586.-149.*cos(.83*dt),164.);
    float rail=gauss(sep-71.,1.75)+.49*gauss(sep-65.,1.1);
    float black=gauss(sep-67.,9.);
    float hole=max(rim,-punch);
    c*=1.-.27*black*aa9(hole);
    c+=aa9(hole)*bronze*(.51*rail+.27*gauss(punch-3.9,1.15)+.033*grain)*(.57+.46*specular);
    c+=ivory*aa9(hole)*(.33*gauss(sep-9.,1.27)+.16*gauss(punch-.9,.77))*caustic;
    float rimShadow=gauss(max(.0,d+20.),45.)*aa9(d);
    c*=1.-.19*rimShadow-.08*gauss(d+27.,41.);
    c+=ivory*(.036*caustic+.016*grain)*aa9(d);
    c=imGlass(c,q,d,297.*cos(.88*dt)+469.,.68);
// !sound
    // Let the demo's actual spectrum be the key light, with finer contours
    // just behind it, read as etching on a soundtrack, not a pile of flares.
    float s9=abs(mid)-91.;
    float seat9=gauss(mid,104.);
    float signal9=gauss(s9,1.7)+.47*gauss(s9-6.,1.);
    c*=1.-.46*seat9*fly;
    c+=fly*bronze*(.17*signal9+.021*noise(vec2(x*.013,mid*.651))*seat9);
    c+=fly*vec3(.065,.051,.041)*gauss(mid+71.,46.);
    c+=fly*col*(.154*seat9+.39*freq*freq*gauss(mid,108.)*ribs);
// !arena
    float pitch=clamp(.73+div-.49*zoom,.38,1.);
    float slant9=m.x+.684*m.y+613.*sin(T*.47);
    float slat=gauss(mod(slant9,821.)-410.5,231.);
    float mullion=gauss(mod(slant9,821.)-410.5,33.);
    float day9=.154+.65*slat-.39*mullion;
    float lightcast=.33+.67*day9;
    float top9=hash(grid+33.4);
    float crossgrain=noise(desk*vec2(.033,.932)+top9*941.);
    float desk9=fb((desk+vec2(21.,371.)*n)*vec2(.004,.092));
    float inset=rounded(desk,vec2(115.,75.),3.);
    vec3 walnut=vec3(.276,.142,.063)*(.54+.64*desk9+.19*crossgrain+.41*light);
    walnut+=bronze*(.423*gauss(edge9+2.,1.21)+.171*gauss(inset,1.13))*(.33+.67*light);
    c=mix(c,walnut,aa9(edge9));
    c=mix(c,imStud(c,abs(desk)-vec2(107.,68.),2.31,n*1.97),aa9(edge9));
    c+=ivory*.036*day9*gauss(body,18.);
    c*=.779+.463*lightcast;
    c+=ivory*.042*gauss(abs(desk.x+62.),4.)*aa9(inset)*lightcast;
// !leaf
    vec2 fibrePos=sheet*5.3+vec2(111.,81.)*(n-.5);
    white*=.837+.165*lightcast+.072*top9;
    white*=1.+.175*imPaper(fibrePos)-.105*gauss(edge10+3.,2.2);
    white+=ivory*(.082*gauss(sheet.x+36.,20.)+.043*gauss(sheet.y+42.,6.));
    float layer9=rounded(rot((top9-.5)*.052)*(sheet-vec2(-.7,2.13)),vec2(67.,49.),.21);
    c=mix(c,bronze*(.19+.23*day9),aa9(layer9));
    c+=ivory*.23*gauss(layer9,1.);
    float cast9=rounded(sheet-vec2(-1.6,2.3),vec2(67.,49.),.3);
    c*=1.-.47*gauss(max(cast9,0.),2.87);
// !pen
    float tip=rounded(pen-vec2(0.,40.3),vec2(1.86,3.72),1.76);
    float band9=gauss(pen.y+23.,.66)+.75*gauss(pen.y+20.,.8);
    float clip9=rounded(pen-vec2(1.56,-32.),vec2(.66,9.6),.45);
    c+=ivory*.29*gauss(pen.x+.79,.61)*aa9(shaft);
    c+=bronze*(.61*aa9(tip)+.76*band9*aa9(shaft)+.44*aa9(clip9));
    vec2 leg=q-vec2(.0,91.);
    vec3 satin=vec3(.152,.064,.037)+bronze*(.163*gauss(leg.y+12.,11.)+.047*noise(leg*.32));
    satin*=1.-.52*gauss(abs(leg.x)-38.,2.1);
    c=mix(c,satin,aa9(back));
    c+=bronze*(.25+.45*day9)*gauss(back+2.,1.1);
// !opening
        // Light from the last bead continues along the film's horizontal
        // gate while it opens. Key the optical gate to the moving film.
        float dt=T-143.28;
        float fly=.797+.203*ramp(143.592,144.426,T);
        float k=(xy.x-1300.)*.001;
        float tilt=(.057+.086*sin(2.9*k+dt*1.09))*fly;
        float sc=1.18-.629*fly+.175*fly*k+.034*sin(dt*3.6)*fly;
        vec2 q=xy-mix(vec2(1237.,429.),mix(vec2(960.,493.),vec2(1300.,371.),fly),z);
        q.y+=q.x*tilt*z;
        vec2 gate=mix(vec2(65.),vec2(998.,636.)*sc,vec2(ramp(.01,.87,z),ramp(.07,.97,z)));
        float d=rounded(q,gate,mix(62.,9.,z));
        float shoulder=1.-S(-9.,9.,d);
        float veil=ramp(.321,.996,z);
        c=mix(c,reel,mix(shoulder,1.,veil)*ramp(.0,.17,z));
        float aperture=sin(pi*z);
        c*=1.-.37*gauss(d-13.,15.)*aperture;
        c+=bronze*aperture*(.73*gauss(d,1.4)+.42*gauss(d-5.,1.7)+.14*gauss(d,32.));
