// The generated image is a flat print in Gemini, held at a real focus distance.
// The moving bust and loss of balance in the preceding shot are all live 3D.
vec3 toy10(vec2 xy){
    float out10=ramp(162.859,163.603,T);
    float drop=ramp(164.57,165.26,T);
    float spin=.039*out10-.098*drop;
    vec2 anchor=mix(vec2(783.,490.),vec2(1159.,454.),out10);
    vec2 q=rot(spin)*(xy-anchor);
    float scale=1.082-.386*out10-.016*sin(2.*T)+drop*.42;
    q/=scale*(1.+q.x*.000102*out10);
    q.y+=13.*sin(5.*T)+785.*drop;
    vec3 bg=vec3(.042,.044,.048)+dust(xy/1109.,28.,.21)*.22;
    bg+=vec3(.134,.094,.052)*gauss(xy.x-258.,753.)*gauss(xy.y-801.,431.);
    float d=rounded(q,vec2(960.,540.),27.);
    vec2 st=q/vec2(1920.,1080.)+.5;
    vec3 pic=texture(collectible,st).rgb;
    vec3 c=bg+vec3(.237,.119,.041)*gauss(d,106.);
    c=mix(c,pic,(1.-S(-1.,1.,d)));
    c+=ivory*(.72*gauss(d,1.45)+.109*gauss(d,5.));
    float shine=gauss(q.x+q.y*.42+1461.-2336.*out10,147.);
    c+=ivory*.153*shine*(1.-S(-3.,0.,d));
    return c;
}
vec3 render(vec2 p){
    vec2 xy=p*1080.+vec2(960.,540.);
    vec3 c=background10(xy);
    if(T<160.449)c=cornea(xy);
    if(T>160.29&&T<163.029)c=mix(c,room10(xy,false),ramp(160.298,160.427,T));
    if(T>162.753&&T<165.29){
        float curtain=ramp(162.768,163.026,T);
        float d=curtain*1.42-xy.y/1080.-.21;
        c=mix(c,toy10(xy),S(-.15,.08,d));
        c+=ivory*(1.24*gauss(d,.052)+.52*gauss(d,.193));
    }
    c*=1.-.683*gauss(xy.x-1431.,394.)*gauss(xy.y-190.,169.)*ramp(160.316,160.523,T)*(1.-ramp(161.04,161.51,T));
    float pop=gauss(T-160.352,.07);
    c+=ivory*pop*(.92+gauss(length(xy-vec2(702.,471.)),662.));
    if(T>164.71)c=mix(c,room10(xy,true),ramp(164.721,165.108,T));
    return c*(1.-.858*S(838.,988.,xy.y));
}
