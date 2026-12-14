#version 430
uniform vec2 jitter;
uniform float seconds;
in vec4 wall;
out vec2 st;
out vec3 normal;
out vec3 pos;
out float clock;
flat out float index;
float expo(float x){return 1.-exp2(-9.*clamp(x,0.,1.));}
float cubic(float x){x=clamp(x,0.,1.);return x<.5?4.*x*x*x:1.-4.*(1.-x)*(1.-x)*(1.-x);}
mat2 turn(float a){return mat2(cos(a),sin(a),-sin(a),cos(a));}
const vec2 tri[6]=vec2[6](vec2(0,0),vec2(0,1),vec2(1,1),vec2(0,0),vec2(1,1),vec2(1,0));
void main(){
    int axis=gl_VertexID/12;
    float sgn=(gl_VertexID%12)<6?-1.:1.;
    float b=(seconds-188.046)/.35928;
    float v=expo((b-.1)*.37);
    float w=cubic((b-3.24)*.57);
    float x=expo((b-7.96)*.41);
    float leave=cubic((b-11.01)*.24);
    bool ground=gl_InstanceID==0;
    float h=ground?.18:(.14+.87*v-.81*w+.55*x)*(1.+.68*expo((b-7.96)*.47))+.06;
    if(!ground)h+=4.*leave*step(4.7,abs(wall.x-7.));
    vec3 size=vec3(wall.zw*1.33,h);
    if(ground)size.xy=wall.zw;
    vec3 center=vec3(wall.xy-7.,h*.5);
    if(ground)center.z=-.09;
    vec3 q=center;
    st=tri[gl_VertexID%6];
    normal=vec3(0.);
    normal[axis]=sgn;
    q[axis]+=sgn*.5*size[axis];
    q[(axis+1)%3]+=(st.x-.5)*size[(axis+1)%3];
    q[(axis+2)%3]+=(st.y-.5)*size[(axis+2)%3];
    pos=q;
    index=float(gl_InstanceID);
    q.xy=turn(-.513+.285*v+.213*w+.288*x-.26*leave)*q.xy;
    q.yz=turn(.962-.421*v-.402*w+.64*x+.556*leave)*q.yz;
    q.z+=.02;
    float zoom=.036+.021*v+.006*w+.018*x+.080*leave;
    float z=1.788-zoom*q.z;
    vec2 c=vec2(.46-.088*v+.04*x-.412*leave,.053-.08*w+.089*x+.225*leave);
    vec2 view=c+q.xy*1.788*zoom/max(.25,z);
    gl_Position=vec4((view*vec2(1.125,-2.)+jitter)*z,z-.77,z);
    clock=b;
}
