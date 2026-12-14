"""35 mm projection for S040–S045. Source video and the song have independent clocks."""
import cv2
from .opening import CMD, TRACK
from .reels import *
from .faces import face
from atelier.film import radical
from engine.typecase import texts

def print_line(plate,xy,txt,role,points,ink,anchor='lm'):
    """Four-times rasterisation of the small type engraved on the reels."""
    texts.add(txt)
    k=4
    ft=face(role,k*points)
    x1,y1,x2,y2=ft.getbbox(txt,anchor=anchor)
    l,t=x1//k-2,y1//k-2
    w,h=x2//k-l+3,y2//k-t+3
    mask=Image.new('L',(k*w,k*h))
    ImageDraw.Draw(mask).text((-l*k,-t*k),txt,font=ft,fill=255,anchor=anchor)
    plate.paste(ink,(xy[0]+l,xy[1]+t,xy[0]+l+w,xy[1]+t+h),mask.resize((w,h),Image.Resampling.LANCZOS))

# Keep the inherited physical camera moving as it crosses the last
# frame of section 5. Hermite interpolation avoids changes in angular velocity.
start=4385/60
clock=np.array([
    [start,0.,1.],[73.65,.394,.48],[74.514,.757,.227],
    [75.951,.991,.189],[77.388,1.317,.366],[78.825,2.09,.435],
    [80.12,2.521,.51],[81.47,3.46,.346],[82.445,3.642,.27],
    [83.356,4.193,.606],[84.574,5.043,.609],[85.866,5.673,.302],
    [87.128,5.955,.205],[88.885,6.43,.357],[89.614,6.748,.56],
    [5419/60,7.097,.443]
])
def path_time(t,clock=clock):
    j=np.clip(np.searchsorted(clock[:,0],t),1,len(clock)-1)
    (x,y,a),(r,s,b)=clock[j-1:j+1]
    d=r-x; u=(t-x)/d
    return y+(s-y)*u*u*(3-2*u)+d*u*(1-u)*(a*(1-u)-b*u)

def source(file):
    return (HERE.parent/'interlude'/file).read_text('utf-8-sig')
def shaders():
    room=source('laboratory.frag').replace('void main(){','uniform float song;\nvoid main(){')
    room=room[:room.index('  float h=S(5.,5.46,t)')]+code('listen.glsl')+' }\n '+room[room.index('if(t>6.688)'):]
    # 06 turns the actual edge of this leaf in afterimage.glsl. Keep the
    # same clean stock on the first frames of 07, including the far corners.
    room=room[:room.index('  float advance=6.671')]+'  c=stock;\n }\n '+room[room.index('o=vec4(c,1.);'):]
    vertex=source('reel.vert').replace('  pos=p;',code('parallel.glsl')+'\n  pos=p;')
    film=source('reel.frag').replace('void main(){',code('showers.glsl')+'\nvoid main(){')
    film=film.replace('uniform float song;', 'uniform float song; uniform sampler2D pages;')
    film=film.replace('float distEdge=.718-abs(v);',"""
    if(layer>0 && layer<4){
        vec2 page=vec2(f,(float(layer)-.5+v*.69)/3.);
        vec3 printing=texture(pages,page).rgb;
        tint=mix(tint,printing,S(.163,.465,t));
    }
    float distEdge=.718-abs(v);""")
    film=film.replace('texture(movie,clamp(filmUV,.0005,.9995))','vec4(crossing(filmUV,t),1.)')
    film=film.replace('float depth=abs(v-.553);',"""
#ifndef SINGLE_TOUCH
    float chase=S(82.23,82.97,song);
    vec2 bead=vec2(.1+.68*chase,.435+.118*S(.0,.6,chase));
    float trail=exp(-sq((uv.x-bead.x)/.077))*exp(-sq((uv.y-bead.y)/.011));
    float glint=trail*S(82.238,82.451,song)*(1.-S(82.755,83.082,song));
    negative+=cream*glint;
    stock+=cream*glint;
#else
    float chase=0.;
#endif
    float depth=abs(v-.553);""")
    film=film.replace('stock+=mix(cream,ember,S(3.98,5.12,t))*wave*.96;',"""
      float transfer=S(82.257,82.83,song)*(1.-S(.0,.12,abs(uv.x-.097)-chase*1.61));
      transfer=mix(transfer,1.,S(82.88,83.163,song));
#ifdef SINGLE_TOUCH
      transfer=0.;
#endif
      stock+=mix(cream,ember,S(3.98,5.12,t))*wave*(.096+.864*transfer);
    """)
    waves=source('waves.vert').replace('void main(){','uniform float song;\nvoid main(){')
    waves=waves.replace('float radius=r*',"""float inhale=1.-.148*S(86.687,87.139,song)+.148*S(87.448,87.688,song);
 float reply=exp(-pow(abs((song-87.587)/.127),2.));
 float radius=r*inhale*(1.+.112*reply)*""")
    waves=waves.replace('tint=vec4(ink*',"""ink=mix(vec3(1.18,.781,.366),ink,S(87.448,87.683,song));
 tint=vec4(ink*""")
    return room,vertex,film,waves

def signal():
    raw=sp.check_output(CMD+['-ss','72','-t','19','-i',TRACK,'-vn','-ac','1','-ar','44100','-f','f32le','-'])
    return np.frombuffer(raw,dtype='<f4')
def trace(data,i):
    center=(i-72*60)*735
    v=data[center-5376:center+5376]
    def smooth(s):
        k=round(3.5*s);gauss=np.exp(-.5*(np.arange(-k,k+1)/s)**2)
        return np.convolve(v,(gauss/gauss.sum()).astype('f'),'same')
    carrier=smooth(3.1);low=smooth(58.)
    tone=smooth(14.2)-low
    return np.tanh(np.stack([2.45*carrier[::7],3.9*tone[::7]],axis=1)).astype('f').tobytes(),float(np.clip(np.std(low)*3.,.13,1.))

def papers(c):
    """Typeset the exposed faces of the paper rolls from the preceding acts."""
    plate=Image.new('RGB',(4096,1536),(30,26,23))
    draw=ImageDraw.Draw(plate)
    red=(252,102,52);gold=(229,178,116);black=(38,31,28);ivory=(245,230,206)
    listings=[
        ['def observe(world, t):','    state = world.read(t)','    return state'],
        ['def attend(q, k, v):','    w = softmax(q @ k.T / sqrt(d))','    return w @ v'],
        ['def reply(context):','    token = sample(context)','    yield token'],
        ['while waiting:','    question = input()','    print(answer(question))']]
    archive=[
        ('1950','I propose to consider','the question,'),
        ('M I N D','The Imitation Game','Can machines think?'),
        ('2017','Attention Is All','You Need'),
        ('2023','Generative Agents','Smallville')]
    proceedings=[
        ('NeurIPS','ImageNet Classification','AlexNet  /  2012'),
        ('Nature','Mastering the game of Go','AlphaGo  /  2016'),
        ('NeurIPS','Attention Is All You Need','Transformer  /  2017'),
        ('UIST','Generative Agents','Smallville  /  2023')]
    for n in range(4):
        x=1024*n
        def line(s,y,size,faceName,color):
            print_line(plate,(x+61,y),s,faceName,size,color)
        def border(y,co):
            draw.rectangle((x+9,y+19,x+1014,y+493),outline=co,width=3)
            draw.line((x+52,y+181,x+965,y+181),fill=co,width=2)
        border(0,(90,70,57))
        for j,s in enumerate(listings[n]):line(s,106+137*j,53 if not j else 44,'figures',[red,ivory,gold][j])
        draw.rectangle((x,512,x+1023,1023),fill=(248,240,220))
        border(512,(133,116,89))
        for j,s in enumerate(archive[n]):line(s,620+139*j,[89,72,91][j],['roman','roman','italic'][j],black)
        border(1024,(89,68,57))
        for j,s in enumerate(proceedings[n]):line(s,1129+142*j,82 if j==0 else 64,'roman',[gold,ivory,red][j])
        for k in range(3):
            print_line(plate,(x+949,89+k*512),'0'+str(n+1),'figures',46,(203,92,56),'rm')
    tex=c.texture(plate.size,3,plate.tobytes())
    tex.build_mipmaps();tex.anisotropy=8.
    return tex

class Projector:
    clock=clock
    advance=0
    film_end=5087/60
    wave_end=float('inf')
    @staticmethod
    def voice_time(s):return s
    @staticmethod
    def film_stock(shader):return shader
    def __init__(self,a,base):
        self.a,self.base,self.program=a,base,base.program
        self.program['composite']=6
        c=a.ctx
        self.col=c.texture((a.w,a.h),4,dtype='f2')
        self.col.repeat_x=self.col.repeat_y=False
        self.target=c.framebuffer([self.col],c.depth_renderbuffer((a.w,a.h)))
        self.song=signal()
        self.signal=c.texture((1536,1),2,dtype='f4')
        self.signal.repeat_x=False
        def vao(vert,frag,**slots):
            pg=c.program(vertex_shader=vert,fragment_shader=frag)
            for k,v in slots.items():pg[k]=v
            return c.vertex_array(pg,[])
        room,vertex,film,waves=shaders()
        vertex=vertex.replace('331.*cut-516.*reveal','238.*cut-423.*reveal')
        vertex=vertex.replace('view*(floorY-filmY)*(1.-S(4.11,4.55,t))','view*(floorY-filmY)*(1.-S(4.11,4.55,t))*(1.-S(3.228,3.514,t)*(1.-S(3.674,4.182,t)))')
        self.room=vao(vs,room,trace=7)
        self.reel=vao(vertex,self.film_stock(film),scroll=3,movie=4,adjacent=5,trace=7,nextFrame=8,edgeType=9,tween=10,pages=11)
        self.printing=papers(c)
        self.waves=vao(waves,source('waves.frag'),trace=7)
        self.pen=vao(vs,source('nib.frag'))
        a.pic('codex').anisotropy=8.
        self.a.pic('gate').anisotropy=4.
        leader=Image.new('L',(3072,104))
        d=ImageDraw.Draw(leader)
        for x,t in ((46,'S O R A    /    2024'),(1194,'35   mm'),(1998,'02  •  15')):
            print_line(leader,(x,51),t,'figures',53,251)
        self.leader=c.texture(leader.size,1,leader.tobytes())
        self.leader.repeat_y=False
        self.leader.build_mipmaps();self.leader.anisotropy=8.
        self.secondary=cv2.VideoCapture('assets/tokyo.mp4')
        self.cache=[-2,-2,-2]
        self.planes=[]
        for j in range(3):
            tex=c.texture((1920,1080),3)
            tex.swizzle='BGR1'
            tex.repeat_x=tex.repeat_y=False
            self.planes.append(tex)
        self.frame=-1
    def load(self,i):
        data,self.level=trace(self.song,i)
        self.signal.write(data)
        # The source advances at its native 30 Hz. Only the in-point changes.
        i+=self.advance
        self.k=max(0,(i-4644)//2)
        if 4530<=i<=5087 and (i-self.advance)/60<=self.film_end+.05:
            for j,at in enumerate([self.k,self.k+1,self.k+48]):
                slot=at%2 if j<2 else 2
                if self.cache[slot]==at:continue
                video=self.a.movie if j<2 else self.secondary
                if int(video.get(1))!=at:video.set(1,at)
                ok,im=video.read();assert ok and im.shape==(1080,1920,3)
                self.planes[slot].write(im)
                self.cache[slot]=at
        self.frame=i-self.advance
    def render(self,vertices):
        a=self.a;c=a.ctx
        s=a.t;u=path_time(s,self.clock)
        if a.frame_no!=self.frame:self.load(a.frame_no)
        pulse=.63*math.exp(-6*(((s-GRID['bar0'])/GRID['beat']+.008)%1))+.37*self.level
        params=(u,pulse,a.w,self.level)
        self.target.use();self.target.clear()
        self.signal.use(7)
        room=self.room.program
        room['param']=params;room['aa']=a.aa;room['song']=self.voice_time(s)
        room['centerA']=(1264.,444.,0.,294.);room['centerB']=(1264.,444.,-197.,216.)
        self.room.render(vertices=3)
        if u<5.054 and s<self.film_end:
            a.pic('codex').use(3);self.printing.use(11)
            self.planes[self.k%2].use(4);self.planes[1-self.k%2].use(10)
            self.planes[2].use(8)
            a.pic('gate').use(5);self.leader.use(9)
            pg=self.reel.program
            pg['song']=s+self.advance/60;pg['param']=params;pg['aa']=a.aa
            pg['phase']=min(1.,max(.0,(a.frame_no+self.advance-4644)*.5-self.k))
            focus=256.-521.*ease(1.14,1.72,u)+265.*ease(1.77,2.26,u)
            pg['dolly']=(a.aa[0]*9.,a.aa[1]*5.,focus)
            c.enable(gl.DEPTH_TEST)
            self.reel.render(mode=gl.TRIANGLE_STRIP,vertices=3490,instances=5 if u<2.04 else 1)
            c.disable(gl.DEPTH_TEST)
        if 4.84<u<7.32 and s<self.wave_end:
            c.enable(gl.BLEND);c.blend_func=gl.SRC_ALPHA,gl.ONE
            pg=self.waves.program;pg['aa']=a.aa;pg['param']=params;pg['song']=self.voice_time(s)
            self.waves.render(mode=gl.TRIANGLE_STRIP,vertices=962,instances=166)
            c.disable(gl.BLEND);c.blend_func=gl.SRC_ALPHA,gl.ONE_MINUS_SRC_ALPHA
        if u>6.79:
            step=ease(6.79,7.124,u)
            c.enable(gl.BLEND);c.blend_func=gl.SRC_ALPHA,gl.ONE_MINUS_SRC_ALPHA
            pg=self.pen.program
            pg['aa']=a.aa
            pg['pose']=(885.+647.*(1-step),271.-158.*(1-step),-.653-.187*(1-step),ease(6.79,7.006,u))
            self.pen.render(vertices=3)
            c.disable(gl.BLEND)
        a.f0.use()
        self.col.use(6)
        self.base.render(vertices=3)
