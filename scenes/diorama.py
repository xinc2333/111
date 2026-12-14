"""Smallville. The buildings, footpaths, doors, agents and trees share one camera."""
import math
import numpy as np
import moderngl as gl
from random import Random
from PIL import Image,ImageDraw
from engine.core import font
from .prelude import code
pi=math.pi
sin=math.sin
cos=math.cos
# Sign conventions: Y up, +Z towards the cafe's front street. One unit is a metre.
def paint(hexcolor):
    if isinstance(hexcolor,str):
        return tuple(int(hexcolor[i:i+2],16)/255 for i in (0,2,4))
    return tuple(hexcolor)
def grade(c,v):
    return tuple(x*v for x in paint(c))
lamp=(2.62,1.39,.478)
bulb=(4.5,2.36,.855)
bronze='b97839'
iron='28252a'
wood='622e20'
cream='f4d6a7'
class Model:
    def __init__(self):
        self.data=[];self.rng=Random(407)
        self.actor=0
        self.pose(0,0,0)
    def pose(self,x,y,z,angle=0):
        self.base=x,y,z
        self.angle=angle
        self.a,self.b=cos(angle),sin(angle)
    def xyz(self,x,y,z):
        cx,cy,cz=self.base
        return (cx+x*self.a+z*self.b,y+cy,cz+z*self.a-x*self.b)
    def panel(self,pts,color,kind=0):
        p=[self.xyz(*v) for v in pts]
        a,b,c=p[:3]
        dx,dy,dz=(b[i]-a[i] for i in range(3))
        ex,ey,ez=(c[i]-a[i] for i in range(3))
        nx,ny,nz=dy*ez-dz*ey,dz*ex-dx*ez,dx*ey-dy*ex
        length=max((nx*nx+ny*ny+nz*nz)**.5,1.e-7)
        attr=(nx/length,ny/length,nz/length,*paint(color),self.actor,kind)
        for j in ((0,1,2,2,3,0) if len(pts)==4 else (0,1,2)):
            self.data.append((*p[j],*attr,*[(0,1),(1,1),(1,0),(0,0)][j]))
    def box(self,x,y,z,w,h,d,c,k=0,bottom=False):
        x0=x-w/2;x1=x+w/2;z0=z-d/2;z1=z+d/2
        y0=y-h/2;y1=y+h/2
        ring=[(x0,z1),(x1,z1),(x1,z0),(x0,z0)]
        for (u,v),(a,b) in zip(ring,ring[1:]+ring[:1]):
            self.panel([(u,y0,v),(a,y0,b),(a,y1,b),(u,y1,v)],c,k)
        self.panel([(u,y1,v) for u,v in ring],c,k)
        if bottom:self.panel([(u,y0,v) for u,v in reversed(ring)],c,k)
    def front(self,x,y,z,w,h,c,k=0):
        self.panel([(x-w/2,y-h/2,z),(x+w/2,y-h/2,z),(x+w/2,y+h/2,z),(x-w/2,y+h/2,z)],c,k)
    def horizontal(self,x,y,z,w,d,c,k=0):
        self.panel([(x-w/2,y,z+d/2),(x+w/2,y,z+d/2),(x+w/2,y,z-d/2),(x-w/2,y,z-d/2)],c,k)
    def cone(self,x,y,z,r,h,s,c,n=8,k=0):
        for j in range(n):
            a=j*pi*2/n;b=(j+1)*pi*2/n
            pts=[(x+r*sin(a),y,z+r*cos(a)),(x+r*sin(b),y,z+r*cos(b)),(x+s*sin(b),y+h,z+s*cos(b))]
            if s>1e-7:pts.append((x+s*sin(a),y+h,z+s*cos(a)))
            # A polar cap is a triangle. Coincident first vertices would
            # create a zero normal and poison the whole defocus pyramid.
            if r<1e-7:pts=pts[1:]
            self.panel(pts,c,k)
    def globe(self,x,y,z,w,h,c,n=9,m=5,k=0):
        for j in range(m):
            a=pi*(j/m-.5);b=a+pi/m
            self.cone(x,y+h*sin(a),z,w*cos(a),h*(sin(b)-sin(a)),w*cos(b),c,n,k)
    def window(self,x,y,z,w,h,lit):
        self.box(x,y,z,w+.13,h+.11,.087,iron)
        self.front(x,y,z+.047,w,h,lit,1)
        self.front(x,y,z+.055,.042,h,wood)
        self.front(x,y+.12*h,z+.056,w,.043,iron)
        self.box(x,y-h*.5-.032,z+.05,w+.18,.078,.174,cream)
    def roof(self,w,d,y,h,c):
        # Ridge cap, overlapping courses, lit cornices and brick chimney.
        for side in [-1,1]:
            z=side*d/2
            self.panel([(-w/2,y,z),(w/2,y,z),(w/2,y+h,0),(-w/2,y+h,0)],c,3)
            self.box(0,y,z,w,.114,.14,wood)
            for i in range(10):
                u=i/10
                self.box(0,y+h*u+.016,z*(1-u),w,.04,.048,grade(c,1.34))
            x=side*(w*.5-.2)
            self.panel([(x,y,-d/2),(x,y,d/2),(x,y+h,0)],'a9704d')
        self.box(0,y+h,0,w+.05,.118,.18,grade(c,1.34))
        self.box(.3*w,y+h,.08*d,.411,1.29,.536,wood)
        self.box(.3*w,y+h+.642,.08*d,.502,.128,.622,'b89679')
    def house(self,n):
        rng=self.rng
        w=rng.uniform(3.26,4.59);d=rng.uniform(2.83,3.97)
        h=rng.choice([2.04,3.22,3.87,2.29])
        z=d*.5
        self.box(0,h/2,0,w,h,d,rng.choice(['ae7d59','8b5645','846b54','91553b','995539','c7aa83']),2)
        self.box(0,.124,0,w+.24,.248,d+.26,'534638')
        self.box(0,1,z,.82,1.83,.1,wood)
        self.front(.03,1.401,z+.059,.492,.54,lamp,1)
        for sign in [-1,1]:
            for j in range(1+int(h>3)):
                self.window(sign*w*.306,1.16+j*1.348,z,.752,.874,grade(lamp,rng.uniform(.24,.96)))
                self.box(sign*(w*.5+.004),1.15+j*1.34,.11,.049,.9,.81,lamp,1)
        if h>3:self.window(0,2.52,z,.69,.88,cream)
        self.roof(w+.483,d+.55,h,rng.uniform(.75,1.37),rng.choice(['b54d31','713327','3e494c','74312a','49505a']))
        self.horizontal(0,.065,0,w+2.1,d+2,'1c1820',6)
    def lamp(self,x,z):
        self.cone(x,.03,z,.112,1.67,.057,iron)
        self.cone(x,1.71,z,.129,.373,.193,bulb,6,1)
        self.cone(x,2.083,z,.257,.19,0,iron,6)
    def tree(self,x,z,h):
        self.cone(x,0,z,.089,h*.63,.045,'583622',6)
        rgb=self.rng.choice(['827033','7d4621','4d593d','304643','bd662a','6c6338'])
        self.horizontal(x,.075,z,h*.91,h*.83,'1b191b',6)
        for j in range(3):
            self.cone(x,.18*h+.198*j*h,z,h*(.254-.048*j),(.49-.03*j)*h,0,grade(rgb,1+j*.126),8,4)
    def cafe(self):
        self.pose(0,0,0)
        # Solid reveal and a recessed opening. Nothing in the doorway is a
        # white clipping plane. The brass frames can swing into the shop.
        for s in [-1,1]:
            self.box(2.038*s,1.766,0,2.564,3.532,3.776,'8d3926',2)
            self.box(2.098*s,.191,0,2.654,.382,3.94,'42302a')
        self.box(0,3.084,0,1.52,.896,3.776,'8d3926',2)
        self.roof(7.03,4.26,3.51,1.11,'652c24')
        for j in (-1,1):
            self.box(j*2.037,1.372,1.911,2.14,2.266,.13,iron)
            self.front(j*2.037,1.433,1.989,2.019,1.968,(1.53,.72,.243),1)
            for k in [-1,0,1]:
                x=j*2.037+k*.564
                self.box(x,1.432,2.,.055,2.063,.092,wood)
            for y in [.742,1.891]:self.box(j*2.037,y,2.,2.087,.082,.1,wood)
            self.box(j*2.037,.417,2.,2.26,.13,.312,'e2ac70')
            for k in [-1,1]:
                self.box(j*2.037+k*1.057,1.474,2.,.132,2.529,.219,cream)
                self.box(j*2.037+k*1.057,2.521,2.01,.184,.15,.279,cream)
            for k in range(10):
                x=j*2.037+(k-5)*.23
                c='f8d69a' if k%2 else 'af3121'
                self.panel([(x,2.357,2.706),(x+.23,2.357,2.706),(x+.23,2.859,1.92),(x,2.859,1.92)],c)
                self.front(x+.115,2.283,2.706,.23,.153,c)
            self.lamp(3.117*j,2.85)
        self.box(0,2.704,1.919,1.719,.148,.181,cream)
        self.box(0,2.625,1.971,1.61,.061,.117,bronze)
        self.front(0,1.382,1.588,1.542,2.556,'6d3c20',9)
        self.box(0,.135,1.828,1.583,.137,.462,'794923',10)
        for s in [-1,1]:
            self.box(s*.804,1.39,1.919,.114,2.778,.148,cream)
            self.box(s*.763,1.391,2.009,.058,2.566,.108,wood)
            for y in (.354,1.24,2.374):
                self.cone(s*.739,y,2.039,.028,.149,.028,bronze,24,11)
                for dy in (.012,.112):
                    self.cone(s*.739,y+dy,2.039,.032,.022,.032,cream,24,11)
            self.actor=40+s
            x=s*.37
            self.box(x,1.394,2.038,.738,2.398,.048,'572518')
            self.front(x,1.652,2.071,.58,1.572,(.941,.481,.198),12)
            for sign in (-1,1):
                self.box(x+.301*sign,1.652,2.077,.022,1.612,.042,bronze,11)
                self.box(x,1.652+.787*sign,2.077,.608,.019,.05,bronze,11)
            self.box(x,.51,2.073,.591,.483,.069,bronze,11)
            self.front(x,.52,2.112,.496,.411,'683223')
            self.cone(s*.068,1.055,2.147,.022,.327,.022,bronze,24,11)
            for y in (1.055,1.381):
                self.globe(s*.068,y,2.147,.024,.024,cream,16,12,11)
                self.box(s*.068,y,2.103,.036,.031,.096,bronze,11)
            self.actor=0
        for j in range(3):
            self.box(0,.06+j*.04,2.46-j*.16,1.948,.13,.341,'ccaa86',10)
            self.box(0,.104+j*.04,2.634-j*.16,1.948,.014,.014,'86542e',11)
        self.box(0,3.137,1.992,4.73,.714,.191,bronze)
        self.box(0,3.137,2.098,4.65,.64,.052,'332128')
        self.front(0,3.134,2.131,4.39,.535,lamp,5)
        for i in range(24):
            self.globe(-3.231+.281*i,3.514,2.154,.042,.049,bulb,5,3,1)
        for s in [-1,1]:
            for k in range(9):
                x=s*(3.28+k*.511);y=3.48-.611*sin(k/8*pi)
                self.globe(x,y,2.361,.056,.056,bulb,5,3,1)
                if k<8:
                    yy=3.48-.611*sin((k+1)/8*pi)
                    self.panel([(x,y,2.36),(x+.511*s,yy,2.36),(x+.511*s,yy+.025,2.36),(x,y+.025,2.36)],iron)
    def build(self):
        self.box(0,-.53,0,38.,1,38.,'373239',8)
        for i in range(-2,3):
            for j in range(-2,3):
                x=i*7.323;z=j*7.18
                self.pose(x,0,z)
                self.box(0,.013,0,5.99,.082,5.52,'89705b',8)
                self.box(0,.049,0,5.83,.031,5.38,'564435',8)
                if i==j==0:self.cafe();continue
                if i==0 and j>0:
                    self.box(0,.075,0,2.586,.041,5.38,'977b5e',8)
                    for s in [-1,1]:
                        self.tree(2.04*s,-1.276,1.936)
                        self.tree(2.04*s,.866,2.482)
                else:
                    if (i+j)%3==0:self.pose(x,.02,z,pi*.5*(-1 if i>0 else 1))
                    self.house(i*5+j)
                    self.tree(-2.581,1.721,self.rng.uniform(1.841,3.242))
                    self.tree(2.617,-1.6,self.rng.uniform(2.624,3.764))
                self.lamp(2.718,2.339)
        self.pose(0,0,0)
        for x in (-10.984,-3.661,3.661,10.984):
            for z in (-10.77,-3.59,3.59,10.77):
                for j in (-1,1):
                    for k in range(5):self.horizontal(x+.21*(k-2),.011,z+j*1.046,.093,.484,'b19168')
        for j in range(25):
            self.walker(j)
        return np.array(self.data,'f')
    def walker(self,j):
        self.actor=100+j
        c=['d25227','376180','e08740','519680','bc4446'][j%5]
        n=24 if j<5 else 10
        self.cone(0,.278,0,.146,.362,.117,c,n,13)
        self.cone(0,.577,0,.14,.066,.129,'ffc35a',n,13)
        self.globe(0,.766,0,.148,.157,'f5b874',n,n//2)
        hair=['432021','572519','262032'][j%3]
        self.globe(0,.851,.017,.161,.117,hair,n,n//2)
        if j<5:
            self.cone(0,.293,0,.147,.021,.146,grade(c,.71),n,13)
            self.box(.059,.498,.12,.047,.176,.024,'ce833b',13)
            for s in (-1,1):
                self.globe(.138*s,.747,-.004,.025,.035,'e69654',12,6)
                self.globe(.064*s,.768,-.132,.013,.018,iron,12,8)
            for m in range(9):
                angle=.286*(m-4)
                self.globe(.122*sin(angle),.812+.016*sin(m*1.79),.124*cos(angle)+.017,
                           .035,.077+.02*cos(m*.87),grade(hair,.84+.13*cos(m*2.87)),12,7)
        if j%2:
            self.cone(0,.868,0,.194,.123,.126,c,n,13)
            self.cone(0,.872,0,.194,.022,.185,grade(c,.692),n,13)
            self.globe(0,1.001,0,.05,.06,cream,n//2,8)
        for k in [-1,1]:
            self.actor=200+j if k<0 else 300+j
            self.cone(.065*k,.078,0,.047,.228,.056,'24202a',n)
            self.box(.067*k,.064,-.032,.102,.075,.183,'231821')
            self.box(.067*k,.035,-.032,.104,.017,.184,'39292a')
            self.actor=400+j if k<0 else 500+j
            self.cone(.15*k,.316,0,.041,.242,.051,c,n,13)
            self.globe(.15*k,.556,0,.051,.058,c,n//2,7,13)
            self.cone(.15*k,.319,0,.043,.033,.043,grade(c,.72),n,13)
            self.globe(.15*k,.308,0,.044,.061,cream,n//2,8)
        self.actor=0

class Town:
    def __init__(self,a,base):
        self.a=a;self.base=base;self.program=base.program
        self.program['hamlet']=6
        c=a.ctx
        def scene(filename):
            return code(filename).replace('#include "hamlet_path.glsl"',code('hamlet_path.glsl'))
        p=c.program(vertex_shader=scene('hamlet.vert'),fragment_shader=scene('hamlet.frag'))
        self.mesh=c.vertex_array(p,[(c.buffer(Model().build().tobytes()),'3f 3f 3f 1f 1f 2f','pos','normal','tint','actor','kind','uv')])
        self.col=c.texture((a.w,a.h),4,dtype='f2')
        self.col.repeat_x=self.col.repeat_y=False
        self.target=c.framebuffer([self.col],c.depth_renderbuffer((a.w,a.h)))
        board=Image.new('L',(1024,124));pen=ImageDraw.Draw(board)
        pen.text((512,59),'H O B B S    C A F É',font=font('en',96),anchor='mm',fill=255)
        self.sign=c.texture(board.size,1,board.tobytes())
        self.sign.build_mipmaps();p['letters']=7
    def render(self,vertices):
        a=self.a;c=a.ctx
        self.target.use();self.target.clear(.018,.014,.016,1.)
        c.enable(gl.DEPTH_TEST);self.sign.use(7)
        p=self.mesh.program
        p['now']=a.t
        p['jitter']=a.aa
        self.mesh.render()
        c.disable(gl.DEPTH_TEST);self.col.build_mipmaps();self.col.use(6)
        a.f0.use()
        self.base.render(vertices=3)
