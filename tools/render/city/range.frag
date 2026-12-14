#version 430
in vec3 site,climate;
in vec4 drift;
uniform vec2 raster;
uniform vec3 eye;
layout(location=0) out vec4 light;
layout(location=1) out vec2 velocity;
float wave(float a,float r){return exp(-a*a/(r*r));}
void main(){
 float dist=length(eye-site),r=length(site.xy);
 vec3 v=(site-eye)/dist;
 float h=site.z;
 float back=pow(max(0.,dot(normalize(v.xy),vec2(.014,.99990))),3.);
 float sun=pow(max(0.,dot(normalize(v.xy),vec2(-.16,.98712))),12.);
 float terraces=pow(max(0.,dot(normalize(v.xy),vec2(-.03,-.99955))),10.);
 float field=smoothstep(172.,536.,r);
 float strata=smoothstep(186.,535.,r+.58*h);
 float lit=(.35+.65*climate.z)*climate.x;
 vec3 rock=mix(vec3(.147,.124,.108),vec3(.324,.257,.186),lit);
 float trough=wave(h-6.,13.)+.42*wave(h-22.,9.);
 float edge=.54*lit*(1.-.39*climate.y);
 vec3 lamp=vec3(1.,.72,.441);
 vec3 albedo=rock*(1.-.47*climate.y)+lamp*edge*.43;
 vec3 haze=mix(vec3(.45,.346,.254),vec3(.801,.616,.391),field);
 haze+=lamp*(.131*sun+.189*terraces+.062*back);
 float air=smoothstep(89.,566.,dist)+.11;
 float opacity=clamp(.55*air+.235*strata+.12*trough,.13,.94);
 vec3 zone=mix(albedo,haze,opacity*.90);
 zone+=lamp*(sun+terraces)*(.105*air+.041*trough);
 zone*=mix(.61,.93,smoothstep(.0,18.,h));
 light=vec4(zone,dist);
 velocity=.5*(drift.xy/max(drift.w,.00001)+1.)-gl_FragCoord.xy/raster;
}
