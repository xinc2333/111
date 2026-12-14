#version 430
in vec2 st;
in vec3 normal;
in vec3 pos;
in float clock;
flat in float index;
uniform sampler2D map_route;
out vec4 frag;
float peak(float x,float w){return exp(-x*x/(w*w));}
float hash(vec2 p){return fract(sin(dot(p,vec2(92.07,153.31)))*5481.5);}
void main(){
    vec2 dist=min(st,1.-st)/max(fwidth(st),vec2(.00001));
    float edge=min(dist.x,dist.y);
    float key=dot(pos,vec3(.069,.045,.037))+.38-.45*sin(clock*.47);
    float lamp=peak(key,.33)+.58*peak(key-.88,.18);
    float shine=.35+.88*lamp;
    float seed=hash(vec2(index,3.));
    vec3 brass=vec3(.726,.506,.287);
    vec3 c;
    if(index<.5){
        vec2 trail=texture(map_route,(pos.xy+8.)/16.).rg;
        vec2 r=abs(fract(pos.xy)-.5);
        float outline=min(r.x,r.y);
        float grid=(1.-smoothstep(.005,.019,outline));
        vec2 unitWidth=max(fwidth(pos.xy),vec2(.0001));
        vec2 ticks=r/unitWidth;
        float cross=(1.-smoothstep(.28,.85,min(ticks.x,ticks.y)))*
                    (1.-smoothstep(3.,4.4,max(ticks.x,ticks.y)));
        c=vec3(.046,.041,.035)+brass*(.021+.125*grid+.43*cross)*shine;
        float survey=step(0.,trail.r)*step(trail.r,(clock-.75)/5.7);
        float path=step(0.,trail.g)*step(trail.g,(clock-4.33)/6.43);
        c+=survey*vec3(.27,.258,.23);
        c+=path*vec3(1.5,.42,.05);
        c+=step(0.,trail.g)*peak((clock-4.33)/6.43-trail.g,.034)*vec3(1.36,.69,.36);
    }else{
        float top=step(.5,abs(normal.z));
        float grain=hash(floor(st*vec2(51.,306.))+index);
        float bevel=peak(edge-.54,.66);
        float cut=peak(edge-1.51,.47);
        float side=.138+.18*normal.y-.081*normal.x;
        float face=.12+.46*side+.34*top;
        // A separate cut direction on each face gives every wall grain
        // that actually turns with the geometry.
        float hatchPos=dot(pos,vec3(9.,-9.,9.));
        float grad=max(fwidth(hatchPos),.001);
        float hatch=(1.-smoothstep(.13,.71,abs(fract(hatchPos+.5)-.5)/grad))*
                    (1.-smoothstep(.25,.67,grad));
        c=(brass*face*shine+vec3(.021))*(.79+.29*grain)*(.87+.28*seed);
        c+=brass*hatch*(.112+.089*top)*shine;
        c*=1.-.46*cut-.66*peak(pos.z,.176)*(1.-top);
        c+=vec3(.84,.772,.65)*bevel*(.27+.24*shine);
        c+=brass*.34*peak(key-.44,.026)*top;
    }
    frag=vec4(c,1.);
}
