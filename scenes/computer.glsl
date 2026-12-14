
// Screens in the same glass-and-brass optical world as the loupe in bar 1.
// panel contains the vector frontend at this frame, before projection.
uniform sampler2D panel;
vec3 pixel(vec2 src,float level){
 vec2 uv=vec2(src.x,1.-src.y);
 vec3 col=textureLod(panel,uv,level).rgb;
 vec2 freq=uv*vec2(1920.,1080.);
 float pixelMask=.5-.5*cos(freq.y*tau);
 vec3 rgbMosaic=cos(tau*(vec3(freq.x)+vec3(0.,.333,.667)));
 return col*(1.009-.018*pixelMask+.012*rgbMosaic*(1.-S(.35,1.,level)));
}
// A single room reflected in three machines. The window mullions ride on
// the outer glass, while the phosphor plane sits back behind the bevel.
vec3 roomGlass(vec2 p,vec2 q,float edge,float spec,vec3 img,vec3 bg){
    vec2 uv=rot(.245+.06*cos(T*.67))*(q-.36*p);
    uv.x+=.306*sin(T*.921)+.006*gauss(edge,.009);
    float pane=gauss(uv.x+.299,.131)*gauss(uv.y+.207,.52);
    float mullion=gauss(uv.x+.235,.016)+gauss(uv.x+.388,.011);
    vec3 sky=vec3(.711,.821,1.)*pane*(.104-.094*mullion);
    vec3 reflected=sky+bronze*(.106*gauss(uv.x-.472,.042)+.026*spec);
    float fresnel=.15+.73*gauss(edge,.047)+.24*length(q);
    float dusting=pow(max(0.,noise(uv*2375.)),14.)*(.013+.069*pane);
    float cover=.93+.044*gauss(length(q-vec2(-.09,-.037)),.54)-.16*gauss(edge,.059);
    return img*cover+reflected*(.44+fresnel)+bg*.092+ivory*dusting;
}
vec3 display(vec2 p,float zoom,float pitch,float yaw,vec2 where,float power,bool bing,vec3 bg){
 vec2 q=(p-where)/zoom;
 q.y/=1.-pitch*q.y-yaw*q.x;
 q.x/=1.-pitch*q.y-yaw*q.x;
 vec2 halfSize=vec2(.804,.3715);
 float edge=rounded(q,halfSize,.011);
 float outer=rounded(q,halfSize+.019,.023);
 vec3 c=bg*(1.-.68*gauss(max(.0,outer),.044));
 vec2 coord=q/vec2(1.608,.9045)+.5;
 float spec=gauss(q.x-.34*q.y-.59*sin(1.775*T),.208);
 float rim=gauss(outer+.002,.0018)+.41*gauss(edge-.003,.0011);
 float rough=noise(q*vec2(1400.,815.));
 float brush=noise(vec2(3194.,376.)*q);
 float chamfer=gauss(outer+.006,.0008)+.33*gauss(outer+.012,.001);
 float echo=.163+.21*cos(q.y*9.2+T*.7);
 vec3 lip=ink+bronze*(.086+.042*rough+.061*brush+.18*spec+rim*(.395+.58*spec));
 lip+=ivory*chamfer*(.13+.32*spec+.23*echo);
 lip*=1.-.62*gauss(edge-.007,.003);
 float back=rounded(q-vec2(.002,.009),halfSize+.020,.022);
 vec3 casing=ink+bronze*(.049+.067*brush+.21*gauss(back+.001,.00088)+spec*.18);
 c=mix(c,casing,1.-S(-.0005,.0004,back));
 c=mix(c,lip,1.-S(-.0004,.0003,outer));
 if(edge<.001){
    float edgeLift=gauss(edge,.013);
    float focal=1.11*S(.39,.82,abs(q.x+.047))+.69*S(.229,.412,abs(q.y+.041));
    float mip=max(0.,log2(float(textureSize(panel,0).x)/1736.64/zoom));
    coord-=q*edgeLift*.0045;
    vec3 img=pixel(coord,mip+focal+.77*edgeLift);
    vec2 ghost=vec2(.0014,.0027)+q*.0036;
    img=mix(img,pixel(coord+ghost,mip+1.44),.028+.046*edgeLift);
    if(bing){
        img*=vec3(.953,.972,1.);
        img-=vec3(.087,.073,.013)*exp(-4.3*dot(q-vec2(.288,.338),q-vec2(.288,.338)));
    }
    float glaze=.42*gauss(edge,.007)+.19*gauss(edge,.038);
    img=roomGlass(p,q,edge,spec,img*(1.-.48*glaze),bg);
    c=mix(c,img,1.-S(-.00046,.0002,edge));
 }
 return mix(bg,c,power);
}
vec3 voices(vec2 p,vec3 bg){
 float spread=ramp(31.40,32.822,T);
 float big=ramp(31.972,33.576,T);
 float slide=ramp(32.052,32.968,T);
 float count=1.+3.1*spread+45.9*big*big*big;
 vec2 q=p-vec2(.247*slide,-.077);
 float th=.017*spread-.157*slide+.098*ramp(33.203,34.626,T);
 q=rot(th)*q;
 float yaw=.069*(1.-spread)+.39*slide;
 q/=(1.+yaw*q.x-.22*slide*q.y);
 q.y+=.026*slide*sin(9.*q.x+T*2.349);
 vec2 unit=vec2(1.626,.78);
 vec2 tile=q*count/unit;
 vec2 id=round(tile);
 vec2 local=tile-id;
 vec2 uv=local*vec2(1.043,.869)+.5;
 float n=hash(id);
 float brightness=.54+.452*sin(id.x*.835+id.y*.314-5.76*T);
 float d=rounded(local,vec2(.478,.468),.025);
 vec3 img=pixel(uv,clamp(log2(count)+.1,0.,7.));
 vec3 glow=mix(bronze,fire,S(.67,.76,n));
 img*=.72+.31*brightness;
 vec2 light=local-vec2(-.059,-.237);
 float b=gauss(length(light),.16);
 vec3 lit=glow*(.043+.29*brightness+b*.63)*(.43+.71*n);
 float h=gauss(d+.049,.028);
 lit+=bronze*(.08+.28*brightness)*h;
 float wave=gauss(length(q)-.66*(T-32.973),.119);
 lit+=glow*(.776*wave+.16*b);
 img=mix(img,lit,S(.27,.84,big));
 vec3 c=mix(bg,img,1.-S(-.012,.002,d));
 c+=bronze*gauss(d,.006)*.26*(1.-big);
 c+=glow*.113*brightness*big*gauss(length(local),.464);
 float place=1.-S(.848,1.12,length(q*vec2(.73,1.)));
 float keep=(1.-.96*slide*(1.-S(-.335,-.059,p.x)))*(1.-.951*S(.227,.362,p.y));
 return mix(bg,c,keep*place);
}
vec3 render(vec2 p){
 vec3 bg=mix(city(p),base(p),ramp(31.763,32.67,T));
 if(T<32.058){
   float inFrame=ramp(27.104,27.846,T);
   float dolly=ramp(28.213,29.067,T);
   float action=ramp(29.041,29.82,T);
   float meet=ramp(29.344,31.051,T);
   float home=ramp(30.951,31.55,T);
   float z=.91+.09*inFrame+.319*dolly+.556*meet;
   z=mix(z,1.,home);
   vec2 loc=vec2(.0,-.067)+vec2(.151*dolly+.106*meet,-.154*dolly+.491*action+.043*meet)*(1.-home);
   float angle=.039+.024*sin((T-27.048)*1.13);
   vec3 c=display(p,z,.034+.127*(1.-inFrame),angle,loc,ramp(27.176,27.616,T),false,bg);
   if(T>31.34)c=mix(c,voices(p,bg),ramp(31.414,31.662,T));
   return c;
 }
 if(T<34.151)return voices(p,bg);
 float arrive=ramp(34.268,34.91,T);
 if(T<34.977)bg=mix(voices(p,bg),base(p),arrive);
 else bg=base(p);
 float answer=ramp(35.312,36.107,T);
 float close=ramp(36.884,37.573,T);
 float open=ramp(38.06,38.784,T);
 float z=.023+.982*arrive+.239*answer-.271*close+.47*open;
 vec2 where=mix(vec2(.249,-.068),vec2(0.,-.079),arrive);
 where+=vec2(.003*answer,-.074*answer+.074*close);
 vec3 c=display(p,z,-.028+.16*(1.-arrive),-.034+.04*close,where,arrive>.012?1.:0.,true,bg);
 return mix(c,base(p),ramp(38.263,38.58,T));
}
