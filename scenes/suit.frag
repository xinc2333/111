#version 430
in vec3 normal,view,point,albedo,style;
uniform float seconds;
out vec4 frag;
float hash(vec2 p){vec3 q=fract(p.xyx*.1031);q+=dot(q,q.yzx+33.33);return fract((q.x+q.y)*q.z);}
void main(){
    vec3 E=normalize(view),N=normalize(normal);
    if(dot(N,E)<0.)N=-N;
    vec3 L=normalize(vec3(1.55,.85,-.99)-point*.64);
    vec3 F=normalize(vec3(-.2,1.,.77));
    float key=max(.0,dot(L,N)),sky=max(.0,dot(F,N));
    float edge=1.-max(.0,dot(E,N));
    float spark=exp(-pow(abs(seconds-160.714)*4.1,2.));
    float gloss=max(.0,dot(N,normalize(E+L)));
    float fill=max(.0,dot(N,normalize(E+F)));
    vec3 back=vec3(1.56,.659,.18)*(1.12+spark*.53);
    vec3 dye=albedo;
    float grain=hash(vec2(point.x+point.z,point.y)*1343.)-.5;
    float silk=style.x==4.?1.:0.;
    float cloth=style.x<1.5?1.:0.;
    if(silk>.5){
        vec2 st=style.yz*vec2(26.,6.);
        st.y+=.5*mod(floor(st.x),2.);
        dye+=.91*(1.-smoothstep(.111,.148,length(fract(st)-.5)));
    }
    float clothWeave=sin((point.x-point.y+point.z)*1787.);
    dye*=.979+cloth*(grain*.161+.038*clothWeave);
    vec3 ambient=vec3(.399,.419,.56)*(.684+.756*sky);
    float occlusion=.51+.49*smoothstep(.013,.104,point.y);
    vec3 c=dye*(ambient+back*key*(.88+.58*key));
    c+=back*(pow(gloss,31.)*.38+.092*key*key+.052*pow(edge,3.));
    c+=back*pow(edge,3.7)*(.24+1.18*key);
    c+=vec3(.27,.31,.4)*(.17*pow(fill,21.)+pow(fill,79.)*(.11+silk*.25));
    c+=vec3(.12,.13,.199)*pow(edge,2.2)*sky;
    if(style.x==3.)c+=vec3(.372,.08,.012)*key;
    if(style.x==2.)c+=back*pow(gloss,53.)*.6;
    if(style.x==1.)c=c*.52+vec3(.242,.247,.256);
    if(style.x==4.)c=mix(c,dye*vec3(.83,.82,1.17)+vec3(.028,.014,.0),.76);
    frag=vec4(c*occlusion,1.);
}
