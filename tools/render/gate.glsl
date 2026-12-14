// Cutaway light
#define THROUGH_GATE
// City optics
vec3 render(vec2 p){
 float f=frame();
 vec3 c=conversation(p);
 if(f<=15030.)return c;
 float r=apertureRadius(f);
 float portal=(1.-S(.741,.956,length(p)/r))*S(15030.,15052.,f);
 if(portal>.0){
   float dive=mix(1.83,1.,S(15030.,15066.,f));
   vec3 scene=district(p*dive,f);
   c=mix(c,scene,portal);
 }
 return c;
}
