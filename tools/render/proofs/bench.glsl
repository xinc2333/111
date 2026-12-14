uniform sampler2D grainMap;
float cubic12(float a,float b,float x){
    float u=sat((x-a)/(b-a));
    return u<.5?4.*u*u*u:1.-4.*(1.-u)*(1.-u)*(1.-u);
}
vec3 stone12(vec2 p){
    // A broad graphite reading slab floats on the same dark axis throughout
    // the handoff. Copper index marks slide underneath the two codices.
    float f=60.*T;
    float handoff=cubic12(12289.,12373.,f);
    float macro=cubic12(12795.,13110.,f);
    vec2 x=p*1080.+vec2(960.,540.);
    vec2 q=(x-vec2(960.,540.))/(1.+.33*macro)+vec2(960.,540.);
    q.x+=1368.*handoff;
    vec3 fibre=texture(grainMap,q/2048.).rgb-.5;
    float brush=noise(q*vec2(.00148,.412));
    float r=q.x+.366*q.y;
    float lamp=gauss(r-1473.,714.)+gauss(r-2042.,551.);
    float fine=gauss(q.y-65.,.724)+gauss(q.y-70.,.649);
    float key=gauss(r-1780.,492.);
    vec3 c=vec3(.055,.053,.052)+vec3(.116,.101,.085)*lamp*(.51+.37*brush+.239*fibre.z);
    c+=bronze*.126*key*gauss(q.x+.13*q.y-1963.,295.);
    float col=mod(q.x+2.,18.);
    float marks=gauss(col-2.,.73)*step(abs(q.y-77.),3.+6.*step(72.,mod(q.x+2.,90.)));
    c+=bronze*.35*lamp*(fine+marks);
    c*=1.-.88*S(.27,.448,p.y);
    c+=ivory*.014*hash(floor(q));
    if(f>14101.){
        c=mix(c,vec3(.062,.054,.044),S(14112.,14212.,f));
        c=threshold15(c,p,f);
    }
    return c;
}
vec3 render(vec2 p){
#if SEA == 1
    float fade=cubic12(200.986,201.864,T);
    if(fade<1.)return mix(crossSection(p)*(1.-.961*(1.-S(-.17,.102,p.x)))*(1.-.819*S(.316,.445,p.y)),stone12(p),fade);
#endif
    return stone12(p);
}
