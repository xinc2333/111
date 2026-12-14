#version 430
uniform vec2 jitter;
uniform float seconds;
in vec3 loc;
out vec3 source;
out vec3 world;
out float clock;
float expo(float x){return 1.-exp2(-9.*clamp(x,0.,1.));}
float cubic(float x){x=clamp(x,0.,1.);return x<.5?4.*x*x*x:1.-4.*(1.-x)*(1.-x)*(1.-x);}
mat2 turn(float a){return mat2(cos(a),sin(a),-sin(a),cos(a));}
void main(){
    float b=(seconds-176.549)/.35928;
    float in0=expo((b+.02)*.37);
    float in1=cubic((b-3.)*.62);
    float in2=expo((b-7.93)*.47);
    float dive=cubic((b-13.13)*.39);
    // Put the actual first zeros in the foreground. A log scale keeps
    // both the saddles and the neighbourhood of each zero in view.
    float H=max(-2.1,-log(1.+1./max(.007,loc.z)));
    float depth=H+.39;
    vec3 q=vec3((loc.x-.5)*.8,(loc.y-21.022)*.138,depth*.253);
    q.xy=turn(-1.08+.58*in0+.675*in1-.672*in2+.502*dive)*q.xy;
    q.yz=turn(.892-.09*in0-.69*in1+.705*in2-.61*dive)*q.yz;
    q.xz=turn(.51-.26*in0-.42*in1+.68*in2)*q.xz;
    float scale=.384+.157*in0-.044*in1+.181*in2+.47*dive;
    vec2 off=vec2(.205+.154*in0-.066*in1+.022*in2+.010*dive,-.067-.066*in2+.063*dive);
    float z=max(.27,1.76-scale*q.z);
    vec2 px=off+scale*1.76*q.xy/z;
    gl_Position=vec4((px*vec2(1.125,-2.)+jitter)*z, z-1.54, z);
    source=loc;
    clock=b;
    world=q;
}
