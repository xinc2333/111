in vec3 site,face;
in vec4 tag;
out vec4 frag;
uniform sampler2D shadowTex;
float sunlit(vec3 p,vec3 n){
    vec3 v=.5+.5*lightSpace(p+n*.011);
    if(max(abs(v.x-.5),abs(v.y-.5))>.497)return .868;
    float k=0.;
    for(int j=-2;j<=2;j++)for(int i=-2;i<=2;i++){
        float b=texture(shadowTex,v.xy+vec2(i,j)/vec2(textureSize(shadowTex,0))).r;
        k+=smoothstep(-.000154,.000096,b-v.z+.00011);
    }
    return k/25.;
}
// Surface gradient on the projected mesh. The world-space relief is tied to
// the rock, so a turn of the camera cannot drag the weathering with it.
vec3 relief(vec3 normal,vec3 p,float h){
    vec3 u=dFdx(p),v=dFdy(p);
    vec3 a=cross(v,normal),b=cross(normal,u);
    float det=dot(u,a);
    vec3 gradient=sign(det)*(dFdx(h)*a+dFdy(h)*b);
    return normalize(max(abs(det),1.e-12)*normal-gradient);
}
void main(){
    vec3 v=site-eye;
    float d=length(v);
    vec3 rd=v/d;
    vec3 n=normalize(face+vec3(.0000001));
    vec3 flatN=normalize(cross(dFdx(site),dFdy(site)));
    int type=int(tag.x+.5);
    vec2 uv=tag.zw;
    float seed=tag.y;
    if(type==5)n=flatN;
    if(type==6)n=normalize(mix(n*sign(dot(n,flatN)),flatN,.35));
    if(dot(n,rd)>0.)n=-n;
    vec2 local=vec2(site.x+.435*site.z+site.y*.15,site.z+site.y*1.78-.272*site.x);
    vec2 grain=local*5.6;
    float crack=turbulence(grain*.546);
    float pepper=noise2(grain*28.);
    float grit=turbulence(grain*4.)*.72+.28*pepper;
    float wear=crack*.57+grit*.43;
    float vein=shine(turbulence(.652*grain+crack)-.366,.013);
    vec3 marble=mix(vec3(.443,.34,.253),vec3(.972,.859,.673),satur(1.76*wear-.23))*(.897+.181*seed);
    marble*=.894+.23*grit-.122*vein;
    float edge=min(min(uv.x,1.-uv.x),min(uv.y,1.-uv.y));
    float spec=.078;
    float micro=grit-.5;
    vec2 localBase=vec2(abs(site.x)-2.34,mod(site.z+6.34,4.68)-2.34);
    float foot=max(abs(localBase.x),abs(localBase.y))-.664;
    float radial=length(localBase);
    float nearBase=1.-smoothstep(.31,.63,site.y);
    if(type==0){
        marble*=.884+.136*smoothstep(.0,.041,edge);
        marble+=.078*shine(edge-.019,.005);
        marble*=.84+.16*smoothstep(.15,.89,site.y);
        float seam=shine(site.y-.058,.011)+shine(site.y-.199,.017)+shine(site.y-.326,.012)+shine(site.y-.446,.022);
        marble*=1.-.52*seam*nearBase;
        marble*=.94+.12*crack+.08*grit;
        n=relief(n,site,.0014*grit+.00061*vein+.0012*crack);
    }
    if(type==1||type==2){
        marble*=type==1?.794:.549;
        marble*=.58+.42*smoothstep(.0,.017,edge);
        marble+=.156*shine(edge-.018,.005);
        float water=smoothstep(.38,.55,crack-.065*grit+.054);
        marble*=1.-.41*water;
        spec=.179+water*.538;
        float rail=abs(site.x);
        float pattern=abs(fract(site.z*3.)-.5)+abs(rail-1.582)*3.;
        marble=mix(marble,hot*.91,shine(pattern-.321,.044)*.73);
        micro*=.32+.49*(1.-water);
    }
    if(type==3){
        float groove=.91+.09*sin(site.y*315.);
        marble=mix(vec3(.313,.148,.061),vec3(1.,.747,.314),wear)*groove;
        marble*=1.-.6*nearBase*shine(radial-.533,.057);
        spec=.435+.109*grit;
    }
    if(type==5){
        float motif=abs(uv.x-.5)+abs(uv.y-.454)*2.81;
        float curl=abs(fract(uv.y*19.)-.5);
        float hem=min(min(uv.x,1.-uv.x),min(uv.y,1.-uv.y)*3.8);
        float embroider=max(max(shine(hem-.053,.008),shine(hem-.029,.004)),max(shine(motif-.29,.012),shine(motif-.162,.017)));
        embroider=max(embroider,shine(abs(uv.x-.5)+curl*.178-.437,.009));
        vec2 weave=uv*vec2(177.,683.);
        vec2 f=sin(2.*pi*weave)*(1.-smoothstep(vec2(.17),vec2(.53),fwidth(weave)));
        float thread=.5+.5*(f.x*f.y);
        float rib=shine(hem-.011,.007);
        float stitch=.5+.5*sin(uv.y*823.+uv.x*217.);
        embroider=max(embroider,(.63+.37*stitch)*rib);
        marble=mix(vec3(.599,.128,.055)*(.84+.29*grit),vec3(1.09,.781,.342),embroider);
        marble*=.8+.26*thread+.081*stitch*rib;
        marble*=.59+.41*smoothstep(.0,.017,hem)+.32*rib;
        spec=.051+.21*embroider;
    }
    if(type==1){
        vec2 tile=site.xz-vec2(0.,9.954);
        float rad=length(tile);
        float ang=atan(tile.y,tile.x);
        float star=abs(sin(ang*4.))*.718;
        float etch=shine(rad-1.044,.009)+shine(rad-.983,.021)+shine(rad-.383,.023)+shine(rad-.091,.029);
        etch+=shine(rad-.88+star,.014);
        etch+=shine(rad-.713,.105)*pow(.5+.5*cos(32.*ang),13.);
        marble=mix(marble,vec3(1.,.694,.28),satur(etch)*(.82+.163*grit));
        spec+=etch*.28;
    }
    if(type==6){
        marble=mix(vec3(.186,.176,.181),vec3(.513,.363,.263),crack);
        marble*=.652+.453*grit+.158*noise2(vec2(site.y*7.,site.x+site.z));
        marble=mix(marble,vec3(.149,.201,.096)*(.58+grit),smoothstep(.29,.75,n.y+.312*(wear-.4)));
        float coast=site.y+1.46-.156*sin(.622*site.z-clockS*1.43)-.195*(grit-.439);
        if(coast<.0)discard;
        vec2 axes=vec2(site.x*.391+site.z*.567,site.y)+seed;
        float fold=turbulence(axes*.73);
        float bed=site.y*.92+.13*site.z-.078*site.x+.172*fold;
        float shelf=turbulence(vec2(axes.x*1.94,bed*6.6+.31*crack));
        float strata=.5-abs(fract(bed*2.14+.17*shelf)-.5);
        float cut=shine(strata,.024+.046*grit);
        float fissure=shine(turbulence(axes*vec2(3.7,.583)+shelf*.21)-.567,.036);
        marble*=.51+grit*.33+.59*shelf;
        marble*=1.-.32*cut-.35*fissure-.2*(1.-fold);
        marble+=vec3(.113,.089,.052)*shine(strata-.079,.026)*(.28+grit);
        n=relief(n,site,.033*shelf-.018*cut-.023*fissure+.058*fold+.007*grit);
        marble+=vec3(.536,.653,.679)*shine(coast,.169+.221*crack);
        marble=mix(marble,vec3(.172,.276,.088)*(.573+.735*grit),smoothstep(.58,.717,shelf)*smoothstep(1.51,6.37,site.y));
    }
    if(type==7){
        marble=mix(vec3(.121,.197,.066),vec3(.659,.708,.179),seed*seed);
        marble*=.82+.391*uv.y+.34*shine(uv.x-.5,.064);
    }
    n=normalize(n+micro*vec3(.197,-.141,.139));
    float light=sunlit(site,n);
    float ndl=max(0.,dot(n,sun));
    float up=n.y*.5+.5;
    vec3 ref=reflect(rd,n);
    vec3 sky=mix(vec3(.119,.079,.044),vec3(.417,.546,.719),up);
    float ao=.48+.52*smoothstep(.0,.53,site.y+.018);
    if(type==1||type==2)ao=1.-.64*shine(max(foot,.0),.245)-.31*shine(foot,.044);
    if(type==0)ao*=1.-.59*shine(site.y,.046)-.29*shine(site.y-.305,.026);
    if(type==6)ao=1.;
    float outside=smoothstep(11.,15.,site.z);
    float sunRef=max(0.,dot(ref,sun));
    vec3 c=marble*(sky*(.653+.392*outside)*ao+vec3(.131,.051,.017)*ao+hot*ndl*light*.901);
    c+=light*spec*(gleam*(.51*pow(sunRef,29.)+2.83*pow(sunRef,261.))+.081*up);
    if(type==5||type==7)c+=marble*hot*light*(.312+.366*abs(dot(n,sun)));
    if(type==5)c+=marble*gleam*.222*pow(1.-abs(dot(n,rd)),3.);
    if(type==3)c+=hot*(.063+.122*up);
    if(type==8){
        vec2 petal=(uv-.5)*vec2(3.52,2.09);
        petal.x+=.23*sin(3.7*petal.y+seed);
        float outline=dot(petal,petal);
        if(outline>smoothstep(.37,1.93,d))discard;
        c=mix(vec3(.915,.253,.089),gleam,seed)*(.679+.531*uv.x);
    }
    c=aerial(rd,d,c);
    if(type==6)c+=.067*hot*shine(site.y-.86,2.78);
    if(type==0||type==1||type==2||type==5){
        vec3 k=(site-eye)*.08333;
        vec3 rayPoint=eye+hash2(gl_FragCoord.xy)*k;
        float fog=0.;
        for(int i=0;i<12;i++){
            vec3 q=lightSpace(rayPoint)*.5+.5;
            fog+=step(q.z,texture(shadowTex,q.xy).x);
            rayPoint+=k;
        }
        c+=vec3(1.,.632,.311)*fog*.00231*min(d,13.)*pow(max(dot(rd,sun),.01),6.);
    }
    frag=vec4(grade(c),1.);
}
