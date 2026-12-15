// City optics
// The input and the last plate are exposures of the same archival type.
// Column boundaries in the scanned opening line, including two spaces.
const float stops[19]=float[](1932.,1969.,2018.,2052.,2122.,2159.,2193.,
    2235.,2257.,2301.,2334.,2370.,2401.,2436.,2479.,2501.,2544.,2591.,2645.);
const float keys[19]=float[](16225.,16232.,16237.,16245.,16254.,16262.,16267.,
    16275.,16280.,16287.,16293.,16298.,16305.,16313.,16320.,16326.,16331.,16337.,16352.);
float ease5(float a,float b,float f){
    float phase=clamp((f-a)/(b-a),0.,1.);
    return phase*phase*phase*(10.+phase*(6.*phase-15.));
}

vec3 returnToPrint(vec2 p,float f){
    vec2 px=p*1080.;
    float open=1.;
    float turnPage=ease5(16376.,16441.,f);
    float unfold=ease5(16380.,16482.,f);
    float back=ease5(16394.,16494.,f);
    float slow=S(16404.,16578.,f);
    float glide=ease5(16374.,16454.,f);
    vec2 halfSize=mix(vec2(50.),vec2(527.,73.),open)+vec2(496.,535.)*unfold;
    float r=mix(50.,73.,open)+56.*sin(pi*unfold);
    float edge=rounded(px,halfSize,r);
    float inside=1.-S(-.74-156.*unfold,.74+156.*unfold,edge);
    float d=length(px);
    float split=sin(pi*open);
    vec3 amberLight=vec3(1.,.741,.399);
    vec3 night=vec3(.027,.028,.034)+vec3(.018,.028,.047)*glow(p.y+.08,.32);
    night+=vec3(.076,.039,.017)*glow(edge,92.);
    vec3 face=vec3(.079,.071,.068)+vec3(.026,.026,.025)*glow(px.y+63.,79.);
    vec3 desk=mix(night,face,inside);
    float line=glow(edge,1.42+2.67*(1.-open))*(1.-S(16377.,16413.,f));
    desk+=amberLight*(.84*line+.097*glow(edge,8.)+.036*glow(edge,52.))*(1.-unfold);
    desk+=amberLight*(1.-S(16156.,16181.,f))*(.49*glow(d-34.,4.)+.18*glow(d-35.,29.));
    // The point of light glides to the right as the two halves of the rim part.
    vec2 button=px-vec2(454.*open,0.);
    float buttonR=mix(9.,47.,open)+5.*split;
    float q=length(button)-buttonR;
    vec3 bead=mix(vec3(1.62,1.37,1.),vec3(.958,.511,.191),S(.23,1.,open));
    float head=max(abs(abs(button.x)-button.y-19.)*.71-2.46,button.y-1.);
    float arrow=min(max(abs(button.x)-2.54,abs(button.y)-20.),head);
    bead=mix(bead,vec3(.108,.065,.032),S(.81,1.,open)*(1.-S(-.81,.81,arrow)));
    desk+=amberLight*(.39-.31*open)*glow(q,18.);
    desk=mix(desk,bead,(1.-S(-.71,.71,q))*(1.-S(16369.,16399.,f)));

    // One coordinate system throughout. First enlarge the lit sentence just
    // enough to centre it, then ease out to the title, signature and first line.
    float scale=mix(.979,.857,glide)+.483*back-.032*slow;
    float tilt=.022*back-.011*slow;
    vec2 origin=vec2(2262.,2284.)+vec2(73.,0.)*(1.-glide);
    origin=mix(origin,vec2(1589.,2146.),back);
    vec2 pos=origin+rot(tilt)*px*scale;
    // Modern punctuation spacing opens back to the printer's original gap.
    float tight=19.*(1.-S(16372.,16407.,f));
    float inputX=pos.x;
    if(inputX>=2589.)pos.x+=tight*(1.-S(31.,44.,abs(pos.y-2284.)));
    float focus=glow(pos.y-2284.,71.);
    float softness=(.81*glow(f-16436.,29.)+.74*back)*(1.-focus);
    float lod=max(0.,log2(length(dFdy(pos))));
    float a=textureLod(paper,pos/pageSize,lod+softness).r;
    float region=(1.-S(32.,39.,abs(pos.y-2284.)))*S(1870.,1882.,pos.x)*(1.-S(2646.,2657.,pos.x));
    float cursor=1883.;
    float shown=0.;
    float previous=1881.;
    for(int i=0;i<19;i++){
        float reached=S(keys[i]-1.,keys[i]+1.6,16225.+1.20*(f-16258.));
        float stepX=stops[i];
        cursor+=(stepX-previous)*reached;
        if(pos.x>=previous && pos.x<stepX)shown=reached;
        previous=stepX;
    }
    float stem=glow(inputX-cursor-3.+tight*S(2591.,2645.,cursor),1.9)*(1.-S(33.,35.,abs(pos.y-2284.)));
    float breathe=.74+.26*cos(.16*(f-16223.));
    desk+=amberLight*stem*S(16232.,16248.,f)*(1.-S(16368.,16379.,f))*breathe;
    float type=region*(1.-a)*shown;
    desk=mix(desk,vec3(1.,.927,.799),type);
    desk+=amberLight*type*.061;

    // A soft reflected light turns the luminous type to ink. The aperture
    // dissolves into the paper before the camera reveals the surrounding print.
    float fibre=.55*noise(pos*.44)+.33*noise(pos*vec2(.72,1.82))+.12*noise(pos*.071)-.5;
    float spill=glow((pos.y-2278.)+.052*(pos.x-2130.),146.)*glow(pos.x-2260.,566.);
    float pool=glow(p.y+.063*p.x-.034,.62)*glow(p.x-.037,.93);
    float falloff=.27+.59*pool+.21*spill;
    falloff*=.952+.055*noise(pos*.0073)+.038*noise(pos*.026);
    vec3 sheet=vec3(.997,.921,.791)*falloff*(1.+.19*fibre);
    vec3 ink0=vec3(.064,.053,.047)+.047*fibre;
    float focusBand=glow(pos.y-2284.,44.)*glow(pos.x-2260.,477.);
    sheet+=vec3(.094,.058,.031)*focusBand;
    vec3 print0=mix(ink0,sheet,a);
    float wipe=f-16.*p.x;
    float inkChange=S(16400.,16403.,wipe);
    float flood=S(16390.,16413.,wipe-12.*abs(p.y));
    float fill=inside*flood+(1.-inside)*S(16403.,16465.,f-11.*abs(p.y));
    vec3 exposure=mix(desk,print0,fill);
    // Keep the type dark as paper spreads out over the frame.
    float flip=mix(1.,0.,inkChange);
    exposure=mix(exposure,mix(ink0,vec3(1.,.932,.807),flip),type*(1.-fill));
    exposure+=amberLight*.071*glow(wipe-16399.,4.)*glow(p.y,.079);
    exposure+=amberLight*.083*glow(edge,14.)*sin(pi*turnPage);
    exposure+=amberLight*.034*glow(length(pos-dotPx),6.)*back;
    return exposure;
}
