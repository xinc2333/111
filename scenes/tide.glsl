// World space is shared on each side of the two adjacent camera rolls.
// Distances are positive inside the vector artwork, in film-gate pixels.
uniform sampler2D whaleField;
uniform vec4 crestPose; // centre, diameter, yaw
const vec3 moon=vec3(.55,.806,1.15);
const vec3 lapis=vec3(.094,.331,1.057);
const vec3 spray=vec3(.695,.917,1.2);

float hull(vec2 px){
    vec2 h=rot(-crestPose.w)*(px-crestPose.xy)/crestPose.z;
    vec2 o=max(abs(h)-.5,0.);
    return (textureLod(whaleField,h+.5,0.).r-length(o))*crestPose.z;
}
float tideHeight(float x){
    float dt=T-113.32;
    float h=462.+176.*ramp(113.19,114.24,T)+18.*sin(1.74*dt)*ramp(113.184,114.44,T);
    float w=gauss(dt-.162,.37);
    float wake=gauss(x-1341.+dt*248.,166.)*w;
    float shift=abs(x-1006.);
    float e=gauss(shift-578.*dt-106.,159.)*gauss(dt-.371,.464);
    float surf=4.4*sin(.016*x-3.*dt)+1.5*sin(.07*x+6.*dt)+3.8*noise(vec2(x*.04,dt*4.));
    return h+surf*ramp(112.52,113.333,T)-106.*wake-68.*e+18.*w*sin(.027*x-6.*dt);
}
// The surface is projected onto a receding plane. Spectral frequencies
// broaden towards the camera, with glints on the slopes facing the horizon.
vec3 ocean(vec2 xy,float dy,float dt,float day){
    float v=max(0.,dy);
    float d=1101./(v+81.);
    vec2 p=vec2((xy.x-960.)*(.00073*d),d*1.37);
    vec2 swell=vec2(sin(p.y*4.1+dt*2.27),cos(p.x*4.+dt*.93));
    p+=.101*swell;
    float sea=0., weight=.52;
    vec2 uvv=p;
    for(int j=0;j<5;j++){
        float b=float(j);
        vec2 q=uvv+vec2(dt*(.69+.41*b)*cos(b*2.1),dt*(.69+b*.16));
        sea+=weight*(noise(q*vec2(2.26,4.4))-.5);
        uvv=rot(.39)*uvv*2.046;
        weight*=.563;
    }
    float fractured=.6*noise(p*vec2(19.,48.)+dt)+.4*noise(p*vec2(43.,81.)-dt);
    float slope=sea+.072*(fractured-.5);
    float reflect=gauss(xy.x-951.+slope*(291.+v*1.39),144.+.386*v);
    float crest=pow(sat(.58+slope*2.12),4.);
    float banding=gauss(sea-.138,.032)*(.7+.3*fractured);
    vec3 c=vec3(.012,.039,.086)+vec3(.04,.133,.29)*(.34+sea);
    c+=lapis*(.65*crest+.28*banding)*(.35+.65*reflect);
    c+=mix(bronze,moon,day)*(crest*crest*(.46+reflect*.64)+banding*.284)*reflect*(.32+fractured);
    c+=mix(bronze,lapis,day)*(.24*reflect*exp(-v/88.)+.25*gauss(dy,18.));
    float undertow=1.-ramp(113.52,114.067,T);
    if(undertow>.001){
        float sub=hull(xy+vec2(sea*121.,sea*54.+7.*sin(p.y*7.)));
        c*=1.-.71*undertow*S(-21.,31.,sub);
        c+=lapis*.46*gauss(sub,46.)*undertow*(.5+fractured);
    }
    if(dt>0.){
        vec2 inv=vec2(xy.x+122.*sea,xy.y-1.96*v+71.*sea);
        float r=hull(inv);
        c+=lapis*S(-11.,7.,r)*(.18+crest*.72)*gauss(dy,211.)*ramp(.0,.75,dt);
    }
    return c*(1.-.79*S(638.,1079.,xy.y))*(.76+.24*gauss(xy.x-960.,975.));
}
vec3 marine(vec2 xy,vec3 prev){
    float dt=T-113.317;
    float day=ramp(112.4,113.55,T);
    float sep=xy.y-tideHeight(xy.x);
    float reflect=gauss(xy.x-985.,567.);
    float flash=gauss(dt-.169,.203);
    float foam=gauss(dt-.265,.414);
    float iris=ramp(112.031,113.013,T);

    float n=noise(xy*.0033+dt*.13);
    float m=noise(xy*.0161+dt*vec2(.091,-.067));
    vec3 c=vec3(.009,.021,.049);
    float stream=xy.x+.42*xy.y-74.*dt;
    c+=vec3(.018,.068,.192)*(.23+.77*n)*gauss(sep,498.);
    c+=vec3(.052,.164,.397)*gauss(sep,209.)*(.34+.66*reflect);
    c+=lapis*.119*gauss(stream-1190.,466.)*(.46+.27*m+.31*sin(.015*stream))*day;
    c+=dust(xy/926.,65.,.49)*moon*.415;
    c+=mix(bronze,moon,day)*gauss(sep,96.)*reflect*(.23+.35*flash);
    float body=hull(xy);
    float up=ramp(113.248,113.599,T);
    if(dt>-.116){
        // Thin refractive veil of water runs off, leaving the exact logo
        // and a subtle porcelain edge. The negative space stays transparent.
        float rim=gauss(body,2.5)+.32*gauss(body,8.)+.11*gauss(body,28.);
        vec2 plane=(xy-crestPose.xy)/crestPose.z;
        float gloss=gauss(plane.x+.41*plane.y+.52-1.26*ramp(.18,1.51,dt),.127);
        float thin=1.-ramp(.36,1.11,dt);
        float film=noise(xy*vec2(.043,.013)+vec2(0.,-3.91*dt));
        float edge=gauss(body-1.97,2.77)+.24*gauss(body-8.6,6.);
        vec3 solid=mix(vec3(.134,.388,1.07),vec3(.338,.604,1.16),sat(.56-.996*plane.y));
        solid+=moon*.41*gloss+vec3(.12,.15,.18)*S(12.,-2.,body);
        solid+=moon*(edge*(.38+.49*thin)+thin*.34*film*film);
        c+=lapis*up*(.39*rim+.23*gauss(body,46.)+.16*gauss(body,206.));
        c=mix(c,solid,S(-.72,.64,body)*up);
        c+=moon*flash*rim*.71;
    }
    if(sep>-3.)c=mix(c,ocean(xy,sep,dt,day),S(-2.4,1.8,sep));
    vec3 warm=mix(vec3(1.2,.593,.198),vec3(.236,.638,1.35),day);
    float closeup=ramp(111.911,112.738,T);
    float tracer=gauss(sep,1.3+.71*m)+.31*gauss(sep,7.4);
    float jet=gauss(xy.x-1355.+dt*120.,194.);
    c+=warm*tracer*(.21+.82*reflect)*(1.-ramp(.0,.73,dt));
    c+=moon*(jet*1.87*flash+foam*.37)*gauss(sep,19.)*(.58+.56*m);
    c+=moon*.81*foam*gauss(sep,7.)*m;
    c*=.93+.078*n;
    // Wide, dark lake leaves room for the typography and both lyric tracks.
    c*=1.-.42*ramp(.55,1.07,dt)*gauss(sep-79.,129.);
    float dim=ramp(.35,.74,dt);
    float left=ramp(115.044,115.788,T);
    float focus=gauss(xy.x-crestPose.x,523.)*gauss(xy.y-753.+left*56.,163.);
    c*=1.-dim*focus*.827;
    c*=1.-.57*dim*S(872.,1002.,xy.y);
    vec3 l=mix(prev,c,iris);
    l+=warm*(1.-iris)*closeup*gauss(xy.x-1182.,100.+950.*closeup)*
       (1.26*gauss(sep,1.85)+.43*gauss(sep,12.)+.196*gauss(sep,46.));
    return l;
}
