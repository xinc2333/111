uniform sampler2D workers,crowd;
vec3 redStage(vec2 xy){
    float arrive=ramp(166.254,166.63,T);
    float fade10=ramp(167.522,168.343,T);
    vec2 centre=vec2(960.,466.);
    vec2 v=xy-centre;
    float r=length(v);
    float a=atan(v.y,v.x);
    float br=hash(vec2(floor(a*203.8),1.));
    float z=1652.*ramp(166.303,166.941,T);
    vec3 ember=vec3(1.13,.109,.034);
    vec3 c=vec3(.039,.016,.019)+.15*ember*gauss(r,714.);
    c+=ember*(.89*gauss(r-z,21.)+.31*gauss(r-z,161.))*(.39+.64*br);
    c+=ember*.54*gauss(r-z*(.7+.6*br),148.)*br;
    float radius=length(v/vec2(1.363,1.));
    for(int j=0;j<6;j++){
        float u=float(j);
        float d=radius-373.-43.*u+29.*sin(a*4.+T*4.+u*.7)+365.*(1.-arrive)-86.*fade10;
        c+=ember*(.38*gauss(d,1.361)+.056*gauss(d,16.))*(.5+.5*sin(17.*a+u-T*5.));
    }
    float hot=gauss(T-166.431,.075);
    c+=vec3(1.,.295,.104)*hot*(.49+.51*gauss(v.y,81.));
    c+=ember*.177*gauss(v.x+556.,251.)*gauss(v.y,337.);
    c+=dust(xy/1168.,128.,.8)*.489;
    c+=ember*.366*gauss(v.y-312.,21.)*gauss(v.x,717.)*(.37+.63*gauss(T-166.545,.198));
    c*=1.-.78*gauss(xy.x-341.,244.)*gauss(xy.y-397.,218.);
    return c*(1.-.38*fade10);
}
vec3 teamPanel(vec2 xy){
    vec3 dark=background10(xy)+vec3(.087,.047,.023)*gauss(xy.x-704.,563.);
    float expand=ramp(168.221,169.401,T);
    float leave=ramp(170.433,171.024,T);
    vec2 screen=xy-vec2(1277.,479.);
    screen=rot(.054-.071*expand+.207*leave)*screen;
    screen/=1.+.000113*screen.x;
    screen/=1.+2.53*leave;
    float tier=step(168.485,T)+step(168.764,T)+step(169.038,T)+step(169.309,T);
    vec2 count=exp2(vec2(ceil(tier*.5),floor(tier*.5)));
    float w=min(1112./count.x,1013./count.y);
    float h=min(718./count.y,1.511*w*.5);
    vec2 ij=vec2(screen.x/w,screen.y/h)+count*.5;
    vec2 q=fract(ij)-.5;
    vec2 id=floor(ij);
    float linear10=id.x+count.x*id.y;
    vec2 st=(q+.5+vec2(mod(linear10,4.),floor(linear10/4.)))/4.;
    vec4 terminal=texture(workers,vec2(st.x,1.-st.y));
    vec3 c=dark;
    float shadow=rounded(screen,vec2(572.,385.),21.);
    c+=bronze*.129*gauss(shadow,124.);
    if(min(id.x,id.y)>=0.&&all(lessThan(id,count))){
        c+=vec3(.117,.051,.023)*gauss(shadow,288.);
        c=mix(c,terminal.rgb,terminal.a);
        c+=vec3(.34,.76,.553)*gauss(T-169.7-linear10*.023,.097)*gauss(q.y,.26)*.32;
    }
    return c;
}
vec3 crowd10(vec2 xy){
    float wide=ramp(170.565,171.825,T);
    vec2 pivot=vec2(1239.,762.);
    vec2 p=xy-vec2(960.,538.);
    p=rot(.026*(1.-wide))*p;
    vec2 uv10=p/(1.014+.791*(1.-wide))+vec2(960.,540.)+(pivot-vec2(963.,587.))*(1.-wide);
    vec3 color=texture(crowd,uv10/vec2(1920.,1080.)).rgb;
    color*=1.-.904*S(305.,819.,xy.y)*(1.-S(430.,1361.,xy.x));
    color+=bronze*.16*gauss(xy.x-341.,343.)*gauss(xy.y-41.,178.);
    return color;
}
vec3 gazette(vec2 xy){
    vec2 q=xy-vec2(960.,512.);
    float x0=abs(q.x);
    float grain=fb(xy*vec2(.161,.319));
    vec3 stock=vec3(.945,.918,.854)*(.956+.068*grain);
    // The woven fibres and engraved edge are picked up again on the
    // preprint in the quiet passage. The centre is reserved for text.
    float highlight=gauss(xy.x-629.*(T-172.03)+xy.y*.32,136.);
    stock*=1.-.036*gauss(q.x+108.,7.)+.033*highlight;
    stock+=ivory*(.046*noise(xy*vec2(.83,.13))+.052*noise(xy*vec2(.157,1.1))-.049);
    vec2 medallion=vec2(abs(q.x)-1018.,q.y-18.);
    float phi=atan(medallion.y,medallion.x);
    float guilloche=length(medallion)+17.*cos(23.*phi)+3.9*sin(phi*86.);
    float carving=band(guilloche,1./6.7,.156)*gauss(guilloche-128.,46.);
    stock*=1.-.17*carving-.17*gauss(x0-865.,.88)-.094*gauss(x0-871.,1.);
    stock-=vec3(.039,.037,.034)*gauss(x0-886.,147.);
    stock-=vec3(.06,.067,.059)*gauss(q.x-745.,192.);
    stock*=.979+.023*sin(xy.y*.011+T*1.2);
    float op=ramp(174.861,175.216,T);
    float close10=ramp(176.128,176.549,T);
    float vel=960.*(1.-close10);
    vec3 c=mix(stock,vec3(.052,.041,.034)+.032*grain+vec3(.151,.024,.011)*gauss(q.x,547.),S(-3.,4.,q.x-976.*(1.-op)));
    c+=bronze*.672*gauss(q.x,3.3)*op;
    c+=bronze*(.202*carving+.24*gauss(x0-866.,.79))*op;
    float fold10=q.x-(976.*(1.-op));
    c+=ivory*.211*gauss(fold10,14.)*sin(pi*op);
    c*=1.-.281*gauss(fold10-26.,56.)*sin(pi*op);
    c*=1.-.58*gauss(x0-vel+41.,81.)*sin(pi*close10);
    c+=ivory*(.18*gauss(x0-vel+14.,7.)+.26*gauss(x0-vel+6.,1.45))*sin(pi*close10);
    float cut=gauss(T-172.839,.079);
    c-=vec3(.00,.129,.169)*cut;
    c=mix(c,background10(xy),S(vel-4.,vel+2.,x0));
    c+=ivory*gauss(x0-vel,5.)*sin(pi*close10);
    c+=bronze*(gauss(q.x,1.4)+gauss(q.x,13.)*.192)*op;
    return c;
}
vec3 render(vec2 p){
    vec2 xy=p*1080.+vec2(960.,540.);
    vec3 c=background10(xy);
    if(T<166.54)c=room10(xy,true);
    if(T>166.188&&T<168.565){
        float wave10=length(xy-vec2(1751.,387.));
        float step10=1872.*ramp(166.202,166.54,T)-97.;
        c=mix(c,redStage(xy),1.-S(-96.,96.,wave10-step10));
        c+=vec3(1.31,.164,.062)*.89*gauss(wave10-step10,53.);
    }
    if(T>168.041&&T<171.086)c=mix(c,teamPanel(xy),ramp(168.066,168.455,T));
    if(T>170.498&&T<172.736){
        float flash=ramp(170.488,170.995,T);
        float now=flash*1.5-.274-(1.-xy.x/1920.);
        c=mix(c,crowd10(xy),S(-.124,.093,now));
        c+=bronze*.67*gauss(now,.061);
    }
    if(T>172.161){
        float slide=ramp(172.163,172.568,T);
        float front=xy.y-1391.*slide+132.;
        c=mix(c,gazette(xy),1.-S(-18.,25.,front));
        c*=1.-.622*gauss(front-27.,49.);
    }
    return c*(1.-.877*S(824.,1004.,xy.y));
}
