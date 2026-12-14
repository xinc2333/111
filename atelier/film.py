from .ink import *
import director
import importlib,os
from math import gcd
ROOT=Path('atelier')
def src(n):return (ROOT/n).read_text('utf-8-sig')
# Selection by integer frame always precedes a sub-frame shutter offset.
REELS=[(1,10),(11,20),(21,31),(32,39),(40,48),(49,57),(58,63),(64,67),(68,73),(74,81),(82,88),(89,92)]
# incoming shot -> optical match type, duration (frames), anchor. Other edits cut directly.
joins={3:(1,14,.708,.51),4:(5,9,.633,.49),5:(6,9,.576,.46),6:(4,13,.65,.52),7:(2,9,.6,.46),8:(4,8,.62,.42),9:(1,10,.572,.52),10:(3,10,.613,.42),11:(5,8,.61,.47),15:(4,4,.589,.481),18:(5,6,.543,.48),21:(1,17,.903,.183),24:(4,12,.54,.445),25:(5,13,.56,.49),26:(6,11,.53,.5),28:(2,12,.64,.46),29:(6,13,.61,.45),30:(1,11,.66,.411),31:(2,12,.686,.43),32:(4,14,.62,.47),34:(3,16,.63,.43),35:(1,13,.585,.43),37:(4,12,.613,.43),39:(1,11,.604,.44),40:(1,23,.618,.47),41:(5,15,.56,.486),42:(5,12,.565,.462),44:(5,13,.538,.459),45:(6,14,.59,.454),46:(2,10,.54,.46),47:(1,15,.45,.43),48:(4,16,.636,.399),49:(6,13,.5,.471),50:(4,15,.764,.581),52:(2,14,.618,.43),54:(5,11,.59,.459),55:(3,13,.55,.453),58:(4,17,.711,.487),59:(6,14,.593,.419),60:(1,17,.68,.418),61:(1,12,.643,.46),63:(1,14,.678,.444),64:(2,13,.636,.451),65:(4,16,.677,.455),66:(2,12,.56,.395),67:(3,15,.617,.424),68:(3,14,.627,.488),69:(4,16,.63,.428),70:(2,13,.64,.47),71:(1,13,.663,.47),72:(4,17,.683,.416),74:(3,12,.572,.487),77:(3,10,.533,.49),78:(1,11,.56,.413),80:(4,17,.5,.49),83:(4,12,.596,.431),84:(1,11,.64,.431),85:(4,13,.618,.44),86:(4,12,.626,.434),87:(1,11,.63,.452),88:(4,12,.56,.448),89:(4,12,.5,.47)}
for transition in (18,25,29,31,35,39,42,44,45,67,68,74,77,80,85,86,87):joins.pop(transition,None)
studyIndex={s:j for j,(_,l,h,_) in enumerate(studies,1) for s in range(l,h+1)}
def identity(s):
 return ('first' if s<=20 else 'public' if s<=39 else 'voice' if s<=57 else 'lab' if s<=67 else 'limit')
def radical(i,base):
 a=0.;f=1/base
 while i:
  a+=(i%base)*f;i//=base;f/=base
 return a
def material(mod):
 code=src(mod+'.glsl')
 if mod=='limit':
  rock=ec.shader('sky.frag').split('float ocean(',1)[1].split('void main()',1)[0]
  coast='float ocean('+rock.replace('R(','rot(').replace('milk','ivory')
  nave=read('theorem').replace('vec3 render(vec2 p)','vec3 reflection(vec2 p)').replace('tables','plate').replace('uniform sampler2D plate;','')
  code=code.replace('// @portico',coast).replace('// @glass',nave)
 return read('common')+'\n'+src('stock.glsl')+'\n'+code
class Press(Print):
 def __init__(self,w,deep=False):
  super().__init__(w);c=self.ctx;self.deep=deep
  vertex=ec.shader('scene.vert').replace('uniform float scale;','uniform float scale;uniform vec2 aa;').rstrip()[:-1]+'\n gl_Position.xy+=gl_Position.w*aa;\n}'
  self.prog=c.program(vertex_shader=vertex,fragment_shader=ec.shader('scene.frag'))
  self.prog['letters']=0;self.prog['img']=1
  self.vao=c.vertex_array(self.prog,[(self.buf,'3f 3f 3f 4f 4f 3f /i','P','A','B','C','U','mode')])
  self.surface0=self.surf;self.f0=self.scene
  self.surface1=c.texture((w,self.h),4,dtype='f2')
  self.surface1.repeat_x=self.surface1.repeat_y=False
  self.f1=c.framebuffer([self.surface1],c.depth_renderbuffer(self.surface1.size))
  self.mixtex=c.texture((w,self.h),4,dtype='f4');self.mixtex.repeat_x=self.mixtex.repeat_y=False
  self.mixfb=c.framebuffer([self.mixtex])
  self.mixer=c.vertex_array(c.program(vertex_shader=vs,fragment_shader=src('resolve.frag')),[])
  self.mixer.program['page']=0;self.mixer.program['neighbour']=1;self.mixer.program['insert']=2
  self.dev=c.vertex_array(c.program(vertex_shader=vs,fragment_shader=src('print.frag')),[])
  if deep:self.output=c.framebuffer([c.texture((w,self.h),4,dtype='f2')])
  # Keep subtitles in film coordinates even during a lens transition.
  self.caption_pass=True
  self.line_tex=c.texture((w,self.h//6),4)
  self.line_tex.repeat_x=self.line_tex.repeat_y=False
  self.line_fb=c.framebuffer([self.line_tex])
  vtext=ec.shader('scene.vert').rstrip()[:-1]+'\n gl_Position.y=6.*gl_Position.y+5.*gl_Position.w;\n}'
  program=c.program(vertex_shader=vtext,fragment_shader=ec.shader('scene.frag'))
  program['letters']=0;program['img']=1;program['scale']=self.w/1920
  self.letters_vao=c.vertex_array(program,[(self.buf,'3f 3f 3f 4f 4f 3f /i','P','A','B','C','U','mode')])
  self.dev.program['verse']=1
  self.proofs={};self.sky={};self.framegrain=.036
  self.screentex={}
 def video(self,t):
  # Exact 30p insert with no repeated seeks at the edges of the shutter.
  idx=max(0,min(1797,int(30*t+.0001)))
  if idx not in self.screentex:
   if self.last+1!=idx:self.movie.set(1,idx)
   ok,frame=self.movie.read();assert ok
   self.last=idx
   if len(self.screentex)>=5:
    i=min(self.screentex);tex=self.screentex.pop(i)
   else:
    tex=self.ctx.texture((1920,1080),3);tex.swizzle='BGR1'
   tex.write(frame);self.screentex[idx]=tex
  return self.screentex[idx]
 def finish(self):
  if self.s==79:
   from .limit import constellations
   constellations(self)
  self.flush();self.ctx.disable(gl.BLEND|gl.DEPTH_TEST)
 def studio(self,s,t,back):
  c=self.ctx;self.scene=self.f1 if back else self.f0
  self.surf=self.surface1 if back else self.surface0
  self.prog['aa']=self.aa
  if s in studyIndex:
   self.xp=(1.,.5,.5,0.)
   name=studies[studyIndex[s]-1][0]
   if name not in self.passes:
    vert=vs.replace("out vec2 uv;","out vec2 uv;uniform vec2 jitter;").rstrip()[:-1]+"uv-=jitter*.5;}"
    body=read(name)
    if name=='theorem':
     body=body.replace('float black=S(-.53,.22,p.x);',src('ordinates.glsl')+'\n float black=S(-.53,.22,p.x);')
     body=body.replace('float f=S(.66,1.49,t);','p+=vec2(sin(133.*t),cos(157.*t))*.00274*exp(-sq((t-.719)/.073));')
    pg=c.program(vertex_shader=vert,fragment_shader=read("common")+"\n"+body)
    self.passes[name]=c.vertex_array(pg,[])
   pg=self.passes[name].program
   if 'jitter' in pg:pg['jitter']=self.aa
   return self.start(studyIndex[s],t)
  self.t=t;self.s=s;self.row=shots[s-1]
  self.d=max(0,t-self.row['start']);self.u=min(.99999,max(0,(t*60-cuts[s-1])/(cuts[s]-cuts[s-1])))
  self.beat=(t-beats['bar0'])/beats['beat']
  self.low,self.mid,self.high=map(float,audio[round(t*60)])
  self.hit=exp(-7*(self.beat%1))*(.32+.68*self.low)
  self.flash=0.;self.fade=1.;self.zoom=0.;self.grain=.032;self.glow=.18
  self.scene.use();self.scene.clear();c.disable(gl.BLEND|gl.DEPTH_TEST)
  self.prog['scale']=self.w/1920
  setting(self)
  mod=identity(s)
  if mod not in self.sky:
   fs=material(mod)
   self.sky[mod]=c.vertex_array(c.program(vertex_shader=vs,fragment_shader=fs),[])
  sky=self.sky[mod];pg=sky.program
  for k,val in dict(timeline=(t,self.d,self.beat,self.hit),U=self.u,shift=(-self.aa[0]*.88889,self.aa[1]*.5),res=(self.w,self.h),gain=1.,shot=s,pale=int(self.light)).items():
   if k in pg:pg[k]=val
  for j,(k,n) in enumerate([('paper','mind'),('memory','recall'),('plate','engrave'),('contactSheet','photos'),('folio','codex')],2):
   if k in pg:self.pic(n).use(j);pg[k]=j
  if 'pieces' in pg:
   table=np.zeros((32,4),'f')
   for j,(x,y,v) in enumerate(boards[min(3,int(self.u*4.21))]):table[j]=[x-3.5,y-3.5,'pnbrqk'.index(v.lower())+1,1. if v.isupper() else -1.]
   pg['pieces'].write(table.tobytes())
  sky.render(vertices=3)
  c.enable(gl.BLEND);self.atlas.use(0)
  importlib.import_module('atelier.'+mod).draw(self)
  if s!=92:inscription(self)
  self.finish()
 def captions(self,i,center):
  self.t=i/60;self.s=center
  c=self.ctx
  self.line_fb.use();self.line_fb.clear()
  if 26.88<=self.t<237.04:
   # Three coverage channels allow the photographic print to develop the two languages independently.
   self.ink=(1.,0.,0.);self.aux=(0.,1.,0.);self.acc=(0.,0.,1.)
   c.enable(gl.BLEND)
   self.atlas.use(0)
   c.blend_func=gl.SRC_ALPHA,gl.ONE_MINUS_SRC_ALPHA,gl.ONE,gl.ONE_MINUS_SRC_ALPHA
   self.vao,self.letters_vao=self.letters_vao,self.vao
   # Align the first chorus with the left edge of the moving sheet, on its own lyric boundaries.
   slide=ease(74.28,74.521,self.t)*(1.-ease(80.089,80.245,self.t))
   verse_flow(self,960-864*slide,1013-18*slide,.5-.5*slide)
   self.flush()
   self.vao,self.letters_vao=self.letters_vao,self.vao
   c.blend_func=gl.SRC_ALPHA,gl.ONE_MINUS_SRC_ALPHA
   c.disable(gl.BLEND)
  self.line_tex.use(1)
 def expose(self,i,n=1):
  c=self.ctx;center=np.searchsorted(cuts,i,side='right')
  self.index=i;self.center=center
  c.disable(gl.BLEND|gl.DEPTH_TEST);self.mixfb.use();self.mixfb.clear()
  join=0
  for z in [center,center+1]:
   if z in joins and abs(i-cuts[z-1])<joins[z][1]/2:join=z
  width=.27 if center in (19,21,22,23,25,26,27,31,46,55,56,57,65,66) else .46
  for j in range(n):
   sub=((j+.5)/n-.5)*width
   f=i+sub
   self.aa=(0.,0.) if n==1 else ((radical(j+1,2)-.5)*1.69/self.w,(radical(j+1,3)-.5)*1.69/self.h)
   k,w,cx,cy=(0,0.,.5,.5) if not join else joins[join]
   q=0. if not join else sat(.5+(f-cuts[join-1])/w)
   s=center if not join else join-1
   self.studio(s,max(cuts[s-1]+.00001,min(f,cuts[s]-.00001))/60,False)
   xp=self.xp;fade=self.fade;flash=self.flash
   if join:
    self.studio(join,max(cuts[join-1]+.00001,min(f,cuts[join]-.00001))/60,True)
    fade=lerp(fade,self.fade,q);flash=lerp(flash,self.flash,q)
   self.mixfb.use();c.enable(gl.BLEND);c.blend_func=gl.ONE,gl.ONE
   self.surface0.use(0);self.surface1.use(1)
   pg=self.mixer.program;pg['weight']=1/n;pg['motion']=(0.,0.,q,k)
   pg['nextTransform']=self.xp
   pg['emulsion']=f/60 if s==41 else 0.
   if s==41 and f>5260.:self.video(0).use(2)
   pg['iris']=(cx,cy,fade,flash);pg['transform']=xp
   self.mixer.render(vertices=3);c.blend_func=gl.SRC_ALPHA,gl.ONE_MINUS_SRC_ALPHA
  c.disable(gl.BLEND|gl.DEPTH_TEST)
  self.captions(i,center)
  self.output.use()
  self.mixtex.build_mipmaps(max_level=6);self.mixtex.use(0)
  glow=.125 if center in (4,7,19,25,28,29,30,31,41,45,48,51,54,58,62,66,70,82,84,85,87) else .29
  if center==92:glow=.0
  self.dev.program['expo']=(i/60,glow,.0 if center in (73,92) else .035,1.)
  self.dev.render(vertices=3)
  return self.output.read(components=4,alignment=1,dtype='f2' if self.deep else 'f1')
