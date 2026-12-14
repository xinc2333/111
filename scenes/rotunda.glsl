// Verification stacks. Analytical primary rays through a cylindrical reading
// room. Continuous vertical travel, separate balustrades and receding lamps.
uniform sampler2D syntaxPlate;
uniform sampler2D windows;
const vec3 brass=vec3(1.34,.682,.228);
const vec3 ice13=vec3(.37,.779,.874);
float arrive(float a,float b){return ramp(a,b,T);}
float lightRail(vec2 h,float v){
    return (.5+.5*cos(h.x*4.6+7.19*h.y))*gauss(v,.041)+.74*mound(v,.008);
}
vec3 stacks(vec2 p){
    float wt=arrive(208.36,210.37);
    float rise=arrive(209.548,216.84);
    float roll=arrive(214.96,217.28);
    float lightup=arrive(217.969,220.276);
    float enter=arrive(220.31,223.13);
    float age=T-209.548;
    float lift=(.15+.21*rise)*age+.42*rise+1.94*roll+1.68*enter;
    vec2 q=p-vec2(.313-.313*arrive(219.43,221.43),-.09);
    q=rot(-.123+.066*rise+.057*roll+.176*enter)*q;
    float bu=1.-roll;
    vec3 eye=vec3(.014+.79*bu,0.,lift*2.);
    vec3 dir=normalize(vec3(q,.702-.132*rise));
    float angle=bu*(1.167-.48*rise);
    dir.xz=rot(angle)*dir.xz;
    float a=max(.00001,dot(dir.xy,dir.xy));
    float b=dot(eye.xy,dir.xy);
    float ang=.98-.078*age-.317*rise-.722*roll-.73*enter;
    float iris=length(q);
    float noon=arrive(218.84,219.997);
    vec3 c=mix(vec3(.009,.015,.023),vec3(.094,.038,.013),lightup);
    // Three shells of different physical radii. The outermost is lined with
    // proof sheets. Open areas of the inner brass frames reveal it behind.
    for(int i=0;i<3;i++){
        float I=float(i);
        float r=1.5-I*.246;
        float z=(-b+sqrt(b*b+(r*r-dot(eye.xy,eye.xy))*a))/a;
        vec3 pos=eye+dir*z;
        float az=atan(pos.y,pos.x)+ang;
        vec2 g=vec2(az/tau*(36.-6.*I),pos.z*(2.9-1.45*step(.5,I)));
        vec2 id=floor(g);
        vec2 uv0=fract(g);
        vec2 h=abs(uv0-.5);
        vec2 bd=.5-h;
        float rnd=hash(id+I*39.);
        float yaw=.5+.5*cos(az*4.+.36*age);
        float gate=fract((az+.031)/tau);
        float lane=floor(gate*4.);
        float run=arrive(210.25,217.013+.305*lane);
        float pass=arrive(216.753+lane*.322,217.2+lane*.322);
        float seq=pos.z-2.*lift+eye.z*.05;
        float flick=gauss(seq-run*8.4+4.32+.61*sin(az*3.),.31);
        float w=arrive(211.9+.42*lane+1.8*rnd,216.84+.23*lane);
        float fill=sat(.16+.2*yaw+.462*w+.22*pass);
        vec3 env=mix(ice13,brass,sat(.42*rnd+.14*yaw+.54*w+.41*pass));
        vec3 s=vec3(.026,.019,.016);
        float spec=pow(yaw,7.);
        float edge=mound(bd.x,.026)+mound(bd.y,.021);
        float vis=1.-S(5.7,23.,z);
        if(i==0){
            vec2 tile=(uv0-.5)*vec2(1.097,1.087)+.5;
            float sh=step(0.,min(tile.x,tile.y))*step(max(tile.x,tile.y),1.);
            vec2 st=fract(tile*vec2(.711,.818)+vec2(.11,rnd));
            float ink0=textureLod(syntaxPlate,st,clamp(1.94+log2(z)+1.07*rise,0.,6.)).r;
            float glow=.159+.731*smoothstep(.57,.924,rnd+.026*sin(23.*rnd+T));
            float litUnit=step(rnd,.115+.39*pass+.236*noon);
            vec3 ground=vec3(.012,.021,.028)+env*.037*(.25+spec)+env*.033*fill;
            s+=sh*(ground+env*(.256+ink0)*fill*glow*(.6+.95*litUnit)+ice13*ink0*.36*(1.-pass));
            s+=env*(.227+spec*.21)*edge;
            s+=env*.34*sh*exp(-46.*(tile.y+.04));
            s+=env*mound(h.y-.357,.006)*sh*.196;
            s+=env*flick*.96*(.26+ink0);
            s+=brass*lightup*(.31*litUnit+.198*edge)*(.5+.5*rnd);
            c=mix(c,s,vis);
        }else{
            float size=i==1?.049:.019;
            float bar=1.-S(size,size+.006,bd.x);
            float sill=1.-S(size*.51,size*.51+.003,bd.y);
            float on=bar+sill-bar*sill;
            float gleam=mound(bd.x-size*.87,.005)+mound(bd.y-size*.41,.003);
            vec3 frame=vec3(.027,.019,.017)+brass*(.064+.19*spec+.086*pass)*(1.-sill*.58);
            frame+=brass*(.249+spec*.86+lightup*.473)*gleam;
            frame+=brass*(.18+.38*pass)*mound(bd.y-size*.22,.002);
            c=mix(c,frame,vis*on);
            float diode=mound(length(vec2(bd.x,bd.y*2.)),.032);
            c+=brass*diode*(.52+flick+pass)*1.74*vis;
            // Thin hanging chains, with pulses rising over successive tiers.
            float wire=bd.x-.187-.086*sin(pos.z*3.7+floor(g.x));
            c+=env*(.23*mound(wire,.004)+.091*mound(wire,.018))*vis;
            c+=env*gauss(wire,.014)*gauss(fract(g.y*.333-age*.61+rnd*.1)-.5,.073)*2.8*vis;
        }
        c+=brass*.086*mound(z-2.5,.54)*edge;
    }
    float track=atan(q.y,q.x);
    float r0=max(.009,iris);
    float lanes=abs(fract(track/tau*4.+.5+.018/r0+ang)-.5);
    float hot=mound(lanes,.00154/r0);
    float point=gauss(iris-.824+.812*arrive(216.425,218.418),.043);
    c+=brass*(.51+point*3.)*hot*arrive(215.,216.78);
    c+=brass*gauss(iris,.177)*(.187+.523*lightup);
    c+=brass*(.084*gauss(iris,.40)+.022)*(.5+.5*sin(track*48.));
    c+=dust(p,19.,1.58)*.52;
    c*=1.-.752*(1.-S(-.149,.28,p.x))*bu;
    float title=arrive(218.79,219.482);
    float shade=1.-S(.045,.254,rounded(p-vec2(.0,-.07),mix(vec2(.394,.282),vec2(.683,.199),title),.09));
    c*=1.-.91*roll*gauss(p.x-.408,.479)*gauss(p.y+.039,.476);
    float readMask=1.-S(-.06,.205,rounded(p-vec2(.39,-.111),vec2(.37,.148),.063));
    c*=1.-.92*arrive(209.49,210.016)*(1.-arrive(216.13,216.81))*(.642+.358*readMask);
    float shock=abs(T-220.237);
    c+=brass*(gauss(iris-2.13*shock,.034)*gauss(shock,.326)*.74*(1.-shade*.957)+gauss(iris,.72)*gauss(shock,.056)*(.059+1.52*(1.-shade)));
    // Keep the kernels and attribution in front of the specular rails.
    float reading=arrive(208.59,209.39)*(1.-arrive(218.41,218.96));
    float field=1.-S(-.04,.145,rounded(p-vec2(.373,-.064),vec2(.386,.353),.056));
    c*=1.-reading*field*(.57+.22*roll);
    return c*wt;
}
// Intersect the camera's primary ray with the tilted paper disc. The dust
// has the same pitch, arm offsets and lens position as orrery() in folio.py,
// so it follows the paper through the pullback instead of sliding over it.
vec3 starDust(vec2 p){
    float depart=S(233.747,235.255,T);
    float rise=S(232.265,232.878,T)*(1.-depart);
    if(rise<.0005)return vec3(0.);
    float age=T-232.34;
    float tilt=1.115-.433*S(232.307,234.132,T);
    float cam=.653+1.756*S(232.232,234.064,T)+1.347*depart;
    float lens=(1342.-219.*S(232.21,234.14,T))*(1.-pow(depart,1.29));
    vec2 q=rot(.371-.136*age)*(p+vec2(0.,95./1080.))*1080./lens;
    float h=cos(tilt)-q.y*sin(tilt);
    if(h<.03)return vec3(0.);
    float y=q.y*cam/h;
    vec2 polar=vec2(q.x*(cam+y*sin(tilt)),y);
    float r=length(polar);
    if(r>2.4)return vec3(0.);
    vec2 drift=rot(-age*.537)*polar;
    float grain0=fb(drift*7.16+74.);
    float phase=atan(drift.y,drift.x)-2.49*r+.418*inversesqrt(max(.031,r));
    float depth=0.;
    for(int i=0;i<6;i++){
        float arm=float(i);
        float outer=1.766*(.724+.276*sq(sin(1.764*arm)));
        float axial=phase-arm*pi/3.-sin(arm*3.248)*.455+.28*(grain0-.485);
        float delta=2.*abs(sin(axial*.5))*r;
        float fall=1.-S(.65*outer,1.239*outer,r);
        depth+=fall*(.62*mound(delta,.047+.054*r)+.65*mound(delta,.16+.08*r));
    }
    vec2 shear=rot(-.63*r)*drift;
    float ash=fb(shear*34.+.74*grain0+5.78);
    float light=fb(shear*4.3+ash*.403+7.84);
    float chroma=fb(drift*1.73+37.161);
    vec3 tint=mix(vec3(.449,.566,.651),vec3(1.16,.56,.199),S(.29,.54,chroma));
    float glow=pow(max(.001,(ash*.72+light*.59+grain0*.58)-.18),3.6);
    float detail=1.-.6*S(.41,.745,fb(shear*11.92+grain0*.68-11.));
    vec3 clouds=tint*depth*glow*detail*(.671*gauss(r-.617,.848)+.14);
    clouds+=brass*(.39*mound(r,.246)+.19*mound(r,.551))*(.31+ash*grain0);
    return clouds*rise*.748;
}
vec3 loft(vec2 p){
    vec2 q=rot(.087*sin(T*.732))*(p-vec2(0.,-.079));
    float z=T-221.04;
    float wave=arrive(226.16,232.72);
    float pull=arrive(231.912,234.757);
    float a=atan(q.y,q.x),r=max(.004,length(q));
    float v=sin(z*.711);
    vec3 red=vec3(1.34,.342,.064);
    vec3 env=mix(brass,red,.31*wave+.11*v);
    float shaft=fb(vec2(a*15.+sin(r*3.8+z),r*2.54-.81*z));
    vec3 c=env*(.033+.32*shaft*shaft)*gauss(r,.52+.43*wave);
    for(int i=0;i<3;i++){
        float u=float(i);
        vec2 uv=vec2(a/tau*(59.+u*17.),.612/r+z*(.624+u*.29+wave*.21));
        float rnd=hash(floor(uv));
        vec2 cp=fract(uv);
        float ray0=mound(cp.x-.5,.012)*gauss(cp.y-.5,.294);
        c+=env*ray0*(.08+.581*step(.924,rnd)+wave*.154)*S(.017,.164,r);
        c+=brass*gauss(length(cp-.5),.032)*step(.83,rnd)*.74;
    }
    c+=env*(.14+.12*wave)*mound(r,.214);
    c+=dust(p,151.,1.57)*.64;
    c*=.17+.83*max(S(-.117,.49,p.x),pull);
    float table=arrive(228.273,228.884)*(1.-arrive(232.187,232.716));
    c*=1.-table*(.9*S(-.29,.153,p.x)+.066);
    c+=ice13*(.017+.063*shaft*shaft)*table*gauss(r,.93);
    c+=env*gauss(r,.263)*gauss(T-232.48,.168)*.197;
    c*=1.-.814*arrive(232.057,232.912);
    return c*(1.-.86*pull)+starDust(p);
}
vec3 render(vec2 p){
    vec3 c=vec3(.012,.012,.014);
    if(T<209.9){
        vec2 v=rot(.537)*p;
        float ann=fb(vec2(v.y*2.+T*.054,sin(v.x*3.+T*.138)*.9));
        c+=vec3(.127,.312,.41)*ann*ann*gauss(length(p),.823);
        c+=brass*.03*gauss(length(p-vec2(.27,-.1)),.34)+dust(p,6.,.53)*.46;
    }
    if(T>208.36&&T<222.49)c=mix(c,stacks(p),arrive(208.36,209.84));
    if(T>220.36)c=mix(c,loft(p),arrive(220.38,222.46));
    c*=1.-.94*arrive(234.16,235.289);
    if(T>234.12){
        // A window lights up underneath the shrinking galaxy. Match the
        // focal centre and the first exposure of lights() in window.glsl.
        float glow=arrive(234.12,235.529);
        float settle=arrive(234.88,236.922);
        vec2 q=(p+vec2(0.,95./1080.))*vec2(.5625,1.)*(1.195-.195*settle)+vec2(.502,.528);
        float lod=6.8-2.66*settle;
        vec3 row=textureLod(windows,q,lod).rgb;
        vec3 lamp=textureLod(windows,q,6.51).rgb;
        c+=glow*(row*(.64+.153*settle)+lamp*.28);
        c+=brass*glow*(.037*gauss(length(p),.74)+.186*gauss(length(p+vec2(0.,95./1080.)),.21));
    }
    return c*(1.-.83*S(.27,.417,p.y));
}
