#version 430
in vec3 P,A,B,mode;
in vec4 C,U;
uniform float scale;
out vec2 v,tex;
flat out vec4 color;
flat out vec3 m;
flat out vec2 wh;
vec4 proj(vec3 p){
 float z=1500.-p.z;
 return vec4((p.xy-vec2(960,540))*vec2(1.5625,-2.777778),z*.999-20.,z);
}
void main(){
 int i=int[6](0,1,2,2,1,3)[gl_VertexID];v=vec2(i&1,i>>1);
 tex=U.xy+U.zw*v;color=C;m=mode;wh=vec2(length(A),length(B));
 vec2 h=v-.5;
 if(m.x==3.){
  vec4 a=proj(P),b=proj(A); vec2 d=(b.xy/b.w-a.xy/a.w)*vec2(960,540);
  float w=B.x*1500./max(100.,(a.w+b.w)*.5)*scale;
  color.a*=min(1.,w);w=max(1.,w);
  gl_Position=mix(a,b,v.x);gl_Position.xy+=vec2(d.y,-d.x)/max(length(d),.001)*h.y*(w+1.3)/scale*gl_Position.w/vec2(960,540);
  m.y=w;
 }else gl_Position=proj(P+A*h.x+B*h.y);
}
