layout(location=0) in vec3 position;
layout(location=1) in vec3 normal;
layout(location=2) in vec4 item;
out vec3 site,face;
out vec4 tag;
uniform int shadowPass;
void main(){
    vec3 p=position;
    float f=clockS*2.81+item.y*18.61+p.z*.77;
    if(item.x==5.){
        p.z+=item.w*(.282*sin(f-5.1*item.w+1.7*item.z)+.136*sin(f*1.382-2.*item.w+11.*item.z)+.436);
        p.x+=item.w*(.156*sin(f*.89-2.1*item.w)+.165);
        p.y+=.071*item.w*sin(f-2.34*item.w+4.*item.z);
    }
    if(item.x==7.)p.xz+=vec2(.078,.043)*sin(f+4.*p.y)*item.w;
    if(item.x==8.){
        p.x+=sin(f+p.z)*.64;
        p.y+=sin(f*.87+item.y*9.)*.435;
        p.z+=1.69*sin(.87*clockS+19.*item.y);
        p.xy+=.034*vec2(cos(f*3.),sin(f*3.))*(item.w-.5);
    }
    site=p;face=normal;tag=item;
    if(shadowPass==1)gl_Position=vec4(lightSpace(p),1.);
    else{
        vec3 a=(p-eye)*camera();
        gl_Position=vec4(a.xy*lens*vec2(.5625,1.)+a.z*jitter,1.001*a.z-.098,a.z);
    }
}
