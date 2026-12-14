uniform sampler2D windows;
// The vellum lies in front of the glass. Its underside briefly catches
// a narrow strip of incident light as the right corner is lifted away.
float leafEdge(vec2 xy,float value){
    float h=xy.y-305.;
    return xy.x-2157.+2540.*ramp(101.041,102.225,value)-.107*h-.000104*h*h;
}
vec3 desk(vec2 xy){
    vec2 wall=xy+vec2(39.*sin(.965*T),0.);
    float strip=mod(wall.x+.02*wall.y,96.)-48.;
    float cut=gauss(strip,10.);
    float wood=noise(wall*vec2(.033,.0028));
    vec3 c=ink*.87+vec3(.037,.019,.008);
    float lamp=gauss(wall.x+.37*wall.y-1834.,417.)*gauss(wall.y-158.,463.);
    c+=bronze*(.029+.115*lamp)*(.54+.47*wood-.41*cut+.36*gauss(strip-16.,11.));
    c+=dust(xy/1014.,8.,.51)*.42;
    return c;
}
vec3 develop(vec2 p,vec2 xy,vec3 c,float pressTime){
    if(T<91.13){
        // The last pen displacement is only 11 px. Transfer the corridor's
        // final travelling glint into the slit, then let it sink into the page.
        vec2 tip=xy-vec2(885.,271.);
        float age=T-90.372;
        float r=length(tip);
        float a=atan(tip.y,tip.x);
        float touch=ramp(90.316,90.378,T)*(1.-ramp(90.391,90.979,T));
        float fibre=noise(2.4*tip)+noise(tip*.36);
        float dist=r-230.*age;
        c+=touch*bronze*(.78*gauss(r,28.)+.24*gauss(r,103.)+.27*gauss(tip.y,1.67)*gauss(tip.x,138.));
        float pres=.064*gauss(dist,1.6)+.088*gauss(dist*.7+17.,.79);
        c*=1.-pres*touch*(.76+.22*cos(a*3.));
        c=mix(c,ink,.76*(1.-S(6.,7.,r-fibre*1.42))*ramp(.0,.124,age));
        return c;
    }
    float drop=ramp(95.64,96.08,T);
    float stamp=gauss(T-96.087,.115);
    vec2 point=vec2(1264,444);
    float rho=length(xy-point);
    c+=.32*bronze*stamp*gauss(rho-294.,19.);
    c+=.17*ivory*gauss(rho-294.-750.*(T-96.09),6.)*drop*(1.-ramp(96.1,96.438,T));
    if(pressTime<100.65)return c;
    vec2 origin=vec2(1738,305);
    vec2 pp=xy-origin;
    float glint=gauss(pressTime-101.458,.17);
    float r=length(pp);
    float slice=pp.x*.78-.62*pp.y+930.*(101.458-pressTime);
    c+=bronze*(.174*gauss(slice,23.)+.127*gauss(slice,67.))*gauss(r,283.);
    float edge=leafEdge(xy,pressTime);
    float roll=sin(pi*ramp(101.041,102.225,pressTime));
    float underside=S(-132.,-16.,edge);
    if(edge> -193. && edge<4.){
        vec2 bent=xy+vec2(-56.,23.)*gauss(edge,88.);
        vec3 print=texture(composite,vec2(bent.x/1920.,1.-bent.y/1080.)).rgb;
        float fibre=noise(xy*vec2(1.32,.533))+.6*noise(xy*.138);
        vec3 fold=vec3(.848,.751,.609)*(.945+.055*fibre);
        c=mix(print,fold,underside);
        c*=1.-.304*gauss(edge+89.,43.);
        c+=ivory*(.16*gauss(edge+31.,18.)+.253*gauss(edge+5.,3.));
    }
    vec3 background=desk(xy)*(1.-.77*roll*gauss(edge-25.,96.));
    c=mix(c,background,S(-1.8,2.2,edge));
    c+=bronze*glint*(.257*gauss(r,53.)+.641*gauss(r,6.)+.274*gauss(pp.y,1.6)*gauss(pp.x,137.));
    return c;
}
vec3 glaze(vec2 xy,vec3 c,float windowTime){
    float rise=ramp(106.398,107.519,windowTime);
    float arrive=ramp(101.467,102.134,windowTime);
    vec2 pivot=vec2(1572.,845.);
    float angle=.049*cos(1.1*(windowTime-101.2))*arrive;
    vec2 vw=xy-pivot;
    vw/=1.+vw.x*angle*.00094;
    vw=rot(angle*.41)*vw;
#ifdef STUDIO
    vw.x-=49.*arrive;
    float front=leafEdge(xy,96.073+2.*(T-96.073));
#else
    float front=leafEdge(xy,T);
#endif
    // Pan down the glass toward the two meters on the console. The
    // calendar and the mixing desk remain distinct, occluding surfaces.
    vw.y+=1087.*rise;
    vw.x+=88.*rise;
    vec2 sxy=vw+pivot;
    vec2 center=vec2(1173.,490.);
    vec2 panel=sxy-center;
    float pane=rounded(panel,vec2(651.,451.),27.);
    float bezel=rounded(panel,vec2(668.,468.),38.);
    float heel=rounded(panel-vec2(1.7,12.+4.*rise),vec2(668.,468.),38.);
    float opacity=S(-1.8,2.2,front)*ramp(101.3,101.427,windowTime);
    if(opacity<=0. || heel>129.)return c;
    float sill=gauss(panel.x-119.+.302*panel.y+133.*cos(.84*T),139.);
    float rim=gauss(bezel+4.,1.1)+.29*gauss(bezel+7.,1.7);
    float grain=noise(sxy*vec2(.472,1.893));
    vec3 metal=vec3(.084,.068,.059)+bronze*(.075*grain+.18*sill);
    metal+=ivory*(.7*gauss(heel+2.,1.4)+.3*gauss(heel+8.,1.33))*(sill+.22);
    metal=mix(metal,ink+ivory*(.036+.018*grain+(.15+.58*sill)*rim),lip(bezel));
    metal+=bronze*(.25+.39*sill)*gauss(pane-1.,1.01);
    float contactShade=gauss(max(.0,heel-12.),31.);
    vec3 display=mix(c*(1.-.83*contactShade),metal,lip(min(heel,bezel)));
    if(pane<1.){
        vec2 edge=sign(panel)*max(abs(panel)-vec2(579.,378.),vec2(0.))/72.;
        vec2 readAt=sxy-edge*3.18*gauss(pane,9.);
        float blur=.094+.44*gauss(panel.y+418.,96.)+1.34*sin(pi*rise);
        vec4 ui=vec4(0.);
        for(int j=0;j<5;j++){
            float theta=float(j)*2.4;
            vec2 delta=vec2(cos(theta),sin(theta))*sqrt(float(j))*.64*blur;
            vec2 v=readAt+delta;
            ui+=.2*texture(windows,vec2(v.x/1920.,1.-v.y/1080.));
        }
        float turn=atan(panel.y,panel.x);
        float cloud=noise(panel*.004+vec2(.052*T,0.));
        vec3 black=vec3(.043,.032,.025)+bronze*(.036+.039*cloud);
        float coil=.34+.66*pow(.5+.5*cos(4.*turn+length(panel)*.016+.62*T),2.);
        black+=vec3(.247,.073,.029)*coil*gauss(length(panel)-499.,252.);
        vec3 b=ui.rgb*(.946+.013*cos(readAt.y*3.137)+.008*cos(readAt.x*2.94));
        b+=black*(1.-ui.a);
        // Reflections cross both the calendar and its wallpaper.
        float reflection=panel.x+.533*panel.y-526.*sin((T-99.67)*1.039)+57.*rise;
        float lamp=gauss(reflection-46.,54.)+.56*gauss(reflection+43.,17.);
        float rail=gauss(panel.y-.26*panel.x+312.,128.);
        float room=gauss(reflection,267.)*gauss(panel.y+261.,397.);
        vec3 ghost=ivory*(.079*room+.071*lamp*rail);
        // A defocused return from the desk lamps beneath the screen.
        // The glints on the glass move independently of the display.
        vec2 reflected=panel+vec2(125.*cos(.953*T)-64.*rise,13.*sin(1.46*T)+93.*rise);
        reflected.y-=.096*reflected.x;
        vec2 m=vec2(abs(reflected.x+145.)-176.,reflected.y-417.);
        float pair=rounded(m,vec2(129.,53.),19.);
        float lights=gauss(m.y+79.,14.)*gauss(mod(reflected.x,56.)-28.,18.);
        ghost+=bronze*(.097*(1.-S(-38.,41.,pair))+.079*lights);
        float mullion=reflected.x+.276*reflected.y-233.;
        ghost+=ivory*(.046*gauss(mullion+81.,79.)+.061*gauss(mullion+38.,16.))*rail;
        ghost+=bronze*(.043+.119*room)*gauss(pane+28.,46.);
        ghost+=ivory*(.091+.12*sill)*gauss(pane+4.,2.);
        b*=1.-.163*gauss(pane+1.,22.);
        b+=ghost*(.61+.39*grain);
        display=mix(display,b,lip(pane));
    }
    display*=1.-.63*gauss(front-28.,101.);
    return mix(c,display,opacity);
}
vec3 render(vec2 p){
    vec2 xy=p*1080.+vec2(960.,540.);
    vec3 c=texture(composite,vec2(.5+.5625*p.x,.5-p.y)).rgb;
    if(T<102.29)c=develop(p,xy,c,T);else c=desk(xy);
    if(T>101.3 && T<107.66)c=glaze(xy,c,T);
    if(T>106.981)c=coupling(xy,c);
    return c;
}
