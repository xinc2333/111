#version 430
in vec3 site,vNormal,base,micro,obj;
in vec2 radial;
flat in float turning;
in vec4 drift;
flat in vec3 paint;
uniform mat4 shadowA,shadowB;
uniform int passID;
uniform float F;
uniform vec3 eye;
uniform vec2 raster;
uniform sampler2DShadow nearSun,farSun;
uniform sampler2D atlas,dieNormal,stator;
layout(location=0) out vec4 light;
layout(location=1) out vec2 velocity;
const vec3 bronze=vec3(1.,.625,.344),amber=vec3(1.,.281,.048),bone=vec3(1.,.909,.781);
const vec3 L=vec3(.17,.88,.44);
float sq(float x){return x*x;}
float gauss(float x,float s){return exp2(-1.443*sq(x/s));}
float hash(vec2 p){vec3 u=fract(p.xyx*.1031);u+=dot(u,u.yzx+33.33);return fract((u.x+u.y)*u.z);}
float sunLight(float f){
 vec3 p=(shadowA*vec4(site,1.)).xyz*.5+.5;
 float bias=.000036+.00013*(1.-f);
 p.z-=bias;
 vec3 q=(shadowB*vec4(site,1.)).xyz*.5+.5;
 q.z-=bias*1.18;
 float k=max(abs(p.x-.5),abs(p.y-.5));
 if(k<.475)return texture(nearSun,p);
 if(max(abs(q.x-.5),abs(q.y-.5))>.498)return 1.;
 return mix(texture(nearSun,p),texture(farSun,q),smoothstep(.475,.496,k));
}
float pulse(float u,float rate,float width){
 float a=fract(u-rate*(F-15000.)*.01666667);
 return gauss(a-.5,width)+.35*gauss(a-.417,width*3.5);
}
vec3 engraving(vec2 st,int part,inout vec3 n){
 vec2 a=vec2(part%2,part/2);
 vec2 pos=(a+.006+.988*fract(st))*.5;
 vec2 dx=dFdx(st)*.494,dy=dFdy(st)*.494;
 vec3 sample0=textureGrad(atlas,pos,dx,dy).rgb;
 vec3 slope=textureGrad(dieNormal,pos,dx,dy).xyz*2.-1.;
 n=normalize(n+.37*(abs(n.z)>.69?slope.xyy*vec3(1,1,0):vec3(slope.x,slope.x,slope.y)));
 return sample0;
}
float grid(vec2 a,float w){
 vec2 q=abs(fract(a+.5)-.5);
 vec2 r=1.-smoothstep(vec2(0.),vec2(w)+fwidth(a),q);
 return max(r.x,r.y);
}
void main(){
 if(passID>0)return;
 int kind=int(paint.x+.5);
 float seed=paint.z;
 vec3 N=normalize(vNormal);
 vec3 view=eye-site;
 float z=length(view);
 vec3 V=normalize(view);
 if(dot(N,V)<0.)N=-N;
 float lit=max(0.,dot(N,L));
 float shadow=sunLight(lit);
 vec3 c=vec3(0.);
 vec3 albedo=vec3(.174,.145,.114);
 float rough=.4,spec=.48;
 float h=site.z;
 float rise=smoothstep(15945.,16056.,F);
 float radius=length(site.xy);
 float street=smoothstep(45.,86.,radius);
 float closeUp=1.-smoothstep(12.,34.,z);
 float hillside=smoothstep(49.8,53.,max(abs(site.x),abs(site.y)));
 float gallery=(1.-smoothstep(2.9,5.7,abs(site.x)))*smoothstep(-30.5,-28.,site.y)*(1.-smoothstep(-11.,-9.,site.y));
 float darkroom=smoothstep(-20.8,-18.8,site.y);
 float spill=gauss(site.y+34.94,5.74)*gauss(site.x,4.41);
 float focal=gauss(site.x-2.89,3.7)*gauss(site.y+60.,6.1);
 float dieBeam=site.y+35.+.62*site.x+.084*(F-15647.);
 float scan=(gauss(dieBeam,.089)*1.13+gauss(dieBeam,.45)*.45+gauss(dieBeam,.012)*2.4);
 float temperature=.63+.37*cos(6.2831853*(F-15637.)/43.113);
 float axisDist=min(abs(site.x),abs(site.y));
 float cascade=52.-max(abs(site.x),abs(site.y))+site.z;
 float surge=gauss(cascade-.478*(F-15942.),12.);
 float crane=smoothstep(15926.,15988.,F);
 if(kind==1){
    vec2 p=site.xy;
    vec3 plate=engraving(p*.018,3,N);
    albedo=.106*bone+plate*.25;
    vec2 banks=abs(p)*vec2(1.,.75);
    float canal=pow(dot(pow(banks/61.5,vec2(8.)),vec2(1.)),.125)*61.5;
    float ring=.25*gauss(canal-69.3,.149)+gauss(canal-69.61,.057);
    float depot=hash(floor(p/7.));
    c+=bronze*(.34*pow(hash(floor(p*1.67)),28.)*depot+ring*depot);
    float river=abs(canal-61.5);
    if(river<5.81){
        // Reflected late sun, broken by short overlapping wave trains.
        float wave=sin(p.y*13.1+p.x*3.04+F*.026)+.47*cos(p.x*7.3-p.y*7.7+F*.06);
        float glint=hash(floor((p+.19*wave)*vec2(1.87,12.)));
        float glitter=gauss(V.x+.23+.103*wave,.22);
        float foam=.09*gauss(river-5.2+.21*wave,.47);
        c=mix(vec3(.129,.106,.094),vec3(.553,.407,.26),shadow)*(.87+.082*wave);
        c+=bronze*(glitter*(.15+.34*glint*glint)*shadow+foam);
        c+=bronze*.15*gauss(river-3.3+.36*wave,.81)*glint;
        albedo=.0*bone;rough=.18;
        spec=.011;
    }
    c+=bronze*.35*gauss(river-6.,.163)*depot;
 }else if(kind<=6){
    bool lid=abs(N.z)>.68;
    vec2 wall=vec2(abs(N.y)>abs(N.x)?site.x:site.y,h);
    vec2 xy=lid?site.xy:wall;
    if(kind==2){
        vec3 hatch=engraving(xy/vec2(6.4,5.2),lid?3:1,N);
        float layer=fract((h+.002)/5.2);
        float belt=gauss(layer-.979,.005)+.3*gauss(layer-.907,.014)+.26*gauss(layer-.214,.008);
        float slit=gauss(fract(wall.x*.33333)-.5,.021);
        float rib=gauss(fract(wall.x*1.3333)-.3,.029);
        float beacon=pulse(wall.x*.033+seed,.31,.042);
        if(!lid){
           float station=hash(vec2(floor(wall.x*.71),seed));
           c+=hatch*hatch*.26+bronze*(.57*belt+.18*slit+.074*rib)*(.26+station*beacon);
           float lantern=gauss(layer-.83,.146)*smoothstep(.69,.91,station);
           c+=amber*lantern*(.31+.72*beacon);
           c+=bronze*gauss(layer-.966,.019)*rise*(.43+.41*seed+.53*beacon);
           c+=bronze*.18*gauss(layer-.59,.27)*gauss(fract(wall.x*.19)-.5,.076);
           albedo=(.25*bone+hatch*.29)*(.41+.58*layer);
        }else{
           float edge=max(abs(site.x),abs(site.y));
           float dist=fract(edge*.10);
           float seam=gauss(dist-.792,.009)+gauss(dist-.854,.004);
           c+=hatch*hatch*.116+bronze*seam*.214;
           albedo=hatch*.45+.113*bone;
        }
    }else{
        vec2 st=lid?site.xy*.53:wall/vec2(2.2,3.3);
        if(kind==5)st=lid?site.xy*.619:vec2(wall.x*.526,wall.y*.31);
        vec3 p=engraving(st,lid?3:(kind==5?0:1),N);
        vec2 g=floor(st*vec2(19.,32.));
        float l=hash(g+seed);
        float lamp=.6+.4*sin(l*824.+.091*F);
        float oled=pow(max(0.,(p.r-.4)*1.592),3.);
        c+=p*p*(lid?.116:.172)*(seed+.26);
        c+=mix(amber,bone,l)*oled*(.62+lamp)*(.29+.71*seed);
        albedo=.092*bone+.27*p;
        if(kind==4)albedo*=.6;
        if(!lid&&kind==5){
            vec2 unit=vec2(fract(wall.x*1.91+.49),fract(wall.y*6.));
            float carved=gauss(fract(wall.x*39.2)-.5,.21)*smoothstep(.11,.28,unit.x);
            float row=gauss(unit.y-.5,.042);
            float edge=gauss(unit.x-.138,.033);
            float dots=gauss(unit.y-.225,.053)*gauss(fract(unit.x*9.)-.45,.125);
            float bank=hash(vec2(floor(wall.x*17.2),floor(wall.y*6.))+seed);
            float onLamp=step(.68,bank)*step(unit.x,.535)*(.57+.42*sin(bank*730.+F*.089));
            c+=bronze*edge*.107+amber*row*edge*lamp;
            c+=dots*onLamp*mix(amber,bone,step(.927,bank))*3.8;
            albedo*=.66+.46*carved;
            c+=bronze*.041*carved;
        }
    }
 }else if(kind==7){
    float a=atan(obj.y,obj.x)*.15915494;
    float stripe=gauss(fract(a*128.)-.5,.071);
    float seam=gauss(fract(obj.z*46.)-.5,.046);
    float band=.38*gauss(obj.z-.951,.009)+gauss(obj.z-.992,.004)+.67*gauss(obj.z-.133,.012);
    float stain=hash(vec2(floor(a*310.),seed));
    float leaks=hash(vec2(floor(a*75.),seed));
    float veil=.16*leaks*smoothstep(.31+.55*stain,.98,obj.z);
    float stain2=textureLod(atlas,vec2(a,seed+obj.z*.45),4.).r;
    float paintLine=gauss(obj.z-.21-.59*seed,.011)+.79*gauss(obj.z-.235-.59*seed,.005);
    albedo=bone*(.215+.086*stain+.093*stripe-.041*seam+.113*obj.z-.63*veil-.076*paintLine+.12*stain2);
    if(length(obj.xy)<.295 && obj.z>.82)albedo*=.37;
    c+=bronze*band*(.43+.17*sin(a*137.));
    c+=amber*gauss(obj.z-.975,.01)*gauss(fract(a*12.)-.5,.063)*2.;
    c+=bone*.47*pow(1.-clamp(abs(dot(N,V)),0.,1.),4.)*(.44+.56*lit);
    spec=.089;
 }else if(kind==8||kind==9){
    albedo=bronze*.42;
    spec=.71;rough=.22;
    c+=amber*gauss(obj.z-.873,.02)*.54;
 }else if(kind<=15){
    float lum=dot(base,vec3(.33,.52,.15));
    albedo=lum*mix(bronze,bone,.53);
    float hot=micro.z;
    c+=mix(amber,bone,seed*.82)*hot*(.45+.45*sq(sin(F*.071+seed*17.+site.z*14.)));
    spec=.4+.42*micro.x;rough=micro.y;
    if(kind==11||kind==12){
        vec3 e=engraving(site.xy*1.85,2,N);
        c+=e*e*.192;
        float trace=grid(site.xy*3.,.002);
        c+=amber*trace*(.026+.195*pulse(site.y*.31,.41,.096));
        albedo*=.79;
        spec=.225;
        if(kind==11){
            float r=length(obj.xy);
            float a=atan(obj.y,obj.x);
            float arc=gauss(r-.489,.003)+.57*gauss(r-.468,.0012);
            float dieFace=1.-smoothstep(.423,.485,r);
            float ring=gauss(r-.476,.003)*gauss(fract(80.*a/3.14159)-.5,.121);
            vec2 waferUV=obj.xy*17.;
            float dies=grid(waferUV,.018);
            float dieTone=hash(floor(waferUV));
            vec2 uv=abs(fract(waferUV)-.5);
            float recess=1.-smoothstep(.37,.412,max(uv.x,uv.y));
            float gleam=pulse(a*.15915494,.264,.071);
            c*=.44+.29*dieFace;
            c+=bronze*(arc*(.78+gleam*2.53)+ring*.92);
            float broad=gauss(obj.x-.42*obj.y+.142+V.x*.16,.097);
            float streak=gauss(obj.x-.42*obj.y-.171+V.x*.16,.034);
            float pads=gauss(max(uv.x,uv.y)-.37,.014);
            float rows=gauss(fract(waferUV.y*12.)-.5,.174);
            c+=bone*dieFace*(dies*.159+recess*.117*dieTone+rows*.047*pads);
            c+=bronze*dieFace*(.27*broad+.163*streak)*(.29+.71*dieTone)*(.32+.68*recess);
            c+=bronze*dieFace*pads*.16;
            c+=mix(amber,bone,dieTone*.45)*scan*dieFace*(.15+.87*recess+.87*dies);
            albedo*=.26+.56*dieFace*(.35+dieTone*.92);
        }else{
            float border=max(abs(obj.x),abs(obj.y));
            float die=1.-smoothstep(.102,.127,border);
            float pad=gauss(border-.126,.0027)+.31*gauss(border-.157,.006);
            c+=amber*scan*(.18+die*.6+pad)+bronze*pad*(.67+temperature*.81);
            c+=amber*die*temperature*.52*(.62+trace);
            float slots=gauss(fract((obj.y+obj.x)*71.)-.5,.086);
            c+=bone*(.064+.09*slots)*gauss(border-.185,.08);
            c+=bronze*.16*gauss(border-.194,.004);
            c+=bronze*.084*gauss(border-.385,.013);
            albedo*=.68+1.29*die;
        }
    }
    if(kind==13){
        float r=length(obj.xy);
        float phi=atan(obj.y,obj.x)/6.28318531;
        float detail=1.-smoothstep(13.,22.,z);
        vec2 st=vec2(phi*4.,obj.z*.68);
        vec3 coat=texture(stator,st).rgb;
        float louvers=smoothstep(.801,.84,r)*smoothstep(.05,.23,obj.z)*(1.-smoothstep(.66,.74,obj.z));
        float nick=textureLod(atlas,obj.xy*3.61,2.6).r;
        float vane=1.-smoothstep(.59,.674,r);
        albedo*=mix(vec3(1.),mix(bone*(.50+.84*nick),vec3(.28)+coat*1.69,louvers),detail);
        spec*=1.-detail*(.36+vane*.07);
        rough*=1.+detail*.29;
        c+=bronze*.236*gauss(r-.74,.011);
        c+=detail*(coat*coat*louvers*.41+amber*gauss(r-.809,.006)*.26);
        // A pair of physical paint marks on the moving hub break the blade symmetry.
        float fiducial=gauss(fract(phi*2.+.5)-.5,.048)*gauss(r-.208,.033);
        c+=amber*fiducial*1.25*detail;
        float discharge=.48+.52*temperature;
        float flux=gauss(r-.235,.018)+.53*gauss(r-.206,.057);
        c+=amber*detail*(.29+focal*.79)*discharge*(.68*flux+.048*vane);
        c+=bronze*gauss(r-.49,.127)*vane*.19*discharge;
    }
    if(kind==15){
        vec2 uv=vec2(obj.x+obj.y,obj.z)*1.17;
        vec3 terminal=texture(stator,uv).rgb;
        albedo*=mix(vec3(1.),.58+terminal,1.-smoothstep(10.,17.,z));
    }
 }else if(kind==18){
    // The black mirror and its chased collimator. Coordinates encoded on the
    // lathe are continuous arc length, radius and distance along the shaft.
    float r=base.x;
    float a=base.y*6.2831853;
    float rim=gauss(r-4.932,.166);
    float scale=gauss(r-7.272,.091)+.33*gauss(r-7.654,.071);
    float side=.5+.5*cos(a-2.37);
    float sun=pow(side,9.);
    float glint=pulse(base.y,.144,.045);
    float ticks=gauss(fract(base.y*192.)-.5,.116);
    float needle=gauss(fract(base.y*24.)-.5,.044);
    float glass=1.-smoothstep(4.68,4.858,r);
    albedo=mix(bronze*.227,vec3(.012,.011,.009),glass);
    spec=.26*(1.-glass);
    rough=.18;
    c+=mix(amber,bone,sun*.8)*rim*(2.1+6.*sun+2.8*glint);
    c+=bronze*(scale*(.56+2.81*side)+.51*gauss(r-8.178,.063));
    c+=bone*(.46+glint)*(ticks+needle)*smoothstep(7.27,7.42,r);
    c+=bronze*gauss(r-4.741,.26)*(.1+.69*sun);
    c+=amber*gauss(r-4.57,.32)*(.11+.84*pow(1.-side,7.));
    c*=smoothstep(3.,24.,z);
 }else if(kind==19){
    float wave=pulse(-site.y*.113+seed,1.27,.049);
    float second=pulse(-site.y*.124+seed*3.,1.72,.028);
    albedo=bronze*.124;
    c+=mix(amber,bone,wave*.57)*paint.y*(.141+wave*3.57+second*1.51);
 }else if(kind==20){
    // Delayed transmission along the main arcs. The branch number is a phase
    // offset so the valley does not light up like a single flat surface.
    float wave=pulse(radius*.009+seed,.33,.071);
    c+=mix(amber,bronze,seed*.4)*paint.y*(.56+wave*2.5);
    spec=.21;
    albedo=bronze*.18;
 }else if(kind==21){
    vec2 st=vec2(atan(obj.y,obj.z)*.159155,(obj.x+.5)*.41);
    float draw=hash(floor(st*vec2(196.,.01)));
    float phase=pulse(site.z*.137+.18*site.x+seed,.83,.071);
    albedo=bronze*(.26+.16*draw);
    c+=amber*paint.y*(.41+1.71*phase);
    c+=bone*.21*gauss(dot(N,vec3(-.54,.51,.68))-.88,.047);
    spec=.79;
    rough=.197;
 }else if(kind==22){
    float flank=max(abs(obj.x),abs(obj.y));
    float grooves=gauss(fract(flank*6.)-.5,.064);
    c+=bronze*(.64*gauss(obj.z-.871,.012)+.041*grooves);
    albedo=bronze*(.137+.18*grooves);
    spec=.32;
 }else if(kind==23){
    float station=hash(vec2(floor((site.x+site.y)*.21),seed));
    float streak=pulse(.015*(site.x+site.y)-seed,.217,.078);
    float baseLight=.77+.83*seed;
    c+=mix(bronze,bone,streak*.54)*paint.y*baseLight*(.55+.35*station+1.22*streak);
    spec=.27;
    albedo=bronze*.19;
 }else if(kind==24){
    float groove=gauss(fract(base.x*7.)-.5,.028);
    float notch=gauss(fract(base.y*39.)-.5,.084);
    float outer=gauss(base.x-.84,.038);
    float crest=gauss(base.y-.917,.046);
    float lightWell=.18+.68*(1.-base.y)+.22*surge;
    c+=bronze*(groove*(.28+.26*notch)+crest*.18)*lightWell;
    c+=amber*gauss(base.x-.851,.021)*smoothstep(.08,.21,base.y)*(.44+.82*surge);
    albedo=bronze*(.26+.14*notch+.28*outer);
    spec=.68;
    rough=.21;
 }else if(kind==25){
    float spark=pulse(-.055*cascade+.084*seed,.63,.059);
    albedo=bronze*.174;
    float hot=step(.5,paint.y);
    c+=mix(bronze,amber,hot)*paint.y*(.19+spark*1.08);
    c+=crane*mix(amber,bone,surge*.64)*(.21+paint.y)*(.57+1.91*surge);
    spec=.26;
 }else if(kind==26||kind==27){
    bool lid=abs(N.z)>.75;
    vec2 yz=vec2(abs(N.y)>.7?site.x:site.y,h);
    vec2 uv=lid?site.xy:yz;
    float scale=kind==27?1.:.45;
    vec3 mesh=engraving(uv*vec2(.156,.196)/scale,lid?3:1,N);
    float ribs=gauss(fract(uv.x*3.6)-.5,.092);
    float aperture=gauss(fract(h*1.52)-.5,.17);
    float frames=gauss(fract(uv.x*1.17)-.5,.056);
    float bays=hash(floor(uv*vec2(1.17,1.52)));
    float offset=hash(floor(uv*.47));
    vec3 steel=mix(vec3(.252,.222,.19),vec3(.716,.602,.48),.76*seed+.21*offset);
    albedo=steel*(.69+.24*mesh.r+.12*ribs);
    if(lid){
        albedo*=1.04+.24*frames;
        c+=bronze*.04*mesh.r;
    }else{
        if(kind==27){
            albedo*=.74-.42*aperture+.22*frames;
            c+=mix(bronze,bone,bays)*aperture*(1.-frames)*(.06+.67*step(.52,bays)*offset);
        }
        c+=bronze*(.52*gauss(obj.z-.85,.026)+.22*gauss(obj.z-.21,.017));
    }
    spec=.38+.28*seed;rough=.36;
 }else if(kind==28||kind==29){
    float a=atan(obj.y,obj.x)/6.2831853;
    float rib=gauss(fract(a*36.)-.5,.088);
    float pipe=gauss(fract(a*7.)-.5,.024);
    float band=gauss(fract(obj.z*6.1)-.5,.04);
    float crown=gauss(obj.z-.907,.027)+.52*gauss(obj.z-.742,.009);
    float wake=hash(floor(vec2(a*36.,seed*6.)));
    albedo=mix(bone,bronze,.44+.46*seed)*(.27+.071*wake+.16*pipe+.073*rib-.13*band+.074*seed);
    if(kind==29){
        albedo*=.68-.36*gauss(obj.z-.86,.069);
        c+=amber*.68*gauss(obj.z-.966,.027);
    }else{
        c+=bronze*(.38*crown+.056*band);
        albedo*=.66+.34*smoothstep(.09,.83,obj.z);
    }
    spec=.75;rough=.21;
 }else if(kind==30){
    float x=abs(N.x)>.68?site.y:site.x;
    float vent=gauss(fract(x*1.88)-.5,.11);
    float spar=gauss(fract(x*.62)-.37,.037);
    float hoop=gauss(fract(h*.87)-.5,.022);
    vec3 panels=engraving(vec2(x*.29,h*.13),1,N);
    float cabin=gauss(obj.z-.867,.036)*step(.46,hash(vec2(floor(x*2.32),seed)));
    albedo=vec3(.149,.122,.093)*(.61+.14*vent+.32*spar+.63*panels.r);
    c+=bronze*(cabin*.87+.082*hoop+.06*vent);
    spec=.53;rough=.32;
 }else if(kind==31){
    float rib=gauss(fract(obj.x*17.)-.5,.083);
    float lock=gauss(abs(obj.x)-.426,.012)+gauss(obj.z-.21,.029);
    float face=paint.y;
    float shell=smoothstep(.126,.165,face);
    albedo=mix(vec3(.071,.064,.054),bone,.13+.56*seed+.21*shell)*(.68+.23*rib);
    if(face<.04)albedo*=.22;
    c+=bronze*(.172*lock+.061*rib)*smoothstep(.05,.14,face);
    c+=mix(amber,bone,smoothstep(.62,1.37,face))*face*step(.63,face);
    spec=.42;rough=.37;
 }else if(kind==32){
    float edge=gauss(abs(obj.y)-.45,.029)+gauss(obj.z-.12,.046);
    vec3 vents=engraving(vec2(site.y,site.z)*1.27,0,N);
    albedo=bone*(.119+paint.y*.39+vents.r*.146);
    c+=bronze*(edge*.091+vents.r*.053);
    c+=mix(amber,bone,smoothstep(.73,1.52,paint.y))*.74*paint.y*smoothstep(.18,.68,paint.y);
    spec=.54;rough=.23;
 }else if(kind==34){
    float face=paint.y;
    float roof=step(.35,face);
    albedo=mix(bronze,bone,smoothstep(.2,.3,face))*(.023+1.42*face+roof*.36);
    c+=bone*roof*.38;
    if(face>.9){
        c+=face<1.1?amber*2.75:mix(bronze,bone,smoothstep(1.4,2.8,face))*face*2.08;
    }else if(face<.17){
        albedo*=.38;
    }
    spec=.34;rough=.29;
 }else if(kind==33){
    float edge=max(abs(obj.x),abs(obj.y));
    float band=gauss(edge-.44,.014)+gauss(obj.z-.81,.064);
    float contact=gauss(fract(obj.x*13.)-.5,.126)*gauss(fract(obj.y*13.)-.5,.126);
    float engraved=gauss(edge-.32,.013)+gauss(edge-.389,.011);
    vec3 p=engraving(site.xy*2.43,2,N);
    float gloss=gauss(site.x-.52*(site.y+35.5)+V.y*.3,.23);
    albedo=mix(bone*.136,bronze*.561,paint.y)*(.52+p*.69+gloss*.43);
    c+=mix(bronze,bone,paint.y)*(.027+paint.y*.195+.256*band+.102*engraved+.151*contact);
    c+=amber*scan*(.21+.42*paint.y)+bronze*gloss*.093;
    spec=.62;rough=.23;
 }else{
    float run=pulse(obj.x*.87+seed,1.73,.061);
    float echo=pulse((site.x+site.y)*.0901-.19*h,.88,.068);
    float core=mix(run,echo,step(10.,length(site.xy)));
    float breath=.85+.15*sin(seed*17.+.2915*F);
    albedo=bronze*.264;
    // Give the iris edge and the surface of the die priority over airborne lights.
    float overhead=smoothstep(25.75,26.5,h)*smoothstep(-7.21,-5.3,site.y);
    float conductor=smoothstep(-41.,-39.,site.y)*(1.-smoothstep(-33.,-31.,site.y))*smoothstep(10.,10.51,h)*(1.-smoothstep(10.7,11.,h));
    if(kind==17)c+=bronze*paint.y*breath*(.4+run*2.)*(1.-.47*overhead);
    else c+=mix(bronze,amber,smoothstep(.3,1.42,paint.y))*paint.y*breath*(.29+core*1.81)*(1.-.51*overhead-.38*conductor);
    spec=.54;rough=.21;
 }
 float key=max(dot(N,L),0.);
 vec3 dir=reflect(-V,N);
 float sky=clamp(.5+.5*N.z,.0,1.);
 float rim=pow(1.-clamp(abs(dot(N,V)),0.,1.),3.);
 float strip=gauss(dir.z-.16,.074)+.51*gauss(dir.z+.28,.051);
 float glint=pow(max(dot(dir,L),.0),mix(95.,9.,rough));
 float silhouette=gauss(dir.x+.22,.21)*gauss(dir.z+.043,.38);
 float panor=smoothstep(15925.,16012.,F);
 float fill=clamp(dot(N,vec3(.824,-.429,.37)),0.,1.);
 float lowSun=shadow*key;
 c+=albedo*(.148+.12*sky+lowSun*.763);
 c+=albedo*(.37+.25*sky+.68*lowSun+.36*fill)*panor;
 if(kind>=26)c+=albedo*(.114+.14*sky);
 c+=bronze*spec*((.079+.26*rim)*strip+1.18*glint*shadow+.181*silhouette);
 c+=bone*.07*rim*(.29+key)*shadow;
 // Alternating wells of light cut down through the two galleries. Warm spill
 // from the cable trunk reaches the lower vents, high clerestories stay in shade.
 if(kind==5||kind==10){
    float level=site.z-(15.6+5.2*darkroom);
    float first=gauss(site.y+15.41,.61)+gauss(site.y+18.21,.29);
    float second=gauss(site.y+24.9,1.1)+.89*gauss(site.y+27.71,.48);
    float window=mix(second,first,darkroom);
    float exposure=.49+.36*window;
    c*=mix(1.,exposure,gallery);
    c+=gallery*bone*window*gauss(level-2.46,.99)*(.25+.75*rim)*(.13+.51*key);
    c+=gallery*amber*gauss(level-.71,.47)*(.09+.37*rim)*(.51+.46*temperature);
    c+=gallery*bronze*pow(rim,2.)*(.16+.29*step(0.,site.x));
    c+=gallery*bronze*albedo*(.44+.58*fill+.71*window)+gallery*bone*.2*rim*window;
 }
 if(kind==7||kind==13||kind==15||kind==12||kind==11){
    // Torch-like grazing reflection from the nearest neighbour's arc lamp.
    float bounce=max(0.,dot(N,normalize(vec3(-.89,-.36,.41))));
    float edge=gauss(dir.x+.81,.24)*gauss(dir.z-.41,.19);
    float pool=1.-smoothstep(9.,28.,z);
    c+=pool*albedo*(vec3(.21)+bronze*(.51*bounce+.28*fill));
    c+=pool*bronze*(.28*edge+.066*rim+.079*strip);
 }
 if(kind==13){
    // A fixed strip lamp catches one arc of each turning wheel. The angle
    // is taken from world space so each blade passes through the pool of
    // light instead of carrying its own highlight around the shaft.
    float r=length(obj.xy);
    vec2 bend=radial/max(.001,length(radial));
    float arc=pow(max(0.,dot(bend,vec2(-.783,-.622))),3.);
    float vaneLight=max(0.,dot(N,normalize(vec3(-.812,-.552,.41))));
    float lamps=.48+.52*focal;
    float ring=gauss(r-.673,.019)+.37*gauss(r-.738,.013);
    float axis=gauss(r-.205,.022)+.26*gauss(r-.128,.009);
    float blade=smoothstep(.211,.291,r)*(1.-smoothstep(.538,.648,r));
    float litFace=(.15+.85*arc)*vaneLight;
    c*=.284+.14*rim+.54*litFace+.167*smoothstep(.62,.77,r);
    c+=mix(amber,bronze,.18)*axis*lamps*(.48+.29*temperature);
    c+=bronze*ring*(.186+.84*arc)*lamps;
    c+=bone*blade*litFace*(.217+.39*rim)*lamps;
    // A pair of unequal ceramic witness marks is physically fixed to the
    // spinning part. A gap and a single opposing amber tip break rotational
    // symmetry against the immobile housing even on a moving camera.
    float hero=smoothstep(15774.,15827.,F)*(1.-smoothstep(15946.,15986.,F));
    vec2 cap=obj.xy/max(r,.0001);
    float phase=seed*5.97-1.05;
    float keyway=dot(cap,vec2(cos(phase),sin(phase)));
    float wide=smoothstep(.944,.984,keyway);
    float tip=smoothstep(.963,.989,-keyway);
    float rail=gauss(r-.539,.015)+.56*gauss(r-.455,.012);
    float shaft=gauss(r-.158,.024)+.77*gauss(r-.099,.013);
    float stripe=wide*(.84*blade+rail+.82*shaft);
    float shortMark=tip*(rail+.31*blade);
    hero*=smoothstep(.44,.64,obj.z);
    c+=turning*hero*(bone*stripe*(.422+.157*arc)+amber*shortMark*.342);
    c+=turning*hero*bronze*blade*max(0.,vaneLight)*.135;

 }
 if(kind==5||kind==10||kind==32||kind==16){
    float a=gauss(site.y+11.79,.65)+gauss(site.y+13.89,.49)+gauss(site.y+15.96,.71);
    float b=gauss(site.y+11.22,.46)+gauss(site.y+12.88,.71)+gauss(site.y+15.42,.46);
    float bay=mix(b,a,smoothstep(-.5,.5,site.x));
    float pool=gauss(h-23.77,.32)+.76*gauss(h-24.91,.511);
    float top=gauss(h-25.037,.53)*gauss(abs(site.x)-1.86,1.18);
    c+=mix(bronze,bone,.57)*bay*(pool*.35+top*.47)*(.33+.56*rim);
 }
 if(kind>=26&&kind<=30){
    float zones=hash(floor((site.xy+vec2(2.4,3.61))*.057));
    float side=gauss(dir.z-.203,.058)*gauss(dir.x+.436,.167);
    float yard=smoothstep(63.,78.,radius);
    float attenuation=mix(.52,.92,zones)*(.84+.24*seed);
    c*=mix(.74,mix(.72,attenuation,yard),rise);
    c+=bronze*(.12*rim+.22*side)*(.54+.46*seed);
    if(kind==30)c+=bronze*rim*(.27+.67*key);
    // Each side of the canal has its own pools of light. Alternate occupied
    // levels with unlit ones and keep lit windows at a stable projected width.
    float quay=smoothstep(64.,72.,max(abs(site.x),abs(site.y)*.75));
    float wall=1.-smoothstep(.28,.78,abs(N.z));
    float aisle=abs(N.x)>.69?site.y:site.x;
    float level=h*.823;
    float freckle=hash(floor(vec2(aisle*.91,level))+floor(seed*13.));
    float workday=smoothstep(.5,.61,freckle);
    float width=clamp(.43*fwidth(level),.06,.21);
    float sill=gauss(fract(level)-.63,width)*.091/width;
    float panel=smoothstep(.013,.11,abs(fract(aisle*.91)-.5));
    float bay=sill*panel*workday*smoothstep(1.3,3.2,h);
    float skylight=clamp(dot(N,vec3(.61,-.67,.34)),0.,1.);
    float wash=gauss(site.x+.16*site.y+88.,10.)+gauss(site.x+.32*site.y-82.,11.);
    float strike=gauss(h-10.4,6.2)+.67*gauss(h-23.,3.2);
    float line=step(.59,seed)*gauss(obj.z-.885,.025);
    vec3 sunlit=mix(bronze,bone,.34+.39*seed);
    c+=quay*sunlit*(.144+.48*wash)*(.11+.89*skylight)*(.43+.57*strike);
    c+=quay*wall*(sunlit*bay*(.76+.84*zones)+bronze*line*.73);
    if(kind==28||kind==29){
        float flank=gauss(dot(N,vec3(.413,-.893,.173))-.891,.079);
        c+=quay*sunlit*(.32*flank+.119*rim+.25*gauss(obj.z-.88,.012));
    }
 }
 // A separate bank of sodium lamps in the transfer yards gives the
 // raised deck and stacks a clean silhouette below the distant foothills.
 if(site.y< -84. && (kind==16||kind==17||kind>=26||kind==8)){
    float yards=smoothstep(84.,98.,-site.y)*(1.-smoothstep(147.,188.,-site.y));
    float road=gauss(site.y+96.7-6.32*sin(site.x*.046)-.116*site.x,2.4);
    float floors=gauss(fract(h*.68)-.5,.046);
    float lamp=step(.6,hash(floor(vec2(site.x*1.41,h*.68))));
    float bay=gauss(fract(site.x*.11)-.5,.19)*(.27+lamp*.73);
    c+=yards*bronze*(.099+.173*rim+.081*fill+.127*sky);
    c+=yards*bone*(.367*floors*bay+.231*road*sky);
    c+=yards*amber*road*(.26+.71*pulse(.016*site.x,.32,.043))*gauss(h-6.1,1.13);
 }
 if(kind==8||kind==28||kind==16){
    float work=gauss(site.y+35.,3.14)*gauss(abs(site.x)-3.67,.96)*gauss(h-11.33,1.05);
    c+=work*(bone*(.114+.342*rim)+bronze*(.142+.34*key));
 }
 if(kind==2||kind==3||kind==4||kind==5||kind==8||kind==9){
    float side=gauss(site.x+17.,32.)*smoothstep(3.,21.,h);
    float focus=1.-.52*spill;
    c*=mix(mix(.92+.64*side,.86,hillside),focus,closeUp);
    // Tiny warm work lights in groups on the outward side of the buildings.
    float depots=hash(floor(site.xy*.122));
    float beacons=step(.916,depots)*step(.7,seed)*gauss(obj.z-.874,.113);
    c+=bronze*.68*beacons*hillside;
    float harbour=gauss(obj.z-.73,.049)*smoothstep(.62,.91,seed)*hillside;
    c+=mix(bronze,bone,depots)*harbour*(.172+.79*depots);
 }
 if(kind==16)c*=1.-.32*step(.12,paint.y)*(1.-rise)-.31*street;
 if(kind!=18&&kind<26)c*=1.-rise*.09*street;
 if(kind!=18&&kind!=25&&kind!=7&&kind!=13){
    float width=gauss(axisDist,1.3)+.44*gauss(axisDist,3.9);
    float band=(.38+.51*key+.37*rim)*width*(.79+.35*shadow);
    c+=crane*band*(1.-hillside)*mix(amber,bronze,surge)*(.17+.46*surge);
 }
 float trans=exp(-z*(.003+.0056*exp(-h*.077))*(1.-.78*rise));
 vec3 air=vec3(.093,.079,.066)+.081*bronze*max(dot(-V,L),0.);
 air=mix(air,vec3(.201,.174,.146)+.181*bronze*max(dot(-V,L),0.),rise);
 c=mix(air,c,trans);
 velocity=.5*(drift.xy/max(drift.w,.00001)+1.)-gl_FragCoord.xy/raster;
 light=vec4(c,z);
}
