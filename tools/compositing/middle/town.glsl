 // A sheet of bevelled glass separates the bar from the evening street.
 vec2 grainCoord=vec2(p.x+.32*p.z,p.y-.47*p.z);
 vec3 pulp=texture(stockScan,grainCoord*.128+vec2(.448,.204)).rgb-.5;
 float tooth=.109*pulp.r-.063*pulp.g;
 vec3 tungsten=vec3(1.,.618,.283);
 if(mode==9){
    vec2 q=st-.5;
    float glow=bell(q.x,.37)*bell(q.y+.1,.39);
    vec3 back=vec3(.104,.058,.037)+tungsten*(.053+.296*glow);
    float board=fract(9.*q.x+.016*pulp.g);
    back*=.827+.171*hash(floor(q.xx*vec2(9.,1.)))+.153*pulp.b;
    back*=1.-.53*bell(board-.013,.018);
    back+=tungsten*.074*bell(board-.048,.012);
    if(q.y>.211){
        float rail=bell(q.y-.242,.006)+.53*bell(q.y-.253,.002);
        back*=.729-.426*bell(q.y-.264,.025);
        back+=tungsten*.319*rail;
    }
    for(int j=-1;j<=1;j++){
        vec2 a=q-vec2(.318*float(j),-.29+.038*abs(float(j)));
        float d0=length(a*vec2(1.,1.625));
        back+=tungsten*(.352*bell(d0,.071)+.149*bell(d0,.226));
    }
    back*=1.-.66*smoothstep(.345,.5,max(abs(q.x),abs(q.y)));
    float refract=bell(q.x-.326*q.y+.17+.044*sin(now*1.223),.026);
    back+=vec3(.186,.223,.264)*.176*refract;
    frag=vec4(back,-18.);
    return;
 }
 if(mode==14){
    float lip=pow(max(0.,dot(n,normalize(vec3(.431,.268,.74)))),14.);
    float key=.218+.64*max(0.,dot(n,normalize(vec3(-.43,.384,.69))));
    c=col*vec3(1.,.81,.68)*(key+tooth)+tungsten*(.147*lip+.073*max(.0,n.y));
    if(col.r>1.5)c=col;
    frag=vec4(c,-18.);
    return;
 }
 if(mode==1 && abs(p.z-1.989)<.005 && abs(p.x)<3.1){
    vec2 h=st-.5;
    float lamps=bell(h.x,.167)*bell(h.y+.214,.093);
    float rib=bell(abs(h.y)-.483,.014)+bell(abs(h.x)-.481,.017);
    float pane=bell(h.x-.334*h.y+.27-.143*sin(now*.923),.038);
    float lintel=bell(h.y-.08*h.x+.065,.136);
    c*=.736+.126*lamps+.06*cos(17.11*st.x)+tooth;
    c+=vec3(.42,.54,.65)*(.183*pane+.063*lintel);
    c+=tungsten*.278*rib;
    c*=1.-.259*bell(fract(3.58*h.x)-.019,.037);
 }
 if(mode==10||mode==8){
    // Broken reflections from the lit windows. The shadow pass remains
    // visible down to the last step, including the thin stone risers.
    vec2 v=p.xz;
    float crack=fract(v.y*3.93+.066*pulp.g);
    float row=bell(crack-.27,.074);
    float lamp0=bell(abs(v.x)-2.07+.072*sin(5.21*v.y),.692);
    float wet=lamp0*bell(v.y-3.73,2.028)*max(.0,n.y);
    c+=tungsten*wet*(.063+.138*row+.042*pulp.r);
    c*=1.+.116*pulp.r+.074*pulp.g;
    if(mode==10)c*=1.-.23*bell(fract(6.25*(v.y-2.31))-.175,.094);
 }
 if(mode==0||mode==2||mode==3||mode==4||mode==13){
    c*=1.+tooth+.061*pulp.b;
    if(mode==3)c*=.938+.083*cos(p.x*11.85+.21*floor(p.z*5.));
    if(mode==4){
        float rim0=bell(p.x+.4*p.y-1.83,1.74);
        c+=tungsten*(.024+.021*rim0)*rim*rim;
    }
 }
 if(mode==11||mode==12){
    c*=.96+.17*pulp.b;
    c+=tungsten*.157*bell(p.x-.49*p.y+.913*cos(now*1.23),.073);
 }
