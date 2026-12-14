// In the rest, only the submerged current survives.
vec3 render(vec2 p){
    vec3 surf=crossSection(p);
    float age=T-205.292;
    float x=.027+.262*ramp(.27,2.81,age)-.289*ramp(213.469,216.612,T);
    vec2 q=p-vec2(x,-.039);
    float quiet=ramp(204.094,205.42,T);
    float amber=ramp(209.55,214.81,T);
    float needle=ramp(215.36,216.753,T);
    float d=p.y-swell(p.x);
    float wave=fb(vec2(p.x*12.+age*.33,p.y*3.-age*.06));
    float shaft=fb(vec2((p.x+.24*p.y)*31.+.33*wave,age*.211+.16*p.y));
    vec3 light=mix(vec3(.27,.53,.653),bronze,amber);
    float lens=gauss(length(q),.66);
    vec3 pool=vec3(.011,.018,.021)+light*(.039+.176*wave)*lens;
    pool+=light*(.32*shaft*shaft)*gauss(p.y+.65,.67)*lens*(1.-amber);
    pool+=light*(.13*gauss(length(q)-.29,.089)*(.29+wave))*(1.-amber);
    pool+=dust(p,7.,.28)*(.38+.46*wave);
    float refraction=ramp(201.,203.85,T);
    surf+=light*pow(shaft,3.)*gauss(d,.209)*S(.01,.12,d)*refraction;
    vec3 c=mix(surf,pool,quiet);
    float title=ramp(201.103,201.842,T)*(1.-ramp(204.479,205.24,T));
    c*=1.-.85*title*(1.-S(-.43,.084,p.x))*(1.-S(.14,.36,p.y));
    c+=light*(.117*gauss(q.x,.23)+.28*gauss(length(q),.069))*amber;
    c=mix(c,ink*.4,.87*needle)+needle*(bronze*(.35*gauss(q.x,.051)+.36*gauss(q.x,.008))+ivory*gauss(q.x,.00187)*1.93);
    c+=ivory*needle*gauss(q.y,.0021)*gauss(q.x,.107);
    if(T>210.39&&T<215.6){
        float slide=805.*(1.-S(210.399,210.905,T)+S(214.87,215.597,T));
        vec2 st=p*1080.+vec2(960.,540.)+vec2(slide,0.);
        float edge=st.x-759.+.025*(st.y-501.)+.8*noise(st*1.16)+3.*noise(st*.029);
        float wing=edge;
        float fold=gauss(edge+13.,21.);
        float type=gauss(st.y-145.,212.);
        vec3 stock=parchment(st*.00093)*(.933+.12*type-.16*fold+.071*gauss(edge+7.,3.));
        stock+=bronze*(.11*gauss(edge,5.)+.029*noise(st*.637));
        c*=1.-.69*gauss(wing,82.);
        c=mix(c,stock,(1.-S(-.5,.6,wing))*(1.-S(788.,911.,st.y)));
    }
    return c*(1.-.799*S(.302,.451,p.y));
}
