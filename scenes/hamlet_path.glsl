// The same gait is evaluated on the agents and on the pavement. Per-foot
// contact uses a stationary stance followed by a lifted, eased swing.
mat2 rot(float t){return mat2(cos(t),-sin(t),sin(t),cos(t));}
vec3 pathAt(float t,float id){
    float u=clamp((t-52.481-id*.248)/2.26,0.,1.);
    if(id==4.)return vec3(-.29*sin(3.14159265*u),10.-8.71*u,0.);
    float side=mod(id,2.)<.5?-1.:1.;
    return vec3(side*(4.54+.854*id)*(1.-smoothstep(-.11,.928,u)),
                3.61+side*.279-2.26*smoothstep(.684,1.,u),
                side*1.56*(1.-smoothstep(.634,.936,u)));
}
float pavement(vec2 p){
    if(abs(p.x)<1.259&&p.y>4.49)return .0955;
    if(abs(p.x)<.963&&p.y<2.631)
        return p.y<2.311?.205:p.y<2.471?.165:.125;
    if(p.y<2.69&&abs(p.x)<2.915)return .0645;
    return -.03;
}
vec3 sole(float id,float side){
    float period=.217;
    float phase=fract(now/period+id*.53985+.25*side);
    float time=now-period*(phase-.25);
    vec3 a=pathAt(time,id),b=pathAt(time+period,id);
    vec2 axis=vec2(side*.0756,-.036);
    vec2 l=a.xy+rot(a.z)*axis;
    vec2 r=b.xy+rot(b.z)*axis;
    float ease=smoothstep(.5,1.,phase);
    vec2 pos=mix(l,r,ease);
    float lift=min(.158,.157*distance(l,r))*sin(3.14159265*ease);
    float h=mix(pavement(l),pavement(r),ease);
    return vec3(pos,max(pavement(pos),h+lift));
}
