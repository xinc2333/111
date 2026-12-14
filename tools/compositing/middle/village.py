"""Restage the original Smallville model in its own, shared depth pass."""
from pathlib import Path
from math import sin, cos, pi
from PIL import Image, ImageDraw
from engine.core import font
from scenes.diorama import Model, Town, grade, code
from scenes.reels import gl

HERE = Path(__file__).resolve().parent


class Street(Model):
    def tree(self,x,z,h):
        self.cone(x,0,z,.091,h*.64,.042,'583622',14)
        rgb=self.rng.choice(['827033','7d4621','4d593d','304643','bd662a','6c6338'])
        self.horizontal(x,.075,z,h*.91,h*.83,'1b191b',6)
        # Scalloped rings with changing azimuth avoid matching silhouettes.
        for j in range(5):
            r=h*(.254-.029*j)
            y=.183*h+.137*h*j
            n=22-j*2
            phi=x*3+z*.192+.58*j+h
            def point(k,top):
                t=phi+k*2*pi/n+.27*top
                radius=r*(1.-.836*top)*(.879+.084*cos(t*3.-phi)+.14*(k%2))
                return (x+radius*sin(t),y+h*(.285*top+.024*sin(5*t-phi)+.018*(k%2)),z+radius*cos(t))
            for i in range(n):
                self.panel([point(i,0),point(i+1,0),point(i+1,1),point(i,1)],
                           grade(rgb,.882+.076*j+.124*sin(i*2.31+phi)),4)
            if j==4:self.cone(x,y+.235*h,z,.044*h,.092*h,0.,rgb,18,4)

    def cafe(self):
        super().cafe()
        # The hinge, rail and slats are visible against the facade as the
        # clients enter. The objects behind the recessed glass get the same
        # depth marker as the old ground-glass plate.
        for s in (-1,1):
            for j in range(3):
                self.box(s*(.865+.025*j),1.381,1.998+.021*j,.024,2.567,.039,'b18858',11)
            for j in range(11):
                x=2.037*s+(j-5)*.229
                self.box(x,2.317,2.714,.007,.122,.011,'7f502f',13)
            for j in range(3):
                self.box(s*2.042,.342+j*.028,2.126,.879+.27*j,.022,.035,'744125')
        for y in (.835,1.225,1.548):
            self.box(0,y,1.625,1.511,.04,.091,'4d2a18',14)
            self.box(0,y+.015,1.674,1.516,.008,.011,'bb9258',14)
        for k in range(21):
            u=k%7
            v=k//7
            x=.204*(u-3)+.015*cos(2.31*k)
            y=(.841,1.230,1.552)[v]
            z=1.651+.022*cos(k)
            h=.107+.049*sin(.739*k+2*v)
            col=('93582d','3f5550','b48662','542b1b','ceb28e')[k%5]
            self.cone(x,y,z,.054,h,.049,col,18,14)
            self.cone(x,y+h,z,.049,.018,.022,col,18,14)
            self.cone(x,y+h+.018,z,.021,.047,.019,'806851',12,14)
        for k in (-1,0,1):
            x=.49*k
            y=2.219-.096*abs(k)
            self.cone(x,y,1.81,.0045,.54,.0045,'342219',12,14)
            self.cone(x,y-.093,1.81,.116,.113,.042,'946234',26,14)
            self.cone(x,y-.095,1.81,.119,.016,.119,'e19b57',26,14)
            self.globe(x,y-.098,1.81,.041,.037,(1.92,1.28,.586),18,9,14)

    def walker(self,j):
        super().walker(j)
        if j>=5:return
        self.actor=100+j
        for k in range(3):
            self.globe(.062,.386+.062*k,.131,.011,.011,'bd9560',9,5,11)
        for side in (-1,1):
            self.actor=(200 if side<0 else 300)+j
            self.box(.067*side,.046,-.032,.103,.009,.185,'88634a',13)
            self.globe(.067*side,.063,-.107,.049,.031,'312527',16,7)
        self.actor=0


def village_shader(filename):
    path=code('hamlet_path.glsl')
    path=path[:path.index('float pavement(')]+'''
float pavement(vec2 p){
    // Top y coordinates and half-extents match the model boxes. Curb
    // heights are evaluated in world space even through a camera rotation.
    vec2 b=abs(mod(p+vec2(3.6615,3.59),vec2(7.323,7.18))-vec2(3.6615,3.59));
    float h=b.x<2.995&&b.y<2.76?.054:-.03;
    if(b.x<2.915&&b.y<2.69)h=.0645;
    if(abs(p.x)<1.293&&p.y>4.49&&b.y<2.69)h=.0955;
    if(abs(p.x)<.974&&p.y<2.6305&&p.y>1.9695)
        h=p.y<2.3105?.205:p.y<2.4705?.165:.125;
    if(abs(p.x)<.792&&p.y<=2.059&&p.y>1.597)h=max(h,.2035);
    return h;
}
''' + path[path.index('vec3 sole('):]
    path=path.replace('float lift=min(.158,.157*distance(l,r))','float lift=min(.115,.125*distance(l,r))')
    src=code(filename).replace('#include "hamlet_path.glsl"',path)
    if filename.endswith('.vert'):
        return src.replace('p.y-=.0265;', 'p.y-=.0270;')
    src=src.replace('return .84*exp(-dot(q,q)-lift*14.);','''
    float ground=exp(-dot(q,q));
    vec2 edge=max(abs(q)-vec2(.57,.66),vec2(0.));
    float contact=exp(-dot(edge,edge)*8.);
    return .685*contact*exp(-lift*26.)+.283*ground*exp(-lift*5.);
    ''')
    src=src.replace('dot(off,axis)-.166','dot(off,axis)-.093')
    src=src.replace('vec2(.217,.413)','vec2(.205,.322)')
    src=src.replace('float lightCut=smoothstep(1.940,2.312,guest.y);','''
            float lightCut=smoothstep(1.94,2.312,guest.y);
            vec2 v=vec2(dot(off,vec2(axis.y,-axis.x)),dot(off,axis));
            float heel=clamp(v.y,.0,.56);
            vec2 caster=vec2(v.x,v.y-heel)/vec2(.142+.14*heel,.147);
            c*=1.-lightCut*.374*exp(-dot(caster,caster)-heel*1.7);
            ''')
    src=src[:src.index(' if(mode==9){')]+(HERE/'town.glsl').read_text('utf8')+'\n'+src[src.rindex(' c*=.943+'):]
    return src.replace('uniform sampler2D letters;', 'uniform sampler2D letters, stockScan;')


class Village(Town):
    def __init__(self,a,base):
        self.a, self.base, self.program = a, base, base.program
        self.program['hamlet']=6
        c=a.ctx
        p=c.program(vertex_shader=village_shader('hamlet.vert'),fragment_shader=village_shader('hamlet.frag'))
        p['stockScan']=15
        self.mesh=c.vertex_array(p,[(c.buffer(Street().build().tobytes()),'3f 3f 3f 1f 1f 2f',
                                     'pos','normal','tint','actor','kind','uv')])
        self.col=c.texture((a.w,a.h),4,dtype='f2')
        self.col.repeat_x=self.col.repeat_y=False
        self.target=c.framebuffer([self.col],c.depth_renderbuffer((a.w,a.h)))
        board=Image.new('L',(2048,248))
        ImageDraw.Draw(board).text((1024,118),'H O B B S    C A F É',font=font('en',192),anchor='mm',fill=255)
        self.sign=c.texture(board.size,1,board.tobytes())
        self.sign.build_mipmaps()
        p['letters']=7
