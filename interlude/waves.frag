#version 430
in vec4 tint;
in float across;
out vec4 o;
void main(){o=vec4(tint.rgb,tint.a*max(0.,1.-abs(across)));}
