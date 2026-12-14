uniform sampler2D album9,paperA;
vec3 bandPrint(vec2 st,float tile){
    vec2 here=clamp(st,vec2(.006),vec2(.993));
    return texture(band9,vec2(here.x,here.y*.5+.50*tile)).rgb;
}
// The group photograph is a pair of still prints. The camera moves past
// actual sheets, with a reveal along the wet edge of the second emulsion.
vec3 photograph(vec2 xy,vec3 bg){
    float show=ramp(126.85,127.48,T);
    float park=ramp(130.499,131.466,T);
    float carry=ramp(134.165,135.151,T);
    float paint=ramp(135.557,136.587,T);
    float rain=ramp(136.757,137.177,T);
    float small=ramp(137.14,137.774,T);
    float lift=ramp(138.642,139.161,T);
    vec2 pivot=mix(vec2(-356.,671.),vec2(304.,478.),show);
    pivot=mix(pivot,vec2(322.,756.),park);
    pivot.x=mix(pivot.x,1292.,ramp(134.036,135.126,T));
    pivot.y=mix(pivot.y,427.+7.*sin(2.12*T),carry);
    pivot=mix(pivot,vec2(1566.,441.),small);
    float yaw=.164+.29*(1.-show)-.081*park-.036*carry-.097*paint+.141*small;
    vec2 q=rot(yaw)*(xy-pivot);
    float scale=mix(.433,.276,park)+(.701+.011*sin(T*2.7))*carry-.647*small;
    q/=scale*(1.+.000093*q.x*(1.-small)-.00004*q.y*(1.-small));
    vec2 size=vec2(549.,424.);
    vec2 img=vec2(520.,343.);
    vec2 page=q-vec2(0.,56.);
    float cut=rounded(page,size,5.);
    vec3 c=bg;
    c*=1.-.72*gauss(max(0.,cut-18.),33.);
    float rim=rounded(page-vec2(-2.,6.),size,5.);
    c=mix(c,vec3(.451,.353,.279),aa9(rim));
    if(cut<3.){
        vec2 st=q/img*.5+.5;
        float fibre=(noise(q*vec2(1.4,3.1))-.5)*.081;
        vec3 stock=ivory*(1.+fibre-.136*gauss(q.x+541.,32.));
        vec3 before=bandPrint(st,0.);
        vec3 after=bandPrint(st,1.);
        float pen=st.x+.293*st.y+noise(q*.016)*.128+noise(q*.062)*.062+.05*noise(q*1.124)-1.86*paint+.061;
        vec3 image=mix(before,after,1.-S(-.034,.037,pen));
        image+=bronze*.61*gauss(pen,.027)+ivory*.273*gauss(pen,.007);
        image*=mix(vec3(1.),vec3(.75,.89,1.03),rain);
        if(rain>.0){
            for(int j=0;j<4;j++){
                float ix=float(j);
                vec2 p=rot(-.195)*(q+vec2(0.,-T*591.));
                p/=vec2(49.+ix*12.,119.+31.*ix);
                p.y-=ix*2.41*T;
                float h=hash(floor(p)+71.*ix);
                vec2 r=fract(p)-vec2(.27+.41*h,.5);
                float m=gauss(r.x,.011+ix*.005)*gauss(r.y,.114+.168*h);
                image+=rain*m*vec3(.29,.41,.48)*S(.34,.74,h);
            }
        }
        float film=rounded(q,img,1.8);
        vec3 out9=mix(stock,image,aa9(film));
        if(q.y>343.){
            vec2 uv=vec2((q.x+960.)/1920.,1.-(q.y-313.)/1080.);
            vec4 lettering=texture(proofSheet,uv);
            out9=out9*(1.-lettering.a)+lettering.rgb;
        }
        out9+=ivory*(.082*gauss(q.x+.45*q.y+911.-1962.*carry,137.)+.052*gauss(q.y+321.,122.));
        c=mix(c,out9,aa9(cut));
    }
    c=mix(c,bg,lift);
    return c;
}
vec3 metalBall(vec2 p,vec3 color){
    float l=length(p);
    float h=sqrt(max(.001,1.-l*l));
    vec3 norm=vec3(p,h);
    vec3 rf=reflect(vec3(0,0,-1),norm);
    float light=sat(dot(norm,normalize(vec3(-.36,-.65,.713))));
    float a=atan(rf.y,rf.x);
    float gleam=gauss(rf.y+.55,.119)*(.43+.57*gauss(rf.x,.66))+.56*gauss(rf.x-.68,.095)*gauss(rf.y,.52);
    vec3 c=color*(.23+.61*light+.09*cos(35.*p.y));
    c+=color*(.73*gauss(p.y-.568,.16)+.426*gauss(l-.932,.087))*(.7+.3*cos(a*7.));
    c+=ivory*(3.1*gauss(length(p-vec2(-.272,-.362)),.125)+.711*gleam);
    c+=vec3(.304,.13,.042)*gauss(p.y+.656,.15);
    c*=1.-.711*gauss(rf.y-.36,.147);
    return c;
}
vec3 accelerate(vec2 xy,vec3 sky){
    float enter=ramp(138.675,139.703,T);
    float leave=ramp(142.881,143.565,T);
    float pass=ramp(139.78,141.984,T);
    float detach=ramp(141.699,142.274,T);
    vec2 q=xy-vec2(1272.,405.);
    vec3 c=sky+e9*.077*gauss(length(q),539.);
    c+=dust(xy/1162.,126.,.95)*.36;
    c+=vec3(.19,.103,.043)*gauss(q.x,695.)*gauss(q.y,315.);
    float shine=gauss(xy.x+xy.y*.48-1011.-614.*(T-139.735),109.);
    for(int side=0;side<2;side++){
        float j=float(side);
        float advance=ramp(138.587+.203*j,139.298+.199*j,T);
        vec2 centre=vec2(962.+616.*j,407.);
        vec2 v=xy-centre;
        v.y+=271.*(1.-advance)*(1.-2.*j);
        v=rot((.07-.14*j)*(1.-pass)+.341*leave)*v;
        v/=(.82+.18*advance+.134*leave)*(1.+v.x*.000153*(1.-2.*j)*(1.-pass));
        float d=rounded(v,vec2(265.),24.);
        float m=gauss(d+.4,1.32)+.32*gauss(d+7.,2.9)+.51*gauss(d+17.,1.4);
        c+=bronze*(.036+.04*shine)*gauss(d,45.)*advance;
        if(d>7.)continue;
        float wood=fb(v*vec2(.009,.077));
        vec3 shell=vec3(.162,.088,.042)*(.52+wood);
        shell+=bronze*(.52+.43*shine)*m;
        shell=mix(shell,vec3(.036,.026,.024)+vec3(.061,.025,.009)*wood,S(1.,-1.,d+19.));
        vec2 t9=v/66.+3.5;
        vec2 id=floor(t9);
        vec2 cell=(fract(t9)-.5)*66.;
        float n=id.x+7.*id.y;
        vec3 alloy=mix(bronze,vec3(.253,.658,.91),j);
        if(abs(id.x-3.)<3.5&&abs(id.y-3.)<3.5){
            float wire=gauss(cell.y,1.66)*.52+gauss(cell.y+2.,1.14)*.495;
            shell+=bronze*wire;
            shell+=bronze*.19*gauss(length(cell)-26.,1.1);
            float pulse9=ramp(139.394+.0334*n+j*.35,139.745+.0334*n+j*.35,T);
            float last=j*step(47.56,n);
            float radius=(17.+6.16*pulse9+1.81*sin(pi*pulse9))*(1.-.999*last*detach);
            vec2 uv9=(cell+vec2(6.*(1.-pulse9),0.))/max(.01,radius);
            vec3 enamel=metalBall(uv9,alloy)*(.384+.664*pulse9);
            shell=mix(shell,enamel,aa9((length(uv9)-1.)*radius));
            shell+=alloy*gauss(length(cell),26.)*(.112*pulse9+.64*sin(pi*pulse9));
            shell+=ivory*shine*.291;
            shell+=e9*gauss(length(cell)-22.,2.)*last*detach*.833;
        }
        c=mix(c,shell,aa9(d)*advance);
    }
    float lens=ramp(142.938,143.582,T);
    vec2 centre=mix(vec2(1778.,605.),vec2(1237.,429.),detach)+vec2(-52.*sin(detach*pi),-154.*sin(pi*detach));
    float radius=24.+33.*detach+24.*lens;
    vec2 u=(xy-centre)/radius;
    c=mix(c,metalBall(u,mix(ind9,fire,detach)),aa9((length(u)-1.)*radius)*ramp(141.699,141.758,T));
    c+=fire*detach*gauss(length(u),1.21)*(.12+.037*sin(T*11.));
    float reflect9=ramp(143.097,143.374,T);
    if (reflect9>0. && length(u)<1.) {
        vec2 st=.5+.36*u*(.79+dot(u,u)*.23);
        vec3 paper=texture(paperA,st).rgb;
        c=mix(c,paper,reflect9*(1.-S(.71,1.,length(u))));
    }
    return c;
}
