// Two crossing trains of gravity waves. Use a bounded steepness correction
// on each mode so backlit crests break up into short, irregular glints.
float seaHeight(vec2 p){
    float h=0.,w=.202;
    for(int j=0;j<6;j++){
        float phase=dot(p,vec2(.102,.714))-clockS*(1.63*exp2(.5*float(j)));
        float gust=noise2(.479*p+vec2(.17*clockS,.0));
        float g=sin(phase+.54*cos(p.x*.701+clockS)+.276*sin(.459*p.y+.239*p.x)+1.35*gust);
        h+=w*(g+.168*g*g);
        p=mat2(1.74,1.064,-1.064,1.74)*p+7.61;
        w*=.503;
    }
    return h;
}
vec3 ocean(vec3 rd){
    // Keep the first root bracketed at grazing angles. A simple iterative
    // height correction folds the surface over itself near the horizon.
    float y=eye.y+1.46;
    float d0=(y-.47)/(-rd.y),d1=(y+.47)/(-rd.y);
    float u=.47,v=-.47;
    for(int j=0;j<8;j++){
        float d=mix(d0,d1,clamp(u/(u-v),.19,.81));
        float delta=y+d*rd.y-seaHeight(eye.xz+rd.xz*d);
        if(delta>0.){d0=d;u=delta;}else{d1=d;v=delta;}
    }
    float d=mix(d0,d1,u/max(.000001,u-v));
    float h=y+d*rd.y;
    vec2 p=eye.xz+rd.xz*d;
    float eps=clamp(d*.0017,.012,.573);
    vec2 e=vec2(eps,0.);
    vec2 grad=vec2(seaHeight(p+e)-seaHeight(p-e),seaHeight(p+e.yx)-seaHeight(p-e.yx))*(.5/eps);
    vec2 flow=p+vec2(-.13,.63)*clockS;
    vec2 breeze=vec2(noise2(flow*31.7),noise2(flow*31.9+17.4))-.5;
    grad+=breeze*.146*(1.-smoothstep(7.,29.,d));
    vec3 n=normalize(vec3(-grad.x,1.,-grad.y));
    vec3 ref=reflect(rd,n);
    float fresnel=pow(satur(1.-dot(-rd,n)),4.6);
    float mu=max(0.,dot(ref,sun));
    vec3 water=mix(vec3(.044,.038,.027),vec3(.288,.197,.139),smoothstep(-.37,.37,h));
    vec3 sky=mix(vec3(.959,.624,.351),vec3(.266,.206,.168),smoothstep(.02,.74,ref.y));
    vec3 c=mix(water,sky,.107+.752*fresnel);
    c+=hot*(.267*pow(mu,21.)+.575*pow(mu,152.)+3.97*pow(mu,716.));
    // Sheared spindrift at the waterline and lace left behind the crest.
    float edge=min(length((p-vec2(-5.51,19.))/1.4),length((p-vec2(6.92,19.24))/1.13));
    float wake=shine(edge-1.21,.43);
    float whitecap=smoothstep(.061,.298,h+.22*wake+.044*grad.y);
    vec2 surface=flow+grad*.372;
    float spray=turbulence(surface*vec2(3.17,5.98)+.79*turbulence(surface*2.46));
    float rim=shine(spray-.58,.043);
    float foam=whitecap*(.119+.541*smoothstep(.47,.61,spray)+.287*rim);
    foam+=wake*.38*smoothstep(.25,.61,spray);
    // Advect torn bubble rafts over the crests. The gradient is part of
    // the moving wave, so the air cells stretch with the breaking water.
    float offshore=smoothstep(.812,1.834,clockS)*(1.-smoothstep(9.,33.,d));
    if(offshore>.0001&&foam>.001){
        vec2 drift=flow+grad*.109+.087*vec2(1.,-.72)*sin(3.53*surface.x+1.961*surface.y+clockS);
        vec2 rafts=drift*vec2(14.61,23.23)+.58*spray;
        float porous=turbulence(rafts*.459)+.21*noise2(rafts*3.82)+.09*breeze.x;
        float air=1.-smoothstep(.46,.72,porous);
        float curve=shine(porous-.707,.046);
        float bits=shine(noise2(rafts*1.13)-.572,.073);
        float film=smoothstep(.34,.77,spray+.164*grad.x);
        float thread=air*film*.974+.512*curve+.327*bits*film+.071*air;
        float lace=whitecap*(.613*thread+.132*rim+.052*air);
        lace+=wake*(.233*thread+.226*bits+.083);
        float firefly=shine(noise2(rafts*2.13)-.922,.054)*whitecap;
        foam=mix(foam,lace+firefly*.526,offshore);
        c+=offshore*hot*(.145*rim+.21*curve+.17*air)*whitecap*pow(mu,27.);
    }
    c=mix(c,vec3(.927,.821,.673)*(.93+.143*breeze.x),min(.92,foam));
    return mix(c,vec3(.784,.501,.291),smoothstep(17.,232.,d)*.94);
}
