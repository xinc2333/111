// Shared negative on both sides of F14215. The two half-sheets pull
// apart while the central leaf stays in the film gate.
vec3 threshold15(vec3 bed, vec2 p, float f){
 vec2 v=p*1080.;
 float close=S(14118.,14211.,f);
 float opening=S(14216.,14273.,f);
 float on=S(14101.,14135.,f);
 float width=mix(849.,415.,close);
 float height=mix(686.,54.,close);
 float roundness=mix(1.,36.,close);
 vec2 a=vec2(abs(v.x)-435.*opening,v.y+34.*opening-324.*opening);
 vec2 q=mix(v,a,step(14215.,f));
 vec2 dim=vec2(mix(width,351.,opening)-72.*sin(pi*opening),mix(height,38.,opening));
 float ed=rounded(q,dim,roundness);
 float live=1.-S(14244.,14268.,f);
 float attention=mix(.37,1.,close);
 float pulp=.65*noise(v*.43)+.35*noise(v*vec2(.66,1.53))-.5;
 float lineV=abs(fract((v.y+23.)/15.)-.5);
 float typeBody=(1.-S(.046,.14,lineV))*(.17+.83*noise(floor(v/vec2(8.,15.))));
 vec3 body=mix(vec3(.727,.682,.615),vec3(.902,.879,.816),close);
 body*=1.-.26*(1.-close)*typeBody;
 body+=pulp*.052;
 body*=1.-.016*pow(abs(q.x)/dim.x,2.);
 float back=exp(-max(0.,ed)/31.);
 bed+=vec3(.252,.147,.064)*back*close*live;
 bed*=1.-.59*gauss(ed-9.,9.)*live;
 body+=vec3(.136,.093,.059)*gauss(ed+1.,1.17);
 float sw=S(14214.,14266.,f);
 float nib=min(abs(v.x+435.*opening+317.*sw),abs(v.x-435.*opening+317.*sw*opening));
 float stroke=gauss(nib,2.76)*step(abs(q.y),mix(41.,22.,opening));
 body=mix(body,vec3(.087,.062,.042),stroke*S(14187.,14212.,f));
 return mix(bed,body,on*live*(1.-S(-.72,.72,ed))*attention);
}
