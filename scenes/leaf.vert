#version 430
// Sheets are curved in camera space. The spine and the fore-edge never share
// a normal. Paired shadow and recto instances keep alpha sorting stable.
uniform vec2 jitter;
uniform vec2 grid;
in vec4 place; // page centre, width at spine, stock index
in vec4 pose; // roll, yaw, bend, illumination
in vec4 film; // opacity, offset cast shadow, selected passage, foil
out vec2 paperUV;
out vec4 mat;
flat out float stock;
flat out float layer;
out vec3 light;
const vec2 tri[6]=vec2[6](vec2(0,0),vec2(1,0),vec2(0,1),vec2(1,0),vec2(1,1),vec2(0,1));
void main(){
    int k=gl_VertexID/6;
    vec2 uv=(vec2(k%int(grid.x),k/int(grid.x))+tri[gl_VertexID%6])/grid;
    if(abs(place.w-8.)<.1&&film.z>1.)uv.y=1.-uv.y;
    paperUV=uv;
    stock=place.w;mat=film;layer=float(gl_InstanceID%2);
    float shadow=1.-layer;
    vec2 d=(uv-.5)*vec2(1.,1.29411765)*(1.+.124*shadow);
    float a=d.x*pose.z*2.,b=pose.y+a;
    float rad=abs(pose.z)>.0001?.5/pose.z:0.;
    float xx=rad!=0.?rad*(sin(b)-sin(pose.y)):cos(b)*d.x;
    float z=rad!=0.?rad*(cos(pose.y)-cos(b)):sin(b)*d.x;
    z+=.07*d.y*pose.z;
    bool cover=place.w>28.5&&place.w<30.5;
    if(cover){
        // Covers swing on a fixed hinge, not about the centre of the page.
        float h=uv.x-.006;
        xx=h*cos(pose.y)+.008*exp(-uv.x*100.);
        z=h*sin(pose.y);
        b=pose.y+.25*exp(-uv.x*60.);
    }
    if(place.w<23.5&&place.z>90.){
        float curl=max(uv.x-uv.y-.776,0.);
        float bend=.69+.28*cos(place.w*14.268);
        z-=bend*curl*curl;
        xx-=curl*curl*bend*.38;
        b+=1.73*bend*curl;
        z+=.0053*sin(12.*uv.y+.7*place.w)*sin(3.14159*uv.x);
    }
    // The marked abc manuscript is drawn fore-edge last. Fold its upper
    // corner back about a 45-degree crease, leaving a shadow beneath it.
    if(abs(place.w-8.)<.1&&film.z>1.){
        float tip=max(0.,uv.x-uv.y*1.29411765-.772);
        float hinge=tip*smoothstep(.0,.032,tip);
        xx-=.966*hinge;
        d.y+=.966*hinge;
        z-=.271*hinge;
        b+=1.07*smoothstep(.0,.038,tip);
    }
    float co=cos(pose.x),si=sin(pose.x);
    vec2 v=mat2(co,si,-si,co)*vec2(xx,d.y);
    float w=1.+z*place.z/1770.;
    vec2 pos=place.xy+place.z*(v+shadow*vec2(.029,.046)*film.y)/w;
    light=vec3(pose.w*(.865+.121*cos(2.*b+.87)-.057*sin(d.y*3.)),z,b);
    gl_Position=vec4(((pos-vec2(960.,540.))/vec2(960.,-540.)+jitter)*w,0.,w);
}
