uniform sampler2D plate;
uniform sampler2D shop;
vec4 plateInk(sampler2D surface,vec2 q){
    vec2 st=q+vec2(960.,486.);
    return texture(surface,vec2(st.x/1920.,1.-st.y/1080.));
}
vec4 screenPrinting(vec2 q,out float occlusion){
    occlusion=0.;
    if(T<117.18)return vec4(0.);
    if(T<118.126)return plateInk(shop,q);
    if(T>=118.459)return plateInk(plate,q);
    vec4 ranking=plateInk(shop,q);
    float open=ramp(118.126,118.459,T);
    vec2 centre=mix(vec2(-270.,44.),vec2(0.,211.),open);
    vec2 hw=mix(vec2(69.),vec2(420.,579.),open);
    float cover=rounded(q-centre,hw,32.+open*47.);
    vec2 page=(q-centre)*vec2(414.,573.)/hw+vec2(0.,211.);
    vec4 dest=plateInk(plate,page);
    float unfold=ramp(.024,.32,open);
    float launch=1.-ramp(.12,.46,open);
    vec4 grown=vec4(dest.rgb+(1.-dest.a)*vec3(.974,.982,.997),1.);
    vec4 badge=plateInk(shop,(q-centre)*69./hw+vec2(-270.,44.));
    grown=mix(grown,vec4(badge.rgb+vec3(.986)*(1.-badge.a),1.),launch);
    ranking.rgb*=1.-.266*unfold;
    occlusion=.18*gauss(cover-3.,23.)*sin(pi*open);
    return mix(ranking,grown,maskD(cover));
}
vec3 handset(vec2 q,float settle,vec3 backlight,vec3 reflection,vec3 bg){
    // Brushed frame, moulded gasket and separate curved cover glass.
    vec2 size=vec2(414.,683.);
    vec2 pos=q-vec2(0.,321.);
    float d=rounded(pos,size,81.);
    float lip=d-21.;
    float side=13.*(1.-.864*settle);
    float edge=rounded(pos-vec2(side,8.),size+vec2(21.),102.);
    float shadow=gauss(max(0.,edge-6.),37.);
    vec3 c=bg*(1.-.73*shadow);
    if(min(lip,edge)>14.)return c;
    float warmth=gauss(q.y+246.,115.)+.59*gauss(q.y-248.,77.);
    float brush=noise(q*vec2(.513,1.768));
    float reflectionBand=gauss(q.x+.547*q.y+134.*cos(2.196*T),196.);
    vec3 housing=vec3(.114,.103,.091)*(.731+.196*brush);
    housing+=ivory*(.087+.27*warmth+.168*reflectionBand)*(.55*gauss(edge+2.,1.7)+.46*gauss(edge+7.,2.36));
    housing+=backlight*(.079+.713*gauss(edge+1.,1.16));
    c=mix(c,housing,maskD(edge));
    // Side controls are joined to the sidewall, with a dark recessed seam.
    if(q.x>424.){
        float key=rounded(q-vec2(433.+side,-31.),vec2(4.,59.),3.27);
        c=mix(c,housing*.53+ivory*(.22+.21*warmth)*gauss(key+1.,1.1),maskD(key));
    }
    vec3 face=vec3(.037,.031,.032)+ivory*(.027*brush+.096*gauss(lip+8.,3.5));
    face+=(ivory*.52+backlight)*(.28+.744*warmth+reflectionBand)*(
        gauss(lip+.57,1.3)+.66*gauss(lip+3.,1.38)+.235*gauss(lip+6.,3.33));
    face+=goldLamp*.342*warmth*gauss(lip+8.,8.);
    face+=moon*.246*gauss(d-2.,1.12);
    face*=1.-.741*gauss(q.y+205.,1.67);
    if(q.y< -357.){
        float grille=rounded(q-vec2(0.,-371.),vec2(68.,2.93),2.27);
        face=mix(face,ink+bronze*.139*gauss(mod(q.x,3.25)-1.625,.72),maskD(grille));
        float lens=length(q-vec2(-102.,-371.));
        face=mix(face,vec3(.029,.034,.057)+moon*(.27*gauss(lens-5.,.81)+.26*gauss(lens,1.74)),maskD(lens-6.));
    }
    c=mix(c,face,maskD(lip));
    if(d>1.1)return c;
    // Refraction increases at the outer edge of the cover. Type is
    // sampled behind the cover, and the reflected sky in front of it.
    vec2 normal=sign(pos)*max(abs(pos)-size+81.,vec2(0.))/81.;
    vec2 samplePoint=q-normal*4.37*gauss(d,9.);
    float shade;
    vec4 logo=screenPrinting(samplePoint,shade);
    vec3 glass=vec3(.974,.982,.997)*(1.-logo.a)+logo.rgb;
    float lum=dot(glass,vec3(.2126,.7152,.0722));
    float angle=gauss(q.x+.42*q.y-314.*sin(.842*T),221.);
    float glare=gauss(q.x+.54*q.y-334.*sin(.842*T)-49.,41.);
    float rim=gauss(d+21.,37.);
    glass*=vec3(.811,.814,.837)*(.961+.027*angle+.009*sin(q.y*3.09));
    glass*=1.-shade-.184*gauss(d+3.,15.)-.089*rim;
    glass+=moon*(.033*angle+.067*rim+.019*glare);
    glass+=goldLamp*.114*gauss(q.x+397.,108.)*gauss(q.y+148.,208.);
    glass+=backlight*(.152+.228*rim)*(.29+.71*lum);
    glass+=reflection*.592*gauss(abs(q.x)-396.,137.)*(.11+.89*lum);
    glass+=ivory*gauss(d+3.,1.4)*(.151+.23*reflectionBand);
    glass+=vec3(.016,.019,.037)*(.86+.21*brush);
    // The dark return of the street runs along the lower part of the
    // glass. No background pixels transmit through the opaque screen.
    float feet=S(172.,427.,q.y);
    vec2 v=q+vec2(16.*cos(1.23*T),.24*q.x);
    float haze=gauss(v.x-.35*v.y-367.,103.);
    float band=gauss(v.x-.28*v.y-273.,26.);
    glass*=1.-feet*(.156+.086*noise(q*.015));
    glass+=ivory*(.025*band+.051*haze)*(.72+.28*angle);
    vec2 city=v/vec2(84.,72.);
    vec2 block=floor(city);
    float hot=hash(block+vec2(8.39,24.7));
    float dotSize=length(fract(city)-.5);
    glass+=goldLamp*feet*.126*S(.41,.929,hot)*gauss(dotSize,.196);
    return mix(c,glass,maskD(d));
}
vec3 receipt(vec2 q,float incoming,vec3 backlight,vec3 bg){
    float progress=ramp(117.18,117.533,T);
    float lift=sin(pi*progress);
    float spine=41.*lift;
    float flex=-29.*gauss(q.x-78.,198.)+9.*sin(q.x*.012+2.1);
    q.y+=flex*(.414+.82*(1.-incoming));
    q.x+=9.*sin(.011*q.y-1.93*T)*(1.-incoming);
    // The upper edge rolls underneath the slip. The inverse cylindrical
    // projection compresses the ink; the mask never replaces type in place.
    float fold=-379.+824.*progress+lift*(.127*q.x+.000091*q.x*q.x);
    float tangent=q.y-fold;
    float bend=asin(clamp(tangent/max(.01,spine),-1.,0.));
    vec2 uv=vec2(q.x,tangent<0.?fold+spine*bend:q.y);
    float tooth=3.07*abs(fract(uv.x/12.6)-.5)*2.;
    float cut=rounded(uv+vec2(0.,5.),vec2(390.,360.),4.)+tooth*S(320.,350.,abs(uv.y));
    float edge=max(cut,-tangent-spine);
    vec3 c=bg*(1.-(.39+.283*lift)*gauss(max(0.,edge-8.),26.+29.*lift));
    float ply=rounded(uv-vec2(1.13,-2.),vec2(390.,360.),4.)+tooth*S(320.,350.,abs(uv.y));
    c=mix(c,vec3(.518,.411,.295)+moon*.061,maskD(max(ply,-tangent-spine)));
    if(edge>1.)return c;
    float nx=(noise(uv*vec2(.93,2.35))-.5)*.079;
    float fibres=noise(uv*vec2(.23,1.98))+noise(uv*vec2(1.62,.216));
    float crinkle=noise(uv*vec2(.011,.034))-.5;
    float emboss=gauss(uv.y-225.,11.)*.077-gauss(uv.y-215.,7.)*.138;
    float left=gauss(q.x+404.,53.);
    vec3 stock=vec3(.963,.929,.865)*(.888+nx+.029*fibres+.051*crinkle+emboss-.141*left);
    stock+=moon*(.09*left+.038*gauss(uv.y-194.,83.));
    vec4 printing=plateInk(plate,uv);
    vec3 face=stock*(1.-printing.a)+printing.rgb;
    face*=.972+.014*crinkle+.036*gauss(q.x-270.,78.);
    face+=backlight*(.137+.102*left)*(.21+.79*(1.-printing.a));
    face+=moon*.127*gauss(uv.y-353.,16.)*(.63+.37*crinkle);
    face*=1.-.435*abs(sin(bend))-.088*gauss(tangent-11.,42.)*lift;
    face+=ivory*lift*(.134*gauss(bend+.57,.162)+.114*gauss(tangent+spine,2.1));
    face*=1.-.066*gauss(cut+1.5,3.2);
    return mix(c,face,maskD(edge));
}
vec3 displayStage(vec2 xy,vec3 bg){
    float incoming=ramp(115.108,115.722,T);
    float phone=ramp(117.126,117.643,T);
    float home=ramp(118.048,118.529,T);
    float settle=ramp(118.941,119.525,T);
    vec2 pivot=vec2(1378.-418.*phone+869.*(1.-incoming),481.-63.*(1.-incoming));
    float turn=.026-.187*(1.-incoming)-.052*phone+.026*settle+.016*sin((T-115.9)*1.81)*(1.-settle);
    vec2 q=rot(turn)*(xy-pivot);
    float lens=1.+q.x*.000104*(1.-settle)-q.y*.000039*(1.-settle);
    q/=lens*(.96+.086*phone+.122*home+.05*settle);
    q.y+=11.*sin(2.3*T)*(1.-settle);
    q.y-=7.*phone;
    vec3 reflection;
    vec3 light=incidentLight(xy,q,pivot,reflection);
    vec3 c=bg;
    if(T>117.106){
        vec3 screen=handset(q,settle,light,reflection,bg);
        float vign=ramp(772.,968.,xy.y);
        screen*=1.-.964*vign;
        c=mix(bg,screen,ramp(117.106,117.233,T));
    }
    if(T<117.536){
        // Broken reflections under the slip on the water. Receding waves
        // pick up the warm paper key as it rises from the blue surface.
        if(q.y>330. && T<117.33){
            float water=noise(q*vec2(.019,.137)+vec2(-.376*T,.67*T));
            float streak=gauss(q.y-373.-31.*water,61.)*gauss(q.x-39.,324.);
            float weight=S(.39,.813,water)*(1.-ramp(117.071,117.33,T));
            c+=(ivory*.196+.135*light)*streak*weight;
        }
        c=receipt(q,incoming,light,c);
    }
    // Keep the reload axis in the same place. The input baseline and
    // its blue ambient return continue through the first terminal exposure.
    if(T>121.604){
        vec2 pos=xy-vec2(758.,707.);
        float collapse=ramp(121.604,121.916,T);
        float closeup=1.-S(1.-collapse-.076,1.-collapse+.036,abs(pos.y)/863.);
        vec3 night=vec3(.018,.016,.014)+dust(xy/1556.,55.,.4)*.134;
        night+=vec3(.24,.43,.66)*gauss(pos.y,1.4)*gauss(pos.x,512.);
        night+=.09*vec3(.27,.39,.55)*gauss(length(pos),448.);
        c=mix(night,c,closeup*(1.-collapse));
        c+=moon*.378*gauss(pos.y,1.72)*gauss(pos.x,563.)*sin(collapse*pi);
    }
    return hinge_08(xy,c);
}
vec3 render(vec2 p){
    vec2 xy=p*1080.+vec2(960.,540.);
    vec3 c=vec3(0.);
    if(T<117.875)c=marine(xy,c);
    if(T>117.076)c=mix(c,holiday(xy),ramp(117.076,117.875,T));
    if(T>116.687)c+=fireworks(xy)*(1.-S(481.,671.,xy.y));
    if(T>115.107)c=displayStage(xy,c);
    return c;
}
