uniform sampler2D layer11;
uniform sampler2D arcade;
float breathe(float e){float u=sat(e);return u<.5?4.*u*u*u:1.-4.*(1.-u)*(1.-u)*(1.-u);}
float start11(float e){return 1.-exp2(-9.*sat(e));}
vec3 slope(vec2 p){
    vec2 u=p*1080.+vec2(960.,540.);
    vec2 v=abs(fract(u/59.+.5)-.5)*59.;
    float grid=1.-S(.15,.69,min(v.x,v.y));
    float tic=(1.-S(.62,1.08,min(v.x,v.y)))*(1.-S(2.,4.,max(v.x,v.y)));
    float wash=gauss(p.x-.382,.51)*gauss(p.y,.68);
    return vec3(.035,.031,.027)+bronze*(.011+.019*wash)*noise(1.89*p)+ivory*(.061*grid+.126*tic)*(.14+.83*wash);
}
vec3 render(vec2 p){
    vec2 st=vec2(.5+p.x*.5625,.5-p.y);
    vec3 c=slope(p);
#if SHOT < 4
    vec4 screen=texture(layer11,st);
    float dark=S(-.245,.158,p.x+.107*p.y);
    float rise=start11((T-176.499)/1.13);
    float alpha=screen.a;
    float safe=.022+.973*dark;
    float b=(T-176.549)/.35928;
#if SHOT == 0
    float close=breathe((b-14.538)*.69);
    float d=abs(p.x-.325);
    float radius=.028+.86*(1.-close);
    float vignette=1.-S(radius-.19,radius+.03,d+.033*p.y);
    alpha*=rise*vignette*(1.-close*.82);
    c=mix(c,screen.rgb,alpha*safe);
    c+=fire*.37*gauss(d,.006)*close;
    c+=fire*.29*gauss(d-radius,.012)*close*(1.-breathe((b-15.15)*1.2));
#elif SHOT == 1
    float show=start11((b-16.)*.47);
    float centre=show*(1.-breathe((b-22.19)*.569));
    vec2 q=p-vec2(.325*(1.-centre),-.013);
    float hollow=length((p-vec2(0.,.005))/vec2(.64,.394));
    safe=mix(safe*S(-.097,.181,p.x-.159*p.y),.04+.96*S(.71,1.47,hollow),centre);
    safe*=1.-.94*(1.-S(-.289,.024,p.x))*(1.-S(-.365,-.217,p.y));
    float a=atan(q.y,q.x);
    float r=length(q);
    float line0=gauss(r-.452,.00089)+gauss(r-.443,.0006);
    float mark=band(a/tau,180.,.047)*(1.-S(.449,.457,r))*S(.431,.447,r+.012*band(a/tau,36.,.058));
    float grid=band(r,34.,.015)*.079+band(a/tau,60.,.033)*.053;
    float inflow=gauss(fract(12.*r+3.*T)-.75,.081)*band(a/tau,24.,.107)*.366;
    float lock=breathe((b-23.9)*.57);
    c+=bronze*(line0*.26+mark*.52+grid*.36+inflow*.16)*(1.-lock*.87)*show*safe;
    c+=fire*.356*gauss(q.x,.008)*(1.-show+lock);
    c+=fire*.214*gauss(r,.108)*lock;
    float release=breathe((b-30.89)*.9);
    float ingress=breathe((b-16.02)*2.18);
    vec3 advected=texture(layer11,vec2(.5+.325*.5625+(st.x-.5-.325*.5625)/(1.-.993*release),st.y)).rgb*1.49;
    c+=vec3(1.41,1.07,.795)*(1.-exp(-advected*.94))*safe*ingress*(1.-release);
    c=mix(c,slope(p)+fire*.51*gauss(q.x,.006),release);
    lock*=1.-release;
    c+=fire*.48*gauss(r,.024)*lock;
    c+=fire*.55*gauss(r,.011)*max(0.,cos((b-28.)*.98))*lock;
#else
    // Expand the maze across the entire film gate as the legend lifts.
    // The maze opens after the heading has released its last word.
    float fill=breathe((b-42.93)*.991);
    float wash=gauss(p.x-.382,.51)*gauss(p.y,.68);
    c+=fill*(vec3(.014,.016,.019)+bronze*(.013+.016*wash)*noise(1.89*p));
    float titleMask=S(-.041,.17,p.x+.006*p.y);
    safe=mix(.028+.972*titleMask,1.,fill);
    float shutter=breathe((b-31.99)*.8);
    float d=abs(p.x-.325);
    c=mix(c,screen.rgb,alpha*safe*(1.-S(-.144,.218,d-1.42*shutter+.014))*breathe((b-31.99)*2.08));
    c+=fire*.54*gauss(d-1.42*shutter,.006)*(1.-shutter);
#if SHOT == 3
    if(T>192.359){
        float q=S(192.36,192.874,T);
        float line=abs(p.x)*(1.026-.36*p.y)-1.548*q+.18+.15*p.y;
        c=mix(c,texture(arcade,st).rgb*(1.-.153*dot(p,p)),1.-S(-.042,.085,line));
        c+=bronze*.296*S(192.36,192.43,T)*gauss(line,.006);
    }
#endif
#endif
#else
    if(T<200.501){
        c=texture(arcade,st).rgb;
        float protect=breathe((T-193.818)/.344)*(1.-breathe((T-196.523)/.4));
        c*=1.-.827*protect*(1.-S(-.795,-.173,p.x))*(1.-S(-.194,.003,p.y));
        c*=1.-.153*dot(p,p);
    }
    if(T>199.3){
        float d=p.y+.046*sin(5.1*p.x-T*3.22)+.148*fb(p*6.+vec2(.0,1.54*T))+1.27*breathe((T-199.3)/1.19)-.68;
        c=mix(c,crossSection(p),S(-.021,.128,d));
        c+=ivory*gauss(d,.066)*(.145+.721*fb(p*59.+T*.76));
        c*=1.-.961*S(11973.,11983.,60.*T)*(1.-S(-.17,.102,p.x));
    }
#endif
    return c*(1.-.819*S(.316,.445,p.y));
}
