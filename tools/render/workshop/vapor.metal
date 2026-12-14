#include <metal_stdlib>
using namespace metal;

constexpr sampler repeat3(coord::normalized,address::repeat,filter::linear);
constexpr sampler field3(coord::normalized,address::clamp_to_zero,filter::linear);
typedef texture3d<half,access::sample> Noise3;
constant float3 boxSize=float3(1.64,1.215,1.59);
constant float3 boxZero=float3(-.82,-.09,-.795);
constant float3 volume=float3(736.,536.,624.);
constant float2 plate=float2(2560.,1440.);
constant float3x3 wind=float3x3(float3(.36,.48,-.8),
                               float3(-.8,.6,0.),float3(.48,.64,.6));
inline uint h1(uint seed){
    seed^=seed>>16;seed*=0x7feb352du;
    seed^=seed>>15;seed*=0x846ca68bu;
    return seed^(seed>>16);
}
inline float rand1(uint k){return float(h1(k))*(1./4294967296.);}
kernel void grains(texture3d<half,access::write> out [[texture(0)]],
                   uint3 i [[thread_position_in_grid]]){
    uint t=i.x+128*i.y+16384*i.z;
    out.write(half4(rand1(t),rand1(t+205649u),rand1(t+58693u),rand1(t+1171848u)),i);
}
inline float3 turbulence(Noise3 lut,float3 v){
    return float3(lut.sample(repeat3,v/128.,level(0)).xyz)-.5;
}
inline float noise(Noise3 lut,float3 v){
    return float(lut.sample(repeat3,v/128.,level(0)).x)-.5;
}
inline float fractal(Noise3 lut,float3 v){
    float f=noise(lut,v);v=wind*v*2.06+14.713;
    f+=.581*noise(lut,v);v=wind*v*2.04+24.526;
    f+=.323*noise(lut,v);v=wind*v*2.09+4.51;
    f+=.185*noise(lut,v);v=wind*v*2.01+47.712;
    return f+.091*noise(lut,v);
}
inline float g(float x){return exp(-x*x);}
inline float low(float a,float b,float w){
    float h=saturate(.5+.5*(b-a)/w);
    return mix(b,a,h)-w*h*(1.-h);
}
struct Shape {
    float t,height,radius,depth,flash,active;
};
inline Shape stage(float frame){
    float x=max(0.,frame-9620.)/78.;
    float t=x<.85?x:.85+.29*(1.-exp(-3.44828*(x-.85)));
    float rise=(1.-exp(-2.162*t));
    Shape sh;
    sh.t=t;sh.active=smoothstep(0.,.057,t);
    sh.height=.031+.718*rise;
    sh.radius=.047+.509*(1.-exp(-3.17*t));
    sh.depth=.022+.171*(1.-exp(-5.14*t));
    sh.flash=g((t-.074)/.069)*sh.active;
    return sh;
}
kernel void generate(constant float& frame [[buffer(0)]],
                     Noise3 lut [[texture(0)]],
                     texture3d<half,access::write> out [[texture(1)]],
                     uint3 i [[thread_position_in_grid]]){
    Shape s=stage(frame);
    float3 p=(float3(i)+.5)/volume*boxSize+boxZero;
    float t=s.t;
    if(s.active<=0. || p.y>s.height+s.depth+.25 || p.y<-.01){
        out.write(half4(0),i);return;
    }
    p.x+=.083*p.y*p.y-.028*sin(p.y*11.+1.32*t)*p.y;
    p.z+=.016*sin(13.9*p.y-3.3*t);
    float rd=length(p.xz),e=p.y-s.height,r=s.radius,d=s.depth;
    // Curl around an expanding torus. The stem advects upwards on a
    // separate clock, so the crown rolls out while the stem stretches.
    float2 edge=float2(rd-.558*r,e);
    float spin=1.35*exp(-dot(edge,edge)/(.147*r+.019))*t;
    float3 q=p;
    float2 turn=float2(cos(spin)*edge.x-sin(spin)*edge.y,
                        sin(spin)*edge.x+cos(spin)*edge.y)-edge;
    q.xz+=turn.x*p.xz/max(.001,rd);q.y+=turn.y;
    q.y-=.73*s.height;
    q/=max(.34,.584+.537*r);
    float3 warp=turbulence(lut,q*5.74+float3(3.19,-1.17*t,2.41));
    q+=warp*.112+turbulence(lut,q*23.3+13.1)*.029;
    float loom=fractal(lut,q*8.37+float3(41.7,-.43*t,25.9));
    float billow=fractal(lut,q*23.61+float3(21.31,8.81,-.64*t));
    float veil=fractal(lut,q*55.27+float3(67.1,.754*t,33.2));
    float cap=(length(float2(rd/r,(e-.108*d)/d))-1.)*d;
    float cap2=(length(float2((rd-.616*r)/(.337*r),(e+.111*d)/(.873*d)))-1.)*.793*d;
    float top=(length(float2(rd/(.63*r),(e-.183*d)/(1.246*d)))-1.)*.87*d;
    cap=low(low(cap,cap2,.022),top,.035);
    float k=saturate(p.y/s.height);
    float width=(.028+.124*(1.-exp(-3.21*t)))*(.78+.62*g((k-.863)/.201)+.936*g(k/.198));
    width+=.014*sin(39.*p.y-5.41*t);
    float pillar=max(rd-width,p.y-s.height);
    float m=g((p.y-.058)/.083);
    float f=saturate(.17+t*3.);
    float curl=abs(fractal(lut,q*11.57+float3(8.,.34*t,0.)))-.185;
    float edgeNoise=(.191*loom+.112*billow+.060*veil+.114*curl)*f;
    cap+=edgeNoise;
    pillar+=f*(.146*loom+.071*billow+.042*veil);
    float mask=low(cap,pillar,.059);
    // Low, ragged skirts spreading across the distant skyline.
    float ring=.118+.827*(1.-exp(-3.53*t));
    float base=length(float2((rd-ring*.488)*.224,p.y-.013))-.066*f;
    base+=.087*loom+.039*veil+.046*billow;
    mask=low(mask,base,.022);
    float den=1.-smoothstep(-.031,.026,mask);
    float wisps=exp(-max(mask,0.)*47.)*.033;
    den=(den*(1.093+1.832*billow+.841*veil)+wisps)*s.active;
    den*=smoothstep(-.013,.019,p.y)*(1.-smoothstep(.514+.067*loom,.788,rd));
    if(den<.001){out.write(half4(0),i);return;}
    float core=g((e+.21*d)/(.867*d))*(1.-smoothstep(.623,1.1,rd/r));
    float heat=.486*core+.73*g((e+.48*d)/(.57*d))*g((rd/r-.43)/.512);
    heat+=.87*g((k-.46)/.561)*g(rd/(width*1.174));
    heat+=1.24*m*g(rd/(.31+.071*t))*(1.-.75*t);
    heat+=.24*s.flash+1.56*max(0.,.47-t);
    heat+=.734*loom+.579*billow+.431*veil;
    heat*=1.273-.201*t;
    out.write(half4(max(den,0.),max(0.,heat),billow,loom),i);
}
kernel void lighting(constant float& frame [[buffer(0)]],
                     Noise3 lut [[texture(0)]],
                     Noise3 object [[texture(1)]],
                     texture3d<half,access::write> out [[texture(2)]],
                     uint3 i [[thread_position_in_grid]]){
    float3 st=(float3(i)+.5)/volume;
    float3 p=st*boxSize+boxZero;
    float4 cell=float4(object.sample(field3,st,level(0)));
    if(cell.x<.001){out.write(half4(0),i);return;}
    Shape s=stage(frame);
    float3 source=float3(0.,s.height-.149,0.);
    float3 inward=normalize(source-p)/boxSize;
    float3 sun=normalize(float3(-.2,.61,-.28))/boxSize;
    float occl=0.,soot=0.;
    float len=.007,travel=.002;
    for(int j=0;j<10;j++){
        travel+=len;
        float swath=float(object.sample(field3,st+sun*travel,level(0)).x);
        occl+=swath*len;
        soot+=float(object.sample(field3,st+inward*travel,level(0)).x)*len;
        len*=1.317;
    }
    float sky=exp(-occl*74.4);
    float gold=exp(-soot*17.1);
    float heat=cell.g;
    float3 orange=float3(1.84,.174,.008);
    float3 ivory=float3(2.63,1.487,.461);
    float glow=pow(max(.0,heat-.027),2.23);
    float3 fire=mix(orange,ivory,smoothstep(.47,1.47,heat))*glow*2.83;
    float3 sootColor=mix(float3(.005,.004,.003),float3(.291,.241,.226),sky);
    sootColor*=.77+.62*(1.32-abs(cell.w))-.12*cell.z;
    float3 rgb=sootColor+.136*orange*gold+fire*(1.21-.345*sky);
    out.write(half4(half3(rgb),half(cell.x)),i);
}
inline float3 haze(float2 p,Shape s,Noise3 lut){
    float3 windp=float3(p.x*1.56+.063*s.t,p.y*4.91,9.34);
    float cirrus=fractal(lut,windp*2.79);
    float cloud=fractal(lut,windp*5.34+float3(17.21,.158*s.t,4.1));
    float horizon=exp(-max(p.y,0.)*4.06);
    float3 deep=mix(float3(.023,.038,.051),float3(.141,.138,.142),horizon);
    float3 atmo=deep*(1.+.591*cirrus+.441*cloud);
    float d=length(float2(p.x,p.y*.69));
    float skyshine=s.active*(.375+1.121*s.flash)*exp(-d*2.191);
    float3 amber=float3(1.,.368,.107);
    atmo+=amber*skyshine*(.701+.82*cirrus+.214*cloud);
    return atmo;
}
kernel void expose(constant float& frame [[buffer(0)]],
                   Noise3 lut [[texture(0)]],Noise3 field [[texture(1)]],
                   device ushort4 *out [[buffer(1)]],
                   device float4 *sums [[buffer(2)]],
                   constant uint& sub [[buffer(3)]],
                   uint2 i [[thread_position_in_grid]]){
    Shape s=stage(frame);
    float2 aa=float2(float((sub*3u+1u)%8),float(sub))*.125+.0625;
    float2 st=(float2(i)+aa)/plate;
    float2 xy=float2(st.x-.711+.046*smoothstep(0.,.9,s.t),.79-st.y)*float2(2.225,1.252);
    float3 sky=haze(xy-float2((frame-9620.)*.000123,.0),s,lut);
    float2 q=xy;
    float cloudLight=s.active;
    float rim=length(float2(q.x,1.69*(q.y-s.height*.567)));
    float r=.024+1.93*s.t;
    float disturbance=fractal(lut,float3(q*15.,s.t*.176))*.009;
    float shock=g((rim-r+disturbance)/(.007+.033*s.t))*exp(-1.9*s.t)*smoothstep(.012,.088,q.y);
    float arc=length(float2(q.x,5.65*(q.y-s.height+.112)));
    float n=fractal(lut,float3(q*24.,s.t*.256))*.029;
    float arcLight=g((arc-.985*s.radius-.087+n)/.057);
    float shell=(.117+.132*shock)*arcLight*smoothstep(.189,.531,s.t)*saturate(.74+n*46.);
    sky+=cloudLight*float3(1.,.498,.169)*(shock*.342+shell);
    float3 rgb=0.;
    float tr=1.;
    uint idx=i.x+2560*i.y;
    uint seed=idx+sub*5526007u;
    if(abs(q.x)<.855 && q.y>-.04 && q.y<s.height+s.depth+.24){
        float dz=.00241;
        float z=.794-dz*rand1(seed);
        for(int j=0;j<660 && tr>.0016;j++,z-=dz){
            float3 p=float3(q*(1.-.038*z),z);
            float3 root=p;
            root.x+=.083*p.y*p.y-.028*sin(p.y*11.+1.32*s.t)*p.y;
            if(length(root.xz)>max(.791,s.radius+.234))continue;
            float4 v=float4(field.sample(field3,(p-boxZero)/boxSize,level(0)));
            if(v.a<.001)continue;
            float3 dev=turbulence(lut,p*107.+float3(.0,-s.t*7.36,6.7));
            float sub=1.+.54*dev.x+.35*dev.y+.16*dev.z;
            float a=1.-exp(-dz*39.16*v.a*max(.14,sub));
            rgb+=tr*a*v.rgb*(.784+.224*sub);
            tr*=1.-a;
        }
    }
    rgb+=sky*tr;
    float energy=g((length(xy*float2(1.,1.07)))/(.161+.396*s.t));
    rgb+=float3(1.,.461,.149)*energy*s.active*(9.74*s.flash+.345);
    rgb+=float3(1.,.324,.099)*s.flash*(.307+.513*g(q.y/.096));
    rgb+=float3(1.,.455,.202)*shell;
    // Distant ridgeline, rooftops and the gaps between them sell the scale.
    if(q.y<.139){
        float lowFog=(.322+s.active*.547)*g(q.y/.044);
        float seedX=xy.x-.046*smoothstep(0.,.9,s.t);
        float hill=fractal(lut,float3(seedX*8.,9.79,6.56));
        float ridge=.011+.033*hill+.007*noise(lut,float3(seedX*149.,4.2,1.35));
        float3 horizon=rgb*(.31+.157*lowFog);
        rgb=mix(horizon,rgb,smoothstep(ridge-.002,ridge+.003,q.y));
        for(int js=0;js<3;js++){
            float width=.007+.007*float(js);
            float coord=seedX/width+1394.6+float(js)*157.;
            float id=floor(coord),x=fract(coord);
            float h=rand1(uint(id+float(js)*715.));
            float v=rand1(uint(id+219.));
            float district=noise(lut,float3(seedX*5.31+55.67,5.291,6.66));
            float cap=.001+.049*h*h*h+.032*pow(v,10.)-.006*float(js);
            cap=cap*(.84+1.456*district)-.005;
            cap+=.003*step(v,.41)*step(.41,x)*step(x,.721);
            cap+=.012*step(.918,h)*step(.44,x)*step(x,.486);
            if(x>.073+v*.149 && x<.979 && q.y<cap){
                float3 dark=mix(float3(.028,.024,.026),float3(.005,.004,.004),.391*float(js));
                dark+=float3(1.,.383,.134)*lowFog*(.072-.026*float(js));
                dark+=float3(.413,.183,.043)*s.active*exp(-abs(cap-q.y)*1854.);
                float windows=rand1(uint(id)*1961u+uint((q.y+.08)*369.));
                dark+=float3(1.,.622,.266)*.124*step(.811,windows)*step(.34,fract(x*6.))*step(.77,fract(q.y*369.));
                rgb=dark+.013*lowFog*float3(1.,.531,.261);
            }
        }
        rgb*=mix(.091,1.,smoothstep(-.023,.009,q.y));
    }
    float3 mapped=1.-exp(-max(rgb,0.)*.777);
    mapped=pow(mapped,float3(.574));
    float4 accum=sub==0u?float4(0.):sums[idx];
    accum.xyz+=mapped;
    sums[idx]=accum;
    if(sub==7u)out[idx]=ushort4(ushort3(65535.*saturate(accum.xyz*.125)),65535);
}
