// The four misclassified points occupy the four corner sockets of the array.
// Its pitch makes the last amber contact coincide with the wave's origin.
uniform sampler2D icePlate;
const vec3 iceLamp=vec3(.904,.817,.693);
vec3 freezeArray(vec2 p){
    vec2 u=p-vec2(.262,-.014);
    float cool=S(9.974,10.854,T);
    float dark=S(11.29,12.64,T);
    vec3 frost=textureLod(icePlate,u/.687+.5,.79).rgb;
    vec3 rough=textureLod(fibre4096,u*.842+.53,.49).rgb;
    float mist=fb(6.31*u+vec2(.032,-.028)*T);
    float vapor=fb(37.8*u+mist*.656);
    float humidity=.46*mist+.24*vapor+.22*rough.g;
    float edge=rounded(u,vec2(.333,.328),.029);
    float key=gauss(u.y+.719*u.x+.251,.159);
    float side=gauss(u.x-.24,.183);
    float spread=S(10.281,11.446,T+humidity*.71);
    float outside=gauss(edge,.167);
    vec3 c=vec3(.035,.03,.026)+iceLamp*(.024*mist+.041*outside*humidity);
    c+=iceLamp*.058*gauss(edge,.084)*(.22+key)*spread;
    c+=iceLamp*.077*gauss(u.y+.078,.349)*gauss(u.x+.384,.317)*(1.-dark)*humidity;
    c+=dust(p,3.,.82)*iceLamp*.078;
    float field=0.;
    float d=0.;
    if(edge<.009){
        vec2 xy=u*(9.5/.232);
        vec2 id=floor(xy)+.5;
        vec2 q=xy-id;
        float rnd=hash(id+vec2(47.,9.));
        float radius=length(q);
        float face=rounded(u,vec2(.313,.309),.019);
        float incidence=gauss(u.x-.422*u.y+.39-.053*cool,.079);
        float rail=gauss(edge,.0011)+.53*gauss(edge+.004,.0008)+.27*gauss(edge+.011,.0011);
        c+=iceLamp*(.294*rail+.19*gauss(face,.00081))*(.48+.57*key+.19*side+.35*rough.b);
        c+=iceLamp*S(-.007,.0,-edge)*(.031*rough.g+.04*incidence);
        vec2 hole=abs(u)-vec2(.301,.296);
        float screw=length(hole);
        c+=iceLamp*(.244*gauss(screw-.0076,.00084)+.06*gauss(screw,.0046));
        c*=1.-.657*gauss(hole.x+.36*hole.y,.0009)*gauss(screw,.008);
        float grid=rounded(u,vec2(.263),.014);
        c+=iceLamp*(.26*gauss(grid,.00067)+.11*gauss(grid-.005,.00089))*(.49+.72*key);
        float number=abs(abs(u.x)-.231);
        float notch=band((u.y+.245)*2.04,20.,.043);
        c+=iceLamp*.116*notch*gauss(number-.048,.005)*step(abs(u.y),.245);
        c+=iceLamp*.067*gauss(u.y-.28,.00084)*step(abs(u.x),.239);
        c+=iceLamp*.091*gauss(u.y+.281,.00084)*step(abs(u.x),.239);
        // Columns drain inward in pairs. The filament contracts and turns
        // bone-white before the front glass loses its last diffuse return.
        if(max(abs(id.x),abs(id.y))<10.){
            float order=9.5-abs(id.x);
            float off=10.261+.159*order+.071*rnd+.024*sin(id.y*.448);
            float elapsed=T-off;
            float fade=1.-S(-.045,.235,elapsed);
            float collapse=1.-S(.0,.173,elapsed);
            float filamentRadius=.214*collapse+.013;
            float warm=1.-S(9.92,10.573,T+.19*rnd);
            float flicker=1.+.038*sin(67.*T+32.*rnd)*fade;
            float power=(.748+.224*rnd)*flicker;
            float residue=gauss(elapsed-.126,.23)*.141;
            float angle=atan(q.y,q.x);
            float rim=.47+.27*cos(angle+2.36)+.17*sin(angle*2.71+rnd);
            float bezel=rounded(q,vec2(.455),.08);
            float foot=.22*gauss(bezel,.027)+.557*gauss(radius-.379,.024)+.16*gauss(radius-.331,.017);
            c+=iceLamp*foot*rim*(.512+.261*key+.174*humidity);
            c+=iceLamp*(.22*gauss(q.y+.191+.186*q.x,.035)*gauss(q.x+.065,.133)+.32*gauss(length(q+vec2(.14,.163)),.047));
            c+=iceLamp*.068*gauss(radius-.225,.078)*(1.-.34*cool);
            float mount=gauss(q.y-.129,.021)*gauss(abs(q.x)-.113,.064);
            c+=iceLamp*.13*mount;
            vec3 glass=mix(iceLamp,vec3(1.035,.636,.278),warm);
            float filament=gauss(q.y-.054*cos(15.3*q.x),.042)*gauss(q.x,filamentRadius);
            float disc=gauss(radius,filamentRadius);
            field=power*(fade*(.614*disc+.41*filament+.245*gauss(radius,.323))+residue*gauss(radius,.366));
            c+=glass*field;
            // Distinct focal drops catch the cold light at the socket rim.
            float condense=S(-.21,.38,elapsed)*S(.364,.68,humidity+.32*rnd);
            c+=iceLamp*condense*gauss(radius-.284,.07)*.31*rough.b;
            d=1.;
        }
        float needle=fract((u.y+.13)*197.73);
        float sweep=gauss(u.x-.37*u.y+.181-.093*sin(T*.923),.096);
        float cloud=S(.15,.91,humidity+.224*outside);
        float engraving=rounded(vec2(u.x,abs(u.y-.007)-.288),vec2(.083,.013),.007);
        float front=S(10.539,11.731,T+.53*humidity+.87*outside-.66);
        float film=front*S(.0,.009,-edge)*(.061+.939*S(-.001,.019,engraving));
        float fern=frost.r*.453+frost.g*.214+frost.b*.124;
        c+=iceLamp*film*(.042*cloud+.153*cloud*rough.b+.072*sweep*humidity+.061*key);
        c+=iceLamp*film*fern*(.49+.64*cloud+.201*key)*(1.-.41*d);
        c+=iceLamp*film*.036*gauss(needle-.27,.153)*gauss(edge,.034);
        c+=iceLamp*.195*gauss(edge+.002,.0013)*incidence;
    }
    // The assembly falls quiet before the reverse pulse. The socket is
    // indexed in absolute glass coordinates so the handoff is continuous.
    c*=1.-.57*dark;
    c=mix(c,vec3(dot(c,vec3(.251,.647,.102))),.69*S(12.461,12.714,T));
    float ember=length(u-vec2(.232));
    float pin=.0074+.004*(1.-cool)+.011*ramp(12.713,12.882,T);
    float hold=.57+.43*(1.-dark)+.04*sin(T*9.17);
    vec3 amber=vec3(1.131,.392,.114);
    c+=amber*hold*(gauss(ember,pin)+.237*gauss(ember,pin*2.)+.118*gauss(ember,.043));
    c+=amber*ramp(12.713,12.887,T)*(.657*gauss(ember,.091)+.37*gauss(ember,.047));
    return c;
}
