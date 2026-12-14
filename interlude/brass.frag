#version 430
uniform sampler2D die;
uniform mat3 turn;
uniform vec4 finish;
in vec3 point;
in vec3 wd;
in vec3 wall;
out vec4 o;
float rand(vec2 p){vec3 s=fract(vec3(p.xyx)*.1031);s+=dot(s,s.yzx+33.33);return fract((s.x+s.y)*s.z);}
float sq(float a){return a*a;}
void main(){
 vec2 p=point.xy;
 float r=length(p);
 float a=atan(p.y,p.x)/6.283185307;
 float light=finish.x,unit=finish.y,fill=finish.z;
 vec3 key=normalize(vec3(-.46+.49*sin(light),-.72,.63+.29*cos(light)));
 vec3 halfV=normalize(vec3(960.,540.,2300.)-wd);
 vec3 N;float occlusion=1.,high=.0,polish=.0;
 float fleck=rand(floor(p*1477.+point.z*7.))-.5;
 if(wall.z>.5){
    vec2 par=(transpose(turn)*halfV).xy*.013;
    vec2 u=vec2(.5)+p*.499;
    vec4 rel=texture(die,u);
    u+=par*rel.a;
    rel=texture(die,u);
    vec2 slope=tan(3.141593*(rel.rg-.50196));
    slope+=fleck*.084+.021*p*sin(r*2009.);
    slope-=p*smoothstep(.993,1.,r)*3.47;
    N=turn*normalize(vec3(-slope*1.26,1.));
    high=rel.a;occlusion=.41+.59*rel.b;
    polish=.28*smoothstep(.91,.96,r)+.64*smoothstep(.043,.31,rel.a);
 }else{
    vec2 radial=normalize(wall.xy);
    float groove=sin(a*214.*6.283185);
    N=turn*normalize(vec3(radial+vec2(-radial.y,radial.x)*.45*groove,.23*sin(point.z*74.)));
    occlusion=.69+.24*cos(a*214.*6.283185);
    polish=.55;
 }
 vec3 reflected=reflect(-halfV,N);
 float lightPart=dot(N,key);
 float facing=max(0.,dot(N,halfV));
 float micro=max(0.,dot(N,normalize(key+halfV)));
 float behind=max(0.,dot(N,normalize(vec3(.82,.64,.32))));
 float gradient=.56+.28*cos(light*.52+1.4*p.x-1.83*p.y);
 vec3 dark=vec3(.174,.083,.031);
 vec3 gold=vec3(.93,.62,.28);
 vec3 ivory=vec3(1.08,.89,.568);
 float gloss=.83+.17*polish;
 float strip=exp(-sq((reflected.x+.37*reflected.y-.69*cos(light*.89+unit))/.26));
 float glint=pow(micro,83.)+1.46*pow(micro,360.);
 vec3 c=dark+gold*(.096+.36*gradient+.32*max(.0,lightPart)+.12*behind);
 c+=ivory*(.31*pow(micro,10.)+glint*.81+.46*strip*gloss);
 c+=ivory*(.53*pow(1.-facing,3.)+.25*high);
 c*=.739+fleck*.083;
 c*=occlusion*(.91+.09*cos(a*12.+r*7.));
 c+=.64*ivory*smoothstep(.963,.998,reflected.y);
 c+=vec3(.53,.20,.055)*exp(-sq((reflected.y-.5*reflected.x-.34)/.116));
 c*=.75+.29*smoothstep(-1.,.5,-p.y-.32*p.x);
 if(unit<.5)c*=1.-.4*smoothstep(.8,1.17,p.x+.22*p.y)*finish.w;
 float press=smoothstep(-.05,.24,fill-(p.y+.36*p.x+1.22)*.316);
 vec3 raw=vec3(.956,.904,.813)*(.94-.086*r+.096*lightPart)*occlusion;
 o=vec4(mix(raw,c,press),smoothstep(-1.,.0,fill));
}
