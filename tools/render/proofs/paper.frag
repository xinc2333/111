#version 430
uniform sampler2DArray facsimile, plates;
uniform sampler2D excerpt, relief;
uniform float frame;
in vec2 paperUV;
in vec4 film;
flat in float stock;
flat in float layer;
in vec3 illumination;
in vec2 app;
out vec4 frag;
float hash(vec2 q){
    vec3 a=fract(q.xyx*vec3(.1021,.1033,.1077));a+=dot(a,a.yzx+33.33);return fract((a.x+a.y)*a.z);
}
float bell(float u,float w){u/=w;return exp(-u*u);}
float ramp(float lo,float hi,float x){
    x=clamp((x-lo)/(hi-lo),0.,1.);
    return x<.5?4.*x*x*x:1.-4.*(1.-x)*(1.-x)*(1.-x);
}
vec3 binding(vec2 u,float gold,vec3 fibres){
    float b=abs(u.x-.049);
    float edge=.42+.58*smoothstep(.002,.011,b);
    float gilt=gold*(.81+.39*bell(u.x+.14*u.y-.576-.38*sin(illumination.z*3.1),.147));
    float textile=sin(u.x*2238.)*sin(u.y*2776.);
    vec3 base=stock<29.5?vec3(.248,.091,.039):vec3(.124,.11,.095);
    base*=edge*(.872+textile*.127+fibres.x*.13);
    base+=vec3(.132,.097,.056)*bell(b-.012,.004);
    base+=vec3(.149,.133,.119)*bell(u.x-.011,.006);
    base+=vec3(.128,.099,.072)*bell(u.x+u.y*.13-.54-.15*cos(2.*illumination.z),.162);
    base=mix(base,vec3(.856,.624,.332)*(.984+fibres.z*.27),gilt);
    return base;
}
// The tympan has a second, foil impression at each mathematical figure.
// Dimensions are in the compositor's 1600 x 1120 page space. The glint
// travels along existing ink after impact, in the rotating leaf's chart.
vec3 engraving(vec3 tone, vec2 page, float ink, float signal, bool dark){
    float age=film.z;
    if(age<7. || frame>14044.)return tone;
    float seat=ramp(7.,15.,age)*(1.-ramp(14021.,14044.,frame));
    int index=int(stock)-40;
    if(index==10){
        vec2 p=(page-vec2(157.,608.))/116.;
        float t=ramp(8.,77.,age);
        float gate=bell(p.x-11.*t,.24)*bell(p.y,.051);
        float slot=floor(p.x+.5);
        float tick=bell(p.x-slot,.007)*step(-.064,p.y)*step(p.y,.064);
        float phase=bell(p.x-11.*t,.53)*step(.29,p.y)*step(p.y,1.91);
        if(slot>=.0 && slot<12.){
            tone*=1.-.54*seat*tick;
            tone+=vec3(.62,.171,.026)*seat*phase*ink;
            tone+=vec3(.23,.074,.011)*seat*gate;
        }
        return tone;
    }
    const vec3 chart[10]=vec3[10](
        vec3(1257.,511.,244.), vec3(1188.,560.,304.),
        vec3(1215.,572.,303.), vec3(383.,539.,309.),
        vec3(1149.,556.,327.), vec3(396.,541.,308.),
        vec3(1229.,659.,251.), vec3(1206.,556.,167.),
        vec3(1232.,683.,224.), vec3(389.,550.,286.));
    vec3 axis=chart[index];
    vec2 v=page-axis.xy;
    if(index==7)v.y/=.837;
    float r=length(v);
    if(r>axis.z*2.57 || (index==6 && page.y<439.) ||
       (index==7 && page.x<983.))return tone;
    float u=r/axis.z;
    float progress=ramp(7.,index==7?91.:(index<6?41.:57.),age);
    if(index==0 || index==2 || index==8 || index==9){
        // Rectilinear figures use their own coordinates. Follow the
        // reduction tree, feasible-set edge, secant or vertical axis.
        vec2 target;
        float size;
        if(index==0){
            float row=4.*(1.-progress);
            float q=clamp(row,0.,4.);
            float x0=floor(q)<1. ? 0. : exp2(-floor(q));
            float x1=exp2(-ceil(q));
            target=vec2(mix(x0,x1,fract(q)),.75-.375*row);
            size=225.;
        }else if(index==2){
            target=mix(vec2(.67,-.55),vec2(.89,-.06),progress);
            size=317.;
        }else if(index==8){
            target=mix(vec2(-.88,.5),vec2(.88,-.77),progress);
            size=211.;
        }else{
            target=vec2(0.,-.628+1.3*progress);
            size=265.;
        }
        vec2 nd=v-size*target;
        float trail=bell(length(nd),69.);
        float cross=(bell(nd.x,.69)*step(abs(nd.y),17.)+
                     bell(nd.y,.69)*step(abs(nd.x),17.));
        float punched=bell(length(nd)-11.,.72);
        float pass13=.047+.953*sin(3.14159265*progress);
        tone=mix(tone,vec3(.717,.192,.048),clamp(.74*cross+.71*punched,0.,1.)*seat);
        tone=mix(tone,vec3(.972,.284,.079),.92*trail*max(ink,signal)*seat*pass13);
        // A common pair of hairline registration points, no outer frame.
        vec2 ticks=abs(v)-vec2(axis.z-13.,axis.z-8.);
        float marks=bell(ticks.x,.68)*step(abs(ticks.y),7.)
                   +bell(ticks.y,.68)*step(abs(ticks.x),7.);
        return tone*(1.-seat*.44*min(1.,marks));
    }
    float a=atan(v.y,v.x);
    float phase=a+1.5707963-progress*6.2831853;
    float crown=pow(max(0.,.5+.5*cos(phase)),17.);
    // The crown and its major divisions are engraved in the stock.
    float division=fract(a*19.098593+.5)-.5;
    float major=fract(a*3.819719+.5)-.5;
    float cut=r-axis.z;
    float gauge=bell(division*axis.z/19.098593,.67)*step(-3.,cut)*step(cut,4.);
    gauge+=bell(major*axis.z/3.819719,.65)*step(-10.,cut)*step(cut,10.);
    gauge+=.48*bell(cut,.64);
    float reveal=ramp(.0,.71,seat);
    vec3 metal=dark ? vec3(.679,.487,.26):vec3(.331,.186,.051);
    tone=mix(tone,metal,clamp(gauge*.79,0.,.94)*reveal);
    float depth=(index==7?bell(u-1.66,.61):bell(u-.63,.57));
    float travelled=seat*crown*depth*sin(3.14159265*progress);
    tone=mix(tone,vec3(1.,.355,.069),travelled*(.77*ink+.14*signal));
    float needle=bell(cut,2.4)*pow(crown,32.)*seat;
    tone=mix(tone,vec3(1.,.324,.067),clamp(needle,0.,1.));
    return tone;
}
void main(){
    vec2 uv=paperUV;
    vec2 d=min(uv,1.-uv);
    float edge=min(d.x,d.y);
    if(layer<.5){
        float opacity=.67*film.x*min(film.y*1.63,1.);
        if(abs(stock-24.)<.1)opacity*=1.-ramp(13223.,13239.,frame);
        float soft=clamp(film.y*.062,.009,.112);
        frag=vec4(.019,.015,.012,opacity*smoothstep(0.,soft,edge));
        if(film.w>.01){
            float fac=stock>39.5?.70:1.29411765;
            float sid=min(d.x,d.y*fac);
            float strip=smoothstep(.0185,.0193,sid);
            float depth=sid*579.+.051*app.x/89.+.11*sin(app.x*.017+stock);
            float lines=.74+.13*cos(6.283185*depth)+.073*sin(depth*2.145);
            float ambient=.56+.37*bell(.019-sid,.011);
            float shade=ramp(13266.,13282.,frame)*(1.-ramp(14044.,14080.,frame));
            float ivory=strip*lines*ambient*illumination.x*
                        (1.-.893*smoothstep(831.,969.,app.y)*shade);
            frag=mix(frag,vec4(vec3(.845,.782,.701)*ivory,film.x),strip);
        }
        return;
    }
    vec2 pt=uv*vec2(612.,792.);
    bool reader=abs(stock-24.)<.01,issue=stock>=40.;
    float mask=film.x;
    vec2 density=uv*(issue?vec2(.767,.54):vec2(.462,.602));
    if(reader)density*=3.;
    vec3 fibres=texture(relief,density+stock*vec2(.138,.211)).rgb-.5;
    float salt=hash(floor(vec2(4087.,2237.)*uv+stock));
    float offset=stock*.177;
    float near=ramp(12854.,13155.,frame);
    float y=abs(pt.y-232.78);
    float focus=reader?max(smoothstep(4.73,11.,y),smoothstep(0.,12.,abs(pt.x-424.8)-30.))*near:0.;
    float pigment,signal=0.;
    if(issue){
        vec2 ink=texture(plates,vec3(uv,stock-40.),-.32).rg;
        pigment=ink.x;
        signal=ink.y;
    }else{
        pigment=texture(facsimile,vec3(uv,stock),-.282).r;
        if(stock<28.)pigment=1.-pigment;
    }
    if(reader){
        vec2 sub=(pt-vec2(345.,195.))/vec2(153.,76.);
        vec2 inset=min(sub,1.-sub);
        float replace=smoothstep(.005,.079,min(inset.x,inset.y))*ramp(12680.,12795.,frame);
        float large=texture(excerpt,clamp(sub,.001,.999),focus*3.33).r;
        pigment=mix(pigment,1.-large,replace);
    }
    float corridor=abs(app.x-960.)+.035*abs(app.y-540.);
    float gap=ramp(14032.,14063.,frame)*(1.-ramp(14125.,14175.,frame))*(1.-smoothstep(298.,481.,corridor));
    float gone=stock==50.?ramp(14029.,14048.,frame):0.;
    pigment*=1.-max(gap,gone);
    signal*=1.-max(gap,gone);
    float light=illumination.x;
    if(stock>28.5&&stock<30.5){
        frag=vec4(binding(uv,pigment,fibres)*min(light,1.),mask);return;
    }
    float lamp=bell(uv.x+.32*uv.y-.646-.139*cos(2.*illumination.z+offset),.42);
    float fold=exp(-abs(uv.x-.013)/.014);
    float fore=bell(uv.x-.997,.0023)+bell(uv.y-.997,.0023);
    float pulp=.04*fibres.x+.068*fibres.y+.018*(salt-.5);
    float chalk=.919+.098*lamp-.105*fold+.126*fore+pulp;
    float spec=pow(max(0.,cos(illumination.z*2.+.373*uv.x-.24)),13.);
    vec3 paper=mix(vec3(.83,.795,.739),vec3(.842,.826,.796),.5+.47*sin(stock*.773));
    float weight=(issue?1.055:1.28)+.109*fibres.x;
    vec3 tone=paper*chalk;
    tone=mix(tone,vec3(.061,.057,.052),clamp(weight*pigment,0.,1.));
    tone=mix(tone,vec3(.872,.258,.062)*(1.+fibres.x*.118+spec*.071),signal);
    tone+=vec3(.027,.022,.016)*spec*(1.-pigment);
    bool dark=stock==41. || stock==45. || stock==47.;
    if(dark){
        vec3 carbon=vec3(.065,.06,.054)+.239*pulp+vec3(.044,.035,.019)*lamp;
        tone=mix(carbon,vec3(.91,.889,.834)*(1.+pulp),pigment);
        tone=mix(tone,vec3(1.10,.297,.066)*(1.+fibres.x*.097),signal);
        tone+=vec3(.43,.235,.098)*fore;
    }
    if(issue)tone=engraving(tone,uv*vec2(1600.,1120.),pigment,signal,dark);
    tone*=light;
    tone*=1.-.22*bell(uv.x-.998,.0012);
    if(stock==31.){
        float current=clamp(film.z*5.4,0.,5.);
        float marker=bell(pt.x-39.,.78)*step(222.,pt.y)*step(pt.y,333.);
        tone=mix(tone,vec3(.613,.234,.082),marker);
        float row=clamp(floor((pt.y-388.)/68.),0.,4.);
        float ruled=smoothstep(387.,413.,pt.y)*step(pt.y,723.);
        float selected=bell(current-row-.55,.334)*ruled;
        float tick=bell(pt.y-421.-68.*row,1.12)*step(26.,pt.x)*step(pt.x,48.);
        float pitch=mod(pt.x+pt.y,6.)-3.;
        float line=bell(pitch,.68)*step(57.,pt.x)*step(pt.x,555.);
        tone*=1.-vec3(.092,.114,.163)*selected*line;
        tone=mix(tone,vec3(.781,.209,.056),selected*tick);
    }
    if(reader){
        float stripe=(1.-smoothstep(4.87,5.53,y))*smoothstep(394.17,394.82,pt.x)*(1.-smoothstep(film.z,film.z+.16,pt.x));
        tone*=mix(vec3(1.),vec3(1.091,.686,.281),stripe);
        tone*=1.-.37*focus-.241*min(1.,length((app-vec2(952.,453.))/vec2(1026.,657.)))*near;
        tone*=.971+.066*hash(floor(pt*vec2(72.,88.)));
        float slant=app.x+.391*app.y;
        float warm=bell(slant-mix(57.,1456.,ramp(12668.,12978.,frame)),231.)*(1.-near)
                  +bell(slant-mix(364.,1931.,ramp(13017.,13249.,frame)),518.)*near;
        tone*=vec3(.996,.987,.981)+vec3(.169,.138,.086)*warm;
        float tear=ramp(13226.,13262.,frame);
        float shift=abs(pt.x-451.915)-179.*tear;
        mask*=mix(1.,smoothstep(-.092,.096,shift),ramp(13226.,13232.,frame));
        tone+=vec3(1.42,.341,.053)*bell(shift,.216)*ramp(13230.,13241.,frame);
    }
    float margin=reader?ramp(12668.,12727.,frame)*(1.-ramp(12964.,13004.,frame)):0.;
    tone*=1.-(.884+.063*margin)*smoothstep(817.,995.-55.*margin,app.y);
    frag=vec4(tone,mask);
}
