#version 430
in vec3 point,axis,metal,grade0;
in vec4 location,dimensions,surface;
uniform mat4 projection,nextP;
uniform float F;
uniform int passID;
out vec3 site,vNormal,base,micro,obj;
out vec2 radial;
flat out float turning;
out vec4 drift;
flat out vec3 paint;
mat2 turn(float a){float c=cos(a),s=sin(a);return mat2(c,s,-s,c);}
float dispatch(float f){
 return 10.-20.*smoothstep(15904.,16181.,f);
}
float highway(float f){
 return 18.*smoothstep(15920.,16190.,f)-9.;
}
// Signed row IDs in Assembly.probe_station identify the six moving assemblies.
// Time the dwell to the zero crossing of dieBeam at each landing point.
vec3 probePose(vec3 pos,inout vec3 normal,float f,out float flash){
 float d=sign(surface.w),j=abs(surface.w)-2.;
 vec2 pivot=vec2(d*(4.62-.62*abs(j)),-35.+2.18*j);
 vec2 target=vec2(d*2.43,-35.31+1.86*j);
 float t=f-15647.+(target.y+35.+.62*target.x)/.084;
 flash=1.-smoothstep(1.,6.,abs(t));
 if(abs(t)>=39.)return pos;
 float travel=smoothstep(-34.,-11.,t)-smoothstep(13.,34.,t);
 float lift=smoothstep(-39.,-30.,t)-smoothstep(30.,39.,t);
 float press=smoothstep(-11.,-2.,t)-smoothstep(4.,13.,t);
 float z=.26*lift-.338*press;
 vec2 reach=mix(vec2(-d*1.29,0.),target-pivot,travel);
 float extension=length(reach)/1.29;
 vec2 dir=-d*normalize(reach);
 mat2 swivel=mat2(dir,vec2(-dir.y,dir.x));
 vec3 scale=vec3(1.);
 pos.xy-=pivot;
 // Extend the guide and horizontal leads. The upper slide, spindle and
 // vertical leads ride the carriage without changing their diameters.
 if((surface.x==33. && dimensions.x>1.) || (surface.x==16. && abs(dimensions.w)<.1)){
    scale.x=extension;
    pos.x*=scale.x;
 }else{
    pos.x-=d*1.29*(extension-1.);
    if(surface.x==8. && dimensions.z>.5){
       scale.z=1.-z/dimensions.z;
       pos.z+=z*(1.-point.z);
    }else if(surface.x==16.){
       scale.z=1.-z/.66;
       pos.z=11.92+(pos.z-11.92)*scale.z;
    }else if(surface.x!=33.)pos.z+=z;
 }
 normal/=scale;
 normal.xy=swivel*normal.xy;
 pos.xy=pivot+swivel*pos.xy;
 return pos;
}
void main(){
 vec3 p=point*dimensions.xyz,n=axis/dimensions.xyz;
 paint=surface.xyz;
 micro=grade0;
 base=metal;
 obj=point;
 float spinning=step(1.85,grade0.x);
 turning=spinning;
 float spin=spinning*.081;
 micro.x-=2.*spinning;
 p.xz=turn(dimensions.w)*p.xz;
 n.xz=turn(dimensions.w)*n.xz;
 mat2 yaw=turn(location.w+spin*(F-15800.));
 // Each car, coupling, window and bogie shares one displacement along the
 // local X axis of the viaduct. Reproject the entire consist at the next time.
 float train=1.-step(.5,abs(surface.x-31.));
 float driver=surface.x==34.?surface.z:0.;
 p.x+=train*dispatch(F)+driver*highway(F);
 p.xy=yaw*p.xy;
 radial=p.xy;
 n.xy=yaw*n.xy;
 site=p+location.xyz;
 p.xy=turn(spin)*p.xy+yaw*vec2(train*(dispatch(F+1.)-dispatch(F))+driver*(highway(F+1.)-highway(F)),0.);
 vec3 nextSite=p+location.xyz;
 if(surface.w!=0.){
    // Exclude travelling heads from the two static shadow maps.
    if(passID!=0){gl_Position=vec4(2.,2.,2.,1.);return;}
    float flash,unused;
    vec3 nextNormal=n;
    site=probePose(site,n,F,flash);
    nextSite=probePose(nextSite,nextNormal,F+1.,unused);
    if(surface.x==17. || surface.x==16.)paint.y*=1.+2.4*flash;
    if(surface.x==33.)paint.y+=.52*flash;
 }
 vNormal=normalize(n);
 drift=nextP*vec4(nextSite,1.);
 gl_Position=projection*vec4(site,1.);
}
