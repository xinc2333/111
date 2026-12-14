// A warm pool on the writing desk carried across the chapter boundary.
// The brass rule below the question becomes the reflection on the window.
vec3 studyTable(vec2 xy){
    vec2 v=rot(.036)*(xy-vec2(958.,472.));
    v.x+=24.*(T-159.3);
    float grain=fb(v*vec2(.0028,.047)+.19*noise(v*.023));
    float strips=gauss(mod(v.y+374.,153.)-76.5,1.9);
    float window=gauss(v.x+.41*v.y-371.,472.);
    float wash=.12+.69*window+.37*gauss(v.x+427.,319.);
    vec3 c=vec3(.061,.039,.031)+vec3(.211,.117,.054)*(.459+grain)*wash;
    c*=1.-.26*strips;
    for(int j=0;j<3;j++){
        float i=float(j);
        vec2 q=rot(-.112+.03*i)*(v-vec2(21.*i,13.*i));
        float d=rounded(q,vec2(737.,384.),9.);
        float thickness=gauss(d-3.,3.);
        float edge=gauss(d+27.,1.4)+gauss(d+34.,1.32);
        vec3 dye=vec3(.089,.067,.049)+.086*vec3(1.,.7,.4)*wash;
        dye+=bronze*(.21*edge+.058*grain+.091*gauss(d+7.,3.));
        c*=1.-.66*gauss(max(d-8.,0.),29.);
        c=mix(c,dye,1.-S(-.9,.9,d));
        c+=bronze*.139*thickness;
    }
    c+=bronze*.066*gauss(v.x+.49*v.y-146.,172.);
    c+=ivory*.163*gauss(xy.y-707.,1.57)*gauss(xy.x-906.,572.);
    c+=dust(xy/1061.+vec2(0.,-T*.017),56.,.63)*.28;
    return c;
}
