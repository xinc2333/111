
// A shared ink layer and an offset keylight, in the optical coordinates of the opening.
float scratch(float d,float w){return 1.-S(w,w+max(.00031,.71*fwidth(d)),abs(d));}
vec3 base(vec2 p){
 float smoke=.026+.046*fb(p*3.1+T*.022);
 return ink+bronze*smoke*gauss(length(p-vec2(.171,-.09)),.662)+dust(p,26.,.44)*.44;
}
vec3 dye(vec2 p){
 return mix(city(p),base(p),ramp(36.93,38.07,T));
}
vec3 texturePaper(vec2 p){
 float k=fb(p*24.)+.41*noise(p*345.);
 float n=.031*noise(p*vec2(271.,1663.)+k)+.077*noise(p*vec2(1882.,251.)+k);
 return vec3(.994,.934,.82)*(.806+.116*k+n+.083*gauss(p.x+.146,.5)-.084*dot(p,p));
}
float arc(vec2 v, float rad, float angle, float f){
 return gauss(length(v)-rad,.00131)*S(-.03,.012,angle)*S(-.036,.035,f-angle);
}
vec3 border(vec2 p){
 float d=rounded(p,vec2(.456,.357),.017);
 vec3 c=texturePaper(p);
 float lines=.21*gauss(d,.00117)+.19*gauss(d+.008,.00079);
 return c-bronze*lines;
}
