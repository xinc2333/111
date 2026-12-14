#version 430
in vec2 paperUV;
in vec4 mat;
flat in float stock;
flat in float layer;
in vec3 light;
uniform sampler2DArray leaves;
uniform float clock;
uniform sampler2D passage;
uniform float timeInSong;
out vec4 frag;
float grain(vec2 q){
 vec3 a=fract(q.xyx*vec3(.1021,.1033,.1077));a+=dot(a,a.yzx+33.33);return fract((a.x+a.y)*a.z);
}
float sq(float x){return x*x;}
float sheen(float x,float r){return exp(-sq(x/r));}
vec3 binding(vec2 u,float ink,float n) {
    float lamp=.5+.5*cos(light.z*2.+u.x*1.9+u.y*.77+timeInSong*.77);
    vec2 warp=u*vec2(403.,582.);
    float weave=sin(warp.x*6.283)*cos(warp.y*6.283);
    float streak=.72+.28*grain(floor(u*vec2(232.,54.)));
    float nap=.64+.55*n+.18*weave;
    float place=abs(u.x-.047);
    float spine=1.+.34*sheen(u.x-.022,.013)-.64*sheen(place,.006);
    vec3 cloth=(stock<29.5?vec3(.256,.089,.045):vec3(.085,.161,.157));
    vec3 base=cloth*nap*spine*(.64+.47*lamp)*streak;
    base+=vec3(.145,.105,.062)*sheen(u.x+.25*u.y-.45-.24*sin(2.*light.z),.22)*nap;
    float foil=clamp(1.-ink,0.,1.);
    vec3 gild=vec3(1.24,.848,.443)*(.81+.48*lamp+.19*n);
    if(abs(stock-33.)<.1){
        vec2 pt=(u*vec2(1224.,1584.)-vec2(638.,941.))/1224.;
        float r=length(pt);
        float theta=atan(pt.y,pt.x)+.436*timeInSong;
        float reflected=pow(max(0.,sin(theta*2.+1.07)),7.);
        float glint=pow(max(0.,cos(theta*4.+r*11.)),17.);
        float lip=sheen(r-.285,.0082)+.91*sheen(r-.116,.0051);
        float bezel=sheen(r-.28,.021)+.61*sheen(r-.114,.012);
        float brushed=.942+.032*sin(1891.*r)+n*.072;
        base*=vec3(1.13,.754,.654);
        base+=vec3(1.31,.648,.215)*brushed*(lip*(.166+.547*reflected)+
               bezel*(.061+.276*reflected+.317*glint)+.139*sheen(r,.093));
        gild*=.78+.861*reflected+glint*.379;
    }
    base=mix(base,gild,foil);
    base+=vec3(1.,.73,.42)*.3*sheen(place-.007,.0018);
    return base;
}
void main(){
    vec2 u=paperUV;
    float fade=1.-smoothstep(.749,.863,1.-gl_FragCoord.y/clock);
    vec2 edge=min(u,1.-u);
    float e=min(edge.x,edge.y);
    if(layer<.5){
        frag=vec4(.012,.007,.004,mat.x*.79*fade*smoothstep(0.,.103,e)*min(1.,mat.y));return;
    }
    float variation=grain(vec2(stock*49.,stock*12.));
    float n=grain(floor(u*vec2(1224.,1584.))+stock*83.);
    float p=texture(leaves,vec3(u,stock),-.52).r;
    if((stock>28.5&&stock<30.5)||abs(stock-33.)<.1){
        vec3 face=binding(u,p,n)*light.x;
        frag=vec4(face,fade*mat.x);return;
    }
    bool reader=abs(stock-24.)<.1;
    vec2 pt=u*vec2(612.,792.);
    float focus=reader?smoothstep(218.408,219.77,timeInSong):0.;
    float end=reader?smoothstep(220.757,221.812,timeInSong):0.;
    float dist0=abs(pt.y-232.78);
    float margin0=smoothstep(3.,22.,abs(pt.x-424.8)-29.);
    float soft=max(margin0,smoothstep(4.,12.,dist0));
    if(reader){
        vec2 st=(pt-vec2(345.,195.))/vec2(153.,76.);
        vec2 inset=min(st,1.-st);
        float m=smoothstep(.005,.083,min(inset.x,inset.y))*smoothstep(218.49,219.43,timeInSong);
        float large=texture(passage,clamp(st,.001,.999),soft*focus*3.29).r;
        p=mix(p,large,m);
    }
    float k=clamp((1.-p)*mix(1.45,1.08,focus),0.,1.);
    vec3 color=mix(vec3(1.04,.956,.797),vec3(.099,.06,.028),k);
    float foil=mat.w;
    float gold=(1.-smoothstep(.001,.003,e))*.84;
    // Each stock retains its own ink. No repeated corner stamp or red rule.
    if(!reader){
        color*=mix(vec3(.91,.843,.784),vec3(.979,1.,1.025),variation);
        float roll=u.x+.285*u.y+.07*light.y;
        float key=sheen(roll-.46-.29*sin(.921*timeInSong+stock*.51),.462);
        float pulp=grain(floor(u*vec2(371.,1352.)+stock*7.));
        color*=.83+.159*key+.047*pulp-.14*sheen(u.x-.009,.021);
        color*=1.-.052*sheen(u.x-u.y-.795,.032);
        color+=vec3(.091,.058,.025)*sheen(u.x-u.y-.84,.041)*(1.-k);
    }
    if(foil>.001){
        vec3 neon=mix(vec3(.061,.034,.016),vec3(1.31,.627,.224),.023+k*.999+gold*.64);
        color=mix(color,neon,foil);
    }
    if(reader){
        float cut=pt.x-451.915;
        float line0=smoothstep(209.652,210.23,timeInSong);
        float stripe=(1.-smoothstep(4.92,5.52,dist0))*smoothstep(133.,134.,pt.x)*(1.-smoothstep(mat.z,mat.z+.19,pt.x));
        stripe*=smoothstep(mix(130.,394.55,focus),mix(131.,394.88,focus),pt.x);
        color*=mix(vec3(1.),vec3(1.07,.637,.247),stripe*line0);
        vec2 pix=gl_FragCoord.xy/vec2(clock*1.7777778,clock);
        float foci=dot(pix-vec2(.49,.573),pix-vec2(.49,.573));
        color*=1.-focus*clamp(.383*soft+1.386*foci,0.,.871);
        color*=.991+.043*grain(floor(pt*vec2(81.,86.)))+.044*grain(floor(pt*vec2(8.,34.)));
        float golden=exp(-abs(timeInSong-220.237)*6.6);
        color+=vec3(.391,.189,.017)*golden*stripe*(1.-k);
        float seam=abs(cut)-153.*pow(end,1.82);
        fade*=smoothstep(-.18,.124,seam);
        color+=vec3(1.41,.562,.133)*exp(-abs(seam)*1.68)*smoothstep(0.,.135,end);
        color*=1.-.79*end;
    }
    color*=.984+.046*n-.10*exp(-u.x*67.)+.048*exp(-e*23.);
    color*=light.x;
    if(abs(stock-8.)<.1&&mat.z>1.){
        vec2 q=vec2(1.-u.x,u.y*1.29411765);
        float turn=.228-q.x-q.y;
        float shadow=max(q.x-.221,q.y-.236);
        color*=1.-.53*sheen(max(shadow,0.),.019);
        color+=vec3(.343,.216,.066)*sheen(turn+.008,.008);
        if(turn>0.){
            float edge0=min(q.x,q.y);
            vec3 underside=vec3(1.34,.576,.138)*(.69+.16*n+.37*sheen(turn-.092,.061));
            underside+=vec3(.88,.71,.352)*sheen(edge0-.019,.002);
            underside*=1.-.68*sheen(turn-.027,.013);
            color=underside*min(1.23,.88+light.x*.6);
        }
    }
    color+=vec3(1.,.64,.289)*gold*min(1.,light.x)*.59;
    frag=vec4(color,fade*mat.x);
}
