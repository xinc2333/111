// The photographed voice trace remains at the centre of the glass.
// Its rim takes the same oblique key as the incoming brass labyrinth.
vec3 render(vec2 p){
    vec2 xy=p*1080.+vec2(960.,540.);
    vec2 z=xy-vec2(1280.,462.);
    float radius=length(z);
    float rise=ramp(81.334,82.177,T);
    float dissolve=1.-ramp(85.39,86.042,T);
    float lens=rise*dissolve;
    float inside=1.-S(311.,314.,radius);
    float edge=radius/317.;
    float curvature=(.028+.061*edge*edge)*gauss(radius-287.,127.);
    vec2 refraction=-z*curvature*inside*lens;
    vec3 c=pickup(p+refraction/1080.);
    if(T<80.47){
        // A broken specular highlight on the moving edge of the film.
        float light=gauss(p.x+.23*p.y-.2-.109*sin(1.226*T),.108);
        c+=vec3(.79,.87,.95)*(.026*light+.006*gauss(p.y+.29,.062))
          *ramp(76.882,77.808,T)*(1.-ramp(79.179,80.18,T));
    }
    if(lens>.00001){
        float a=atan(z.y,z.x);
        float d=(radius-315.)/886.;
        float angle=.039*sin(.96*T);
        float key=gauss(z.x+.48*z.y+117.-34.*sin(.73*T),49.);
        float fall=gauss(z.x-.47*z.y-193.,94.);
        float rim=gauss(radius-311.,4.)+.42*gauss(radius-299.,19.);
        c*=1.-lens*(.46*gauss(radius-373.,18.)+.19*gauss(radius-311.,21.));
        if(radius>314. && radius<379.){
            vec3 holder=brassRing(a,d,z/886.,.838,angle);
            holder*=.99+.122*feel(z*1.537).b;
            float opacity=S(314.,318.,radius)*(1.-S(367.,378.,radius));
            c=mix(c,holder,lens*opacity*.754);
        }
        vec2 normal=z/317.;
        float facing=sqrt(max(.001,1.-dot(normal,normal)));
        vec2 env=normal*facing;
        float light=gauss(env.y-.352*env.x+.29,.042)*gauss(env.x+.21,.241);
        float rack=gauss(env.y-.315*env.x+.187,.009)*gauss(env.x+.396,.106);
        float halo=gauss(env.x-.344,.033)*gauss(env.y-.167,.181);
        vec3 silver=vec3(.77,.864,1.);
        vec3 lamp=ivory*(.176*light+.099*rack+.098*halo)+silver*(.048*key+.079*fall);
        lamp+=ivory*(.102+.281*key+.296*fall)*rim;
        c+=lamp*inside*lens;
    }
    if(T>89.105){
        float h=xy.y-390.;
        float roll=xy.x-2160.+2520.*ramp(89.112,90.303,T)+.163*h-.00012*h*h;
        c=mix(c,proofPaper(xy,c),S(.0,11.,roll));
    }
    return c;
}
