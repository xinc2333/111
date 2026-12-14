#version 430
uniform float seconds;
uniform bool portraitRig;
uniform bool newLens;
uniform vec2 offset;
in vec3 at,radius,albedo,euler,param;
out vec3 normal,base,pnt,eyeVec;
flat out float kind;
out vec2 faceUV;
float sp(float a,float n){return sign(a)*pow(abs(a),n);}
mat2 rot(float a){return mat2(cos(a),sin(a),-sin(a),cos(a));}
vec3 orient(vec3 v){
    v.yz=rot(euler.z)*v.yz;
    v.xz=rot(euler.y)*v.xz;
    v.xy=rot(euler.x)*v.xy;
    return v;
}
void main(){
    int j=gl_VertexID/6;
    int k=int[6](0,1,3,3,1,2)[gl_VertexID%6];
    vec2 st=(vec2(j%20,j/20)+vec2(k==1||k==2,k>1))/vec2(20.,14.);
    float a=st.x*6.2831853,b=(st.y-.5)*3.14159;
    float m=param.x;
    float cp=sp(cos(b),m);
    vec3 pos=vec3(cp*sp(cos(a),m),sp(sin(b),m),cp*sp(sin(a),m));
    vec3 n=vec3(sp(pos.x,2./m-1.),sp(pos.y,2./m-1.),sp(pos.z,2./m-1.));
    n.y-=param.z*.52*(1.-abs(pos.y));
    pos.xz*=1.+pos.y*param.z;
    vec3 world=at+orient(pos*radius);
    normal=normalize(orient(n/radius));
    pnt=world;base=albedo;kind=param.y;
    float r=smoothstep(160.23,162.48,seconds);
    float spin=smoothstep(160.29,161.475,seconds);
    float empty=smoothstep(164.74,165.08,seconds);
    float push=smoothstep(160.322,161.513,seconds);
    vec3 aim=vec3(.22+.128*(1.-push),.619+.399*(1.-push),0.);
    aim.x=mix(aim.x,.021,empty);
    float phi=.128+.458*r+.23*empty;
    if(newLens)phi+=.187*(1.-r);
    vec3 cam=aim+vec3(sin(phi),.04+.135*r,cos(phi))*mix(1.09,2.86,push);
    vec3 z=normalize(cam-aim),x=normalize(cross(vec3(0,1,0),z)),y=cross(z,x);
    faceUV=vec2(0.);
    if(kind>4.5){
        // Relief head. UV coordinates are fixed to the surface as the neck tips back.
        vec2 u=2.*st-1.;
        faceUV=vec2(st.x,1.-st.y);
        float relief=sqrt(max(.0,1.-dot(u*vec2(1.15,1.),u*vec2(1.15,1.))));
        relief+=.19*exp(-28.*dot(u-vec2(.42,-.12),u-vec2(.42,-.12)));
        vec2 local=rot(euler.x)*(u*radius.xy);
        vec3 f=normalize(cam-at);
        vec3 g=normalize(cross(vec3(0.,1.,0.),f));
        vec3 up=cross(f,g);
        world=at+g*local.x+up*local.y+f*relief*radius.z;
        if(newLens)world+=f*.055;
        normal=normalize(g*u.x+up*u.y+f*relief);
        pnt=world;
    }
    vec3 v=world-cam;
    eyeVec=-v;
    vec2 p=vec2(dot(x,v),dot(y,v));
    p=rot(.097*sin(3.141592*spin)-.109*(1.-spin))*p;
    float w=-dot(z,v);
    p*=1.699-.157*push;
    vec2 shift=vec2(mix(-.283+.165*smoothstep(161.701,162.868,seconds),.269,empty),.02+.112*push);
    if(portraitRig)shift-=vec2(.476,.094)*(1.-smoothstep(160.456,160.965,seconds));
    if(newLens)shift-=vec2(.062,.166)*(1.-smoothstep(160.594,161.021,seconds));
    gl_Position=vec4(p*vec2(1.125,2.)+w*(shift+offset),w*.97-.45,w);
}
