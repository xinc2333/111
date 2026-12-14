// The crease follows the hand drawing. The last edge is the first ray of the next exposure.
vec3 render(vec2 p){
    vec3 c=pageStack(p);
    if(T<43.911)return c;
    float turn=ramp(43.911,44.334,T);
    float x=p.x+.068*p.y+2.18*turn-1.071;
    float curl=gauss(x+.067,.07);
    c*=1.-.44*gauss(x,.035)+.061*curl;
    vec3 leaves=signatures(p)*(1.-.46*gauss(x-.018,.073));
    c=mix(c,leaves,S(-.002,.003,x));
    return c+bronze*(.62*gauss(x,.0021)+.173*gauss(x,.023));
}
