uniform sampler2D score25,queries;
float seg9(vec2 p,vec2 a,vec2 b){
    vec2 e=b-a;
    return length(p-a-e*sat(dot(e,p-a)/dot(e,e)));
}
float motif9(vec2 p){
    // A compass construction in relief, with the three circumcircle radii.
    float r=length(p),a=atan(p.y,p.x);
    float t9=mod(a+pi*.5+pi/3.,tau/3.)-pi/3.;
    vec2 q=r*vec2(cos(t9),sin(t9));
    float tri=seg9(vec2(q.x,abs(q.y)),vec2(127.,0.),vec2(-63.5,109.985));
    float line=gauss(tri,2.84)+.55*gauss(r-127.,1.78);
    line+=.533*gauss(r-63.5,1.99)+.57*gauss(q.y,1.47)*S(128.,124.,q.x);
    line+=.66*gauss(length(q-vec2(64.,0.))-64.,1.82);
    line+=.544*gauss(length(q-vec2(127.,0.))-127.,1.49)*S(119.,101.,r);
    line+=gauss(length(q-vec2(127.,0.)),8.4);
    float petals=gauss(r-149.-8.*sin(a*32.),1.21)+gauss(r-149.+8.*sin(a*32.),1.21);
    float frets=band(a/tau,184.,.28)*gauss(r-206.,11.);
    float val=.46*line+.153*petals+.148*frets;
    val+=.67*gauss(r-170.,3.5)+.31*gauss(r-177.,1.1)+.551*gauss(r-214.,1.93);
    val+=.277*gauss(r-199.,2.4)+.169*gauss(r-138.,1.29);
    float l=mod(a+.021,tau/49.)-pi/49.;
    float leaf=length(vec2(l*r,r-188.));
    return val+.43*gauss(leaf,4.2)+.725*S(173.,168.,r);
}
vec3 bullion9(vec2 p,float g){
    float r=length(p);
    float a=atan(p.y,p.x);
    float h=motif9(p);
    float hx=motif9(p+vec2(.916,0.))-h;
    float hy=motif9(p+vec2(0.,.916))-h;
    vec3 n=normalize(vec3(vec2(hx,hy)*-6.92+.176*p/220.,1.));
    vec3 to=normalize(vec3(-.526,-.592,.556));
    vec3 rf=reflect(vec3(0.,0.,-1.),n);
    vec3 alloy=mix(vec3(.671,.742,.791),vec3(1.126,.677,.188),g);
    float blaze=gauss(p.x+.441*p.y-(.47+sin(T*2.876))*158.,61.);
    float lines=.054*sin(3.1*r)+.059*noise(.69*p)+.017*noise(.046*p);
    float schlick=.48+.33*sin(a+.52)+.299*cos(3.*a+.211*T);
    float rot9=gauss(1.-dot(rf,to),.124);
    float val=.163+.831*sat(dot(n,to))+.21*blaze+lines;
    val*=1.-.32*gauss(r-159.,7.);
    val+=.34*h+.41*gauss(r-213.,4.5)+.243*gauss(r-115.,15.)*blaze;
    val*=.87+.131*sin(p.y*.036+3.);
    vec3 face=alloy*val;
    face+=ivory*(.941*rot9+.427*gauss(rf.x+.451,.053)+.291*blaze)*(.377+.623*schlick);
    face+=ivory*.911*gauss(r-217.,1.75)*(.76+.221*cos(8.*a));
    face*=1.-.41*gauss(r-171.,2.17);
    return min(face,vec3(.89))+max(face-.89,vec3(0.))*.39;
}
vec3 archiveStock(vec2 p,float g,vec3 c){
    vec2 q=p-vec2(960.,478.);
    float d=rounded(q,vec2(819.,395.),4.);
    if(d>93.)return c;
    float fold=gauss(q.x-277.,16.)-.67*gauss(q.x-267.,7.);
    float grain=.055*(noise(q*1.95)-.5)+.036*(noise(q*.131)-.5)+.013*(noise(q*.48)-.5);
    vec3 bond=mix(vec3(.931,.908,.845),vec3(.976,.923,.818),g);
    float fibres=fb(q*vec2(.068,.291));
    float gutter=gauss(q.x-156.,43.)-.86*gauss(q.x-177.,25.);
    bond*=.982+.059*(fibres-.5)-.035*gutter+grain-.023*fold-.129*gauss(q.y-426.,88.)-.045*gauss(q.x+703.,166.);
    bond-=vec3(.127,.071,.049)*gauss(d+1.,21.);
    vec3 accent=mix(vec3(.293,.373,.433),vec3(.607,.329,.091),g);
    bond=mix(bond,accent,.791*gauss(d+39.,1.6)+.591*gauss(d+46.,.997));
    // Guilloche watermark and corner registration marks.
    vec2 key=abs(q)-vec2(757.,337.);
    float leaf=gauss(length(key)-23.,1.5)*S(-16.,1.,-max(key.x,key.y));
    bond*=1.-.39*leaf;
    vec2 mp=p-vec2(1384.,561.);
    float a=atan(mp.y,mp.x),r=length(mp);
    float fine=gauss(r-228.-13.*cos(55.*a),1.3)+gauss(r-228.+13.*cos(55.*a),1.3);
    bond=mix(bond,accent,.333*fine);
    vec2 uv9=vec2(p.x/1920.,1.-p.y/1080.);
    vec4 tx=g>.5?texture(score25,uv9):texture(page9,uv9);
    bond=bond*(1.-tx.a)+tx.rgb;
    float cast9=gauss(max(0.,d-21.),32.);
    c*=1.-.931*cast9;
    c=mix(c,vec3(.478,.369,.221)+bronze*.176*cos(d*.858),aa9(d-18.));
    c=mix(c,bond,aa9(d));
    float ready=g>.5?ramp(154.441,154.931,T):ramp(150.149,150.63,T);
    float take=1.-ready;
    float bore=length(mp);
    float angle=take*.522;
    vec2 disk=rot(angle)*mp;
    disk.x*=1.+take*.056;
    float rz=length(disk);
    float shadow=length(mp-vec2(9.,13.+14.*take));
    vec3 prep=vec3(.727,.59,.421)*.093;
    c*=1.-.648*gauss(max(0.,shadow-209.),19.+21.*take)*(.62+.38*ready);
    c=mix(c,mix(vec3(.244,.266,.294),vec3(.521,.272,.082),g)+.056*sin(a*212.),aa9(shadow-214.)*ready);
    if(rz<222.){
        vec3 minted=bullion9(disk,g);
        vec3 diagram=bond*(1.-.724*sat(motif9(disk)-.69));
        diagram=mix(diagram,accent,.71*gauss(rz-204.,1.39));
        float flow=ramp(-.17,.16,1.75*ready-.349-(.53+.0019*disk.x+.00041*disk.y));
        vec3 relief=mix(diagram,minted,flow);
        relief+=ivory*.346*sin(pi*flow);
        c=mix(c,relief,aa9(rz-219.));
    }
    c+=bronze*(.653+.239*cos(a*7.))*gauss(rz-217.,4.66)*ready;
    return c;
}
vec3 paperDesk(vec2 xy){
    float grain=fb(xy*vec2(.00164,.031));
    float glow=gauss(xy.x-831.,732.)*gauss(xy.y-323.,603.);
    vec3 c=vec3(.156,.061,.024)*(.44+.86*grain)*(.71+glow);
    c+=bronze*.064*noise(xy*vec2(.082,.571));
    float settle=ramp(148.209,149.496,T);
    float drag=ramp(151.562,152.449,T);
    float push=ramp(156.024,156.982,T);
    vec2 view=xy-vec2(960.,471.);
    view=rot(-.313*(1.-settle)+.041-.08*drag+.041*ramp(154.132,155.82,T))*view;
    view/=1.+1.53*(1.-settle)+.058*sin(T*.756)+view.x*.000042*(1.-settle);
    vec2 origin=vec2(960.,478.)+vec2(424.,83.)*(1.-settle);
    vec2 p=origin+view;
    p=mix(p,vec2(922.,754.)+view*.068,push);
    for(int j=0;j<5;j++){
        float z=float(j);
        vec2 paper9=rot(.012+.127*cos(z*2.96+.42)-.013*T+2.)*(p-vec2(966.-7.*z,526.-z*7.));
        float dip=rounded(paper9,vec2(835.,394.),5.);
        c*=1.-.837*gauss(max(dip,0.),18.);
        c=mix(c,vec3(.756,.649,.492)*(.81+.037*z-.3*gauss(dip+4.,3.)),aa9(dip));
    }
    if(T>151.344)c=archiveStock(p,1.,c);
    if(T<152.458){
        vec2 mobile=rot(.246*drag)*(p-vec2(912.,485.))+vec2(912.+2100.*drag,485.-399.*drag);
        c=archiveStock(mobile,0.,c);
    }
    c*=.948+.034*grain+.054*glow;
    return c;
}
// An infinite perspective archive. Each depth slice holds four inclined
// banks of paper and a few loose pages crossing the vanishing point.
vec3 platePrint9(float row,vec2 st,float lod9){
    float no=mod(floor(row),8.);
    vec2 corner=vec2(mod(no,4.),floor(no/4.));
    vec2 coord=(corner+.5+clamp(st,vec2(-.5),vec2(.5))*vec2(.891,.932))/vec2(4,2);
    return textureLod(queries,vec2(coord.x,1.-coord.y),lod9).rgb;
}
vec3 corridor9(vec2 xy){
    float now=T-156.43;
    float speed=now*1.247+.991*now*now+.56*now*now*now;
    float dive=ramp(156.512,157.641,T);
    float roll=.114*sin(3.488*now)+.45*ramp(157.792,159.039,T);
    vec2 screen=rot(roll)*(xy-vec2(960.+82.*sin(3.*now)*dive,484.+175.*(1.-dive)));
    vec3 c=vec3(.037,.023,.032)+fire*gauss(length(screen),372.)*.159;
    float fwd=fract(speed);
    for(int lane=0;lane<4;lane++){
        vec2 q=rot(float(lane)*pi*.5)*screen/620.;
        if(q.x<.021||q.x<abs(q.y)*.66)continue;
        vec2 h=vec2(q.y/q.x*4.6,3.6/q.x+speed);
        vec2 idx=floor(h);
        vec2 v=fract(h)-.5;
        float r=hash(idx+8.2*float(lane));
        float shadow=S(.011,.689,q.x);
        float div=gauss(v.y-.475,.019)+gauss(v.x,.49)*gauss(v.y+.485,.021);
        vec3 beam=bronze*.768*div+vec3(.12,.05,.022)*(.34+.66*r);
        float d=rounded(v,vec2(.405,.385),.021);
        vec3 item=platePrint9(8.*r,v/vec2(.814,.777),clamp(1.11-1.51*log2(q.x),.68,4.))*(.255+.519*r);
        item*=mix(vec3(.611,.727,.819),vec3(1.,.946,.833),r);
        item*=1.-.37*gauss(d+.065,.011);
        item*=1.-.339*gauss(v.y-.327,.078);
        c=mix(c,mix(beam,item,aa9(d*119.)),shadow);
    }
    float near9=ramp(156.427,156.905,T);
    for(int i=11;i>=0;i--){
        float k=float(i);
        float depth=.271+k-fwd;
        float id=k+floor(speed);
        if(depth<.143)continue;
        float h=hash(vec2(id,34.56));
        float u=hash(vec2(id,3.76));
        vec2 path9=vec2(cos(id*2.3999),sin(id*2.3999));
        vec2 pos=path9*vec2(1.179,.892)*(.602+h)*near9;
        vec2 p=(screen*depth/1502.-pos);
        p=rot(id*4.621+.67*now)*p;
        p.x/=max(.19,.72+.43*cos(h*29.+now)+.148*p.y);
        float d=rounded(p,vec2(.349,.484),.006);
        if(d>.2)continue;
        float light=.52+.471*sin(id*76.813);
        float opacity=ramp(.2,.66,depth)*(1.-ramp(8.,11.,depth));
        c*=1.-.81*gauss(max(d,0.),.118)*opacity;
        vec3 card=platePrint9(id*5.,p/vec2(.697,.968),clamp(log2(depth*.443),.12,3.))*(.702+.324*light+.134*p.x);
        card*=1.-.42*gauss(d+.044,.0023);
        card+=bronze*.251*gauss(p.y+.322,.018)+e9*.247*gauss(d+.012,.021);
        c=mix(c,card,aa9(d*252.)*opacity);
    }
    float focus=gauss(length(screen),102.+155.*ramp(158.11,159.04,T));
    c+=fire*focus*.312+ivory*gauss(length(screen),47.)*.312;
    float u=atan(screen.y,screen.x)*67.782;
    float id=hash(vec2(floor(u),32.));
    float z=length(screen);
    float flare9=gauss((fract(u)-.5)*z,42.)*gauss(z-137.-mod(518.*id+speed*123.,943.),18.+76.*id);
    c+=bronze*flare9*.734*dive;
    c*=1.-.417*S(442.,1138.,z);
    c+=dust(screen/1080.,436.,2.3)*.42;
    return c;
}
vec3 answer9(vec2 xy,vec3 sky){
    vec3 c=sky;
    if(T<157.072)c=paperDesk(xy);
    if(T>156.341){
        // Match the last unfilled scoring box, including the current lens
        // and zoom, before the camera passes through the page.
        float s=ramp(156.341,156.459,T);
        float push=ramp(156.024,156.982,T);
        float lens=(1.+.058*sin(T*.756))/(1.-.932*push);
        vec2 delta=vec2(-38.,276.)*(1.-push)*lens;
        vec2 outline=vec2(51.,45.)*lens*s*(1.+1.041*ramp(156.573,156.983,T));
        float aperture=rounded(xy-vec2(960.,471.)-delta,outline,6.*lens);
        float k=(1.-S(-3.,3.,aperture))*s;
        c=mix(c,corridor9(xy),k);
        c+=ivory*.419*gauss(aperture,7.)*s;
    }
    float entry=ramp(148.19,148.603,T);
    c+=ivory*(1.-entry)*.334;
    return c;
}
