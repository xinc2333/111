"""Frame-space compositor and gapless audiovisual muxer."""
from .prelude import *
from .opening import CMD, FF, graded
from atelier.film import audio
from engine.core import Stage
from PIL import ImageDraw
from pathlib import Path
import subprocess as sp

class Reel(Prelude):
    def text(self,*args,**kw):
        return Stage.text(self,*args,**kw)
    def program(self,kind):
        if kind in self.nodes:return self.nodes[kind]
        vertex=vs.replace('out vec2 uv;', 'out vec2 uv;uniform vec2 shift;').rstrip()[:-1]+'uv-=shift*.5;}'
        brass=code('journal.glsl').split('// Each socket')[0]
        pr=self.ctx.program(vertex_shader=vertex,fragment_shader=read('common')+'\n'+brass+'\n'+self.material(kind))
        for key,val in [('gain',1.),('paper',2),('photos',3),('pulse',(GRID['bar0'],GRID['beat']))]:
            if key in pr:pr[key]=val
        self.nodes[kind]=self.ctx.vertex_array(pr,[])
        return self.nodes[kind]
    def expose(self,i,n):
        self.kind=self.shot(i)
        self.journal=self.program(self.kind)
        return Journal.expose(self,i,n)
    def legend(self,i):
        c=self.ctx
        self.line_fb.use();self.line_fb.clear()
        self.in_caption=True
        c.enable(gl.BLEND);self.atlas.use(0)
        c.blend_func=gl.SRC_ALPHA,gl.ONE_MINUS_SRC_ALPHA,gl.ONE,gl.ONE_MINUS_SRC_ALPHA
        self.vao,self.letters_vao=self.letters_vao,self.vao
        self.ink=(1.,0.,0.);self.aux=(0.,1.,0.);self.acc=(0.,0.,1.)
        self.t=self.frame_no/FPS
        verse_flow(self,1052,1012,.5)
        self.scale_date(self.frame_no)
        self.flush()
        self.vao,self.letters_vao=self.letters_vao,self.vao
        c.blend_func=gl.SRC_ALPHA,gl.ONE_MINUS_SRC_ALPHA
        c.disable(gl.BLEND);self.line_tex.use(1)
        self.in_caption=False
    def scale_date(self,i):
        dial(self,np.interp(i,*zip(*self.dates)))
    def words(self,s,x,y,size,start,t,color=P,face='sc',alpha=1,track=0,dur=.33,delay=.034,rise=14):
        if t<=start or alpha<=0:return
        glyphs=self.layout(s,face,112 if size<60 else 160 if size<115 else 224)[0]
        for j,(ch,g) in enumerate(zip(s,glyphs)):
            k=ease(start+delay*j,start+delay*j+dur,t)
            if k==0:break
            self.text(ch,x,y+rise*(1-k),size,color,face,alpha=k*alpha)
            x+=g[0]*size+track


def publish(cam,tag,rolls,chapters):
    cache = Path('build/rolls')
    cache.mkdir(parents=True, exist_ok=True)
    edit=cache/(tag+'.ffconcat')
    lines=['ffconcat version 1.0']
    pos=rolls[0][0]
    for lo,hi,src in rolls:
        assert lo==pos and hi>lo and src.exists()
        pos=hi
        lines.extend(["file '"+src.resolve().as_posix()+"'",'duration %.9f'%((hi-lo)/FPS)])
    edit.write_text('\n'.join(lines)+'\n',encoding='utf8')
    start,stop=rolls[0][0],rolls[-1][1]
    note=cache/(tag+'.ffmeta')
    note.write_text(';FFMETADATA1\n'+''.join(
        f'[CHAPTER]\nTIMEBASE=1/60\nSTART={lo-start}\nEND={hi-start}\ntitle={title}\n'
        for (lo,title),hi in zip(chapters,[k[0] for k in chapters[1:]]+[stop])),'utf8')

    from tools.render.soundtrack import ensure
    from tools.render.project import place_release
    music=str(ensure())
    common=CMD+['-f','concat','-safe','0','-i',str(edit),'-i',music,'-i',str(note),
        '-map','0:v:0','-map','1:a:0','-map_metadata','2','-map_chapters','2','-c:v','copy',
        '-af',f'atrim=start_sample={735*start}:end_sample={735*stop},asetpts=PTS-STARTPTS',
        '-movie_timescale','44100','-movflags','+faststart']
    common+=['-bsf:v','h264_metadata=colour_primaries=1:transfer_characteristics=1:matrix_coefficients=1:video_full_range_flag=0',
                 '-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-color_range','tv']

    def output(extension,*opts):
        file=DEST/(tag+extension)
        stage=file.with_suffix('.stage'+file.suffix)
        sp.run(common+[*opts,str(stage)],check=True)
        return place_release(stage,file.name)
    output('_1080p60.mp4','-c:a','aac','-b:a','320k','-aac_pns','0','-aac_is','0','-aac_ms','0','-cutoff','22050')
    output('_lossless_1080p60.mov','-c:a','alac','-sample_fmt','s16p')
