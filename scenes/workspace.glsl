// Slack unfolds from the side of the wordmark. End with a close-up of the reply.
vec3 render(vec2 p){
    vec3 bg=signatures(p);
    if(T<46.045)return bg;
    float inView=ramp(46.078,46.79,T);
    float lead=ramp(46.589,47.749,T);
    float drift=ramp(47.035,48.173,T);
    float push=ramp(47.641,49.913,T);
    float z=.119+.871*inView+.095*lead+.412*push;
    vec2 origin=vec2(-.294,-.063)+vec2(.294*inView+.109*push,-.069*drift-.227*push);
    bg=mix(bg,base(p),inView);
    return display(p,z,.024*(1.-push),-.025+.049*lead,origin,ramp(.134,.469,inView),false,bg);
}
