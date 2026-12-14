// voyage.Coast uses 193.0 s as t=0. The maze opens at 192.35 s (F11541).
float buildFrame(){return clockS*60.+39.;}
float path11(vec3 w){
    return w.z+.37*w.y+.179*w.x+.24*sin(.997*w.x+1.807*w.y);
}
// Both shadow and camera passes use this field. Even the distant islands
// finish their octagonal-to-contoured deformation by local frame 38.
float first11(vec3 w){return buildFrame()-14.-clamp(.76*path11(w),-3.,20.);}
float second11(vec3 w){return buildFrame()-24.-clamp(1.37*path11(w),-5.,61.);}
float carving(vec3 w){return smoothstep(-3.4,3.8,first11(w));}
float glaze(vec3 w){return smoothstep(-4.,6.,second11(w));}
vec3 frontLight(vec3 w){
    float a=first11(w),b=second11(w);
    float glow=.16*shine(a,.34)+.12*shine(a,1.39)+.145*shine(b+.66,2.37)+.67*shine(b,.34);
    return vec3(1.28,.683,.226)*glow*(1.-smoothstep(33.,39.,buildFrame()));
}
float net11(vec2 q,float width){
    vec2 dx=max(fwidth(q),vec2(.00001));
    vec2 line=1.-smoothstep(vec2(.028),vec2(width+.106),abs(fract(q+.5)-.5)/dx);
    line*=1.-smoothstep(.19,.58,dx);
    return max(line.x,line.y)*(1.-smoothstep(28.,38.,buildFrame()));
}
