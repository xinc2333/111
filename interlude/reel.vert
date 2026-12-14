#version 430
uniform vec4 param;
uniform vec2 aa;
uniform vec3 dolly;
out vec3 pos;
out vec2 film;
out float curl;
flat out int layer;
#define S smoothstep
#define PI 3.14159265
mat2 rot(float a){return mat2(cos(a),sin(a),-sin(a),cos(a));}
void main(){
  int k=gl_VertexID;
  float u=(float(k/2)/1744.-.5)*7.0;
  float v=(float(k%2)-.5)*1.436;
  float t=param.x;
  layer=gl_InstanceID;
  float f=float(layer);
  if(layer==0) u=max(u,-.527-3.0*(1.-S(.402,1.139,t)));
  float unlock=S(.718,1.67,t);
  float roll=u+.36*t-.42;
  float b=2.13*roll+f*1.256637+1.36+.27*t;
  float r=299.+71.*sin(2.5*roll-t*2.12+f);
  float bank=.67+1.18*sin(roll*3.2+f*.9-1.67*t);
  float w=276.+72.*cos(.74*f)+48.*sin(1.81*t+f);
  vec2 xy=vec2(cos(b),sin(b))*(r+v*w*cos(bank));
  xy.y*=.89;
  xy.y+=112.*sin(4.21*roll-.39*t+f*.92);
  float z=202.-roll*596.+v*w*sin(bank);
  z=89.+1168.*tanh((z-89.)/1168.);
  vec2 g=vec2(1332.,455.)+xy+vec2(82.,-26.)*roll;
  g.x+=max(0.,z)*.25;
  g.x+=max(.0,805.-g.x)*.33;
  g.y=393.+(g.y-444.)*.866-max(.0,z)*.18;
  vec3 p=vec3(g,z);
  if(layer==0){
   // The leading galley flattens into one broad moving 35 mm strip.
   float appear=S(1.17,2.08,t);
   float cut=S(2.474,3.492,t);
   float reveal=S(3.64,4.287,t);
   float enter=S(4.28,4.981,t);
   float running=S(3.788,4.576,t);
   float x=u-running*.942;
   float y=v-.553*(1.-(1.-enter)*(1.-enter));
   float height=574.+53.*appear+331.*cut-516.*reveal+enter*1856.;
   float turn=mix(-.27+.059*t,.176,reveal)-.176*enter;
   float bend=(137.+67.*sin(2.64*t))*(1.-cut*.83)+77.*reveal;
   bend*=1.-enter;
   float amount=1.-S(1.78,2.441,t);
   vec2 center=vec2(1301.-345.*cut+42.*reveal,401.-18.*cut+25.*reveal);
   center.y=mix(center.y,477.,enter);
   float pitch=.169*(1.-cut)*sin(1.69*t)+.358*reveal*(1.-enter);
   float zz=-389.*(1.-cut)*(1.-reveal)+.0;
   float side=1.32*x;
   vec2 q=vec2(x*height*1.81,y*height);
   zz+=bend*(cos(2.7*x+.7*t)-.17);
   q.y+=bend*(sin(2.7*x+.7*t)-.13)*.58;
   q.y+=y*bend*.22*sin(x*4.+.4*t);
   zz+=q.x*pitch+q.y*.21*sin(x*2.4+t)*(1.-enter);
   q.x+=y*amount*158.*sin(3.4*x+t);
   // Recede into space along the two edges of the film.
   zz-=S(.396,.882,abs(x))*(1.-reveal)*1329.;
   vec3 body=vec3(center+rot(turn)*q,zz);

   p=mix(p,body,unlock);
   float cap=1.-S(1.035,1.452,t);
   p.x+=cap*(.45*max(0.,816.-p.x)+146.*sin(unlock*3.14));
  }else{
   float escape=S(.927,1.64,t);
   p.xy+=escape*(xy*2.5+vec2(1507.,543.*cos(f*18.)));
   p.z-=escape*3278.;
  }
  pos=p; film=vec2(u,v);curl=bank;
  float view=2350.-p.z;
  vec2 coord=(p.xy-vec2(960.,540.))*2350.;
  // The camera arcs under the film to keep the anamorphic track above the titles.
  float filmY=coord.y/view+540.;
  float floorY=748.+129.*tanh((filmY-748.)/129.);
  if(filmY>748.)coord.y+=view*(floorY-filmY)*(1.-S(4.11,4.55,t));
  coord+=dolly.xy*(p.z-dolly.z);
  gl_Position=vec4(coord/vec2(960.,-540.)+aa*view,view*.988-176.,view);
}
