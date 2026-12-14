// Journal's grain lives in sheet coordinates. Its frequency and highlights
// are coupled to the sheet scale, so a rack focus cannot make grains swim.
float imPaper(vec2 pos) {
    vec2 fibreUV=pos*.142;
    float grain=.33*fb(fibreUV*.41)+.24*noise(fibreUV*2.7)+.43*noise(fibreUV*vec2(6.,11.));
    float whorl=noise(fibreUV*1.71)+noise(fibreUV*6.12)-1.;
    float pulp=noise(fibreUV*vec2(.7,12.)+.19*whorl);
    return .82*(grain-.47)+.18*(pulp-.5);
}
vec3 imStock(vec3 stock,vec2 paperXY,float edge,float timeOffset) {
    float grain=imPaper(paperXY);
    float dip=paperXY.y+.184*paperXY.x+47.*sin(timeOffset*.76);
    float lambert=.74+.235*gauss(dip,422.)+.072*gauss(dip+338.,201.);
    float reflect=gauss(paperXY.x+paperXY.y*.37-351.+89.*cos(.69*timeOffset),145.);
    float curl=gauss(edge+8.,9.)-.49*gauss(edge+21.,13.);
    float rough=gauss(paperXY.x-129.+.017*paperXY.y,4.)-.53*gauss(paperXY.x-124.+.017*paperXY.y,8.);
    stock*=lambert*(1.01+.195*grain-.041*rough-.147*curl);
    stock+=ivory*(.039*reflect+.037*gauss(edge+2.,1.11));
    return stock;
}
// Scrim and narrow wooden mullions reflected by two optical planes.
// The ghost is offset in substrate space, with a greenish edge absorption.
vec3 imGlass(vec3 col,vec2 p,float d,float drift,float power) {
    if(d>8.||power<.001)return col;
    float a=p.x+.366*p.y-drift;
    float b=p.y-.128*p.x;
    float window=gauss(a,178.)*(1.-.82*gauss(a-32.,12.))*(1.-.92*gauss(b+53.,13.));
    float soft=gauss(a-247.,89.)+.51*gauss(a+754.,105.);
    float bevel=gauss(d+1.4,1.07)+.25*gauss(d+4.7,.69);
    float stripe=(.92*gauss(a-143.,5.)+.21*gauss(a-151.,6.))*gauss(b+38.,174.);
    float veil=(.076*window+.043*soft+.035*stripe+.016*gauss(a-37.,201.));
    float scratch=noise(p*vec2(.069,1.28))-.48;
    vec3 seal=vec3(.481,.681,.755);
    vec3 ambient=mix(vec3(.69,.80,.89),ivory,gauss(a-73.,267.));
    vec3 glass=col*(1.-.18*gauss(d+3.,5.));
    glass+=ambient*(veil+.017*scratch*window);
    glass+=seal*(.33+.89*window+.19*soft)*bevel;
    glass+=bronze*.33*gauss(d-1.4,.78)*gauss(a+396.,371.);
    return mix(col,glass,power*(1.-S(1.42,3.,d)));
}
// Turning marks and highlights use the same brass as the opening magnifier.
vec3 imStud(vec3 under,vec2 q,float radius,float cut) {
    float r=length(q);
    if(r>radius*3.)return under;
    float a=atan(q.y,q.x);
    float h=(r-radius*.60)/radius;
    vec3 base=under*(1.-.69*gauss(max(0.,length(q-vec2(1.2,2.9))-radius),.49*radius));
    float key=gauss(a+2.15,.77)+.56*gauss(a-.44,.53);
    vec3 metal=bronze*(.173+.61*key+.053*noise(q*1.4));
    metal+=ivory*(.25*gauss(h+.197,.38)+.38*gauss(h-.29,.061))*key;
    float slot=abs((rot(cut)*q).x)/radius;
    metal*=1.-.87*gauss(slot,.123)*(1.-S(.024,.17,h));
    if(h>.064)metal=mix(metal,brassRing(a,max(.0,h-.064)*.21,q/1080.,.75,cut),.58);
    return mix(base,metal,1.-S(radius-.58,radius+.53,r));
}
