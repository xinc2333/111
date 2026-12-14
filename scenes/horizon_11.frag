in vec3 dir;
out vec4 frag;
vec3 sky11(vec3 rd){
    float y=max(rd.y,.0);
    float mu=dot(sun,rd);
    vec3 sky=mix(vec3(1.21,.708,.377),vec3(.205,.414,.629),smoothstep(-.087,.49,y));
    sky+=hot*.306*shine(y,.093);
    vec2 p=rd.xz/(y+.08)*vec2(1.37,2.75);
    p+=vec2(clockS*.037,0.);
    float grain=turbulence(p*.56+2.23);
    float billow=turbulence(p*1.6+grain*1.81);
    float cut=billow*.517+grain*.716;
    vec3 cumulus=mix(vec3(.364,.346,.391),vec3(1.21,.807,.447),satur(1.02-(cut-.44)*1.9));
    cumulus+=gleam*shine(cut-.611,.079)*.437;
    sky=mix(sky,cumulus,smoothstep(.518,.664,cut)*.823*smoothstep(.011,.133,y));
    float m=max(.0,mu);
    sky+=hot*(.41*pow(m,29.)+.86*pow(m,201.))+gleam*1.18*smoothstep(.99943,.99965,m);
    float h=rd.y;
    float ridge=.082*turbulence(rd.xz*11.)+.037*turbulence(rd.xz*39.)-.026;
    ridge*=.44+.84*smoothstep(.06,.35,abs(rd.x-.276));
    if(h<ridge)sky=mix(vec3(.407,.38,.414)+hot*.266*pow(m,9.),sky,.34+.61*smoothstep(.0,.09,ridge-h));
    // A small flock crosses the gap between the island and the sun.
    if(rd.z>.43&&rd.y>.0&&rd.y<.53){
        vec2 screen=rd.xy/rd.z;
        for(int j=0;j<9;j++){
            float q=float(j);
            float tick=clockS*4.8+q*2.84;
            vec2 loc=vec2(-.661+.169*clockS-q*.056,.134+.04*sin(clockS*.84+q)+.047*cos(8.*q)+.008*q);
            float w=.019+.016*hash2(vec2(q,1.));
            vec2 u=(screen-loc)/w;
            float s=abs(u.x);
            float wing=.117*sin(4.*s)+sin(tick)*.32*s+.153*s;
            float bird=(1.-smoothstep(.047,.116,abs(u.y-wing)))*(1.-smoothstep(.31,1.,s));
            sky=mix(sky,vec3(.076,.055,.047),bird*.91);
        }
    }
    return sky;
}
float seaHeight(vec2 q){
    float a=0.;
    float w=.204;
    vec2 p=q;
    for(int j=0;j<6;j++){
        float f=float(j);
        vec2 v=vec2(.22,.622)*p;
        v+=.71*noise2(v*.72+19.);
        float g=sin(v.y+.25*v.x-clockS*(1.43+.741*f)+.622*cos(v.x+clockS));
        a+=w*(g-.181*g*g);
        p=mat2(1.91,.763,-.763,1.91)*p+7.61;
        w*=.52;
    }
    return a;
}
vec3 ocean(vec3 rd){
    float d=-(eye.y+1.46)/rd.y;
    float h=0.;
    for(int j=0;j<4;j++){
        h=seaHeight(eye.xz+rd.xz*d);
        d=mix(d,-(eye.y+1.46-h)/rd.y,.712);
    }
    vec2 p=eye.xz+rd.xz*d;
    float eps=clamp(d*.0012,.013,.421);
    vec2 grad=vec2(seaHeight(p+vec2(eps,0))-seaHeight(p-vec2(eps,0)),seaHeight(p+vec2(0,eps))-seaHeight(p-vec2(0,eps)))*.5/eps;
    vec3 n=normalize(vec3(-grad.x,1.,-grad.y));
    vec3 ref=reflect(rd,n);
    float fresnel=pow(satur(1.-dot(-rd,n)),3.2);
    float mu=max(0.,dot(ref,sun));
    vec3 water=mix(vec3(.017,.157,.211),vec3(.084,.523,.54),smoothstep(-.42,.29,h));
    water*=.77+.23*max(dot(sun,n),0.);
    vec3 sky=mix(vec3(1.,.67,.413),vec3(.17,.383,.58),smoothstep(.02,.74,ref.y));
    vec3 c=mix(water,sky,.122+.767*fresnel);
    c+=hot*(.36*pow(mu,21.)+.57*pow(mu,125.)+3.78*pow(mu,650.));
    float edge=min(length((p-vec2(-5.51,19.))/1.4),length((p-vec2(6.92,19.24))/1.13));
    float swirl=turbulence(p*2.64+grad*2.3+vec2(0.,clockS*.91));
    float foam=smoothstep(.67,.845,swirl+.374*shine(edge-1.23,.45)+h*.53);
    c=mix(c,vec3(.891,.907,.814),foam*.78);
    return mix(c,vec3(.786,.611,.492),smoothstep(16.,261.,d)*.92);
}
void main(){
    vec3 rd=normalize(dir);
    vec3 col;
    if(rd.y<-.004)col=ocean(rd);
    else col=sky11(rd);
    frag=vec4(grade(col),1.);
}
