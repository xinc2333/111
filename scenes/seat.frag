#version 430
in vec3 normal,base,pnt,eyeVec;
flat in float kind;
in vec2 faceUV;
uniform sampler2D faceMap;
uniform float seconds;
uniform bool portraitRig;
out vec4 frag;
float h(vec2 p){vec3 q=fract(p.xyx*.1031);q+=dot(q,q.yzx+33.33);return fract((q.x+q.y)*q.z);}
void main(){
    vec3 n=normalize(normal),eye=normalize(eyeVec);
    vec3 light=normalize(vec3(.97,.44,-.82)-pnt*.38);
    float k=clamp(dot(n,light),0.,1.);
    float rim=pow(1.-abs(dot(eye,n)),3.);
    float fade=smoothstep(164.6,165.,seconds);
    float kick=exp(-pow(abs(seconds-160.685)*6.,2.));
    vec3 sun=mix(vec3(1.61,.647,.231),vec3(.27,.34,.43),fade);
    vec3 mat=base;
    if(kind>2.5)mat*=.91+.072*h(pnt.xy*1190.)+.061*sin(233.*pnt.y+sin(pnt.z*43.)+pnt.x*61.);
    vec3 c=mat*(vec3(.098,.118,.164)+sun*(k*k*.94+.146*k));
    c+=sun*rim*(.143+1.68*k)*(1.+kick);
    c+=vec3(.092,.134,.212)*pow(max(0.,dot(n,normalize(vec3(-.8,.35,.212)))),3.)*(.29+.79*rim);
    float m=kind>1.5&&kind<2.5?1.:.09;
    c+=sun*(m*4.7)*pow(max(0.,dot(n,normalize(light+eye))),37.);
    c+=sun*.53*k*k*k*(.33+kick);
    if(kind==1.)c+=vec3(.31,.07,.02)*k;
    c*=.72+.28*smoothstep(.06,1.1,pnt.y);
    if(portraitRig && kind<4.5)c+=base*vec3(.36,.302,.286)*(.47+.53*max(n.z,0.));
    if(kind==4.)c+=vec3(.321,.31,.276)*smoothstep(.82,.96,sin(pnt.y*386.)*cos(pnt.z*376.));
    if(kind>4.5){
        vec4 skin=texture(faceMap,faceUV);
        if(skin.a<.48)discard;
        float fill=.38+.51*smoothstep(.18,.89,faceUV.x)+.1*(1.-smoothstep(.21,.92,faceUV.y));
        c=skin.rgb*fill*vec3(1.,.86,.79)+sun*(.074+.36*k)*k*(1.+kick)+sun*rim*.29;
        c+=skin.rgb*vec3(.053,.091,.169)*(1.-k);
        c*=1.-.36*smoothstep(.768,.98,faceUV.y);
    }
    frag=vec4(c,1.);
}
