out vec3 dir;
void main(){
    vec2 p=vec2(gl_VertexID==1?3.:-1.,gl_VertexID==2?3.:-1.);
    dir=camera()*vec3((p-jitter)*vec2(1.77777778,1.)/lens,1.);
    gl_Position=vec4(p,.999998,1.);
}
