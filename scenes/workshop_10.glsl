// The screen light falls across the edge of a milled aluminium shell.
vec3 messenger(vec2 xy,vec3 desk){
    float dock=ramp(165.837,166.517,T);
    float z=1.092-.355*dock+.017*cos(3.2*T);
    vec2 q=chatCoords(xy);
    float rim=rounded(q,vec2(552.,354.),56.);
    float edge=rounded(q,vec2(584.,386.),83.);
    float rear=rounded(q-vec2(-4.,14.),vec2(584.,386.),83.);
    float shadow=rounded(q-vec2(-9.,26.),vec2(584.,386.),83.);
    float wav=fb(q*vec2(.012,.003));
    float lamp=gauss(q.x+q.y*.32-357.+54.*sin(T*2.),174.);
    float key=gauss(q.x+q.y*.95+512.,142.);
    float brushed=.152*noise(q*vec2(.001,.686));
    vec3 c=desk*(1.-.73*gauss(max(shadow,0.),52.));
    c+=vec3(.091,.155,.219)*gauss(edge,167.)*(.26+wav);
    vec3 metal=vec3(.152,.135,.118)*(.56+.84*wav+brushed);
    metal+=ivory*(.23*lamp+.128*key+.086*gauss(rear,1.23));
    c=mix(c,metal,1.-S(-1.,1.,rear));
    c=mix(c,vec3(.012,.014,.018)+ivory*(.042*lamp+.024*wav),1.-S(-1.,1.,edge));
    c+=ivory*(.28+.6*lamp+.35*key+brushed)*(.95*gauss(edge,1.49)+.24*gauss(edge+6.,1.11));
    c+=vec3(.113,.334,.52)*.25*gauss(rim,16.);
    vec2 refractQ=q*(1.-.0041*gauss(rim,15.));
    vec2 uv=refractQ/vec2(1920.,1080.)+.5;
    vec4 ui=texture(chat,vec2(uv.x,1.-uv.y));
    ui.rgb*=1.-.26*gauss(rim,7.);
    c=c*(1.-ui.a)+ui.rgb;
    c=glass10(c,q,edge+9.,z,368.*cos(T*1.13));
    float cam=length(q-vec2(0.,-367.))-6.;
    c=mix(c,vec3(.055,.107,.141),1.-S(-1.,1.,cam));
    c+=vec3(.12,.18,.29)*gauss(cam,1.08);
    return c;
}
// Four 16:9 overview cards become the four groups of four compiler windows.
// Only one worker and one slide texture are needed per pixel.
vec3 workshop(vec2 xy,vec3 c){
    float team=ramp(169.035,169.569,T);
    float divide=ramp(169.634,170.56,T);
    float coast=ramp(170.514,172.153,T);
    float away=ramp(172.079,172.509,T);
    vec2 center=mix(vec2(1372.,567.),vec2(1265.-11.*coast,469.+29.*coast),team);
    vec2 zone=vec2(896.,504.)*(1.+.182*team+.088*divide+.029*coast);
    vec2 q=rot(.022-.048*team+.021*coast)*(xy-center);
    q/=(1.+q.x*.000057*(.43+team))*(1.-.056*away);
    vec2 grid=clamp(floor(2.*q/zone+1.),0.,1.);
    vec2 sub=zone*.5;
    vec2 target=(grid-.5)*sub;
    float id=grid.x+2.*grid.y;
    float tap=ramp(167.481+.071*id,167.956+.083*id,T);
    if(tap<=0.)return c;
    vec2 incoming=target+vec2(-61.,43.);
    vec2 local=q-mix(incoming,target,tap);
    local=rot((1.-tap)*(.092*id-.213))*local;
    local/=max(.01,tap);
    local.y/=.71+.29*tap;
    float teamPage=ramp(169.045+.053*id,169.413+.049*id,T);
    float sp=ramp(-.02+.024*id,.879+.04*id,divide);
    vec2 grid2=step(vec2(0.),local);
    vec2 cell2=(grid2-.5)*sub*.5;
    vec2 leaf=mix(local,local-cell2,sp);
    vec2 primary=local+sub*.25*sp;
    vec2 primarySize=sub*(1.-.5*sp);
    vec2 extent=mix(sub,sub*.5,sp);
    vec2 wh=mix(vec2(.477,.459),vec2(.487,.476),sp);
    float d=rounded(leaf,wh*extent,4.+5.*teamPage-3.*sp);
    float leader=rounded(primary,wh*primarySize,4.+5.*teamPage-3.*sp);
    float alpha=ramp(.042,.321,tap);
    d=min(d,leader);
    c*=1.-.689*gauss(max(0.,d-3.),28.-18.*sp)*alpha;
    if(d>14.)return c;
    vec2 p=clamp(local/(sub*vec2(.952,.915))+.5,.001,.999);
    vec2 tex=(p+grid)*.5;
    vec3 card=texture(slides,vec2(tex.x,1.-tex.y)).rgb;
    card*=.92+.046*noise(local*.56)+.052*gauss(local.x+local.y*.73+97.,64.);
    vec2 w=clamp(leaf/extent+.5,.012,.988);
    vec2 k=grid*2.+grid2;
    vec2 lone=grid*2.;
    // Source frame from the top left of the group resolves into all four jobs.
    vec2 a=(w+k)*.25;
    vec2 b=(clamp(primary/primarySize+.5,vec2(.011),vec2(.989))+lone)*.25;
    vec4 job=texture(workers,vec2(a.x,1.-a.y));
    vec4 solo=texture(workers,vec2(b.x,1.-b.y));
    // Keep the active job visible while the other three slide out from
    // underneath. The upper left job follows the resizing bezel exactly.
    vec3 panel=mix(vec3(.056,.043,.037),job.rgb,ramp(.154,.788,sp));
    panel=mix(panel,solo.rgb,1.-S(-1.,1.,leader));
    panel+=vec3(.037,.024,.015)*gauss(leaf.x+.37*leaf.y-54.,73.);
    float streak=gauss(q.x+q.y*.25+221.+119.*cos(2.2*T),107.);
    float fold=leaf.y+.371*leaf.x-595.*teamPage+297.;
    float turn=1.-S(-32.,32.,fold);
    vec3 color=mix(card,panel,turn);
    color*=1.-.257*gauss(fold+13.,19.)*sin(pi*teamPage);
    color+=ivory*.237*gauss(fold,2.1)*sin(pi*teamPage);
    c=mix(c,vec3(.164,.123,.091),alpha*(1.-S(1.,3.,d)));
    c=mix(c,color,alpha*(1.-S(-.91,.91,d)));
    c+=bronze*alpha*(.235+.47*streak)*gauss(d,1.18);
    c+=ivory*alpha*(.055*streak+.019*noise(q*.532))*(1.-S(-1.,.4,d));
    return c;
}
// Bound announcements on the wood desk. The joint of the spine is fixed in
// picture space. At the end it stays behind as the next instrument's slit.
vec3 gazette(vec2 xy,vec3 desk){
    float appear=ramp(172.155,172.502,T);
    float change=ramp(174.745,175.192,T);
    float close=ramp(176.335,176.54,T);
    vec2 q=xy-vec2(960.,493.);
    vec2 p=q/(.876+.124*appear);
    float rs=step(0.,p.x);
    vec2 f=vec2(abs(p.x)-421.,p.y);
    float rim=rounded(f,vec2(411.,389.),6.);
    float volume=rounded(f-vec2(0.,16.),vec2(422.,399.),13.);
    float edge=rounded(f-vec2(0.,9.),vec2(414.,390.),5.);
    float top=gauss(f.x-.236*f.y-303.+63.*cos(T*1.8),236.);
    float light=.56+.31*gauss(p.x-122.,823.)+.237*top;
    float stripes=.37+.185*sin(4.28*f.y)+.36*noise(f*vec2(.033,.881));
    float grain=noise(f*.634);
    float marbling=fb(f*.014+41.*rs);
    vec3 c=desk*(1.-.75*gauss(max(0.,volume-8.),38.));
    vec3 cover=vec3(.211,.084,.022)*(.53+marbling+.251*grain);
    c=mix(c,cover,1.-S(-1.,1.,volume));
    c+=bronze*.42*light*gauss(volume,1.42);
    c=mix(c,vec3(.64,.513,.386)*stripes,1.-S(-1.,1.,edge));
    vec3 black=vec3(.076,.054,.043)+vec3(.12,.058,.028)*(marbling+.18*grain);
    vec3 bone=vec3(.829,.747,.619)+vec3(.184,.166,.153)*(marbling-.442)+.051*grain+.027*stripes;
    vec3 sheet=mix(black,bone,rs);
    float hinge=abs(p.x);
    float curve=.932-.486*gauss(hinge,37.)+.148*gauss(hinge-87.,69.)-.056*gauss(hinge-222.,57.);
    sheet*=curve*(.784+.222*light);
    sheet+=ivory*.018*noise(f*.874+3.*rs);
    float frame=gauss(rim+21.,1.08)+.52*gauss(rim+26.,.82);
    sheet=mix(sheet,mix(bronze,ink,rs),frame*.436);
    float b=ramp(173.199,173.657,T);
    // A lithographed wing pattern recedes under the Mozilla result.
    vec2 u=f/vec2(184.,259.);
    float a=atan(u.y,abs(u.x));
    float r=length(u);
    float lobe=(.132+pow(abs(cos(a-.788)*cos(a+.788)),.6))*(1.09+.139*sin(8.*a));
    float wing=abs(fract(13.*(r-lobe)+4.*sin(4.*a))-.5);
    sheet*=1.-.372*gauss(wing,.094)*gauss(r-lobe,.371)*rs*(1.-.885*b);
    sheet*=1.-.137*rs*gauss(f.y+170.,1.2)*b;
    float bind=gauss(f.y-109.,1.2)*change*gauss(f.x,351.);
    sheet=mix(sheet,mix(bronze,ink,rs),.55*bind);
    sheet+=ivory*.076*top;
    c=mix(c,sheet,1.-S(-.93,.92,rim));
    c+=ivory*(.203+.237*top)*gauss(rim,.981);
    c*=1.-.372*gauss(hinge,23.);

    float slit=abs(q.x)/1080.;
    c+=bronze*(gauss(slit,.0013)+.192*gauss(slit,.012))*(.64+.36*close)*(1.-S(.271,.363,(xy.y-540.)/1080.));
    return mix(c,hinge_10((xy-vec2(960.,540.))/1080.),close);
}
