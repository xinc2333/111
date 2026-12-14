// !ui
    // Glass has two separated faces. Restrict the second specular to the
    // bezel, so the OpenClaw request remains legible in motion.
    float day=gauss(q.x+.214*q.y-412.+81.*cos(T*1.56),163.);
    float groove=.59*gauss(edge+12.,1.16)+.36*gauss(edge+16.,.84);
    c+=bronze*(groove*(.22+day)+.21*gauss(rear+2.,1.13));
    c=imGlass(c,q,rim,258.+112.*cos(1.77*T),.707*ramp(165.051,165.432,T));
// !panel
    // Different films are registered to each physical cell. Before the
    // four-way split there is one display with one continuous solder joint.
    vec2 panelPoint=mix(leaf,primary,1.-S(-2.,2.,leader));
    float glassRise=alpha*turn*team;
    float pitch=(.5-grid.x)*.076+(grid.y-.5)*.052;
    float z1=gauss(panelPoint.x+.38*panelPoint.y-69.+31.*sin(T*.92+id*.7),51.);
    float narrow=gauss(q.x+.214*q.y-291.+178.*cos(T*1.4),183.);
    float nick=noise(panelPoint*vec2(1.73,.043));
    float localLight=.31+.33*narrow+.19*z1+.09*nick;
    float seam=gauss(d+2.2,.91)+.42*gauss(d+5.,.87);
    vec3 solder=mix(vec3(.065,.056,.048),bronze,localLight*.46);
    solder+=ivory*seam*(.31+.58*narrow+.14*z1);
    c=mix(c,solder,glassRise*(1.-S(1.3,3.,d))*S(-4.7,-3.,d));
    c+=bronze*.43*gauss(d-1.,.84)*localLight*alpha;
    float wash=gauss(q.y+171.+.036*q.x,189.);
    c+=glassRise*vec3(.027,.043,.053)*wash*gauss(d+57.,53.);
    vec2 spanPoint=mix(q,panelPoint,.117);
    c=imGlass(c,spanPoint,d+3.6,41.+283.*sin(.95*T)+pitch*274.,.63*glassRise);
    c+=ivory*alpha*(.037*streak+.014*noise(q*.532))*(1.-S(-1.,.4,d));
// !press
    // Cotton stock, rubbed cloth and book block. Marks use page coordinates.
    float lamp=gauss(p.x+.348*p.y-764.+127.*cos(T*.93),284.);
    float inkWell=gauss(hinge-57.,44.);
    float slant=p.y+.184*p.x;
    float primary=gauss(slant+73.-81.*sin(T*1.79),413.);
    float pad=gauss(f.x-101.,276.)*gauss(f.y-275.,93.);
    float field=gauss(f.y+201.,221.)*gauss(f.x+71.,439.);
    float felt=imPaper(vec2(p.x*1.8,p.y*.78));
    float yarn=sin(p.x*2.28+sin(p.y*.29))*.36+sin(p.y*2.81+.14*p.x)*.34;
    vec3 cloth=vec3(.042,.034,.032)+vec3(.093,.054,.019)*(.71+.42*marbling+.71*primary+.37*lamp);
    cloth+=bronze*(.083*felt+.012*yarn+.053*inkWell+.061*field);
    cloth*=.84+.169*gauss(f.y,319.);
    if(rs<.5)sheet=cloth;
    else {
        sheet=imStock(vec3(1.012,.929,.787)*(.94+.056*grain),f,rim,T-172.);
        sheet*=1.-.061*pad-.108*gauss(f.x-357.,68.);
        sheet+=ivory*.026*lamp;
    }
    sheet*=curve;
    float burnish=gauss(rim+19.3,.97)+.29*gauss(rim+25.9,1.2);
    float stamp=gauss(rim+31.8,.83)*.284;
    vec2 point=abs(f)-vec2(363.,341.);
    float notch=gauss(length(point)-14.,.87)*(1.-S(1.6,3.,max(point.x,point.y)));
    float corner=gauss(length(point)-20.,.89)*(1.-S(2.,3.,max(point.x,point.y)));
    float rule=clamp(burnish+stamp+corner+.67*notch,0.,1.);
    vec3 ornament=mix(bronze*(.372+.234*primary+.116*field+.17*grain),vec3(.327,.175,.070),rs);
    sheet=mix(sheet,ornament,rule*.81);
    sheet+=ivory*.022*gauss(rim+29.,.78);
    // Discrete gilt thread buried in the gutter, including its short shadow.
    float yThread=mod(f.y+388.,23.)-11.5;
    float stitch=rounded(vec2(hinge-24.,yThread),vec2(1.47,7.8),1.34);
    sheet*=1.-.29*gauss(stitch-1.9,1.32)*gauss(hinge-24.,4.);
    sheet=mix(sheet,bronze*(.24+.38*primary+.12*grain),.78*(1.-S(-.54,.81,stitch)));
    float spine=gauss(hinge-49.,8.)-.43*gauss(hinge-64.,11.);
    sheet*=1.-.177*spine;
// !book
    // An oblique grazing highlight moves along the stiff pages during the
    // April to June change, while the spine stays locked to the next dial.
    float lift=sin(pi*change);
    float fold=abs(p.x)-902.+974.*change+.25*p.y;
    float cut=ramp(.19,.84,change);
    float edgeLamp=gauss(fold,2.6)+.33*gauss(fold-6.,1.41);
    float penumbra=gauss(fold+34.,47.);
    sheet*=1.-lift*(.334*penumbra+.054*gauss(fold-93.,211.));
    sheet+=ivory*.21*lift*edgeLamp+bronze*.071*gauss(fold-29.,49.)*lift;
    sheet+=ivory*.032*top;
    vec2 foreEdge=vec2(abs(f.x)-393.,abs(f.y)-361.);
    float curl=gauss(length(foreEdge),29.);
    sheet+=ivory*.058*curl;
    float stack=1.-S(-.94,.91,edge);
    c+=bronze*stack*.168*gauss(rim-4.4,1.)*(.37+grain);
    c*=1.-.51*gauss(rim-7.,3.2)*stack;
