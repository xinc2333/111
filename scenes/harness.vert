#version 430
uniform vec2 aa;
uniform float seconds;
uniform int fromStudio;
out vec4 local;
out vec3 samplePos;
float wave(float s){return fract(sin(s*19.5+13.1)*136.113);}
float e(float a,float b,float x){return smoothstep(a,b,x);}
const float pi=3.14159265;
vec2 path(float h,float j,float now,out float depth){
    float a=wave(2.*j+.12), b=wave(j+1.26), z=wave(3.*j+1.55);
    float left=floor(j/6.),right=mod(j,6.);
    float y0=462.+147.*(left-2.);
    float y1=462.+138.*(right-2.5);
    float p=sin(pi*h);
    float rot=(now-107.64)*1.22;
    float val=e(109.02+.24*a,109.856+.12*b,now);
    float push=e(110.029,110.442,now)+.077*sin((now-110.442)*32.)*e(110.41,110.48,now)*(1.-e(110.457,110.73,now));
    float far=abs(h-.5);
    float theta=6.2831853*(b+h*(.5+a))+.77*rot;
    depth=p*sin(theta)*(1.-val);
    float x=mix(743.,1737.,h);
    x+=p*((119.+82.*b)*sin(3.*pi*h+6.*z+rot*.72)+42.*sin(16.*h+a*6.+rot))*(1.-val);
    float y=mix(y0,y1,e(.0,1.,h));
    y+=p*(1.-val)*((206.-73.*z)*cos(theta)+84.*sin(h*13.+a*5.-rot)+39.*sin(8.*h+14.*z+rot));
    // Every loose pair terminates at a ferrule. The middle of the bundle
    // shortens into a single copper axis as the two halves slide in.
    float dx=202.+98.*(1.-push);
    float u=1.-e(dx-22.,474.,abs(x-1240.));
    float endY=mix(y0,y1,step(.5,h));
    float lane=mix((right-2.5)*2.6,(left-2.)*3.,step(.5,h));
    float bundled=mix(endY,462.+lane,u);
    float tilt=18.*sin(9.3*(now-109.4)+j)*val*(1.-val)*4.;
    y=462.+473.*tanh((y-462.)/492.)*p+y*(1.-p)-462.*(1.-p);
    y=mix(y,bundled+tilt*p,val);
    float fade=e(111.83,112.71,now);
    x=mix(x,1240.+(x-1240.)*.49,fade);
    y=mix(y,462.,fade);
    if(fromStudio!=0 && now<107.972){
        // Two leads per console strip. As the lower bank falls away, all
        // thirty runs pivot from the fader rows to the new socket banks.
        float fader=floor(j*.5)-7.5;
        float side=(mod(j,2.)-.5);
        float start=106.91+.011*abs(fader)+.066*a;
        float k=clamp((now-start)/.786,0.,1.);
        float onset=e(0.,.727,k);
        float lifted=e(.0,.97,k);
        float low=e(.26,1.,k);
        float move=mix(lifted,low,h);
        float fly=sin(k*pi)*sin(pi*h);
        float u=1212.+fader*58.+side*14.;
        float v=825.+214.*h-.026*(u-1212.);
        u=1212.+(u-1212.)*(1.+.00047*(v-858.));
        v-=92.*e(106.65,107.672,now);
        x=mix(u,x,move)+fly*(83.+156.*z)*sin(j+6.3*h+4.*k);
        y=mix(v,y,move)-fly*(89.+236.*a);
    }
    return vec2(x,y);
}
void main(){
    int i=gl_VertexID/2;
    float h=float(i)/192.;
    float j=float(gl_InstanceID);
    float d,k;
    vec2 p=path(h,j,seconds,d);
    vec2 v=path(h+.00061,j,seconds,k)-path(h-.00061,j,seconds,k);
    vec2 n=normalize(vec2(v.y,-v.x));
    float delta=float(gl_VertexID%2)*2.-1.;
    float radius=16.+4.*d;
    vec2 pos=p+delta*n*radius;
    local=vec4(delta*radius,h,j,d);
    samplePos=vec3(p,n.y);
    gl_Position=vec4((pos-vec2(960,540))*vec2(1./960.,-1./540.)+aa,0.,1.);
}
