uniform sampler2D composite;
// A pair of solid bodies with turned metal, knurled collars, a plated
// contact tongue and a ceramic insulator. Dimensions are in gate pixels.
float lip(float d){return 1.-S(-.64,.64,d);}
vec3 plating(float h,float r,vec2 v,float side,float shine){
    float y=clamp(h/r,-1.,1.);
    float z=sqrt(max(0.,1.-y*y));
    float a=atan(y,z);
    float diff=.145+.19*z+.098*sin(-8.*a+.5);
    float belt=.41*gauss(a-.7,.29)+.61*gauss(a+.856,.263);
    float beam=.65*gauss(a+.54,.086)+.28*gauss(a-.863,.054)+.62*gauss(a-1.37,.049);
    float bar=.36*gauss(abs(v.x)-103.,52.)+.19*gauss(abs(v.x)-13.,8.);
    float grain=noise(v*vec2(.49,2.1));
    vec3 g=mix(vec3(.791,.694,.565),vec3(1.,.526,.197),side);
    vec3 c=g*(diff+bar+belt+shine*gauss(a+.39,.56));
    c+=ivory*(beam+shine*.13);
    return c*(.937+.113*grain);
}
vec3 ferrule(vec3 c,vec2 q,float push,float flash){
    bool left=q.x<0.;
    float space=90.*(1.-push);
    vec2 u=vec2(abs(q.x)-space,q.y);
    float x=u.x, y=u.y;
    float radius=left?74.:78.;
    float rim=rounded(u-vec2(86.,0.),vec2(85.,radius),12.);
    float tail=rounded(u-vec2(205.,0.),vec2(54.,42.),13.);
    float neck=rounded(u-vec2(179.,0.),vec2(19.,61.),6.);
    float body=min(rim,min(neck,tail));
    float tip=rounded(q-vec2(-space+43.,0.),vec2(56.,44.),5.);
    c*=1.-.78*gauss(max(.0,body-6.),18.);
    if(tip<2.){
        vec2 core=q+vec2(space,0.);
        vec3 metal=plating(y,44.,core,.13,.28);
        float slot=rounded(core-vec2(56.,0.),vec2(16.,22.),4.);
        metal=mix(metal,mix(ink,bronze,.107+band(core.y/42.,8.,.26)*.87),lip(slot));
        metal+=ivory*gauss(slot,1.26)*.51;
        c=mix(c,metal,lip(tip));
    }
    if(body<2.){
        vec3 cover=plating(y,radius,u,.61,.009);
        float grooves=band(x,1./3.37,.152)*S(113.,124.,x)*(1.-S(148.,154.,x));
        float ridges=gauss(x-12.,1.5)+gauss(x-112.,2.)+gauss(x-155.,2.);
        vec3 outer=cover*(.415+.31*ridges+.32*grooves)+vec3(.015,.012,.011);
        float trim=gauss(x-24.,2.11)+gauss(x-30.,1.12)+gauss(x-105.,1.39);
        outer+=cover*trim*1.31;
        outer=mix(outer,cover*1.159,lip(x-14.));
        float slot=rounded(u-vec2(69.,0.),vec2(18.,6.),5.);
        outer=mix(outer,ink,lip(slot));
        outer+=mix(fire,ivory,push)*(.39+push+flash)*(lip(slot+2.)+.36*gauss(slot,7.));
        if(rim>0.){
            vec3 grip=plating(y,61.,u,.97,.03);
            vec3 jacket=plating(y,42.,u,.46,.04)*(.29+.37*band(x,1./11.,.24));
            outer=mix(jacket,grip*(.66+.4*gauss(x-192.,2.)),lip(neck));
        }
        outer*=1.-.47*gauss(body,2.);
        outer+=bronze*.44*gauss(body+3.,1.47);
        c=mix(c,outer,lip(body));
    }
    c+=bronze*(.36*gauss(body,18.)+.215*gauss(body,45.))*flash;
    return c;
}
vec3 calibre(vec2 q,vec3 c,float open){
    float r=length(q);
    float a=atan(q.y,q.x);
    float distanceFromEdge=406.-r;
    float d=distanceFromEdge/1080.;
    float fit=1.-S(406.,409.,r);
    vec3 b=ink+vec3(.019,.015,.013)+vec3(.048,.024,.015)*gauss(r,344.);
    b+=bronze*(.021*noise(q*.38)+.043*noise(q*.009));
    b+=bronze*.052*gauss(r-287.,97.);
    b+=bronze*.031*band(a/tau,576.,.085)*S(41.,226.,r);
    float ticks=band(a/tau+.5/60.,60.,.079);
    float hours=band(a/tau+.5/12.,12.,.019);
    b+=ivory*(.57*ticks+.32*hours)*S(288.-hours*20.,291.-hours*20.,r)*(1.-S(307.,308.,r));
    b+=bronze*(.66*gauss(r-317.,.91)+.22*gauss(r-284.,.96)+.53*gauss(r-217.,1.13));
    if(r>323.)b=mix(b,brassRing(a,d,q/1080.,1.05,0.),S(324.,335.,r));
    b+=ivory*(.049+.163*gauss(q.y+.4*q.x+251.,96.))*gauss(r-302.,81.);
    vec3 metal=mix(c*.68,b,fit);
    metal+=bronze*(.46*gauss(r-405.,2.)+.19*gauss(r-413.,2.5)+.09*gauss(r-417.,16.));
    return mix(c,metal,open);
}
vec3 coupling(vec2 xy, vec3 background){
    vec2 q=xy-vec2(1240.,462.);
    float radius=length(q);
    float join=ramp(109.378,110.009,T);
    float push=ramp(110.029,110.442,T);
    float seating=push+.077*sin((T-110.442)*32.)*ramp(110.41,110.48,T)*(1.-ramp(110.457,110.73,T));
    float flash=gauss(T-110.465,.077);
    float wait=ramp(111.836,112.83,T);
    vec3 c=vec3(.029,.023,.019)+bronze*.023*noise(q*.006);
    c+=bronze*(.07*gauss(radius,358.)+.033*gauss(radius-593.,241.));
    c+=dust(xy/924.,5.,1.)*.72;
    c+=bronze*.026*(band(q.x/49.,1.,.015)+band(q.y/49.,1.,.015))*S(522.,778.,xy.x);
    float a=atan(q.y,q.x);
    float disc=join*(1.-wait);
    c+=bronze*disc*(.263*gauss(radius-327.,1.15)+.193*gauss(radius-315.,1.35)+.28*band((a+.041*T)/tau,192.,.117)*S(297.,300.,radius)*(1.-S(309.,312.,radius)));
    c+=bronze*disc*(.155*gauss(radius-220.,.88)+.051*gauss(radius-210.,46.));
    vec4 fibre=texture(composite,vec2(xy.x/1920.,1.-xy.y/1080.));
    c=c*(1.-fibre.a)+fibre.rgb;
#ifndef TIDE
    c=calibre(q,c,wait);
#endif
    if(join>.0001 && wait<.997){
#ifdef TIDE
        float straighten=ramp(111.849,112.461,T);
        vec2 adjusted=rot(straighten*1.5707963)*q;
        adjusted.x/=1.-.966*wait;
        adjusted.y/=(1.+wait*10.)*max(.041,join);
#else
        vec2 adjusted=rot(wait*1.0472)*q;
        adjusted.y/=max(.041,join*(1.-wait*.948));
        adjusted.x/=1.-wait*.67;
#endif
        if(abs(adjusted.y)<175. && abs(adjusted.x)<430.) c=ferrule(c,adjusted,seating,flash);
        c+=ivory*(flash*(2.6*gauss(q.x,8.)*gauss(q.y,174.)+.92*gauss(radius,106.)));
        c+=fire*(.36*push*gauss(q.x,5.)*gauss(q.y,68.)+.36*flash*gauss(q.x,27.)*gauss(q.y,243.));
    }
    float rp=radius-917.*(T-110.414);
    c+=(ivory*.37*gauss(rp,5.)+fire*.49*gauss(rp,21.))*push*(1.-ramp(110.984,111.241,T));
#ifdef STUDIO
    // As in the stage rig, the new loom is already present before the
    // desk falls out of focus. It never cuts to a second set of wires.
    float phase=107.166+.153*(.5-xy.y/1080.)+.061*noise(vec2(xy.x/267.,.26));
    float veil=ramp(phase-.052,phase+.39,T);


    return mix(background*(1.-fibre.a)+fibre.rgb,c,veil);
#else
    // Look through the tick on the calendar into the wiring under the glass.
    float zoom=ramp(106.624,107.68,T);
    vec2 origin=vec2(1572.,845.)+vec2(-43.,-1.)/(1.-.885*zoom);
    float rad=length(xy-origin);
    float iris=1830.*ramp(106.981,107.873,T);
    float h=max(1.-S(iris-10.,iris+9.,rad),ramp(107.672,107.913,T));
    return mix(background,c,h)+bronze*(.24*gauss(rad-iris,47.)+.72*gauss(rad-iris,3.))*(1.-ramp(107.649,107.873,T));
#endif
}
