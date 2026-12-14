#include <metal_stdlib>
using namespace metal;
constant float turn=6.28318530718;
float rnd(float2 p){
    float3 q=fract(float3(p.xyx)*float3(.1031,.103,.0973));
    q+=dot(q,q.yzx+33.33);
    return fract((q.x+q.y)*q.z);
}
float band(float2 p){
    float2 i=floor(p),s=fract(p);
    s=s*s*(3.-2.*s);
    return mix(mix(rnd(i),rnd(i+float2(1.,0.)),s.x),
               mix(rnd(i+float2(0.,1.)),rnd(i+1.),s.x),s.y);
}
float cloak(float x,float w){return exp(-x*x/(w*w));}
float2 plain(uint2 id){
    float a=float(id.x)*turn/4096.;
    float r=151.+float(id.y)*1.2;
    return float2(cos(a),sin(a))*r;
}
kernel void strata(device float *out [[buffer(0)]], uint2 id [[thread_position_in_grid]]){
    float2 p=plain(id),v=normalize(p);
    float r=length(p);
    float2 seed=p*.009;
    float offset=band(seed*1.7+54.)-.5;
    float curving=band(seed*.68+28.)-.5;
    float path=r+34.*curving+19.*offset;
    float near=cloak(path-226.,27.);
    float middle=cloak(path-324.,34.);
    float far=cloak(path-467.,58.);
    float back=cloak(path-559.,48.);
    float notch=1.-.59*cloak(v.x+.27,.173)-.30*cloak(v.x-.51,.19);
    float amp=notch*(21.*near+52.*middle+82.*far+79.*back);
    float2 a=p*.017+float2(.42*offset,.71*curving);
    float high=0.,weight=.58;
    for(int j=0;j<8;j++){
        float z=abs(band(a)-.5)*2.;
        high+=weight*pow(1.-z,.91f);
        a=float2(.89*a.x+.453*a.y,-.453*a.x+.89*a.y)*2.119+7.1;
        weight*=.489;
    }
    float h=amp*(.14+1.42*high*high)+2.+2.1*curving+1.37*offset;
    h=.67*h+.33*amp;
    h=(h+2.)*smoothstep(164.f,207.f,r)-1.;
    out[id.x+4096*id.y]=h;
}
float H(device float* land,float2 p){
    float angle=fract(atan2(p.y,p.x)/turn+.5/4096.);
    float height=clamp((length(p)-151.)/1.2,0.,383.);
    return land[int(angle*4096.)%4096+4096*int(height)];
}
kernel void horizon(device float *land [[buffer(0)]],device half4 *map [[buffer(1)]],uint2 id [[thread_position_in_grid]]){
    float2 p=plain(id);
    uint n=id.x+id.y*4096;
    float h=land[n];
    float2 dx=float2(.98,0.),dy=dx.yx;
    float3 N=normalize(float3(H(land,p-dx)-H(land,p+dx),H(land,p-dy)-H(land,p+dy),1.96));
    float3 L=normalize(float3(.17,.88,.44));
    float blocked=0.,occ=0.;
    // 12 azimuths, 16 exponentially spaced probes. Local crests shade the
    // escarpment beneath, keeping the skyline legible even through the haze.
    for(int i=0;i<12;i++){
        float a=turn*(float(i)/12.);
        float2 ray=float2(cos(a),sin(a));
        float angle=0.,s=1.53;
        for(int j=0;j<16;j++){
            float above=(H(land,p+s*ray)-h)/s;
            angle=max(angle,above);
            if(i==3)blocked=max(blocked,(H(land,p+s*L.xy)-h)/s-L.z);
            s*=1.341;
        }
        occ+=saturate(angle*.48)/12.;
    }
    float key=max(dot(N,L),0.f)*(1.-smoothstep(0.f,.27f,blocked));
    map[n]=half4(h,key,occ,N.z);
}
