// Local browser coordinates in a 1920 x 1080 aperture. The locks fall in
// front of the glass, stopping just clear of the disabled composer.
vec3 interlock(vec2 q, vec3 live){
    float j = clamp(floor((q.x+.804)*5./1.608),0.,4.)-2.;
    float local = q.x-j*.3216;
    float d = .1608-abs(local);
    if (d<0. || q.y<-.3715 || q.y>.221) return live;
    float fall = T - 37.013 - (j==0.?0.:j<0.?-.091*j:.091*j+.044);
    if (fall<=0.) return live;
    float age = sat(fall/.151);
    float hit = gauss(fall-.151,.026);
    float bounce = max(0.,fall-.151);
    float travel = mix(-.374,.221,age*age);
    travel -= .019*sin(92.*bounce)*exp(-bounce*39.);
    vec2 blade = vec2(local,q.y-travel);
    float lip = -blade.y;
    float key = gauss(local+.074+.05*j,.081);
    float rib = gauss(d-.008,.0012)+.51*gauss(d-.012,.0008);
    float trim = gauss(lip-.026,.0013)+.39*gauss(lip-.032,.0007);
    float brush = textureLod(fibre4096,.42+blade.yx*vec2(.994,.153)+.161*j,.19).b;
    vec3 steel = vec3(.095,.081,.068)*(.57+.28*brush+.64*key+.25*float(abs(j)));
    steel += vec3(.37,.255,.15)*(.77*rib+.87*trim+.29*key*gauss(d-.045,.033));
    float face = rounded(vec2(local,blade.y+.297),vec2(.133,.239),.008);
    steel += vec3(.121,.096,.062)*gauss(face,.00082);
    steel *= .72+.246*S(.0,.009,abs(face));
    steel *= 1.-.84*gauss(d,.0028);
    float stud = length(vec2(abs(local)-.134,abs(blade.y+.297)-.25));
    steel += vec3(.49,.395,.27)*(.73*gauss(stud-.0055,.0009)+.23*gauss(stud,.005));
    steel *= 1.-.52*gauss(q.x,.47)*gauss(q.y+.108,.19);
    // A stripe on each blade and one travelling edge of reflected light.
    float v = fract(117.*(local+lip));
    float warning = S(.006,.011,lip)*(1.-S(.024,.029,lip));
    warning *= S(.021,.025,d)*S(.01,.08,v)*(1.-S(.13,.21,v));
    vec3 alert = vec3(1.09,.37,.127);
    float pilot = gauss(lip-.032,.00083)*S(.021,.025,d);
    steel += alert*(.395*warning+.689*pilot+.51*hit*gauss(lip,.116));
    steel += vec3(.83,.62,.38)*(.74*gauss(lip-.004,.00082)+.37*gauss(d-.003,.00079));
    live *= 1.-.56*gauss(lip,.024);
    return mix(live,steel,S(-.0007,.0007,lip));
}
vec3 render(vec2 p){
    vec3 c=base(p);
    float arrive=snap(34.147,34.835,T);
    float look=snap(35.267,35.798,T);
    float gate=snap(37.13,37.545,T);
    float shock=gauss(T-37.17,.055)+.55*gauss(T-37.305,.069)+.38*gauss(T-37.4,.057);
    float z=.006+1.007*arrive+.079*look-.058*gate+.013*shock;
    vec2 anchor=vec2(.693,-.118);
    vec2 loc=mix(anchor,vec2(0.,-.067-.017*look+.009*gate),arrive);
    loc.y+=.004*shock*sin((T-37.15)*82.);
    if(T<34.863){
        vec3 crowd=seats(anchor+(p-anchor)/(1.+.52*arrive),c);
        c=mix(crowd,c,ramp(.36,.91,arrive));
    }
    float yaw=.071*(1.-arrive)-.018+.018*gate;
    c=display(p,z,.054*(1.-arrive),yaw,loc,ramp(.0,.049,arrive),false,c);
    if(T>37.013){
        vec2 q=(p-loc)/z;
        q/=1.-yaw*q.x;
        c=interlock(q,c);
        c+=vec3(.235,.123,.071)*gauss(T-37.15,.027);
    }
    return T>38.736?examLeaf(p,c):c;
}
