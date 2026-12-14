#version 430
uniform vec2 aa;
uniform vec4 param;
uniform sampler2D trace;
out vec4 tint;
out float across;
#define S smoothstep
#define pi 3.14159265
vec2 turn(vec2 p,float t){return vec2(p.x*cos(t)-p.y*sin(t),p.x*sin(t)+p.y*cos(t));}
void main(){
 float t=param.x;
 float pulse=param.y;
 int i=gl_InstanceID;
 float phi=float(i)/165.;
 float u=float(gl_VertexID/2)/480.;
 float alpha=S(4.94,5.348,t)*(1.-S(6.742,7.134,t));
 float open=S(4.831,5.69,t)*(1.-S(6.46,7.26,t));
 across=float(gl_VertexID%2)*2.-1.;
 float a=phi*2.*pi;
 float b=u*pi;
 float z=cos(b);
 float r=sin(b);
 float harmonic=sin(phi*25.133+t*3.)*cos(4.5*b-t*5.2);
 float wave=textureLod(trace,vec2(u,.5),0.).y;
 float radius=r*(1.+.074*harmonic+.052*wave+.099*pulse);
 vec3 m=vec3(-z,radius*cos(a),radius*sin(a));
 m.yz=turn(m.yz,1.98*u+1.33*t+.47*sin(t*6.+u*7.4)+wave*.03);
 m.xy=turn(m.xy,.72*sin(t*1.7+u*4.31)+.47*u);
 m.xz=turn(m.xz,-.621+.571*sin(2.7*t));
 m.yz=turn(m.yz,.32*t+.7);
 float th=sin(a*2.-t*2.+u*12.);
 float glow=.65+.35*cos(t*6.+u*11.+a*2.);
 float alive=pow(.5+.5*sin(u*32.-t*9.+a),7.);
 float ridge=m.z;
 float h=244.+21.*pulse;
 float w=1.+.79*alive+.38*th;
 vec2 mxy=vec2(1280.,462.)+h*m.xy*(2100./(2100.-m.z*h));
 vec2 base=vec2(476.+u*1501.,464.+(phi-.5)*106.*wave);
 vec2 xy=mix(base,mxy,open);
 float hand=S(6.638,7.124,t);
 float l=S(6.83,7.136,t);
 vec2 inkTip=vec2(885.,271.);
 vec2 line=inkTip+vec2((u-.43)*(1.-l)*1460.,(1.-l)*186.*sin(a+3.14*u)*sin(u*3.14));
 xy=mix(xy,line,hand);
 xy+=w*vec2(-sin(b*3.+a),1.)*across;
 gl_Position=vec4((xy-vec2(960,540))*vec2(1./960.,-1./540.)+aa,0,1);
 vec3 ink=mix(vec3(1.18,.333,.081),vec3(1.,.938,.804),.49+.45*th);
 tint=vec4(ink*(.65+.25*ridge+.47*alive),(.29+.52*glow)*alpha*(.064+.48*open));
}
