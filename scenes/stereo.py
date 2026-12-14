"""Bar 100. Print DeepMind's origami demo and its native sound on separate planes."""
from .opening import CMD, TRACK
from .refine import *
import cv2

PAPER='assets/edition/veo3_paper.mp4'
def frequency_strip(c):
    buf=sp.check_output(CMD+['-i',PAPER,'-vn','-ac','1','-ar','24000','-f','f32le','-'])
    y=np.frombuffer(buf,'<f4')
    assert len(y)>184000
    y=np.pad(y,(0,max(0,192000-len(y))))
    samples=np.pad(y,(1024,2048))
    fft=np.abs(np.fft.rfft(np.lib.stride_tricks.sliding_window_view(samples,1024)[::100][:1920]*np.hanning(1024)))
    band=np.log1p(16*fft[:,np.geomspace(2,480,320).astype(int)])
    mag=np.max(np.abs(y[:192000].reshape(-1,100)),axis=1)
    img=np.stack([np.clip(band/np.percentile(band,99.88),0,1),np.broadcast_to((mag/mag.max())[:,None],band.shape)],axis=-1)
    tex=c.texture((1920,320),2,img.transpose(1,0,2).astype('f2').tobytes(),dtype='f2')
    tex.repeat_x=tex.repeat_y=False
    return tex

class Native9(Table):
    def __init__(self,a,base):
        super().__init__(a,base)
        self.player=None
        self.program['proofSheet']=15
        self.proof=None
        self.index=-1
        for i,u in enumerate(['sound_09','paperA','paperB']):self.program[u]=12+i
    def read(self,tex):
        ok,pic=self.player.read()
        if not ok:raise ValueError('Veo 3 frame')
        tex.write(pic)
    def render(self,vertices):
        s=self.a.t
        if 126.5<s<139.5 or 147.25<s<149.68:
            if self.proof is None:
                a=self.a;c=a.ctx
                self.proof=c.texture((a.w,a.h),4)
                self.proof.repeat_x=self.proof.repeat_y=False
                fb=c.framebuffer([self.proof]);fb.use();fb.clear()
                c.enable(gl.BLEND);a.atlas.use(0)
                c.blend_func=gl.SRC_ALPHA,gl.ONE_MINUS_SRC_ALPHA,gl.ONE,gl.ONE_MINUS_SRC_ALPHA
                cutline=(.124,.083,.047)
                a.text('三号棚',561,100,79,cutline,'body700',track=5)
                a.line(894,68,894,137,cutline,2.6,.55)
                a.text('周五',963,99,71,cutline,'body500')
                a.text('20:00',1177,98,82,(.547,.174,.056),'term')
                # Different papers on the examination desks. Freeze the ink
                # before the perspective dive, keep all rules in paper space.
                for j in range(2):
                    x=480+960*j;y=649
                    a.text('IMO',x-383,y-248,59,cutline,'en')
                    a.text('GEOMETRY' if not j else 'ALGEBRA',x+383,y-247,30,cutline,'term',1,.86,3.)
                    a.line(x-389,y-199,x+389,y-199,cutline,3.2,.81)
                    for ir,row in enumerate((['AB = AC','D ∈ BC','∠BAC = 2α','∠ACB = 90° − α'],['x + y + z = 0','x³ + y³ + z³','  = 3xyz','x² + y² ≥ 2xy'])[j]):
                        a.text(row,x-379,y-125+ir*79,39,cutline,'body500')
                    if not j:
                        a.ring(x+203,y,128,cutline,2.91,.89)
                        a.path(vec([x+203,x+92,x+314,x+203,x+177],[y-128,y+64,y+64,y-128,y+64]),cutline,3.)
                        for lab,dx,dy in [('A',203,-158),('B',68,82),('C',336,82),('D',175,91)]:a.text(lab,x+dx,y+dy,31,cutline,'en',.5)
                    else:
                        a.line(x+38,y+16,x+369,y+16,cutline,2.3)
                        a.line(x+211,y+149,x+211,y-156,cutline,2.3)
                        t=np.linspace(-1,1,142)
                        a.path(vec(x+211+141*t,y+16+109*t*t),cutline,3.)
                    for k in range(3):
                        a.line(x-385,y+179+37*k,x+367,y+179+37*k,cutline,1.6,.47)
                a.flush();a.f0.use()
                c.disable(gl.BLEND);c.blend_func=gl.SRC_ALPHA,gl.ONE_MINUS_SRC_ALPHA
                self.proof.build_mipmaps();fb.release()
            self.proof.use(15)
        if 143.062<s<148.52:
            if self.player is None:
                self.player=cv2.VideoCapture(PAPER)
                self.track=frequency_strip(self.a.ctx)
                self.roll=[self.a.ctx.texture((1920,1080),3) for j in range(2)]
                for z in self.roll:z.swizzle='BGR1';z.repeat_x=z.repeat_y=False
            i=min(190,max(0,int((s-143.12)*41.8)))
            if i!=self.index:
                if self.index>=0 and i==self.index+1:
                    self.roll.reverse()
                else:
                    self.player.set(cv2.CAP_PROP_POS_FRAMES,i)
                    self.read(self.roll[0])
                self.read(self.roll[1])
                self.index=i
            self.track.use(12)
            self.roll[0].use(13);self.roll[1].use(14)
        super().render(vertices)

class Stereo(Reprise):
    date_track=Rush.date_track
    dates=[(i,x) for i,x in Reprise.dates if i not in (8671,8696)]+[(8848,4320)]
    dates.sort()
    def program(self,k):
        if k not in self.nodes:self.nodes[k]=Native9(self,Reel.program(self,k))
        return self.nodes[k]
    def material(self,k):
        src=super().material(k)
        return (src[:src.index('vec3 showroom9')].replace('uniform sampler2D carshow;','')+
            code('sound_09.glsl')+'\n'+src[src.index('// Oblique perspective'):].replace('showroom9(','native9('))
    def title(a,s):
        if not 143.36<s<147.5:return Reprise.title(a,s)
        end=1.-ease(146.989,147.422,s)
        reveal(a,'Veo 3',110,229,190,143.938,s,P,'en',end,.321,42,-6.)
        reveal(a,'视频与音频',121,402,75,144.059,s,P,'body500',end,.274,23)
        reveal(a,'同步生成',115,522,83,144.248,s,GOLD,'body700',end,.347,21)
