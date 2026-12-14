// A continuous negative for the two production rolls. All distances below
// are either metres in water space or pixels on the original film gate.
uniform sampler2D whaleField;
uniform vec4 crestPose;
const vec3 moon=vec3(.55,.806,1.15);
const vec3 swTint=vec3(.042,.274,.745);
const vec3 swGold=vec3(1.08,.56,.18);
const vec3 swSilver=vec3(.724,.864,1.054);

float swHull(vec2 point){
    vec2 p=rot(-crestPose.w)*(point-crestPose.xy)/crestPose.z;
    return (textureLod(whaleField,p+.5,0.).r-length(max(abs(p)-.5,0.)))*crestPose.z;
}
// Seventeen independent deep-water waves. The normal comes from the
// derivative of the same displacement function used at the waterline.
// Wave energy rolls off before its projected period drops below a pixel.
vec3 swWaves(vec2 p,float time0,vec2 footprint){
    vec3 sum=vec3(0);
    float k=1.209;
    float amplitude=.045;
    for(int i=0;i<18;i++){
        float h=float(i);
        float lean=sin(h*2.388+.341)*.97+.22*cos(h*4.13);
        vec2 axis=vec2(sin(lean),cos(lean));
        float pixel=k*dot(abs(axis),footprint);
        if(pixel<4.35){
            float phase=dot(axis,p)*k+sqrt(9.806*k)*time0+57.42*cos(43.389*h);
            float b=cos(phase),v=sin(phase);
            float gain=amplitude*(1.-S(.75,4.35,pixel));
            float choppy=.125*(1.-S(.72,2.73,pixel));
            sum+=gain*vec3(v-choppy*b*b,b*(1.+2.*choppy*v)*k*axis);
        }
        amplitude*=.681;
        k*=1.403;
    }
    return sum;
}
vec3 swSky(vec2 xy,float horizon,float dt,float phase){
    float dy=xy.y-horizon;
    vec2 q=vec2(.00096*xy.x,.0025*dy);
    float n=fb(q*vec2(3.4,5.1)+dt*vec2(.046,.016));
    float f=fb(q*vec2(1.091,2.01)+n*.31+vec2(-.023*dt,.047*dt));
    float mid=gauss(xy.x-969.,694.);
    float mist=(.3+.7*mid);
    vec3 c=vec3(.004,.007,.014);
    c+=vec3(.013,.056,.157)*gauss(dy+103.,311.)*mist*(.17+.81*n+.81*f);
    c+=moon*.068*gauss(dy+74.*f,85.)*mist;
    float flight=gauss(dt-.27,.54);
    vec3 dusk=mix(swGold,vec3(.65,.772,1.05),.78*phase);
    float distant=gauss(xy.x-833.,412.)*(.493+.507*gauss(dy,89.));
    c+=dusk*distant*gauss(dy,96.)*(.248+.208*flight)*(.53+.69*f);
    c+=swGold*gauss(dy,21.)*(.034+.169*gauss(xy.x-866.,427.));
    c+=moon*gauss(xy.x-crestPose.x,586.)*gauss(dy+120.,296.)*.056*flight;
    float drift=xy.x+xy.y*.427-26.*dt;
    c+=vec3(.012,.021,.048)*gauss(drift-1176.,687.)*sin(drift*.021+n*.29)*mist;
    c+=dust(xy/1140.,12.,.26)*.192*swSilver;
    return c;
}
vec3 swOcean(vec2 xy,float horizon,float dt,float waterline,float profile,float fade){
    float y=max(xy.y-horizon,.1);
    float depth=2180./max(4.,y);
    float x=(xy.x-960.)/1418.;
    vec2 p=vec2(x,1.)*depth;
    vec2 foot=vec2(depth/1418.,depth*depth/2180.);
    vec3 wobble=swWaves(p,.79*dt,foot);
    // Mild parallax from the long-period displacement. Short crests
    // cannot drag the sky boundary, which is measured on the camera.
    p*=1.-wobble.x*.117*S(16.,103.,y);
    vec3 sea=swWaves(p,.79*dt,foot);
    float ring=length((p-vec2(.54,15.))*vec2(.69,1.));
    float age=dt+.29;
    float r0=ring-(.72+2.195*age);
    float wake=gauss(r0,.751+.31*age)*ramp(-.351,.22,dt)*(1.-ramp(.37,1.93,dt));
    vec2 rr=normalize((p-vec2(.54,15.))*vec2(.69,1.)+.0001);
    sea.yz+=rr*.176*wake*cos(r0*8.9-1.61*dt);
    sea.x+=.11*wake*sin(r0*6.37-.96*dt);
    vec3 V=normalize(vec3(-x,y/1418.,-1.));
    vec3 N=normalize(vec3(-sea.y,1.,-sea.z));
    vec3 R=reflect(-V,N);
    float fresnel=.022+.978*pow(1.-max(dot(N,V),0.),5.);
    float height=max(0.,R.y);
    float light=.052+.948*gauss(height-.045,.146);
    float gradient=.29+.71*gauss(R.x-.033,.521);
    float crest=sat(.43+4.241*sea.x);
    vec3 deep=vec3(.0022,.0083,.021);
    vec3 reflected=vec3(.017,.057,.134)*(.47+light)*gradient;
    reflected+=swSilver*.122*gauss(R.y-.04,.078)*.62*gradient;
    vec3 water=deep+reflected*(.113+.831*fresnel)*(.4+.599*S(-.22,.08,R.y));
    water+=vec3(.007,.044,.077)*crest*.72*gradient;
    float white=gauss(R.y-.074,.043)*gauss(R.x+.062,.059);
    float soft=gauss(R.y-.101,.093)*gauss(R.x+.067,.173);
    float gild=gauss(R.x+.117,.097)*gauss(R.y-.047,.064);
    vec3 glint=(swSilver*white*1.66+moon*soft*.263+swGold*gild*.59);
    water+=glint*(.38+.77*fresnel)*(.29+.71*crest);
    water+=swGold*gauss(R.y-.045,.043)*.038*gradient;
    float farField=1.-S(12.,105.,y);
    water+=moon*farField*.036;
    water+=swSilver*gauss(y,18.)*gauss(xy.x-847.,286.)*.126;
    float breaking=gauss(profile,26.)*gauss(dt-.308,.522)*gauss(xy.x-958.,477.);
    float foam=max(0.,sea.x*4.3+.16)+.34*noise(p*18.+vec2(.061,1.)*dt);
    water+=swSilver*wake*(.052+.419*S(.54,.95,foam));
    water+=moon*breaking*(.071+.517*S(.44,.86,foam));
    float scatter=gauss(R.y-.156,.116)*(.351+.649*crest);
    water+=swTint*scatter*(.181+.133*gradient);
    water+=vec3(.005,.038,.095)*(.34+.66*crest)*(.4+.62*gradient);
    float pathOfLight=gauss(R.x+.015,.515)*gauss(R.y-.18,.072);
    water+=moon*pathOfLight*(.022+.145*crest+.049*fresnel);
    water+=vec3(.017,.039,.082)*gauss(y,63.);
    // The down-going image and the submerged silhouette have distinct
    // paths; neither is sampled on the displaced horizon.
    vec2 mirror=xy;
    mirror.y=2.*waterline-xy.y;
    float aspect=max(0.,xy.y-waterline);
    vec2 smear=(vec2(-sea.y,sea.z)+.01)*(103.+1.34*aspect);
    mirror+=smear;
    float inverted=swHull(mirror);
    float reflection=S(-13.,14.,inverted)*S(-4.,11.,profile)*gauss(aspect,282.);
    water+=swTint*reflection*(.23+1.21*pow(sat(.51+2.73*sea.z),3.))*ramp(-.42,.39,dt);
    float sub=swHull(xy+vec2(.61,-.61)*smear);
    water*=1.-.442*fade*S(-22.,36.,sub)*gauss(profile,229.);
    water+=swTint*.105*gauss(sub,31.)*fade*gauss(profile,142.);
    float lip=gauss(profile,4.1)*gauss(dt-.26,.49)*gauss(xy.x-1006.,408.);
    water+=moon*lip*(.111+.49*S(.31,.82,foam));
    return water*(1.-.58*S(691.,1080.,xy.y))*(.76+.24*gauss(xy.x-960.,941.));
}
vec3 swRelief(vec2 xy,vec3 bg,float dt,float hole){
    vec2 q=(xy-crestPose.xy)/crestPose.z;
    float gauge=crestPose.z/692.;
    vec2 casting=vec2(4.79,11.42)*gauge;
    float back=swHull(xy-casting);
    float mid=swHull(xy-casting*.493);
    float depth=max(hole,max(back,mid));
    bg+=swTint*.095*gauss(hole,27.);
    if(depth<-2.)return bg;
    float span=clamp(.077*hole+1.4,1.7,8.);
    vec2 a=vec2(span,0.);
    vec2 n=vec2(swHull(xy-a)-swHull(xy+a),swHull(xy-a.yx)-swHull(xy+a.yx))/(2.*span);
    vec2 g=normalize(n+.00019);
    float e=max(0.,dot(g,vec2(-.62,-.784)));
    float rim=max(0.,dot(g,vec2(.779,.627)));
    float grain=.55*noise(q*vec2(52.,1235.))+.45*noise(q*1879.);
    float angle=hole/(11.7*gauge);
    float line=gauss(mid-.438,1.11);
    vec3 wall=mix(swSilver,bronze,.7)*(.082+.413*e+.312*rim)*(.63+.69*grain);
    wall*=.39+.61*S(-.119,3.,depth);
    wall+=bronze*(.417*line+.69*gauss(back-1.,1.19))*(.141+.6*e+.8*rim);
    wall+=swSilver*.35*gauss(hole+2.38,1.048)*(.54+e);
    vec3 c=mix(bg,wall,S(-.91,.62,depth));
    if(hole<-.99)return c;
    float bevel=1.-S(.0,1.22,angle);
    vec3 N=normalize(vec3(n*bevel*1.49+q*.666,1.));
    vec3 R=reflect(normalize(vec3(q*.23,-1.)),N);
    float wet=1.-ramp(.15,1.23,dt);
    float v=1.-ramp(-.13,1.802,dt);
    float sky=gauss(R.y+.62-.24*R.x,.115);
    float key=gauss(R.x+.341-.32*R.y-.191*sin(.825*dt),.072);
    float soft=gauss(R.x+.443-.29*R.y-.217*sin(.791*dt),.274);
    float shine=gauss(R.x-.53+.11*R.y,.081);
    float caustic=fb(vec2(q.x*8.3,-q.y*5.44+dt*.61));
    vec3 glass=mix(vec3(.007,.058,.205),vec3(.043,.266,.737),S(-.523,.25,-q.y-.28*q.x));
    glass+=vec3(.024,.137,.214)*gauss(q.y+.157+.136*q.x,.24);
    glass*=.879+.168*grain;
    glass*=1.-.53*gauss(angle-.61,.21);
    glass+=swSilver*(.156*soft+.234*sky+.186*key+.17*shine)*(.58+.42*bevel);
    glass+=moon*gauss(angle-.2,.128)*(.286+.39*e+.265*rim);
    glass+=ivory*(.57*e+.14)*gauss(hole-1.22,.88);
    glass+=swGold*gauss(hole-.91,1.32)*rim*.42;
    glass+=swTint*.237*gauss(angle-1.21,.147);
    glass+=moon*.113*gauss(hole-22.*gauge,15.8);
    glass+=swSilver*wet*.219*caustic*caustic;
    float film=fb(vec2(q.x*23.,q.y*5.91-dt*3.8));
    glass+=swSilver*wet*(S(.647,.859,film)*.251+gauss(film-.654,.032)*.097);
    glass+=swSilver*v*(.228*gauss(q.x+.407*q.y+.68-1.21*ramp(.226,1.79,dt),.093));
    return mix(c,glass,S(-.66,.824,hole));
}
vec3 marine(vec2 xy,vec3 prev){
    float dt=T-113.317;
    float iris=ramp(112.031,113.013,T);
    float day=ramp(112.4,113.55,T);
    float horizon=462.+47.*ramp(-.174,1.1,dt);
    float waterline=horizon+129.+16.*sin(1.341*dt);
    float worldX=(xy.x-960.)*.01039;
    vec3 surf=swWaves(vec2(worldX,15.),dt*.79,vec2(.011,.01));
    float breakTime=gauss(dt-.21,.422);
    float edge=waterline-91.*surf.x;
    edge-=breakTime*(38.*gauss(xy.x-1283.+dt*244.,123.)+25.*gauss(xy.x-832.,147.));
    edge-=breakTime*(5.*sin(xy.x*.053+dt*9.6)+2.*sin(xy.x*.133-dt*6.5))*gauss(xy.x-1022.,540.);
    float sep=xy.y-edge;
    float y=xy.y-horizon;
    vec3 c=swSky(xy,horizon,dt,day);
    if(y>=-6.4)c=mix(c,swOcean(xy,horizon,dt,waterline,sep,1.-ramp(.2,1.16,dt)),S(-6.32,5.26,y));
    float k=gauss(xy.x-972.,544.);
    c+=mix(swGold,swSilver,day)*(.14+.41*k)*gauss(y,1.31)*(1.-ramp(112.573,113.347,T));
    float hull=swHull(xy);
    if(sep<2.9&&hull>-41.){
        float rise=ramp(112.893,113.408,T);
        vec3 badge=swRelief(xy,c,dt,hull);
        c=mix(c,badge,rise*(1.-S(-2.23,1.78,sep)));
        c+=moon*.309*gauss(hull,19.47)*gauss(sep,22.)*breakTime;
        float spray=fb(xy*vec2(.062,.24)+dt*vec2(.28,3.62));
        c+=swSilver*S(-22.,7.,hull)*breakTime*gauss(sep,11.)*S(.384,.761,spray)*1.18;
    }
    float focus=gauss(xy.x-crestPose.x,535.)*gauss(xy.y-744.+ramp(114.947,115.894,T)*52.,155.);
    c*=1.-.82*ramp(.347,.681,dt)*focus;
    c*=1.-.61*ramp(.3,1.,dt)*S(861.,1011.,xy.y);
    vec3 l=mix(prev,c,iris);
    float tip=ramp(111.911,112.738,T);
    l+=mix(swGold,moon,day)*(1.-iris)*tip*gauss(xy.x-1182.,100.+950.*tip)*
       (1.26*gauss(y,1.85)+.43*gauss(y,12.)+.196*gauss(y,46.));
    return l;
}
