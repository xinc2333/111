#version 430
uniform sampler2D land;
uniform mat4 projection,nextP;
out vec3 site;
out vec3 climate;
out vec4 drift;
void main(){
 ivec2 ij=ivec2(gl_VertexID%4096,gl_VertexID/4096);
 vec4 topo=texelFetch(land,ij,0);
 float a=6.28318530718*float(ij.x)/4096.;
 float r=151.+1.2*float(ij.y);
 vec2 xy=r*vec2(cos(a),sin(a));
 float w=sin(5.*a+1.3)*8.+cos(13.*a)*4.+sin(33.*a+.8)*2.+cos(71.*a)*.93;
 float front=183.+w+7.*cos(a*2.);
 float foothill=smoothstep(front-3.,front+24.,r);
 float lift=topo.x*.79*foothill;
 site=vec3(xy,lift-(1.-foothill)*(1.8+.53*sin(a*87.)));
 climate=topo.yzw;
 gl_Position=projection*vec4(site,1.);
 drift=nextP*vec4(site,1.);
}
