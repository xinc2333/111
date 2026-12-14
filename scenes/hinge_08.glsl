const vec3 ember=vec3(1.16,.187,.045);
const vec3 goldLamp=vec3(1.269,.725,.317);
float maskD(float d){return 1.-S(-.68,.68,d);}
vec3 sparksInSky(vec2 v,float dt,float radius,float seed,vec3 col){
    if(dt<0.||dt>2.426)return vec3(0);
    float amt=1.-exp(-dt*2.95);
    float glint=exp(-dt*2.15);
    vec2 q=v-vec2(0.,68.*dt*dt);
    float r=length(q);
    float a=atan(q.y,q.x)/tau+.5;
    vec3 b=col*(.786*gauss(r,41.)*exp(-8.*dt)+.21*gauss(r,169.)*glint);
    for(int j=0;j<3;j++){
        float n=86.-16.*float(j);
        float h=a*n+seed+float(j)*4.72;
        float k=floor(h);
        float ran=hash(vec2(k,seed+float(j)));
        float d=r*(fract(h)-.23-.55*ran)*tau/n;
        float l=radius*amt*(.72+.28*ran)*(1.-.26*float(j));
        float castoff=(r-l)/radius;
        float fog=gauss(d,3.8)*gauss(castoff,.071);
        float line=gauss(d,1.2+.78*ran)*gauss(castoff,.19);
        float strobe=.56+.44*cos(ran*12.+r*.063+21.*dt);
        b+=mix(col,ivory,ran*.59)*(.19*line+.66*fog+1.19*gauss(d,2.7)*gauss(r-l,4.3))*glint*(.54+strobe)*ramp(.08,.36,dt);
    }
    return b;
}
// One schedule for the sky, the matte paper, the bevel and the glass.
// The first shell rises off the water just before the sheet is rolled up.
const vec4 bursts[7]=vec4[7](
    vec4(899.,213.,116.687,187.),vec4(279.,255.,117.657,236.),
    vec4(1597.,212.,118.232,242.),vec4(1728.,379.,118.756,157.),
    vec4(137.,418.,119.163,139.),vec4(1498.,344.,120.47,162.),
    vec4(304.,267.,121.546,223.));
const float seeds[7]=float[7](13.,7.,5.,3.,1.,11.,41.);
vec3 shellColor(int i){
    if(i==2)return vec3(.519,.687,1.069);
    if(i==3)return ember;
    return goldLamp*(i==0?.78:i==4?.57:i==5?.59:1.);
}
vec2 fireOrigin(int i){
    float drift=1.-ramp(117.126,119.329,T);
    return bursts[i].xy+(i==0?vec2(0.):vec2(122.,-39.)*drift);
}
vec3 fireworks(vec2 xy){
    vec3 sky=vec3(0.);
    for(int i=0;i<7;i++){
        float age=T-bursts[i].z;
        if(age<0.||age>2.426)continue;
        sky+=sparksInSky(xy-fireOrigin(i),age,bursts[i].w,seeds[i],shellColor(i));
    }
    return sky;
}
// A distant source gives a broad return on the facing edge of the
// receipt. The specular image stays near the curved edge of the phone.
vec3 incidentLight(vec2 xy,vec2 local,vec2 pivot,out vec3 specular){
    specular=vec3(0.);
    vec3 irradiance=vec3(0.);
    for(int i=0;i<7;i++){
        float age=T-bursts[i].z;
        if(age<0.||age>2.426)continue;
        vec2 lamp=fireOrigin(i);
        vec3 tint=shellColor(i);
        float signX=lamp.x>pivot.x?1.:-1.;
        float envelope=ramp(.0,.133,age)*exp(-1.772*age);
        float fall=gauss(length(xy-lamp),485.);
        irradiance+=tint*(.51+1.23*fall)*envelope*gauss(local.x-signX*397.,293.);
        vec2 center=vec2(signX*(391.-72.*age),lamp.y-428.);
        vec2 mirrored=(local-center)*vec2(-1.237,1.448);
        mirrored.x+=.29*mirrored.y;
        specular+=sparksInSky(mirrored,age,bursts[i].w,seeds[i],tint);
    }
    return irradiance;
}
// Defocused silk at the edge of the frame. The ribs trace meridians.
vec3 lantern(vec2 xy,vec3 bg){
    vec2 p=rot(.053*sin(T*1.951)+.093)*(xy-vec2(-33.,-11.));
    p.y-=179.;
    float u=p.y/142.;
    float m=sqrt(max(.001,1.-u*u));
    float theta=asin(clamp(p.x/(178.*m),-.999,.999));
    float slat=cos(theta*22.);
    float r=length(p/vec2(178.,142.));
    float da=abs(u);
    float warm=gauss(p.x,138.)*gauss(u+.07,.81);
    vec3 silk=vec3(.407,.055,.021)+vec3(.556,.196,.029)*warm;
    silk+=vec3(1.,.22,.036)*(.164*gauss(u,.314)+slat*.069);
    silk*=.82+.18*cos(theta*2.);
    vec3 c=bg+ember*.193*gauss(r,1.46);
    c=mix(c,silk,(1.-S(.948,1.065,r))*(1.-S(.864,.956,da)));
    float head=gauss(max(abs(p.x)-59.,0.),9.)*gauss(da-.948,.073);
    c=mix(c,vec3(.319,.079,.026)+goldLamp*(.187+gauss(p.x-37.,17.)*.63),head);
    c+=goldLamp*.627*gauss(da-.899,.033)*gauss(p.x,75.);
    vec2 fringe=p-vec2(0.,170.);
    float reach=gauss(max(abs(fringe.y-36.)-61.,0.),19.);
    c+=ember*.61*reach*gauss(fringe.x,23.+.046*fringe.y);
    return c;
}
vec3 holiday(vec2 xy){
    float drift=1.-ramp(117.126,119.329,T);
    vec2 q=xy+vec2(-122.*drift,39.*drift);
    vec2 p=q/1080.;
    float n=noise(3.5*p+T*.036);
    vec3 c=mix(vec3(.014,.023,.061),vec3(.141,.086,.126),S(.04,.791,p.y)*(.4+.6*n));
    c+=dust(p,17.,.22)*.55;
    c+=ember*(.128+.081*sin(T*3.))*(gauss(q.x-36.,451.)+gauss(q.x-1876.,365.))*gauss(q.y-712.,274.);
    // Staggered apartment blocks with a few radios blinking on rooftops.
    for(int j=0;j<3;j++){
        float z=float(j);
        vec2 b=q+vec2(14.*z*drift+424.89*z,0.);
        float scale=73.+z*59.;
        float block=floor(b.x/scale);
        float rnd=hash(vec2(block,z+7.));
        float h=667.+92.*z-191.*rnd;
        float x=fract(b.x/scale)-.5;
        float loc=abs(x);
        float dist=max((loc-.448)*scale,h-b.y);
        dist=min(dist,max((abs(x-.067)-.233)*scale,h-b.y-24.*rnd));
        vec2 tile=vec2(x*6.+3.,(b.y-h)/(19.+z*11.));
        float heat=hash(floor(tile)+block+z*.351);
        vec2 w=(fract(tile)-.5)*vec2(.897,1.13);
        vec3 town=mix(vec3(.086,.072,.092),vec3(.023,.026,.041),z*.46);
        town*=.966-.31*S(.21,.267,x);
        vec3 light=mix(vec3(.42,.635,1.),goldLamp,S(.49,.739,heat));
        town+=light*gauss(length(w),.247)*S(.45,.941,heat)*(.51+.22*rnd)*S(2.,19.,b.y-h);
        c=mix(c,town,S(7.+z,-6.-z,dist));
        c+=ember*.632*gauss(length(vec2(x*scale-3.,b.y-h+24.*rnd)),3.)*
           S(.1,.45,rnd)*(.61+.389*sin(5.*T+32.*rnd));
    }
    // Warm circles of confusion strung over the lane.
    for(int j=0;j<3;j++){
        float z=float(j);
        vec2 cell=q/(92.+z*49.)+vec2(4.68*z+.238*drift,0.);
        vec2 k=floor(cell);
        float u=hash(k+vec2(14.,z));
        float d=length(fract(cell)-.224-.551*vec2(hash(k+45.),hash(k+75.)));
        float r=.043+.134*hash(k+39.);
        c+=mix(ember,goldLamp,hash(k+6.))*(.73*gauss(d,r*.82)+.25*gauss(d-r,.032))*
           S(.553,.93,u)*S(410.,685.,q.y)*(.914+.086*sin(9.*u+4.*T));
    }
    c+=ember*.071*gauss(q.x-82.,122.)*S(243.,788.,q.y);
    c=lantern(xy+vec2(104.*drift,56.*drift),c);
    return c*(1.-.88*S(763.,1058.,q.y));
}
// The screen powers down on the reload axis. The glass carries both
// shots, including the trailing shell and apartment lights, until the
// terminal is at full intensity. Keep this in absolute song time.
vec3 hinge_08(vec2 xy,vec3 bg){
    if(T<121.604 || T>122.34)return bg;
    float wake=ramp(121.604,121.879,T);
    float change=ramp(121.646,122.034,T);
    float release=1.-ramp(121.946,122.332,T);
    float launch=ramp(121.93,122.28,T);
    float halfHeight=mix(858.,415.,change);
    vec2 q=xy-vec2(960.,mix(24.,75.,change)+halfHeight);
    q/=1.+q.x*.0009*.069*launch;
    q.y+=sin(2.08*T)*launch*3.4;
    vec2 dimensions=vec2(mix(530.,835.,change),halfHeight);
    float radius=mix(124.,59.,change);
    float edge=rounded(q,dimensions,radius);
    float lip=rounded(q,dimensions-vec2(mix(26.,28.,change)),radius-28.);
    float shell=maskD(edge);
    float face=maskD(lip);
    vec3 city=holiday(xy);
    vec3 glint=sparksInSky(xy-fireOrigin(6),T-bursts[6].z,bursts[6].w,seeds[6],goldLamp);
    float cut=1.-S(736.,985.,xy.y);
    float bounce=gauss(q.x+.71*q.y-674.+124.*sin(T*.89),63.)+.89*gauss(q.x+.71*q.y+811.,137.);
    float bevel=.416*gauss(edge+3.,2.6)+.461*gauss(edge+8.,.88)+.129*gauss(edge+12.,1.61);
    float spec=gauss(xy.x+.43*xy.y-518.+177.*change,89.);
    vec3 rim=vec3(.031,.024,.022)+bronze*bevel*(.443+1.06*bounce);
    rim+=ivory*(.139+.41*bounce)*gauss(edge+2.,1.97)+bronze*.132*gauss(lip+2.,1.51);
    vec3 image=vec3(.033,.037,.046)+vec3(.034,.023,.01)*gauss(q.y-138.,396.);
    float light=gauss(xy.x+.54*xy.y-1639.,157.)+.51*spec;
    image+=vec3(.089,.07,.057)*light;
    image+=bronze*.086*gauss(lip,79.)*(.47+.84*bounce);
    vec2 mirrored=xy-fireOrigin(6)-vec2(78.-51.*change,17.);
    mirrored.x+=.14*mirrored.y;
    vec3 echo=sparksInSky(mirrored*vec2(-1.147,1.076),T-bursts[6].z,bursts[6].w,seeds[6],goldLamp);
    image+=.125*city+.46*echo;
    vec3 surface=mix(rim,image,face);
    vec3 room=(.718*city+.787*glint)*(1.-.583*gauss(edge,28.));
    return bg+wake*release*cut*mix(room,surface,shell);
}
