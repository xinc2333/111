// RGB = paper pulp, relief slope and drawn metal from the Studio plate.
uniform sampler2D stockScan;
vec3 feel(vec2 p){return texture(stockScan,(p+vec2(2014.,1829.))/4096.).rgb-.5;}
float glancing(vec2 p){
    vec3 grains=feel(p*1.344);
    return .99+.059*grains.r+.102*grains.g;
}
vec3 proofPaper(vec2 xy,vec3 paper){
    vec2 q=xy-vec2(1264.,444.);
    float edge=gauss(q.x+.036*q.y+614.,17.)*(1.-ramp(93.794,95.473,T));
    float blade=gauss(q.x+.39*q.y-82.*sin(T*.59),537.);
    float window=gauss(q.x-.442*q.y+177.,137.);
    float value=min(paper.r,min(paper.g,paper.b));
    float white=S(.31,.68,value);
    float shade=.909+.087*blade+.043*window-.128*edge;
    paper*=mix(1.,shade*glancing(xy),white);
    paper+=bronze*white*.018*gauss(q.x-.336*q.y+343.,295.);
    return paper;
}
