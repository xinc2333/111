"""Shared drawing routines for six optical studies."""
from engine.design import *
from optics.types import lettering
from pathlib import Path
import subprocess,sys,argparse,time
studies=[('contact',1,2,[.98,2.97]),('move',11,14,[20.736,21.144,22.033]),('invitation',32,33,[53.35,55.58]),('current',40,40,[75.66,78.18,80.88]),('theorem',78,79,[220.39,222.46,225.75]),('witness',89,91,[256.54,264.16,269.43])]
cuts=[0]+list(map(int,np.cumsum([r['frames'] for r in shots])))
def read(n):return Path('optics/'+n+'.glsl').read_text('utf-8-sig')
bone=(.982,.927,.822);black=(.056,.048,.042);hot=(1.28,.316,.086)
class Print(Stage):
 def __init__(self,width):
  super().__init__(width)
  self.end=self.ctx.vertex_array(self.ctx.program(vertex_shader=vs,fragment_shader=read('develop')),[])
  self.passes={}
 def start(self,k,t):
  n,l,h,_=studies[k-1]
  self.t=t;self.s=max(l,min(h,np.searchsorted(cuts,t*60,side='right')))
  self.row=shots[self.s-1]
  self.d=max(0,t-self.row['start']);self.u=self.d/self.row['duration']
  self.beat=(t-beats['bar0'])/beats['beat']
  self.low,self.mid,self.high=map(float,audio[round(t*60)])
  self.hit=exp(-7*(self.beat%1))*(.32+.68*self.low)
  self.flash=0.;self.fade=1.;self.zoom=0.;self.grain=.052;self.glow=.19
  self.scene.use();self.scene.clear();self.ctx.disable(gl.BLEND|gl.DEPTH_TEST)
  self.prog['scale']=self.w/1920
  if n not in self.passes:
   pg=self.ctx.program(vertex_shader=vs,fragment_shader=read('common')+'\n'+read(n))
   self.passes[n]=self.ctx.vertex_array(pg,[])
  v=self.passes[n];pg=v.program
  if 'gain' in pg:pg['gain']=1/3 if k==6 and t-shots[l-1]['start']<10.9 else 1.0
  for key,val in dict(res=(self.w,self.h),timeline=(t,t-shots[l-1]['start'],self.beat,self.hit)).items():
   if key in pg:pg[key]=val
  for j,(key,name) in enumerate([('paper','mind'),('folio','codex'),('memory','recall'),('tables','engrave')],2):
   if key in pg:self.pic(name).use(j);pg[key]=j
  if 'stones' in pg:pg['stones'].write(np.array(go,'f').tobytes())
  if k==3:
   from optics.town import Model
   if not hasattr(self,"model"):self.model=Model(self)
   self.model.draw(self,pg)
  if k==6 and t-shots[l-1]['start']<10.9:
   c=self.ctx
   c.enable(gl.BLEND)
   c.blend_func=gl.ONE,gl.ONE
   for dt in [-.0023,0.,.0023]:
    pg['timeline']=(t+dt,t-shots[l-1]['start']+dt,self.beat,self.hit)
    v.render(vertices=3)
   c.blend_func=gl.SRC_ALPHA,gl.ONE_MINUS_SRC_ALPHA
   c.disable(gl.BLEND)
  else:v.render(vertices=3)
  if k==4:
   c=self.ctx
   if not hasattr(self,"strips"):
    self.strips=c.vertex_array(c.program(vertex_shader=Path('optics/strips.vert').read_text('utf-8-sig'),fragment_shader=Path('optics/strips.frag').read_text('utf-8-sig')),[])
   c.enable(gl.DEPTH_TEST)
   self.pic("codex").use(4)
   self.strips.program['printAtlas']=4;self.strips.program['clock']=(self.d,self.hit)
   self.strips.render(mode=gl.TRIANGLE_STRIP,vertices=642,instances=5)
   c.disable(gl.DEPTH_TEST)
  self.ctx.enable(gl.BLEND);self.atlas.use(0)
  layers(self,k)
  return self.finish()
def verse(a,x=960,y=1013,ink=bone,active=hot,align=.5):
 if getattr(a,'caption_pass',False):return
 t=a.t
 for _,p,q,jp,l,r,cn,*rest in lyrics:
  if l<=t<r:a.text(cn,x,y,32,ink,'sc',align,ease(0,.089,t-l)*ease(0,.083,r-t),3.1)
  if p<=t<q:
   it=iter(rest[-1]);colors=[]
   for ch in jp:
    onset=next(it,p) if not ch.isspace() else p
    colors.append(active if onset<t else ink)
   a.text(jp,x,y-48,25,ink,'jp',align,ease(0,.077,t-p)*ease(0,.093,q-t),2.3,colors=colors)
def layers(a,k):
 row,s,u,t,d=a.row,a.s,a.u,a.t,a.d
 if k==1:
  f=ease(.35,.87,t)*ease(3.95,3.73,t)
  a.text(quotes[0][4],96,125,40,bone,'sc',0,f,1)
  a.text(quotes[0][6],98,190,26,hot,'it',0,f,1.35)
 if k>1:lettering(a,k)
 if k in (3,5):verse(a)
 if k==4:verse(a,96,994,align=0)
