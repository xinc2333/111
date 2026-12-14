#version 430
in vec3 source;
in vec3 world;
in float clock;
out vec4 frag;
float gaussian(float v,float r){return exp(-v*v/(r*r));}
float ruling(float u,float thickness){
    float d=abs(fract(u+.5)-.5), dd=max(.001,fwidth(u));
    return (1.-smoothstep(thickness,thickness+.62,d/dd))*(1.-smoothstep(.29,.9,dd));
}
void main(){
    vec3 n=-normalize(cross(dFdx(world),dFdy(world)));
    vec3 diffuse=normalize(vec3(-.82,-.44,.46));
    float edge=pow(1.-abs(n.z),3.);
    float glint=pow(max(0.,dot(n,normalize(vec3(-.41,-.49,.81)))),32.);
    float light=clamp(.44+.52*dot(n,diffuse)+.6*glint+.36*edge,.17,1.17);
    float h=-log(1.+1./max(.02,source.z));
    float core=gaussian(source.x-.5,.0025);
    float delta=gaussian(source.x-.5,.015);
    float front=world.z;
    float dark=clamp(.849+.47*front,.47,1.);
    float rings=ruling(h*18.,.213);
    float levels=ruling(h*4.,.249);
    float latitude=ruling((source.x-.5)*33.,.24);
    float longitude=ruling(source.y*3.,.24);
    float major=ruling((source.x-.5)*3.,.45);
    float rim=smoothstep(-.25,1.76,source.z);
    float pulse=gaussian(source.y-14.134725-2.16*(clock-1.98),1.89);
    float point=gaussian(source.z,.086);
    float hot=gaussian(source.z,.314);
    // The burin runs across alternate contour intervals. Cut screen-space
    // frequencies below one pixel before the camera dives into a well.
    float hatch=ruling((source.y-21.022)*2.49+(source.x-.5)*18.,.128);
    float shadow=smoothstep(.36,.84,fract(h*4.))*(1.-smoothstep(.84,1.,fract(h*4.)));
    vec3 c=vec3(.035,.031,.028)+vec3(.063,.047,.031)*light*dark;
    c+=vec3(.629,.448,.237)*.43*hatch*shadow*dark;
    c+=vec3(.817,.782,.693)*(.89*rings+.55*levels+.35*(latitude+longitude)+.23*major)*light*dark;
    c+=vec3(.25,.177,.089)*(glint+.17*edge);
    c+=vec3(1.29,.32,.051)*(.58*core+.25*delta+.75*core*pulse+.27*hot+point+.05*levels*(1.-rim));
    c+=vec3(.73,.49,.28)*(.56*pulse*point+.54*core*pulse);
    frag=vec4(c,1.);
}
