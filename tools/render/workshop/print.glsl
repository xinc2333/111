// The right-hand April leaf rises about the binding. Its verso is
// Fable 5, its recto Firefox 150. A separate band lands on Mythos 5.
    float turning=mc3(174.48,175.552,T);
    float theta=pi*turning;
    float openSin=sin(theta);
    float openCos=cos(theta);
    float cover10=mc3(172.82,173.167,T);
    float inkLevel=1.-mc3(176.308,176.516,T);
    float lit=gauss(p.x-.193*p.y+211.-419.*sin(T*2.4),313.);
    float fire10=mc3(173.33,173.727,T);
    vec4 printBase=rs>.5?ink10(chat,p,.0):ink10(slides,p,.0);
    // Only the verso underneath the moving leaf must change early.
    // The recto covers it precisely until the paper starts to lift.
    if(T>=172.82){
        if(rs>.5 && T>173.22){
            sheet=imStock(vec3(.956,.888,.754),f,rim,T-174.)*curve;
            sheet=mix(sheet,vec3(.488,.348,.201),rule*.701);
            sheet*=1.-.581*gauss(max(0.,hinge-19.),52.);
            sheet+=ivory*.066*lit;
        }
        if(rs<.5 || T>173.22)sheet=sheet*(1.-printBase.a*inkLevel)+printBase.rgb*inkLevel;
        if(rs>.5 && T>175.081)
            sheet=ribbon10(xy,sheet,strike(175.081,175.446,T));
    }
    sheet+=ivory*.021*top;
    vec2 foreEdge=vec2(abs(f.x)-393.,abs(f.y)-361.);
    float curl=gauss(length(foreEdge),29.);
    sheet+=ivory*.058*curl;
    float stack=1.-S(-.94,.91,edge);
    c+=bronze*stack*.168*gauss(rim-4.4,1.)*(.37+grain);
    c*=1.-.51*gauss(rim-7.,3.2)*stack;
    c=mix(c,sheet,1.-S(-.93,.92,rim));
    // Ink is sampled in true page coordinates through perspective
    // foreshortening, including the near-edge and the reverse orientation.
    if(T>=172.82){
        float d10=max(.00031,abs(openCos))+.00019*abs(p.x)*openSin;
        float u10=abs(p.x)/d10;
        float v10=p.y*(1.-u10*.00019*openSin)+.077*u10*openSin;
        float across=openCos<.0?-1.:1.;
        vec2 leaf10=vec2(u10*across,v10);
        vec2 front10=vec2(u10-421.,v10);
        float fold10=rounded(front10,vec2(411.,389.),6.);
        // As the leaf goes edge-on its shadow has a finite width on the
        // table. Inverse page coordinates alone diverge at that angle.
        float projected10=833.*abs(openCos)/(1.-.00019*833.*openSin);
        float mask10=max(fold10*max(.012,abs(openCos)),
                         max(-p.x*across,abs(p.x)-projected10));
        float shade10=gauss(max(0.,mask10-6.*openSin),43.+61.*openSin);
        c*=1.-.516*shade10*openSin;
        c*=1.-.331*openSin*gauss(hinge-137.,172.)*gauss(p.y,639.);
        if(mask10<2.3){
            float reflect10=gauss(u10-531.-279.*cos(theta+1.1),163.);
            vec3 paper10=imStock(vec3(.939,.872,.753),front10,fold10,T-172.);
            float wall10=.97-.431*gauss(u10,41.)+.117*gauss(u10-97.,53.);
            paper10*=wall10*(.926+.079*noise(front10*.312));
            float fillet10=gauss(fold10+19.3,1.27)+.51*gauss(fold10+25.9,1.1);
            float fast10=gauss(abs(v10)-344.,1.06)*gauss(u10-422.,213.);
            float centre10=gauss(v10-109.,1.22)*gauss(u10-419.,317.);
            paper10*=1.-.43*fillet10-.129*fast10-.34*centre10*step(openCos,.0);
            float mip10=clamp(log2(.91/max(.02,abs(openCos))),.0,4.);
            vec4 inkLeaf=across>.0?ink10(slides,leaf10,mip10)*fire10:
                                         ink10(chat,leaf10,mip10)*inkLevel;
            if(across>.0){
                vec2 uv10=front10/vec2(172.,216.);
                float phi=atan(uv10.y,abs(uv10.x));
                float rv=length(uv10);
                float shell10=(.14+pow(abs(cos(phi-.83)*cos(phi+.83)),.64))*(1.17+.182*sin(6.*phi));
                float etch=gauss(fract(17.*(rv-shell10)+2.46*sin(4.*phi))-.5,.114);
                paper10*=1.-.42*etch*gauss(rv-shell10,.479)*(1.-.904*fire10);
                paper10*=1.-.136*gauss(v10+171.,1.19)*fire10;
            }
            paper10=paper10*(1.-inkLeaf.a)+inkLeaf.rgb;
            paper10*=1.-.25*openSin+.17*reflect10*openSin;
            paper10+=bronze*(.376*gauss(mask10+.61,.91)+.132*openSin*gauss(fold10+18.,37.));
            paper10+=ivory*.034*lit;
            c=mix(c,paper10,(1.-S(-.88,.91,mask10))*cover10);
        }
        c+=bronze*.285*gauss(mask10-1.29,1.45)*openSin;
    }
    c+=ivory*(.203+.237*top)*gauss(rim,.981);
    c*=1.-.372*gauss(hinge,23.);
