"""The 1950 paper, loupe and first photocell."""
import argparse
import math
import os
import shutil
import subprocess
import time
from pathlib import Path
import json
import moderngl as gl
from PIL import Image
from atelier.film import read, vs, radical, ease, P, quotes
from timing.press import Camera
from timing.score import AT

HERE = Path(__file__).parent
DEST = Path('out/silicon_chronicles')
LOGOS = Path('assets/data/logos')
TRACK = 'assets/audio/skyclad_observer.flac'
FF = os.environ.get('FFMPEG_BIN') or shutil.which('ffmpeg')
CMD = [FF, '-nostdin', '-loglevel', 'error', '-y']
FPS = 60
GRID = json.loads(Path('assets/audio/beats.json').read_text('utf-8-sig'))
def downbeat(n):
    return GRID['bar0'] + GRID['bar']*n
END = round(downbeat(2)*FPS)
TAIL = round(downbeat(3)*FPS)
assert (END,TAIL)==(246,332)


class Journal(Camera):
    short_neon=False
    def __init__(self, width):
        super().__init__(width)
        body = (HERE/'journal.glsl').read_text('utf-8')
        vertex = vs.replace('out vec2 uv;', 'out vec2 uv;uniform vec2 shift;').rstrip()[:-1]+'uv-=shift*.5;}'
        self.journal = self.ctx.vertex_array(self.ctx.program(
            vertex_shader=vertex,fragment_shader=read('common')+'\n'+body),[])
        self.journal.program['paper'] = 2
        self.journal.program['gain'] = 1.
        self.journal.program['pulse'] = (GRID['bar0'],GRID['beat'])
        self.s = self.center = 1
        self.prog['scale'] = self.w/1920

    def title(self, t):
        # Both sources are typeset from the quotations, in the same margin.
        first,second=quotes[:2]
        amber=(1.12,.448,.195)
        if t<first[3]:
            if t<first[2]:return
            opening,mark,question=first[4].partition('“')
            left=ease(first[2],.73,t)
            fade=1-ease(3.53,first[3],t)
            self.text(opening,96,108+9*(1-left),39,P,'sc',alpha=left*fade,track=.85)
            for j,ch in enumerate(mark+question):
                lift=ease(.757+.047*j,1.061+.047*j,t)
                x=62+62*j-(22 if ch=='”' else 0)
                self.text(ch,x,191+15*(1-lift),60,P,'sc',alpha=fade*lift)
            self.text(first[6],98,268,27,amber,'it',alpha=ease(1.214,1.648,t)*fade,track=.65)
            return
        if t>=second[3]:return
        fade=1-ease(7.919,second[3],t)
        # The paper develops from right to left. Reverse the ink on that same
        # front, without blending two low-contrast letters over the grey.
        def pigment(x,credit=False):
            if self.frame_no>=round(411.7-.0071*x):
                return (.54,.163,.042) if credit else (.115,.084,.06)
            return amber if credit else P
        for row,line in enumerate(second[4].splitlines()):
            start=second[2]+row*.231
            x=75 if row==0 else 96
            op=ease(start,start+.308,t)
            for j,ch in enumerate(line):
                px=x+38*j-(16 if ch=='”' else 0)
                self.text(ch,px,108+60*row+10*(1-op),38,pigment(px),'sc',alpha=fade*op)
        self.text(second[6],98,234,26,pigment(280,True),'it',
                  alpha=ease(4.431,4.809,t)*fade,track=.52)
        dt=t-downbeat(2)
        out=1-ease(6.22,6.63,t)
        if out:
            for j,ch in enumerate('感知机'):
                op=ease(.78+j*.060,1.12+j*.060,dt)
                self.text(ch,96+j*71,499+(1-op)*24,67,(.79,.711,.611),'display',alpha=op*out)
            self.text('Perceptron',100,575,32,amber,'it',alpha=ease(.9,1.31,dt)*out,track=1.1)

    def expose(self, i, n=4):
        c = self.ctx
        self.index = i
        self.s = self.center = 1 if i<END else 3
        self.frame_no = i
        self.mixfb.use()
        self.mixfb.clear()
        c.disable(gl.BLEND|gl.DEPTH_TEST)
        from tools.render import filament as signal
        events=signal.active(i)
        for j in range(n):
            # Sub-exposures keep their parent frame for captions and score marks.
            timecode = (i+getattr(self,'phase_offset',0.)+((j+.5)/n-.5)*0.22)/FPS
            self.t = timecode
            self.aa = ((radical(j+1,2)-.5)*1.85/self.w,(radical(j+1,3)-.5)*1.85/self.h)
            self.prog['aa'] = self.aa
            self.f0.use()
            self.f0.clear()
            self.pic('mind').use(2)
            pg = self.journal.program
            pg['shift'] = self.aa
            pg['timeline'] = (timecode,timecode,(timecode-GRID['bar0'])/GRID['beat'],0.)
            self.journal.render(vertices=3)
            c.enable(gl.BLEND)
            self.atlas.use(0)
            self.title(timecode)
            if any(events):signal.expose(self,timecode,events)
            self.flush()
            self.mixfb.use()
            c.blend_func=gl.ONE,gl.ONE
            self.surface0.use(0)
            self.surface1.use(1)
            mix = self.mixer.program
            mix['weight'] = 1/n
            mix['motion'] = (0.,0.,0.,0.)
            mix['nextTransform'] = mix['transform'] = (1.,.5,.5,0.)
            mix['emulsion'] = 0.
            mix['iris'] = (.5,.5,1.,0.)
            self.mixer.render(vertices=3)
            c.blend_func = gl.SRC_ALPHA,gl.ONE_MINUS_SRC_ALPHA
            c.disable(gl.BLEND)
        # Date ink goes through a separate, unblurred plate.
        self.legend(i if i<=125 else AT[3]+i-END)
        self.output.use()
        self.mixtex.build_mipmaps(max_level=7 if self.w>1920 else 6)
        self.mixtex.use(0)
        if 6773<=i<7064 and 'whaleProof' in self.dev.program:
            from tools.compositing.sea.proof import posture
            self.dev.program['whaleProof']=14
            self.dev.program['whalePose']=posture(i/FPS)
        self.dev.program['warm'] = 0.
        self.dev.program['expo'] = (i/FPS,.237,.032,1.)
        self.dev.render(vertices=3)
        return self.output.read(components=4,alignment=1)


def graded(width,crf):
    return ['-vf',f'scale={width}:-2:flags=lanczos:out_color_matrix=bt709:out_range=tv,format=yuv420p',
        '-color_primaries','bt709','-colorspace','bt709','-color_trc','bt709',
        '-c:v','libx264','-profile:v','high','-crf',str(crf),'-preset','fast','-threads','10','-g','60']
