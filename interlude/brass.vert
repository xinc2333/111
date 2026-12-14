#version 430
uniform vec2 aa;
uniform vec4 C;
uniform mat3 turn;
uniform float coin;
out vec3 point;
out vec3 wd;
out vec3 wall;
void main() {
 int k=gl_VertexID/3;
 int part=k%3;
 int a=gl_VertexID%3;
 float phi0=6.283185307*float(k/3)/768.;
 float phi1=phi0+.008181230869;
 float phi=mix(phi0,phi1,float(part==2?a!=0:a==2));
 float radius=float(part!=0||a!=0);
 float z=part==0?.064:(part==1?(a==0?.064:-.064):(a==2?-.064:.064));
 vec2 u=vec2(cos(phi),sin(phi));
 point=vec3(u*radius,z);
 wall=part==0?vec3(0,0,1):vec3(u,0.);
 wd=C.xyz+C.w*(turn*point);
 float w=2300.-wd.z;
 gl_Position=vec4((wd.xy-vec2(960.,540.))*vec2(2300./960.,-2300./540.)+aa*w,w*.97-121.,w);
}
