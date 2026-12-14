// A ribbon wraps the fore-edge. Shadows depend on its distance from
// the paper. The fluted crimp and the sunken mark land on the final beat.
vec3 crimp10(vec2 p,vec3 c,float progress10){
    float radius=64.+64.*(1.-progress10);
    float a=atan(p.y,p.x);
    float r=length(p);
    float teeth=pow(.5+.5*sin(a*43.+.71),.71);
    float tool=p.x+.437*p.y;
    float relief=gauss(r-radius+3.64,3.63)+.614*gauss(r-radius+11.,1.05);
    relief+=.684*gauss(r-radius+14.,.98);
    float edge=r-radius+1.7*teeth;
    float hole=abs(mod(a,pi/6.)-pi/12.);
    float crest=max(hole*r-2.82,max(r-36.,6.-r));
    float shadow=gauss(max(0.,length(p-vec2(5.7,8.)*(2.-progress10))-radius),13.+15.*(1.-progress10));
    c*=1.-.721*shadow*progress10;
    vec3 alloy=bronze*(.635+.201*noise(p*.392)+.068*sin(r*4.39));
    alloy*=.766+.462*cos(2.*a+.799)+.129*teeth;
    alloy+=ivory*(.371*gauss(tool-24.,23.)+.36*relief*gauss(tool+29.,42.));
    alloy-=vec3(.153,.069,.017)*gauss(crest-1.,1.);
    alloy*=1.-.632*(1.-S(-.71,.64,crest));
    alloy+=bronze*(.496*relief+.252*gauss(crest+.7,.86));
    c=mix(c,alloy,progress10*(1.-S(-.92,.77,edge)));
    c+=ivory*.628*gauss(edge+.62,1.02)*gauss(tool+42.,23.)*progress10;
    return c;
}
vec3 ribbon10(vec2 xy,vec3 page10,float progress10){
    float stamp=strike(175.331,175.579,T);
    vec2 q=xy-vec2(1381.,683.);
    float length10=782.*progress10;
    float start=420.-length10;
    float end=418.;
    float h=q.y-.009*q.x;
    float u=(q.x-start);
    float tail=abs(h)-70.;
    float cut=max(max(tail,start-q.x+.313*(71.-abs(h))),q.x-end);
    float curve=gauss(u-23.,41.);
    float shadow=gauss(max(cut-5.,0.),10.+13.*(1.-progress10)+9.*curve);
    page10*=1.-.54*shadow*progress10;
    float stitch=gauss(abs(h)-58.,1.1)*S(-.2,.2,sin(q.x*.369));
    vec3 linen=vec3(.378,.104,.024)*(.789+.179*noise(.116*q)+.233*gauss(q.x+73.,186.));
    linen+=bronze*(.066*noise(vec2(q.x*1.21,h*.083))+.047*sin(h*2.47)+.28*stitch);
    linen+=bronze*(.443*gauss(abs(h)-64.,1.39)+.349*gauss(cut+1.,1.21));
    linen+=ivory*.08*curve;
    vec4 title=textureLod(workers,vec2(xy.x/1920.,1.-xy.y/1080.),.0);
    linen=linen*(1.-title.a)+title.rgb;
    linen*=1.-.255*gauss(q.x-397.,8.1)-.671*S(413.,421.,q.x);
    page10=mix(page10,linen,(1.-S(-.84,.73,cut))*progress10);
    return crimp10(q-vec2(-255.,0.),page10,stamp);
}
vec4 ink10(sampler2D image10,vec2 p,float lod10){
    vec2 coord10=vec2(.5+p.x/1920.,1.-(p.y+493.)/1080.);
    return textureLod(image10,coord10,lod10);
}
