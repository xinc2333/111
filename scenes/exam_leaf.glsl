// A leaf from the examination booklet slips over the five stops. Rollout
// finishes at the music boundary. Both adjacent shots use the same stock.
vec3 examLeaf(vec2 p,vec3 shutters){
    float angle=ramp(38.997,39.299,T);
    float edge=.632-1.26*angle;
    float slope=(1.-angle)*(.119*p.x+.036*cos(3.5*p.x));
    float d=p.y-edge-slope;
    vec2 paperPos=p-vec2(.071*(1.-angle),edge+.628);
    vec3 stock=pageStack(paperPos);
    stock*=1.-.17*gauss(d-.031,.029);
    stock+=ivory*(.104*gauss(d-.007,.009)+.09*gauss(d-.061,.032));
    shutters*=1.-.57*gauss(d,.081);
    return mix(shutters,stock,S(-.002,.001,d));
}
