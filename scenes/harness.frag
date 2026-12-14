#version 430
in vec4 local;
in vec3 samplePos;
out vec4 pixel;
uniform float seconds;
uniform int fromStudio;
float sq(float a){return a*a;}
float wave(float s){return fract(sin(s*19.5+13.1)*136.113);}
float pulse(float h,float a){return exp(-sq(h/a));}
void main(){
    float h=local.y, j=local.z, t=seconds;
    float lane=wave(j*7.5+1.2);
    float folded=smoothstep(109.167,109.966,t);
    float deployed=smoothstep(110.18,110.446,t);
    float d=local.x;
    float dist=abs(samplePos.x-1240.);
    float edge=mix(246.,151.,deployed);
    float connect=1.-folded*(1.-smoothstep(edge-9.,edge,dist));
    float opacity=connect*(1.-smoothstep(111.981,112.464,t));
    float depth=local.w;
    float sz=2.8+depth*1.06+lane*1.8-.96*folded;
    float roll=d/sz;
    float edgeTone=pulse(roll+.58*samplePos.z,.243)+.53*pulse(roll-.73*samplePos.z,.158);
    float metal=.18+.65*lane+.37*depth;
    float z=sin(14.*h+4.*j+1.49*t);
    vec3 color=mix(vec3(1.,.31,.059),vec3(.96,.717,.429),lane);
    float light=(.52+.63*edgeTone+.19*z)*metal;
    float glow=pulse(fract(1.39*h-.685*t+lane)-.5,.049)*(1.-folded)
              +2.2*pulse((dist-136.)/386.-(t-110.443)*1.67,.139)*deployed;
    float vis=1.-smoothstep(sz-.63,sz+.77,abs(d));
    vec3 c=vec3(.051,.034,.022)+color*(light+.28*folded)+glow*vec3(1.,.85,.57);
    float halo=(.12+glow*.38)*pulse(d,sz*2.73);
    if(fromStudio!=0 && t<107.75){
        float lead=t-106.91-.011*abs(floor(j*.5)-7.5)-.066*wave(2.*j+.12);
        opacity*=smoothstep(0.,.165,lead);
        c+=vec3(1.1,.58,.192)*pulse(h+3.*lead-1.05,.128);
    }
    pixel=vec4(c,opacity*max(vis,halo));
}
