vec3 launch(vec2 xy,vec3 c){
    float rise=ramp(159.345,159.881,T);
    vec2 v=xy-mix(vec2(758.,707.),vec2(515.,482.),rise);
    float glow=gauss(length(v),136.);
    c+=bronze*(.061*gauss(v.y,396.)*gauss(v.x,714.)+.149*glow)*rise;
    c+=ivory*gauss(v.y,1.62)*gauss(v.x,143.+421.*rise)*sin(pi*rise)*.179;
    return c;
}
vec3 render(vec2 p){
    vec2 xy=p*1080.+vec2(960.,540.);
    vec3 desk=studyTable(xy);
    float start=ramp(159.963,160.395,T);
    vec3 c=desk;
    if(T<160.37)c=launch(xy,desk);
    if(T>159.887&&T<163.199){
        vec3 office=room10(xy,false);
        float roll=ramp(159.975,160.391,T);
        float front=xy.x+.349*xy.y-3121.*roll+478.;
        float reveal=mix(1.-S(-311.,337.,front),start,.37);
        c=mix(c,office,reveal);
        float shade=gauss(xy.x-1409.,471.)*gauss(xy.y-171.,162.);
        c*=1.-.852*shade*ramp(160.154,160.418,T)*(1.-ramp(162.387,162.787,T));
    }
    if(T>162.422&&T<165.882){
        vec3 back=desk;
        if(T>164.514)back=mix(back,messenger(xy,desk),ramp(164.521,164.875,T));
        vec3 product=flyprint(xy,back);
        if(T<163.159){
            // Shift focus at the silhouette. The chair and hands stay on the
            // same optical axis as light travels from the base to the hair.
            float phase=ramp(162.444,163.092,T);
            vec2 axis=(xy-vec2(612.,386.))/vec2(183.,454.);
            float body=1.-S(.79,1.52,length(axis));
            body=max(body,1.-S(.86,1.51,length((xy-vec2(835.,699.))/vec2(356.,237.))));
            float edge=xy.y+.182*(xy.x-641.)-1451.+1852.*phase;
            float pass=S(-39.,39.,edge);
            float blur=S(-227.,148.,edge+31.);
            float light=gauss(edge,64.);
            // The glass light rolls across the shoulders. Swap the facial
            // plane as one unit between shutters, never across the eyes.
            vec2 eye=(xy-vec2(567.,162.))/vec2(141.,149.);
            float portrait=1.-S(.786,1.205,length(eye));
            float plane=mix(mix(blur,pass,body),ramp(162.822,162.828,T),portrait);
            c=mix(c,product,plane);
            c+=ivory*.124*light*sin(pi*phase);
        }else c=product;
    }
    if(T>=165.882&&T<169.623)c=messenger(xy,desk);
    if(T>168.967&&T<169.655)c=mix(c,desk,ramp(168.979,169.363,T));
    if(T>166.04&&T<169.49)c*=1.-.64*gauss(xy.x-1372.,441.)*gauss(xy.y-169.,122.)*ramp(166.182,166.518,T)*(1.-ramp(169.062,169.49,T));
    if(T>167.47&&T<172.604)c=workshop(xy,c);
    if(T>172.155)c=mix(c,gazette(xy,desk),ramp(172.155,172.502,T));
    return c*(1.-.852*S(848.,1009.,xy.y)*(1.-ramp(176.329,176.541,T)));
}
