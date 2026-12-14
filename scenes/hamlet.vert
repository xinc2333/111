#version 430
in vec3 pos,normal,tint;
in vec2 uv;
in float actor,kind;
uniform float now;
uniform vec2 jitter;
out vec3 world,N,col;
out vec2 st;
flat out int mode;
out float dist;
flat out float through;
#define E(a,b) smoothstep(a,b,now)
#include "hamlet_path.glsl"
void main(){
 float fly=E(50.84,53.93);
 float arrive=E(52.772,55.42);
 float press=E(55.331,55.914);
 float yaw=.94-.71*fly-.22*arrive;
 float tilt=1.02-.378*fly-.531*arrive;
 float d=38.2-10.6*fly-20.51*arrive-6.86*press;
 vec3 aim=vec3(0.,1.06+.46*arrive,1.27+.78*arrive);
 vec3 axis=vec3(sin(yaw)*cos(tilt),sin(tilt),cos(yaw)*cos(tilt));
 vec3 X=vec3(cos(yaw),0.,-sin(yaw));
 vec3 Y=cross(axis,X);
 vec3 p=pos;
 mode=int(kind+.5);
 through=0.;
 N=normal;
 if(actor>38.&&actor<42.){
   float sign1=actor-40.;
   vec2 hinge=vec2(.74*sign1,2.068);
   p.xz=hinge+rot(-sign1*E(53.993,54.654)*1.46)*(p.xz-hinge);
   N.xz=rot(-sign1*E(53.993,54.654)*1.46)*N.xz;
 }
 col=tint;
 if(actor>=100.){
    float id=mod(actor,100.);
    float group=floor(actor/100.);
    float swing=sin(now*18.+id*3.392);
    float limb=group==2.||group==5.?1.:-1.;
    vec2 foot;
    float angle=0.;
    if(id<5.){
        vec3 route=pathAt(now,id);
        foot=route.xy; angle=route.z;
        through=1.-smoothstep(1.940,2.312,foot.y);
        vec3 left=sole(id,-1.),right=sole(id,1.);
        float y=.5*(left.z+right.z);
        if(group==2.||group==3.){
            vec3 planted=group==2.?left:right;
            vec2 delta=rot(-angle)*(planted.xy-foot);
            float blend=1.-smoothstep(.102,.302,p.y);
            p.xz+=blend*(delta/1.129-vec2(group==2.?-.067:.067,-.032));
            p.y+=blend*(planted.z-y)/1.129;
        }
        if(group>=4.){
            float hand=group==4.?-1.:1.;
            float reach=(rot(-angle)*(left.xy-right.xy)).y*hand;
            p.z+=.26*reach*(1.-smoothstep(.28,.557,p.y));
        }
        p.y-=.0265;
        p*=1.129;
        if(p.y>.323&&p.y<.721)col*=1.24;
        p.y+=y;
    }else{
        if(group>=2.)p.z+=swing*limb*(group>=4.?.071:.125);
        if(group==2.||group==3.)p.y+=max(.0,-limb*cos(now*18.+id*3.392))*.101;
        float n=id-5.;
        foot=vec2((mod(n,4.)-1.5)*7.323,(floor(n/4.)-2.)*6.21+1.19*sin(now*1.27+id*1.2));
        if(abs(foot.x)<6.&&foot.y>3.)foot.x+=sign(foot.x)*7.323;
        angle=3.1415926*step(0.,cos(now*1.27+id*1.2));
    }
    p.xz=rot(angle)*p.xz+foot;
    N.xz=rot(angle)*N.xz;
 }
 world=p;
 st=uv;
 vec3 v=p-aim;
 float depth=d-dot(v,axis);
 vec2 center=vec2(.217*(1.-E(53.467,55.749)),-.064+.031*arrive+.053*press);
 vec2 clip=(center*depth+1.166*vec2(dot(v,X),-dot(v,Y)))*vec2(1.125,-2.);
 dist=depth-d;
 gl_Position=vec4(clip+jitter*depth,depth*1.002-.20,depth);
}
