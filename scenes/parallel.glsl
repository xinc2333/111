
// Bring five independent helices into the same vanishing point on 平行線.
// u and v stay attached to the paper so the text bends with the surface.
float lineUp=S(.287+.031*f,.774+.017*f,t);
float splice=S(1.005+.016*f,1.572+.011*f,t);
float flow=lineUp*(1.-splice);
float lane=f-2.;
float d=u+.011*lane;
float bend=.29*sin(d*5.1+1.6*t)+.12*sin(7.8*d-2.1*t);
vec3 strips=vec3(815.+d*575.-53.*lane,
      427.+152.*lane+v*87.+32.*sin(3.92*d+t*2.74)+d*47.,
      104.+v*123.*bend+214.*cos(d*3.781+t*2.21)-73.*lane);
strips.x=686.+216.*tanh((strips.x-694.)/218.)+max(.0,strips.x-831.);
strips.z-=2179.*S(-.035,1.31,-d);
strips.y+=84.*bend-72.*d*d;
strips.x+=85.*sin(t*2.)-31.*d;
strips.xy+=vec2(55.*lane,17.*lane)*splice;
p=mix(p,strips,flow);
if(layer==0){
    float stage=S(2.47,3.19,t)*(1.-S(3.64,4.28,t));
    p.y+=78.*stage;
    // Start the dolly while the film stock is still accelerating. Sharing
    // the travel between the take-up and the lens keeps the boots in focus.
    float macro=S(3.028,3.534,t)*(1.-S(3.663,4.164,t));
    vec2 filmPoint=vec2(u+.017,v-.325);
    vec3 shoe=vec3(960.+filmPoint.x*4620.-139.*(t-3.5),386.+filmPoint.y*2589.,
                   -filmPoint.y*177.+74.*sin(4.15*u+t)+142.*(t-3.5));
    p=mix(p,shoe,macro);
}
