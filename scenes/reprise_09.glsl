
// One sheet, turned on its diagonal, shrinks to the width of a single
// exam booklet. Its obverse inherits the film, its verso the exam print.
vec3 landing9(vec2 xy,vec3 film,vec3 hall){
    float phase=ramp(147.396,148.298,T);
    float snap=ramp(148.072,148.317,T);
    float turn=ramp(147.453,148.157,T);
    vec2 center=mix(vec2(1203.,422.),vec2(959.,485.),phase);
    vec2 v=rot(mix(.041,-.184,phase)-.17*sin(pi*phase))*(xy-center);
    float w=mix(670.,31.,phase);
    v/=w;
    float k=dot(v,vec2(.766,.643))-1.44+2.96*turn;
    float d=rounded(v,vec2(1.,.72),.014);
    float lift=sin(pi*phase);
    vec3 c=mix(film,hall,ramp(.0,.57,phase));
    c*=1.-.64*gauss(max(0.,d-.036),.115)*lift;
    vec3 reverse=ivory*(.779+.091*noise(v*397.)+.042*cos(13.*k));
    vec2 uv=(vec2(480.,649.)+v*vec2(469.,479.))/vec2(1920.,1080.);
    vec4 exam=texture(proofSheet,vec2(uv.x,1.-uv.y));
    reverse=reverse*(1.-exam.a)+exam.rgb;
    reverse*=1.-.352*gauss(k,.094)-.084*gauss(abs(k)-.22,.133);
    vec3 side=mix(film,reverse,S(-.009,.009,k));
    side+=ivory*(.55*gauss(k,.0041)+.186*gauss(k,.047));
    c=mix(c,side,1.-S(-.002,.002,d));
    c+=bronze*(.073*gauss(d,.034)+.33*gauss(d,.004))*lift;
    return mix(c,hall,snap);
}
vec3 render(vec2 p){
    vec2 xy=p*1080.+vec2(960.,540.);
    vec3 sky=backdrop9(xy),c=sky;
    if(T<131.636)c=monitor9(xy,sky);
    if(T<122.57){
        vec2 q=xy-vec2(758.,707.);
        float slide=ramp(121.936,122.469,T);
        vec3 beam=mix(vec3(.24,.43,.66),bronze,slide);
        c+=(beam*gauss(q.y+204.*slide,1.4)*gauss(q.x,512.+203.*slide)
            +.09*vec3(.27,.39,.55)*gauss(length(q),448.))*(1.-slide);
        c=hinge_08(xy,c);
    }
    if(T>130.555&&T<135.208){
        c=mix(c,bench9(xy,sky),ramp(130.638,131.354,T)*(1.-ramp(134.151,135.094,T)));
    }
    if(T>137.112&&T<139.48)c=mix(c,prints9(xy,sky),ramp(137.134,137.67,T));
    if(T>126.722&&T<139.172)c=photograph(xy,c);
    if(T>138.706&&T<143.871){
        float z=ramp(138.725,139.361,T);
        vec2 v=rot(.067)*(xy-vec2(962.,408.));
        vec2 cell=floor(v/75.5+.5);
        float phase=length(cell);
        float rise=ramp(0.,1.,1.71*z-.035*phase-.117*hash(cell));
        float ring=length(v-75.5*cell);
        vec3 next=accelerate(xy,sky);
        float latch=sin(pi*rise);
        c=mix(c,next,S(.0,1.,rise));
        c+=bronze*gauss(ring-26.,1.62)*latch*.83+ivory*gauss(ring,13.)*.28*latch;
    }
    if(T>143.077&&T<148.51){
        vec3 reel=native9(xy,sky);
        float z=ramp(143.216,143.833,T);
        vec2 uv=xy-vec2(1237.,429.);
        float d=rounded(uv,vec2(54.,48.)+vec2(627.,322.)*z,50.-41.*z);
        float open=mix(aa9(d),1.,ramp(.43,1.,z));
        c=mix(c,reel,open*ramp(.0,.211,z));
        c+=bronze*(gauss(d,1.96)*.74+gauss(d-7.,1.47)*.43+gauss(d,38.)*.153)*sin(pi*z);
        c*=1.-.39*gauss(d-24.,19.)*sin(pi*z);
    }
    if(T>147.397&&T<149.65)c=landing9(xy,c,arena9(xy));
    if(T>149.14){
        vec2 m=xy-vec2(731.,731.);
        float impact=gauss(T-154.767,.103);
        float gate=ramp(149.224,149.49,T);
        vec2 q=rot(.046)*(xy-vec2(960.,490.));
        float fold=q.x+.46*q.y+2311.*gate-1142.;
        float turn=S(-42.,45.,fold);
        c=mix(c,answer9(xy+m*.027*impact,sky),turn);
        c+=bronze*gauss(fold,15.)*.19*sin(pi*gate);
        float rise=ramp(154.59,155.598,T);
        float l=length(m),a=atan(m.y,m.x);
        float spark=hash(vec2(floor(211.*a),244.));
        float hot=gauss(l-(1572.*rise)*(.81+.34*spark),43.);
        c+=vec3(1.,.52,.056)*(hot*.138*spark+.139*gauss(l,727.)*impact)*sin(pi*rise);
    }
    if(T>158.433)c=mix(c,studyTable(xy),ramp(158.433,159.182,T));
    if(T>157.695 && T<159.301){
        float arrival=S(157.696,158.242,T);
        float slip=S(159.117,159.317,T);
        vec2 q=xy-mix(vec2(960.,471.),vec2(758.,707.),slip);
        q=rot(-.535*(1.-arrival))*q;
        q.y+=468.*(1.-arrival);
        float z=.18+.82*arrival;
        q/=z;
        float d=rounded(q,vec2(471.,332.)*(1.-slip)+vec2(7.,14.)*slip,6.);
        vec3 leaf=ivory*(.863+.093*fb(q*.027)+.071*noise(q*.723));
        leaf*=1.-.11*gauss(q.x-63.,13.);
        leaf-=vec3(.101,.112,.126)*gauss(q.x-454.,67.);
        leaf*=1.-.66*gauss(d+23.,1.23)-.46*gauss(d+28.,.87);
        float g=S(.0,.4,arrival)*(1.-ramp(158.896,159.238,T));
        c*=1.-.57*gauss(max(0.,d-13.),59.)*g;
        c=mix(c,leaf,(1.-S(-1.,1.,d))*g);
    }
    // A deliberate accent as the paper lands, with desk silhouettes intact.
    c+=bronze*gauss(T-148.245,.081)*.15*gauss(length(xy-vec2(960.,458.)),427.);
    return c*(1.-.852*S(848.,1009.,xy.y));
}
