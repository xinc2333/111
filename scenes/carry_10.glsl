// The supplied photo stays registered to the chair during the focus pull.
// Glass, chromium, acrylic and the paper print have different specular widths.
vec3 glass10(vec3 c,vec2 v,float d,float z,float travel){
    float rim=d*z;
    float face=1.-S(-1.,.7,rim);
    float stripe=v.x+.402*v.y-travel;
    float side=noise(v*vec2(.036,.21));
    float soft=gauss(stripe,112.)+.39*gauss(stripe-241.,61.);
    float reflect=.162*gauss(stripe,61.)+.074*soft+.063*gauss(v.y+309.,167.);
    float box=rounded(rot(.376)*(v-vec2(travel-81.,168.)),vec2(169.,531.),16.);
    float lcd=gauss(v.y+281.,77.)*gauss(v.x-21.,152.);
    float dusting=noise(v*.73);
    vec3 glass=ivory*reflect*(.379+.253*side+.263*gauss(rim,24.));
    glass+=vec3(.386,.591,.837)*(.077*gauss(box,15.)+.057*lcd);
    glass+=ivory*(dusting-.53)*.014;
    c+=glass*face;
    c+=mix(vec3(.223,.432,.567),ivory,S(-197.,376.,stripe))
       *(.631*gauss(rim-1.,1.07)+.052*gauss(rim+2.,4.7))*(.51+.54*soft+.21*side);
    return c;
}
vec2 chatCoords(vec2 xy){
    float dock=ramp(165.837,166.517,T);
    vec2 screen=rot(-.028+.065*dock+.009*sin(3.*T))*(xy-vec2(960.-431.*dock,474.+21.*dock));
    return screen/((1.092-.355*dock+.017*cos(3.2*T))*(1.-screen.x*.000061));
}
vec3 toyLens(vec2 st,float paper,float z){
    float u=st.x;
    float v=st.y;
    float focus=S(.218,.409,u)*(1.-S(.55,.666,u))+.277*gauss(v-.695,.197);
    float coc=(1.-min(1.,focus))*(1.435-paper);
    float lod=clamp(log2(.881/z)+coc,0.,3.2);
    vec3 imprint=textureLod(collectible,st,lod).rgb;
    vec3 diffuse=textureLod(collectible,st,lod+1.271).rgb;
    vec3 col=imprint+.113*(imprint-diffuse);
    float dist=length((st-vec2(.515,.818))/vec2(.214,.086));
    float spec=.185*gauss((dist-1.)*54.,1.4)*S(.808,.861,v);
    float downlight=gauss(u-.55-.083*sin(T*2.53),.217)*gauss(v-.931,.081);
    col+=ivory*(spec+.24*downlight*col.r);
    col+=bronze*.097*gauss(u-.952,.172)*gauss(v-.132,.21);
    return col;
}
vec3 flyprint(vec2 xy,vec3 back){
    float phase=ramp(164.45,165.072,T);
    float above=ramp(165.418,165.813,T);
    float flush=ramp(162.926,163.607,T);
    // A C1 camera track meets three fixed cues on the supplied print
    // in order: wheels, cuff, near eye. Decelerate into the title frame.
    float u=clamp((T-162.733)/.874,-.164,1.);
    vec2 anchor=vec2(765.+411.*u*(1.281+u*(.438-.719*u)),502.-40.*flush);
    vec2 screen=chatCoords(xy);
    vec2 q=rot(.032*flush)*(xy-anchor);
    float scale=( .946-.251*flush-.014*sin(2.*T))*(1.+q.x*.000089*flush);
    q.y+=6.*sin(3.*T)*scale;
    float bow=sin(pi*phase);
    q=mix(q,screen-vec2(283.,-26.-377.*above),phase);
    q+=vec2(-87.,53.)*bow;
    q=rot(.083*bow)*q;
    float z=mix(scale,.204,phase);
    q/=z;
    q.x/=(1.-.103*bow+.000042*bow*q.y);
    float d=rounded(q,vec2(960.,540.),8.+86.*phase);
    vec2 st=q/vec2(1920.,1080.)+.5;
    vec3 pic=toyLens(st,flush,z);
    float mask=1.-S(.932,1.,phase)*S(214.,224.,-screen.y);
    vec3 c=back;
    c*=1.-.678*gauss(max(d*z-19.,0.),51.-26.*phase)*mask;
    c+=bronze*.109*gauss(d*z,89.)*(1.-phase);
    float board=rounded(q-vec2(3.,10.)/z,vec2(962.,542.),11.+87.*phase);
    c=mix(c,vec3(.358,.266,.163)+.19*noise(q*.037),mask*(1.-phase)*(1.-S(-.6,.83,board*z)));
    c=mix(c,pic,(1.-S(-.77,.56,d*z))*mask);
    c+=ivory*gauss(d*z,1.21)*.37*mask;
    c+=bronze*gauss(d*z-2.,2.91)*gauss(q.y+376.,201.)*.118*mask;
    c+=ivory*.092*gauss(q.x+q.y*.42+1461.-2236.*flush+2111.*phase,147.)*(1.-S(-3.,0.,d))*mask;
    return c;
}
