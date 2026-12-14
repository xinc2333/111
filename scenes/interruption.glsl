// The browser remains live under each shutter until the corresponding leaf lands.
vec3 shutter(vec2 p,vec3 image){
    float n=clamp(floor((p.x+.89)*5./1.78),0.,4.);
    float x=p.x-(n-2.)*.356;
    float drop=T-37.144-.081*(n<.5?0.:n<1.5?2.:n<2.5?4.:n<3.5?3.:1.);
    float hit=gauss(drop-.139,.034);
    float brake=sat(drop/.141);
    float h=p.y+.524-1.092*brake*brake;
    float gap=.178-abs(x);
    float rib=gauss(gap-.018,.0012)+.41*gauss(gap-.021,.00067);
    float brushed=noise(vec2(68.,2155.)*p);
    float blue=gauss(x-.083-.064*sin(8.*T+.56*n),.082);
    float rim=gauss(gap,.004)+.32*gauss(gap-.008,.001);
    vec3 iron=ink+vec3(.044,.046,.055)*(.38+brushed+blue+.52*rim);
    float edge=gauss(gap-.003,.0007);
    iron+=bronze*(.046*rim+.23*edge+.038*rib);
    float stud=length(vec2(abs(x)-.132,abs(p.y+.031)-.374));
    iron+=bronze*.316*(gauss(stud-.0091,.0011)+.5*gauss(stud,.003));
    iron+=fire*(.73*gauss(h,.007)+.27*gauss(h+.015,.062)+.124*hit);
    float release=ramp(37.693,38.191,T);
    iron*=1.-.63*gauss(length(p*vec2(1.,1.45)),.454);
    iron+=fire*gauss(gap,.0015)*(.27+.59*hit)*(1.-.81*release);
    image*=1.-.38*gauss(h,.038);
    return mix(image,iron,1.-S(-.001,.001,h));
}
vec3 render(vec2 p){
    vec3 c=base(p);
    if(T<37.627){
        float arrive=ramp(34.147,34.861,T);
        float look=ramp(35.256,35.937,T);
        float z=.006+1.010*arrive+.128*look+.077*ramp(35.921,37.151,T);
        vec2 anchor=vec2(.693,-.118);
        vec2 loc=mix(anchor,vec2(0.,-.067-.013*look),arrive);
        if(T<34.863){
            // Follow one individual from the rim of the last zero, then
            // watch the glass unfold from that same point.
            vec3 crowd=seats(anchor+(p-anchor)/(1.+.52*arrive),c);
            c=mix(crowd,c,ramp(.36,.91,arrive));
        }
        c=display(p,z,.054*(1.-arrive),.071*(1.-arrive)-.027,loc,ramp(.0,.049,arrive),true,c);
    }
    if(T<37.14)return c;
    vec2 q=p;
    float impact=gauss(T-37.613,.174);
    q.y+=.009*impact*sin(179.*T);
    q.x+=.004*impact*sin(134.*T);
    c=shutter(q,c);
    float pulse1=gauss(T-37.174,.033);
    float latch=ramp(37.539,37.762,T);
    float beam=gauss(T-37.753,.057);
    c+=fire*pulse1*.194;
    // Five incandescent stops in the rail. Mechanical impact travels inwards.
    float slot=clamp(floor((p.x+.36)*5./.72),0.,4.);
    float d=rounded(p-vec2((slot-2.)*.144,.041),vec2(.062,.005),.003);
    float lit=ramp(37.547,37.609,T-slot*.039);
    c+=fire*lit*(.71*gauss(d,.004)+.114*gauss(d,.039));
    c+=fire*latch*(.125+.144*beam)*gauss(length(p-vec2(-.131,-.082)),.148);
    c+=fire*beam*.49*gauss(p.y-.041,.034)+bronze*dust(p,7.,.96)*.472;
    return T>38.99?examLeaf(p,c):c;
}
