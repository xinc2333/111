uniform sampler2D seascape;
vec3 traverse(vec2 p){
    vec2 st=vec2(.5+p.x*.5625,.5-p.y);
    vec3 c=texture(seascape,st).rgb;
    float screen=ramp(193.857,194.21,T)*(1.-ramp(196.456,197.064,T));
    c*=1.-.785*screen*(1.-S(-.804,-.264,p.x))*(1.-S(-.201,.016,p.y));
    c*=1.-.232*dot(p,p);
    return c;
}
vec3 render(vec2 p){
    vec3 col;
    if(T<177.59){
        // The identical inner hinge in the previous lens still carries its
        // two leaves. The darkest side clears first, behind Claude's name.
        float along=abs(p.x)*.147+.231*S(-.159,.163,p.x);
        float on=ramp(176.55,177.167,T-along);
        col=mix(hinge_10(p),studyPlate(p),on);
    }else if(T<182.05)col=studyPlate(p);
    // The two drum accents introduce different subjects. Take a short
    // optical dip through the ambient field, with no travelling datum.
    else if(T<182.30)col=mix(studyPlate(p),night(p),.78*ramp(182.05,182.30,T));
    else if(T<183.19){
        vec2 q=p-vec2(.156*(1.-ramp(182.353,183.168,T)),0.);
        col=mix(night(p),forced(q),.25+.75*ramp(182.3,182.64,T));
    }
    else if(T<187.348)col=forced(p);
    else if(T<188.04)col=mix(forced(p),night(p),.84*ramp(187.73,188.04,T));
    else if(T<188.49)col=floorPlan(p)+bronze*.12*gauss(length(p-vec2(.234,.06)),.44)*(1.-ramp(188.04,188.49,T));
    else if(T<193.941)col=floorPlan(p);
    else col=vec3(0.);
    if(T>193.08&&T<200.51){
        float speed=ramp(193.145,193.976,T);
        float wall=abs(p.x)*(1.14+p.y*.45);
        float line=wall-(speed*1.671-.248);
        float wipe=1.-S(-.107,.112,line);
        col=mix(col,traverse(p),wipe)+bronze*.982*gauss(line,.037);
    }
    if(T>199.279){
        float d=p.y+.046*sin(5.1*p.x-T*3.22)+.182*fb(p*6.+vec2(.0,1.54*T))+.997*(T-199.281)-.619;
        col=mix(col,crossSection(p),S(-.021,.128,d));
        col+=ivory*gauss(d,.076)*(.192+1.04*fb(p*59.+T*.76));
    }
    return col*(1.-.799*S(.302,.451,p.y)*ramp(176.573,176.952,T));
}
