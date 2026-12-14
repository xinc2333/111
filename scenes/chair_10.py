"""Articulated miniature, in metres. Each instance sweeps a superellipse about a bone."""
import math
from math import sin,cos,pi
import numpy as np
if __package__:
    import moderngl as gl
    from .reels import code
def r(a,b,x):
    f=min(1.,max(0.,(x-a)/(b-a)))
    return f*f*(3-2*f)
skin=(.74,.439,.268)
hair=(.059,.043,.046)
ebony=(.062,.065,.078)
fabric=(.083,.119,.162)
cream=(.82,.828,.818)
metal=(.339,.377,.388)
tie=(.6,.076,.029)
def rotate(p,angle):
    x,y,z=p;return (x*cos(angle)-y*sin(angle),x*sin(angle)+y*cos(angle),z)
def add(a,b):return tuple(x+y for x,y in zip(a,b))
def mid(a,b):return tuple((x+y)*.5 for x,y in zip(a,b))
def delta(a,b):return tuple(x-y for x,y in zip(a,b))
def pose(s,empty=False,portrait=False,cushion=None):
    coat=(.137,.167,.237) if portrait else cream
    silk=(.063,.089,.172) if portrait else tie
    # The rolling base coasts after the body hits the seat. The back, head and
    # forearms decelerate at different times and settle with underdamped motion.
    u=max(0.,s-160.335)
    hit=r(.075,.768,u)
    roll=r(.295,1.637,u)
    inert=math.exp(-max(0.,u-.669)*4.6)*sin((u-.669)*14.)*r(.606,.695,u)
    swing=-.25+.801*hit+.077*inert
    back=.108+.52*hit+.048*inert
    trail=r(.17,1.232,u)
    bank=.144*r(.352,.703,u)-.107*r(.7,1.39,u)
    center=.392*(1.-roll)
    shapes=[]
    def piece(p,scale,c,angle=0.,m=.85,kind=0,rotY=0.,rotX=0.,taper=0):
        shapes.append((*add(p,(center,0,0)),*scale,*c,angle,rotY,rotX,m,kind,taper))
    def rod(a,b,radius,c,thickness=None,m=.64,kind=0,over=.44,taper=0):
        x,y,z=delta(b,a)
        span=math.sqrt(x*x+y*y+z*z)
        piece(mid(a,b),(radius,span*.5+over*radius,thickness or radius),c,math.atan2(-x,y),m,kind,0.,math.atan2(z,math.hypot(x,y)),taper)
    def box(p,size,col,angle=0.,m=.26,kind=0):
        piece(p,size,col,angle,m,kind)
    # Five casters, tread, brushed metal spokes and hydraulic column.
    for j in range(5):
        a=j*pi*.4+.87+.46*roll
        px=.317*cos(a);pz=.317*sin(a)
        rod((0,.161,0),(px,.09,pz),.022,metal,.029,.46,2)
        piece((px,.071,pz),(.024,.032,.019),ebony)
        for side in [-1,1]:
            piece((px-.011,.036,pz+side*.017),(.036,.036,.013),ebony,0.,.77,0,.23+.32*roll)
            piece((px-.011,.036,pz+side*.031),(.018,.018,.004),metal,0.,.74,2,.23+.32*roll)
    for y,rad,dy,col in [(.207,.047,.102,ebony),(.312,.032,.096,metal),(.393,.073,.051,ebony)]:
        piece((0,y,0),(rad,dy,rad),col,0.,.32,2)
    box((-.018,.426,0),(.216,.041,.216),ebony,.046)
    box((-.015,.476,0),(.251,.052,.249),(.122,.124,.123),.073,.43,3)
    def rear(x,y,z):return add((-.178,.493,0),rotate((x,y,z),back))
    if cushion is not None:back=cushion
    box(rear(-.11,.29,0),(.041,.349,.214),ebony,back,.29)
    box(rear(-.066,.286,0),(.044,.309,.205),(.105,.114,.137),back,.47,3)
    for j in range(9):
        box(rear(-.022,.043+j*.057,0),(.002,.0011,.156),ebony,back)
    # Piped leather, with independent bolsters on both sides of the back.
    for sign in (-1,1):
        box(rear(-.037,.302,.174*sign),(.035,.279,.038),(.098,.076,.061),back,.56,3)
        box(rear(-.016,.302,.149*sign),(.0022,.236,.0023),(.22,.163,.113),back,.51,3)
        box((-.018,.495,sign*.244),(.215,.0023,.0032),(.237,.17,.102),.073,.48,3)
        box(rear(-.062,.658,.161*sign),(.032,.054,.0025),(.13,.096,.081),back-.12,.56,3)
    box(rear(-.058,.651,0),(.049,.082,.17),(.093,.091,.108),back-.12,.54,3)
    for sign in [-1,1]:
        z=sign*.24
        rod((-.078,.435,z*.86),(-.063,.656,z),.018,metal,kind=2)
        box((-.012,.681,z),(.161,.016,.035),ebony,.04)
    if empty:return shapes
    seat=(-.036-.039*hit,.589-.016*hit-.011*inert,0)
    def body(x,y,z):return add(seat,rotate((x,y,z),swing))
    # Loose shirt over a tucked waistband.
    piece(body(0,.231,0),(.124,.264,.197),coat,swing,.75,3,taper=.104)
    piece(body(.008,.083,0),(.126,.102,.16),coat,swing,.7,3)
    for j in range(4):
        piece(body(.007,.05+.023*j,0),(.119+.011*sin(4.3*j),.023,.153),coat,swing+.078*cos(j),.78,3)
    piece(seat,(.139,.105,.183),fabric,0,.74,3)
    piece(body(0,.014,0),(.132,.025,.17),ebony,swing,.47)
    box(body(.133,.014,0),(.006,.023,.04),metal,swing)
    # Shoes remain planted while the chair rolls away.
    for sign in [-1,1]:
        z=sign*.104
        foot=(.417+.138*roll+.082*sign,.093,sign*.173)
        hip=add(seat,(.017,.001,z))
        knee=(.365-.041*hit+.027*sign,.532-.028*hit-.034*sign,sign*.126)
        rod(hip,knee,.091,fabric,.086,.663,3,.74,-.177)
        rod(knee,foot,.069,fabric,.071,.71,3,.835,-.243)
        piece(knee,(.072,.066,.069),fabric,0,.77,3)
        for j in range(3):
            p=add(knee,(.005*j,-.054-j*.03,0))
            piece(p,(.066,.012,.071),fabric,-.35+.23*j,.84,3)
        shoe=add(foot,(.067,-.035,0))
        piece(shoe,(.136,.051,.062),ebony,-.138,.603)
        piece(add(shoe,(.006,-.036,0)),(.143,.014,.062),(.284,.258,.222),0,.415)
        for j in range(4):box(add(shoe,(.014+j*.015,.044-.004*j,0)),(.004,.003,.041),(.444,.39,.34),-.3)
        # rolled sleeves, forearm and individually curled fingers
        shoulder=body(0,.398,sign*.184)
        drop=r(.064+.155*(sign>0),.99,u)
        flail=sin(pi*drop)
        elbow=add((.144*(1.-drop)-.111*drop,.735-.068*drop+.143*flail,sign*(.248+.061*drop)),(.048*sign,0,0))
        wrist=(.49*(1.-drop)+.075*drop+.029*sign,.769-.302*drop+.332*flail+.024*inert,sign*(.154+.186*drop+.101*flail))
        rod(shoulder,elbow,.081,coat,.076,.761,3,.79,-.108)
        piece(shoulder,(.077,.079,.074),coat,swing,.8,3)
        rod(elbow,wrist,.048,skin,.046,.86,1,.67,-.287)
        if portrait:
            cuff=tuple(q*.13+w*.87 for q,w in zip(elbow,wrist))
            rod(cuff,wrist,.049,cream,.047,.52,3,.16,-.03)
            rod(elbow,cuff,.066,coat,.064,.62,3,.43,-.176)
        a=tuple(q*.709+w*.291 for q,w in zip(elbow,wrist))
        if not portrait:rod(elbow,a,.071,cream,.062,.493,3,.78,.037)
        if not portrait:rod(a,mid(elbow,a),.073,(.756,.742,.712),.062,.451,3)
        rot=-1.29*drop-.19+.092*inert
        def palm(x,y,z):return add(wrist,rotate((x,y,z),rot))
        piece(palm(.042,0,0),(.062,.024,.043),skin,rot,.815,1)
        rod(palm(.029,.007,-sign*.031),palm(.082,-.017,-sign*.063),.013,skin,kind=1)
        for j in range(4):
            z1=-.027+.018*j
            extra=.016*sin(j*1.15)
            rod(palm(.076,0,z1),palm(.125+extra,-.023,z1*1.37),.0095,skin,kind=1)
            rod(palm(.125+extra,-.023,z1*1.37),palm(.132+extra,-.041,z1*1.37),.008,skin,kind=1)
    # Knotted silk tie lifting in the draught
    for sign in [-1,1]:
        piece(body(.064,.444,sign*.062),(.067,.043,.061),cream,swing-.233,.38,3)
        if portrait:
            rod(body(.133,.221,sign*.018),body(.095,.438,sign*.116),.02,(.204,.238,.321),.04,.43,3,.17,.22)
            rod(body(.145,.21,sign*.005),body(.114,.403,sign*.051),.015,cream,.037,.48,3,.63,.29)
    tie0=body(.139 if portrait else .109,.401,0)
    tie1=body((.17 if portrait else .14)+.176*bank,.262,.011)
    tie2=body(.139+.61*bank,.087+.402*bank,-.036)
    piece(tie0,(.027,.032,.035),silk,swing,.57)
    rod(tie0,tie1,.012,silk,.021,.37,3,.42,.33)
    rod(tie1,tie2,.008,silk,.04,.32,4 if portrait else 3,.5,.31)
    # Head pivots about the neck, independent of the spring in the backrest.
    neck=body(.007,.454,0)
    nod=swing+.44*r(.18,.972,u)-.251*r(1.,1.57,u)+.07*inert-.218*(1.-hit)
    skull=add(body(.013,.474,0),rotate((.031,.123,0),nod))
    def face(x,y,z):return add(skull,rotate((x,y,z),nod))
    rod(neck,face(-.028,-.034,0),.059,skin,kind=1)
    if portrait:
        piece(face(.016,.02,0),(.172,.175,.096),skin,nod*.656-.12,.81,5)
        return shapes
    piece(skull,(.113,.142,.102),skin,nod,.95,1)
    piece(face(.044,-.055,0),(.079,.087,.084),skin,nod-.128,.782,1)
    piece(face(.116,-.019,0),(.022,.033,.02),skin,nod+.34,.75,1)
    piece(face(.119,-.067,0),(.007,.01,.032),(.153,.052,.04),nod,.84)
    piece(face(-.041,.046,0),(.114,.122,.119),hair,nod,.93)
    # Combed and windswept locks
    for j in range(45):
        a=j*2.39996
        x=.087*cos(a)-.027;z=.087*sin(a)
        y=.096+.029*sin(j*13.322)+.031*cos(a)
        piece(face(x,y,z),(.054+.021*sin(j),.048,.043),hair,nod+.23*sin(a*3)+.16,.861)
        rod(face(x,y+.019,z),face(x-.079-.06*bank,y+.034+.031*sin(j*43)+.23*bank,z+.011),.017,hair,m=.93,taper=-.67)
    for sign in [-1,1]:
        piece(face(-.019,-.009,sign*.09),(.026,.043,.018),skin,nod,.9,1)
        piece(face(-.021,-.008,sign*.105),(.012,.024,.005),(.411,.198,.119),nod,.9,1)
        piece(face(.104,.013,sign*.046),(.008,.007,.017),hair,nod,.9)
        rod(face(.096,.045,sign*.029),face(.087,.052,sign*.071),.006,hair)
        # temple and rim, thin enough to catch the backlight
        rod(face(-.026,.022,sign*.095),face(.132,.023,sign*.091),.004,metal,kind=2)
        for j in range(16):
            def rim(k):return face(.126+.006*cos(k),.014+.042*cos(k),sign*(.051+.044*sin(k)))
            rod(rim(pi*j/8),rim(pi*(j+1)/8),.0035,metal,kind=2)
    rod(face(.127,.014,-.013),face(.127,.014,.013),.004,metal,kind=2)
    return shapes

class Actor:
    def __init__(self,a,portrait=False):
        c=a.ctx
        self.a=a
        tex=c.texture((a.w,a.h),4,dtype='f2')
        tex.repeat_x=tex.repeat_y=False
        self.tex=tex
        self.buf=c.framebuffer([tex],c.depth_renderbuffer((a.w,a.h)))
        self.inst=c.buffer(reserve=512*15*4,dynamic=True)
        pr=c.program(vertex_shader=code('seat.vert'),fragment_shader=code('seat.frag'))
        self.v=c.vertex_array(pr,[(self.inst,'3f 3f 3f 3f 3f/i','at','radius','albedo','euler','param')])
        self.portrait=portrait
        pr['portraitRig']=portrait
        pr['faceMap']=12
        if portrait:
            from PIL import Image
            with Image.open('assets/edition/head.png') as im:
                self.head=c.texture(im.size,4,im.convert('RGBA').tobytes())
            self.head.build_mipmaps()
            self.head.repeat_x=self.head.repeat_y=False
        self.prev=None
    def draw(self,s,empty=False):
        a=self.a
        c=a.ctx
        self.buf.use();self.buf.clear()
        if self.portrait:self.head.use(12)
        arr=np.array(pose(s,empty,self.portrait),np.float32)
        self.inst.write(arr.tobytes())
        self.v.program['seconds']=s
        self.v.program['offset']=a.aa
        c.enable(gl.DEPTH_TEST)
        self.v.render(vertices=20*14*6,instances=len(arr))
        c.disable(gl.DEPTH_TEST)
        a.f0.use()
        self.tex.use(6)
