"""Five separate articulated miniature costumes built around the existing footprint rig."""
from types import FunctionType
from math import sin,cos,pi,sqrt
import numpy as np
from scenes.reels import Reel,code,ease,P,GOLD,EM,vec
from scenes.diorama import grade,paint
from tools.compositing.middle import camera as old, village
from .screen import slack,snap,workspace_glsl,cadence,workspace_plate

class Streets(village.Street):
    def globe(self,x,y,z,w,h,c,n=9,m=5,k=0):
        if k==1 and n==5 and m==3 and y>2.5:
            if z<2.2:z+=.111
            c=grade(c,.673+.076*sin(17.*x))
            w*=.858
            h*=.84
            n,m=18,9
        return super().globe(x,y,z,w,h,c,n,m,k)

    def roof(self,w,d,y,h,c):
        # Slating runs underneath the gable trim. Its inclined edges are
        # continuous, even where the staggered tile courses end at the verge.
        close=w>6.
        for s in (-1,1):
            z=s*d*.5
            def pitch(x,u,b=0):return (x,y+h*u+b,z*(1-u))
            def board(x0,x1,u0,u1,b,col,kind=22):
                p=[pitch(x0,u0,b),pitch(x1,u0,b),pitch(x1,u1,b),pitch(x0,u1,b)]
                self.panel(p if s>0 else p[::-1],col,kind)
            board(-.5*w,.5*w,0.,1.,0.,c,21)
            self.box(0,y-.056,z,w+.069,.113,.112,'422416',22)
            self.box(0,y-.022,z+.057*s,w+.075,.021,.017,'925333',22)
            for hand in (-1,1):
                x=.5*w*hand
                self.panel([pitch(x,0,-.109),pitch(x,1,-.109),pitch(x,1,.036),pitch(x,0,.036)],'40261a',22)
                board(x-.072,x+.014,.0,1.,.037,'793f24')
                board(x-.022,x+.022,.0,1.,.045,'a5683b')
                trim=x-hand*.11
                board(trim-.021,trim+.022,0.,1.,.008,'341f18')
                if close:
                    for i in range(11):
                        u=(i+.29)/11
                        board(x-.012,x+.014,u,u+.012,.049,'523123')
            # Overlapping semi-cylindrical terracotta caps cast their own
            # thin contact shadow on the tile below.
            board(-w*.498,w*.498,.908,1.,.012,grade(c,.72))
            x=s*(w*.5-.2)
            self.panel([(x,y,-d/2),(x,y,d/2),(x,y+h,0)],'806143')
        pieces=17 if close else 9
        for k in range(pieces):
            x0=(k/pieces-.5)*w-.011
            x1=x0+w/pieces+.013
            def cap(x,a,r):return (x,y+h-.032+r*cos(a),r*sin(a))
            for i in range(10):
                u=pi*(i/10-.5)
                v=u+pi/10
                self.panel([cap(x0,u,.122),cap(x1,u,.111),cap(x1,v,.111),cap(x0,v,.122)],
                   grade(c,.93+.33*cos(u)+.041*sin(k*3.1)),22)
                self.panel([cap(x0,u,.105),cap(x0,u,.122),cap(x0,v,.122),cap(x0,v,.105)],'402717',22)
        self.box(.3*w,y+h,.08*d,.411,1.29,.536,'693c2b',2)
        self.box(.3*w,y+h+.642,.08*d,.502,.128,.622,'b89679')
    def tree(self,x,z,h):
        world=self.xyz(x,0,z)
        if abs(world[0])>7.0 or world[2]<-3. or world[2]>10.:
            return super().tree(x,z,h)
        self.rng.choice(range(6)) # keep the neighbouring roofs on the same stock
        self.cone(x,0,z,.087,h*.87,.029,'593323',18)
        self.horizontal(x,.075,z,h*.91,h*.83,'1b191b',6)
        hue='514631' if x>0. else '524932'
        # Branches droop around a tapering crown. Each needle fan is split at
        # its spine so it picks up the street lamps on just one half.
        for row in range(16):
            y=.33+row*.044
            count=14-int(row*.4)
            for b in range(count):
                az=2*pi*b/count+row*2.37+x
                r=(1.012-y)**.78*(.326+.044*cos(b*2.463+row))
                lift=.038*cos(2.41*row-.889*b)
                ca,sa=cos(az),sin(az)
                def needle(u,v,e):
                    rise=lift*u-.161*u+.069*u*u+.007*sin(b*.664+u*3.11)
                    return (x+(u*sa+v*ca)*r*h,(y+e+rise)*h,z+(u*ca-v*sa)*r*h)
                brightness=.73+.137*cos(b+x*row*17.)+.021*row
                for k in range(8):
                    u=k*.118
                    spread=.29*(1.-.81*u)
                    for sign in (-1,1):
                        c=grade(hue,brightness*(.92+sign*.17+.18*sin(k*2.411+b)))
                        p=needle(u,0,0)
                        q=needle(u+.136,0,.002)
                        tip=needle(u+.25+sign*.013,sign*spread,-.037+.017*k/8)
                        self.panel([p,q,tip] if sign==1 else [q,p,tip],c,4)
                        self.panel([p,tip,needle(u+.074,sign*spread*.68,-.036)],grade(c,.82),4)
    # Elliptic lofts, each cross-section specifies shoulder, waist or hem,
    # then an optional fore/aft offset. Place normals in curved local space.
    def loft(self,x,z,rows,c,n=20,k=15,fold=0,phase=0):
        def ring(r,j):
            y,w,d,*data=rows[r]
            a=2.*pi*j/n
            sr,cr=sin(a),cos(a)
            off=data[0] if data else 0.
            f=1+fold*(.8*cos(5.*a+y*21.+phase)+.5*sin(8.*a-y*13.1+phase))
            rgb=grade(c,.975+.025*sin(a*5.3+phase))
            pos=(x+sr*w*f,y,z+cr*d*f+off)
            below=rows[max(0,r-1)];above=rows[min(len(rows)-1,r+1)]
            dx=(above[1]-below[1])*sr
            dz=(above[2]-below[2])*cr
            dy=max(1.e-6,above[0]-below[0])
            px=sr*d;py=-(px*dx+cr*w*dz)/dy;pz=cr*w
            q=max(1e-6,sqrt(px*px+py*py+pz*pz))
            return (*pos,px/q,py/q,pz/q,*rgb,self.actor,k,j/n,y)
        a=[ring(0,j) for j in range(n+1)]
        for r in range(1,len(rows)):
            b=[ring(r,j) for j in range(n+1)]
            for j in range(n):self.data.extend((a[j],a[j+1],b[j+1],b[j+1],b[j],a[j]))
            a=b

    def walker(self,j):
        if j>=5:return super().walker(j)
        coat=('49362e','8a603d','462d26','5e4738','4d3528')[j]
        hair=('211711','38201b','291b13','4a2f21','2e1811')[j]
        scarf=('b9814a','e4d4be','933911','ca996b','c85624')[j]
        leather=('463224','4b4136','6e3f24','62462f','764122')[j]
        skin='b97f5c'
        n=42
        self.actor=100+j
        self.loft(0,0,[(.303,.077,.064),(.311,.123,.087),(.323,.137,.096),(.346,.143,.101),
            (.361,.132,.093),(.376,.135,.095),(.395,.121,.083),(.409,.125,.09),
            (.436,.119,.085),(.472,.108,.081),(.49,.109,.082),(.504,.114,.083),
            (.521,.112,.083),(.536,.119,.087),(.564,.128,.088),(.577,.122,.084),
            (.589,.127,.085),(.628,.136,.097),(.649,.141,.091),(.671,.142,.099),
            (.694,.139,.091),(.717,.121,.078),(.743,.071,.052),(.768,.043,.039)],coat,n,15,.077,j)
        for y,w,d in [(.324,.142,.098),(.514,.115,.083)]:
            self.loft(0,0,[(y-.006,w,d),(y,w+.001,d+.003),(y+.004,w,d)],grade(coat,.64),n,15,.048,j)
        self.loft(0,0,[(.716,.053,.044),(.785,.053,.046),(.8,.062,.068),(.85,.042,.036)],skin,n,18)
        self.loft(0,-.022,[(.758,.023,.032,-.04),(.772,.061,.063,-.033),
            (.793,.081,.084,-.017),(.827,.091,.094),(.867,.088,.096),
            (.902,.073,.079),(.927,.026,.043)],skin,n,18)
        for k in (-1,1):
            self.globe(.084*k,.821,-.022,.013,.022,skin,12,6,18)
            self.globe(.035*k,.827,-.11,.006,.009,'281a13',10,6,18)
        self.loft(0,-.009,[(.813,.074,.079,.012),(.845,.093,.096),(.861,.098,.107),
             (.881,.095,.105),(.907,.088,.096),(.929,.072,.083),(.948,.038,.059),(.95,.002,.006)],hair,34,16,.019,j)
        for m in range(16):
            ang=(m-7.5)*.207
            height=.024+.012*sin(j+m*1.49)
            self.loft(.083*sin(ang),.081*cos(ang)-.01,[(.807-height,.001,.004),(.822,.016,.018),
               (.853,.021,.014),(.888,.021,.018),(.924-height*.35,.006,.004)],grade(hair,.72+.323*cos(m*2.28)),9,16,.06,j)
        if j%2:
            self.loft(0,-.006,[(.841,.104,.112),(.855,.111,.113),(.867,.117,.119),
                 (.874,.109,.111),(.925,.094,.092),(.961,.057,.063),(.97,.005,.012)],scarf,34,17,.023)
            self.globe(0,.983,.002,.026,.024,'ae9a83',16,8,17)
        self.loft(0,0,[(.683,.093,.091),(.695,.119,.095),(.709,.116,.099),
             (.722,.099,.079),(.737,.113,.097),(.754,.104,.086),(.773,.084,.074)],scarf,n,17,.043)
        # A satchel with gussets, rolled lid and metal clasps, attached at the shoulders.
        if j in (1,3,4):
            self.loft(.012,.109,[(.388,.051,.019),(.394,.079,.037),(.409,.092,.045),(.429,.094,.047),(.478,.098,.05),
                 (.574,.092,.045),(.63,.083,.04),(.658,.044,.028),(.66,.011,.005)],leather,32,19,.043,j)
            self.loft(.012,.114,[(.527,.052,.025),(.536,.081,.046),(.544,.093,.051),
               (.557,.097,.055),(.571,.101,.051),(.625,.092,.047),(.658,.052,.027)],grade(leather,1.055),32,19,.016,j)
            for y,w,d in [(.546,.095,.052),(.412,.095,.043),(.557,.099,.054)]:
                self.loft(.012,.114,[(y-.004,w,d),(y,w+.002,d+.004),(y+.003,w,d)],grade(leather,.58),32,19)
            self.loft(.012,.149,[(.429,.034,.008),(.434,.053,.018),(.495,.061,.021),(.516,.051,.011)],grade(leather,.72),26,19)
            self.loft(.012,.152,[(.485,.057,.021),(.493,.063,.023),(.513,.059,.019),(.522,.039,.012)],grade(leather,1.15),26,19)
            self.globe(.013,.493,.174,.009,.009,'d7b075',12,7,11)
            self.loft(-.071,.086,[(.462,.006,.005,.027),(.473,.022,.012,.032),
                 (.531,.028,.012,.022),(.586,.024,.015,.024),(.642,.024,.028,.021),
                 (.716,.031,.021),(.739,.042,.029,-.011)],grade(scarf,.812),22,17,.089,j)
            for k in (-1,1):
                self.box(.012+k*.065,.549,.161,.013,.116,.008,'38251a',19)
                self.box(.012+k*.065,.554,.167,.021,.019,.004,'d89d50',11)
                self.box(.012+k*.065,.554,.171,.012,.009,.003,'483622',19)
                self.loft(k*.081,.071,[(.543,.015,.026,.027),(.627,.013,.013,.016),
                  (.693,.014,.009,.011),(.719,.014,.022,-.017),(.726,.012,.018,-.04)],grade(leather,.75),12,19)
        for s in (-1,1):
            # A sleeve bends out at the elbow. The hand shares its swing.
            self.actor=(400 if s<0 else 500)+j
            self.loft(s*.145,0,[(.383,.029,.028,-.022),(.396,.04,.035,-.02),
               (.447,.04,.041,-.012),(.511,.049,.046,.009),(.527,.044,.04,.011),
               (.544,.043,.052,.013),(.558,.048,.047,.012),(.597,.044,.051,.007),
               (.66,.05,.056),(.685,.047,.054),(.702,.029,.035),(.706,.003,.004)],coat,18,15,.043,j)
            self.loft(s*.145,-.02,[(.385,.038,.037),(.401,.041,.039),(.416,.039,.04)],grade(coat,.61),18,17)
            self.loft(s*.145,-.023,[(.315,.004,.004),(.329,.017,.028),(.36,.027,.035),(.391,.025,.026)],skin,16,18)
            self.actor=(200 if s<0 else 300)+j
            self.loft(.067*s,0,[(.068,.042,.042),(.106,.039,.041),(.127,.045,.043),
                 (.152,.037,.041),(.216,.043,.044,-.005),(.229,.052,.052,-.015),
                 (.252,.047,.046,-.013),(.287,.055,.054),(.355,.066,.073),(.387,.061,.069)],'2d2725',18,15,.057)
            self.loft(.067*s,-.03,[(.027,.049,.092),(.039,.052,.094),(.046,.049,.092),
               (.059,.047,.089),(.068,.044,.072),(.079,.041,.054,.022),(.105,.041,.042,.031)],'291b17',24,19)
            self.loft(.067*s,-.03,[(.028,.05,.093),(.038,.052,.095),(.041,.05,.094)],'644633',24,19)
        self.actor=0

def new_shader(file):
    src=village.village_shader(file)
    # All five guests remain opaque. The first four continue past the
    # jambs, while the last crosses the threshold before the hinges return.
    # Evaluate the same motion for the shoes and their contact shadows.
    src=src.replace('10.-8.71*u,0.);','10.-8.71*u-.746*smoothstep(54.93,55.505,t),0.);')
    src=src.replace('side*(4.54+.854*id)*(1.-smoothstep(-.11,.928,u)),',
        '''side*((4.54+.854*id)*(1.-smoothstep(-.11,.928,u))+
            1.19*smoothstep(.886,1.039,(t-52.481-id*.248)/2.26)),''')
    src=src.replace('side*1.56*(1.-smoothstep(.634,.936,u))',
         'side*(1.56*(1.-smoothstep(.634,.936,u))-1.13*smoothstep(.872,.994,u))')
    src=src.replace('p.y>1.597','p.y>.462')
    if file.endswith('.vert'):
        # Recess the cabinet and lamps behind the swinging door. Its return
        # is solid in the depth buffer from the leading edge to the brass.
        src=src.replace('vec3 p=pos;',r'''vec3 p=pos;
            if(kind==9.||kind==14.){
                p.z-=1.299;
                p.x*=1.176;
                p.y=1.37+(p.y-1.37)*1.107;
            }
            if(kind==10.&&abs(p.x)<.821&&p.z<1.626)p.z-=1.325;''')
        src=src.replace('E(53.993,54.654)*1.46','E(53.993,54.654)*(1.-E(55.394,55.641))*1.46')
        src=src.replace('float blend=1.-smoothstep(.102,.302,p.y);',
            '''float under=1.-smoothstep(1.921,2.57,foot.y);
               float bound=mix(.69,.244,under);
               delta.x=bound*tanh(delta.x/bound);
               delta.y=.387*tanh(delta.y/.387);
               float blend=1.-smoothstep(.102,.302,p.y);''')
        return src.replace('smoothstep(.102,.302,p.y)','smoothstep(.102,.355,p.y)').replace(
                'p.z+=.26*reach*(1.-smoothstep(.28,.557,p.y));',
                'p.z+=.42*reach*(1.-smoothstep(.305,.675,p.y));').replace(
                'if(p.y>.323&&p.y<.721)col*=1.24;', '''if(p.y>.323&&p.y<.721)col*=1.08;
                vec2 stride=rot(-angle)*(left.xy-right.xy);
                float lean=smoothstep(.341,.861,p.y);
                float wind=.339*stride.y*lean;
                p.xz=rot(wind)*p.xz;
                N.xz=rot(wind)*N.xz;
                p.x+=.045*stride.y*lean;
                p.z-=.042*lean;
                if(group==4.||group==5.)p.x+=sign(p.x)*.019*sin(3.14159*smoothstep(.414,.765,p.y));''')
    src=src[:src.index(' // The last part of the stride')]+src[src.index(' vec3 n=N*inversesqrt'):]
    cut=r'''
 if(mode==12){
    vec2 panel=st-.5;
    float mullion=bell(abs(panel.x)-.488,.025);
    float line=bell(panel.x+.31*panel.y-.17*n.x,.016);
    float etch=bell(fract(panel.x*6.)-.5,.057)*bell(fract(panel.y*15.)-.5,.067);
    c=c*.238+tungsten*(.106*line+.044*tooth+.158*etch+.173*mullion);
 }
 if(mode==4){
    c*=.97+.211*tooth+.137*hash(floor(st*128.));
    float crown=bell(st.y-.053,.073);
    c+=tungsten*(.017+.061*crown)*(.8+.39*n.y);
 }
 if(mode==1&&abs(p.x)>1.&&abs(p.x)<3.1&&abs(p.z-1.989)<.005){
    vec2 uv=st;
    float sg=sign(p.x);
    float strip=bell(uv.x+.24*uv.y-.622-.261*sg,.111);
    float shelf=bell(uv.y-.577,.016)+bell(uv.y-.77,.019);
    float fixture=bell(uv.x-.5,.23)*bell(uv.y-.355,.286);
    float filigree=sin(uv.x*117.+pulp.x*1.2)*.5+.5;
    float brassGlow=bell(uv.y-.309,.132)*bell(uv.x-.5,.143);
    c*=.418+.093*filigree+.376*fixture-.31*shelf;
    c+=tungsten*(.019+.043*strip+.316*brassGlow+.031*tooth);
    vec2 jar=vec2(uv.x*13.,(uv.y-.58)*5.36);
    vec2 offset=fract(jar)-.5;
    float ix=hash(floor(jar)+sg);
    float cutoff=1.-smoothstep(.0,.047,abs(offset.x)-.311+.238*step(offset.y,-.04));
    float glass=step(uv.y,.756)*step(.445,uv.y)*cutoff*step(.4-.6*ix,offset.y);
    c*=1.-.53*glass;
    c+=vec3(.805,.72,.53)*.159*bell(offset.x+.154,.03)*glass;
 }
 if(mode==21){
    vec2 tile=st*vec2(31.,11.);
    tile.x+=mod(floor(tile.y),2.)*.5;
    float variation=hash(floor(tile));
    vec2 local=fract(tile)-.5;
    float occlude=bell(local.y-.414,.113)+.434*bell(abs(local.x)-.494,.064);
    float lip=bell(local.y+.437,.047)+.412*bell(local.x+.442,.031);
    float bevel=bell(local.x-.326,.145);
    float damping=1.-smoothstep(.714,1.5,fwidth(tile.x)+fwidth(tile.y));
    c*=.734+.35*variation+.154*tooth+.088*bevel-.351*occlude*damping;
    c+=tungsten*(.061*lip+.053*bevel+.041*bell(local.y+.324,.143))*damping;
 }
 if(mode==22){
    c*=.851+.164*pulp.r+.063*tooth;
    c+=tungsten*(.042+.077*bell(st.y-.914,.079));
 }
 if(mode>=15 && mode<=19){
    float rimW=pow(max(0.,dot(n,normalize(vec3(.57,.481,-.586)))),3.8);
    vec3 held=vec3(1.,.592,.271)*rimW;
    float sideKey=max(0.,dot(n,normalize(vec3(-.492,.842,.662))));
    float sheen=pow(max(0.,dot(n,normalize(vec3(-.44,.382,.652)))),12.);
    // Tangent coordinates follow the sweater during a stride.
    float twill=sin(st.y*669.+73.*st.x)*sin(st.y*266.-368.*st.x);
    float seam=bell(fract(st.x*2.+.508)-.511,.017);
    float indent=bell(fract(st.x*2.+.51)-.492,.009);
    vec3 lux=vec3(1.,.674,.442);
    c=col*(.472+1.03*sideKey+.134*n.z)+(.094+col)*held*1.21;
    c+=lux*(.145+.36*sheen)*exp(-.67*lac);
    if(mode==15){
        float placket=bell(abs(st.x-.50)-.145,.008);
        float stitch=bell(abs(st.x-.50)-.162,.006)*(.5+.5*cos(307.*st.y));
        float elbow=sin(st.x*21.+st.y*55.)*bell(st.y-.536,.068);
        float roll=sin(st.x*6.283)*.019+sin(st.x*18.8)*.005;
        float pleat=bell(st.y-.381+roll,.009)+.6*bell(st.y-.592+roll,.013);
        c*=.891+.137*twill-.31*seam+.16*indent-.288*placket-.157*pleat+.142*elbow;
        c+=lux*.138*stitch;
        c+=lux*(.065*rimW+.028*sheen+.023*tooth);
    }
    if(mode==16){
        float locks=sin(199.*st.x+36.*st.y);
        c*=.614+.166*locks+.28*rimW;
        c+=lux*(.114+.075*locks)*sheen;
    }
    if(mode==17)c*=.888+.22*twill+.113*sin(st.x*128.);
    if(mode==18)c=c*.884+lux*.053*sheen;
    if(mode==19){
        float stitch=bell(st.y-.564,.0041)+.71*bell(st.y-.419,.0031);
        float lip=bell(st.y-.535,.011)+.64*bell(st.y-.478,.008);
        float edge=bell(abs(fract(st.x+.5)-.5)-.139,.013);
        c=c*(.725+.134*pulp.g+.143*tooth-.354*lip-.24*edge)+lux*(.141*sheen+.039*rimW);
        c+=lux*stitch*(.127+.109*cos(st.x*227.));
    }
 }
 '''
    return src.replace(' c*=.943+.073',cut+'\n c*=.943+.073')

class Evening(village.Village):
    __init__=FunctionType(village.Village.__init__.__code__,dict(vars(village),Street=Streets,village_shader=new_shader))

def jamb(src):
    # The same brass jamb and the same camera law exist in both reels.
    return src.replace('float enter=ramp(55.927,56.865,T);','float enter=snap(55.927,56.865,T);').replace(
        'float axis=mix(.838+2.54*ramp(55.407,55.918,T),1.,enter);',
        'float axis=mix(.516+2.604*snap(55.267,55.802,T),1.,enter);').replace(
        'c+=bronze*gauss(q.x,.116)*gauss(q.y,.451)*(.213*(1.-enter));',
        '''c+=bronze*gauss(q.x,.116)*gauss(q.y,.451)*(.109*(1.-enter));
        float centre=gauss(q.x,.0008);
        float reach=gauss(T-55.874,.423);
        c+=fire*reach*(.93*centre+.17*gauss(q.x,.015))*gauss(q.y,.29);
        c+=bronze*reach*(.41*gauss(q.x-.138,.002)+.41*gauss(q.x+.138,.002));''')

class Town(old.Letter):
    def town_type(self,t,f):
        self.words('斯坦福',102,137,18,51.182,t,GOLD,'grotesk',f,5.5,.279,.026)
        self.words('AI',92,268,163,51.198,t,P,'en',f,-4,.337,.081,24)
        self.words('小镇',289,266,148,51.309,t,P,'display',f,1.,.318,.056,28)
        self.text('Smallville',101,391,18,GOLD,'mono',alpha=f*ease(51.454,51.798,t),track=.22)
        self.line(238,391,281,391,GOLD,.94,f*ease(51.509,51.762,t))
        self.words('居民自发组织聚会',307,391,19,51.515,t,GOLD,'headline',f,1.2,.265,.022,10)
        # Each of the three rows is the same street of 25 windows.
        # Keep the first 12 lit for the invitations and five for the guests.
        count=np.arange(25)
        x=246.+10.2*count+4.2*(count//5)
        for n,label,y,start in [(25,'位 AI 居民',505,51.72),
                                (12,'人收到邀请',638,51.994),
                                (5,'人如约而至',773,53.159)]:
            g=snap(start,start+.315,t)
            if not g: continue
            arrival=n==5
            color=EM if arrival else P
            self.text(str(n),101,y+17*(1-g),117 if arrival else 97,color,'contrast',0,f*g,-1.1)
            self.words(label,242,y-4,20 if arrival else 18,start+.076,t,color,
                       'lead' if arrival else 'grotesk',f,1.23,.266,.027)
            level=f*g*np.clip((t-start-.082-.008*count)*10.,0.,1.)
            self.lines(vec(x,y+25),vec(x,y+34),GOLD,.91,level*.61)
            self.many(vec(x[:n],y+29.5),vec(4.4,0),vec(0,9.),color,level[:n]*.87)
            if arrival:
                self.sparks(vec(x[:n],y+29.5),29.,EM,level[:n]*.37)

    def program(self,k):
        if k=='mail' and k not in self.nodes:
            self.nodes[k]=Evening(self,Reel.program(self,k))
        return super().program(k)
    def panel_draw(self,i):
        if i<3350:return lambda a,t:slack(a,min(t,50.067),1.-snap(50.126,50.326,t)) if t<51.06 else None
        return super().panel_draw(i)
    def material(self,k):
        src=super().material(k)
        if k!='mail':return src
        src=workspace_plate(src)
        src=src.replace('float scale=.081+.26*ramp','float scale=.318+.047*ramp')
        src=src.replace('vec3 red=vec3(.783,.075,.054);',
                        'vec3 red=mix(vec3(.877,.117,.27),vec3(.783,.213,.054),ramp(50.168,51.036,T));')
        src=src.replace('ramp(50.141,50.478,T)','ramp(50.184,50.487,T)')
        src=src.replace(code('workspace.glsl').replace('vec3 render(vec2 p){','vec3 groupchat(vec2 p){'),
            workspace_glsl.replace('vec3 render(vec2 p){','vec3 groupchat(vec2 p){'))
        src=src.replace('float through=raw.a< -14.?ramp(55.364,55.787,T):ramp(55.715,55.828,T);',r'''
            float seam=gauss(p.x-.011*(1.-ramp(55.612,55.717,T)),.0019);
            float edge=ramp(55.528,55.611,T)*(1.-ramp(55.652,55.727,T));
            c+=fire*edge*(.618*seam+.081*gauss(p.x,.024))*gauss(p.y,.248);
            float through=raw.a< -14.?snap(55.27,55.775,T):snap(55.465,55.799,T);
            if(T<55.76){
                float travel=clamp((T-55.593)/.165,.0,1.);
                float reach=mix(-.063,1.036,pow(travel,1.47));
                float contact=abs(p.x-.007*(1.-travel))-.028*p.y*p.y-reach;
                float shine=sin(pi*travel);
                c*=1.-.471*gauss(contact-.064,.107)*shine;
                c+=bronze*(.226*gauss(contact-.023,.0027)+.072*gauss(contact,.043))*shine;
                through=1.-S(-.028,.042,contact);
            }
        ''')
        # Keep the brass surrounds in shot as the sealed invitation rises.
        src=src.replace('1.53*sweep','.634*sweep').replace('ramp(50.528,51.035,T)','snap(50.456,51.035,T)')
        return cadence+jamb(src)
class Doors(old.Brass):
    def title(self,t):
        from .brands import open_weights
        open_weights(self,t)

    def material(self,k):
        return cadence+jamb(super().material(k))

def choose(i):
    if i<3350:return Town
    if i<3718:return Doors
    if i<4385:
        from .brands import Gemini
        return Gemini
    from .desk import choose as rest
    return rest(i)
