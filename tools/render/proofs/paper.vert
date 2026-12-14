#version 430
invariant gl_Position;
uniform vec2 jitter;
uniform vec2 grid;
uniform int firstLayer;
in vec4 layout0;  // centre of leaf in pixel space, width, plate number
in vec4 camera0;  // roll, yaw, curl, lamp
in vec4 weight0; // opacity, cast shadow scale, progress, pile index
out vec2 paperUV;
out vec4 film;
flat out float stock;
flat out float layer;
out vec3 illumination;
out vec2 app;
const vec2 tri[6]=vec2[6](vec2(0,0),vec2(1,0),vec2(0,1),vec2(1,0),vec2(1,1),vec2(0,1));
void main(){
    int k=gl_VertexID/6;
    vec2 uv0=(vec2(k%int(grid.x),k/int(grid.x))+tri[gl_VertexID%6])/grid;
    paperUV=uv0;
    stock=layout0.w;film=weight0;layer=float(gl_InstanceID%2);
    float shadow=1.-layer;
    float aspect=stock>=40.? .70 : 1.29411765;
    float expand=shadow*clamp(weight0.y*.067,.019,.121);
    if(weight0.w>.01)expand=shadow*(.041+.019*weight0.w);
    vec2 d=(uv0-.5)*vec2(1.,aspect)*(1.+expand);
    float bend=2.*d.x*camera0.z;
    float yaw=camera0.y+bend;
    float rad=abs(camera0.z)>.00001?.5/camera0.z:0.;
    float x=rad!=0.?rad*(sin(yaw)-sin(camera0.y)):cos(yaw)*d.x;
    float z=rad!=0.?rad*(cos(camera0.y)-cos(yaw)):sin(yaw)*d.x;
    z+=.07*d.y*camera0.z;
    bool hinge=stock>28.5 && stock<30.5;
    if(hinge){
        // Closed and open positions refer to exactly the same brass hinge.
        float h=uv0.x-.003;
        x=h*cos(camera0.y)+.004*exp(-uv0.x*50.);
        z=h*sin(camera0.y);
        yaw=camera0.y+.13*exp(-uv0.x*50.);
    }else if(stock>=40. || stock<24.){
        float h=sin(stock*14.354);
        float tip=max(0.,uv0.x-.86*uv0.y-.75);
        z-=tip*tip*(.26+.23*h);
        x-=tip*tip*.17;
        yaw+=tip*1.69;
        z+=.0033*sin(uv0.y*7.84+stock)*sin(uv0.x*3.14159);
        if(weight0.w>.01){
            float corner=max(0.,.31-uv0.x-uv0.y*.68);
            z-=corner*corner*.47;
            x+=corner*corner*.204;
            yaw-=corner*1.75;
        }
    }
    float co=cos(camera0.x),si=sin(camera0.x);
    vec2 tangent=mat2(co,si,-si,co)*vec2(x,d.y);
    float depth=max(.51,1.+z*layout0.z/2187.);
    vec2 thrown=weight0.w>.01?vec2(.013,.017)*weight0.w:vec2(.016,.023)*film.y;
    vec2 pos=layout0.xy+layout0.z*(tangent+shadow*thrown)/depth;
    illumination=vec3(camera0.w*(.935+.069*cos(2.*yaw+.87)-.045*sin(d.y*3.)),z,yaw);
    app=pos;
    // Painter's order is authoritative. An opaque page can hide every
    // page beneath it, but neither its penumbra nor a fading leaf may do so.
    float zOrder=firstLayer==0?0.:.8-float(firstLayer+gl_InstanceID)/96.;
    gl_Position=vec4(((pos-vec2(960.,540.))/vec2(960.,-540.)+jitter)*depth,zOrder*depth,depth);
#ifdef COVERAGE
    if(layer<.5 || weight0.x<1.)gl_Position=vec4(2.,2.,2.,1.);
#endif
}
