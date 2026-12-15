import moderngl as gl, numpy as np, cv2, math, json, glob, re, functools
from PIL import Image,ImageFont,ImageDraw
from pathlib import Path
from math import sin,cos,pi,exp,sqrt,tau
from functools import lru_cache
_timeline = json.loads(Path('assets/data/timeline.json').read_text('utf8'))
shots = _timeline['shots']
quotes = _timeline['quotes']
lyrics = _timeline['lyrics']
go = _timeline['go']
boards = _timeline['boards']
beats = json.loads(Path('assets/audio/beats.json').read_text('utf8'))
audio=np.load('assets/data/audio.npy')
def sat(x):return min(1,max(0,x))
def smooth(x):
 x=sat(x);return 4*x**3 if x<.5 else 1.-4*(1.-x)**3
def ease(a,b,x):return smooth((x-a)/(b-a))
def lerp(a,b,x):return a+(b-a)*x
def ry(a):return np.array([[cos(a),0,sin(a)],[0,1,0],[-sin(a),0,cos(a)]],dtype='f')
def rx(a):return np.array([[1,0,0],[0,cos(a),-sin(a)],[0,sin(a),cos(a)]],dtype='f')
def rz(a):return np.array([[cos(a),-sin(a),0],[sin(a),cos(a),0],[0,0,1]],dtype='f')
W=(1.05,.96,.81); O=(1.65,.55,.11); G=(1.28,.86,.44); B=(.45,.8,1.12); D=(.07,.071,.076);K=(.032,.035,.042);R=(1,.27,.16);J=(.48,1,.75);I=(1,1,1);M=(.6,.63,.66)
def mul(c,f):return tuple(a*f for a in c)
def vec(x,y,z=0):return np.stack(np.broadcast_arrays(x,y,z),-1).astype('f')
def xyz(p):return (*p,0) if len(p)==2 else p
from engine.typecase import font,FONTS,layout as compose_line
def shader(n):return Path('engine/'+n).read_text('utf-8-sig')
vs='''#version 430
out vec2 uv;
void main(){uv=vec2((gl_VertexID<<1)&2,gl_VertexID&2);gl_Position=vec4(uv*2.-1.,0.,1.);}'''
class Stage:
 face_font=staticmethod(font)
 def __init__(self,width):
  self.w=width;self.h=width*9//16
  c=self.ctx=gl.create_standalone_context(require=430)
  # ModernGL binds a scratch texture on writes and mipmap generation.
  # Its default may alias stockScan (15) and overwrite the paper binding
  # for the rest of an exposure. Keep it clear of scene samplers 0..16.
  c.default_texture_unit=c.info['GL_MAX_COMBINED_TEXTURE_IMAGE_UNITS']-1
  print(c.info['GL_RENDERER'],self.w,self.h,flush=True)
  self.surf=c.texture((self.w,self.h),4,dtype='f2');self.surf.repeat_x=self.surf.repeat_y=False
  self.scene=c.framebuffer([self.surf],c.depth_renderbuffer(self.surf.size))
  self.output=c.simple_framebuffer(self.surf.size,components=4)
  self.atlas_size=16384 if self.w>1920 else 8192
  self.atlas=c.texture((self.atlas_size,self.atlas_size),1)
  self.gx=self.gy=self.gh=0
  self.prog=c.program(vertex_shader=shader('scene.vert'),fragment_shader=shader('scene.frag'))
  self.buf=c.buffer(reserve=80*260000,dynamic=True)
  self.vao=c.vertex_array(self.prog,[(self.buf,'3f 3f 3f 4f 4f 3f /i','P','A','B','C','U','mode')])
  self.arr=np.empty((260000,20),'f');self.n=0
  self.bg=c.vertex_array(c.program(vertex_shader=vs,fragment_shader=shader('sky.frag')),[])
  self.end=c.vertex_array(c.program(vertex_shader=vs,fragment_shader=shader('lens.frag')),[])
  self.prog['letters']=0;self.prog['img']=1
  self.movie=cv2.VideoCapture('assets/tokyo.mp4')
  self.film=c.texture((1920,1080),3);self.film.swizzle='BGR1';self.last=-1
  self.pic('mind').use(2);self.bg.program['paper']=2
  self.pic('photos').use(3);self.bg.program['photos']=3
  c.blend_func=gl.SRC_ALPHA,gl.ONE_MINUS_SRC_ALPHA
  self.tex=self.film
  self.depth=False
 @lru_cache(None)
 def pic(self,n):
  im=Image.open(next(Path('assets/data').glob(n+'.*'))).convert('RGBA')
  x=self.ctx.texture(im.size,4,im.tobytes());x.build_mipmaps();x.repeat_x=x.repeat_y=False
  return x
 def video(self,t):
  i=max(0,int(t*30))
  if self.last!=i:
   if self.last+1!=i:self.movie.set(1,i)
   self.film.write(self.movie.read()[1]);self.last=i
  return self.film
 def begin(self,t):
  self.t=t;self.s=1+sum(t>=x["end"]-1e-6 for x in shots[:-1]);self.row=shots[self.s-1]
  self.d=t-self.row['start'];self.u=self.d/self.row['duration'];self.beat=(t-beats['bar0'])/beats['beat']
  self.low,self.mid,self.high=map(float,audio[round(t*60)])
  self.hit=exp(-6*(self.beat%1))*(.32+.68*self.low)
  self.flash=0.;self.fade=1.;self.zoom=0.;self.grain=.031;self.glow=.26
  self.scene.use();self.scene.clear();self.ctx.disable(gl.BLEND|gl.DEPTH_TEST)
  self.prog['scale']=self.w/1920
  self.bg.program['clock']=(t,self.u,self.hit,self.mid)
  self.bg.program['shot']=self.s
  if self.s>=89:self.pic("history").use(3)
  self.bg.render(vertices=3)
  self.ctx.enable(gl.BLEND);self.atlas.use(0)
 def finish(self):
  self.flush();self.ctx.disable(gl.BLEND|gl.DEPTH_TEST)
  self.surf.build_mipmaps(max_level=6);self.surf.use(0)
  self.output.use()
  self.end.program['settings']=(self.t,self.glow,self.grain,self.zoom)
  self.end.program['light']=(self.flash,self.fade)
  self.end.render(vertices=3)
  return self.output.read(components=4,alignment=1)
 def ztest(self,v):
  self.flush();self.depth=v
  if v:self.ctx.enable(gl.DEPTH_TEST)
  else:self.ctx.disable(gl.DEPTH_TEST)
 def flush(self):
  if self.n:
   self.tex.use(1);self.buf.orphan();self.buf.write(self.arr[:self.n])
   self.vao.render(vertices=6,instances=self.n);self.n=0
 def alloc(self,n):
  if self.n+n>len(self.arr):self.flush()
  i=self.n;self.n+=n;return self.arr[i:self.n]
 def obj(self,p,a,b,c=W,alpha=1,k=0,uv=(0,0,1,1),r=0,q=0):
  if alpha<=0:return
  self.alloc(1)[0]=(*xyz(p),*xyz(a),*xyz(b),*c,alpha,*uv,k,r,q)
 def many(self,p,a,b,c=W,alpha=1,k=0,r=0,q=0,uv=(0,0,1,1)):
  p=np.asarray(p).reshape(-1,3)
  if not len(p):return
  m=self.alloc(len(p));m[:,:3]=p;m[:,3:6]=a;m[:,6:9]=b;m[:,9:12]=c;m[:,12]=alpha;m[:,13:17]=uv;m[:,17]=k;m[:,18]=r;m[:,19]=q
 def rect(self,x,y,w,h,c=W,alpha=1,r=0,a=0,z=0):
  self.obj((x,y,z),(w*cos(a),w*sin(a)),(-h*sin(a),h*cos(a)),c,alpha,0,r=r)
 def disc(self,x,y,r,c=W,alpha=1,z=0):self.obj((x,y,z),(r*2,0),(0,r*2),c,alpha,1)
 def sparks(self,p,size,c=W,alpha=1,k=2):
  self.many(p,vec(size,0),vec(0,size),c,alpha,k)
 def flare(self,x,y,r,c=O,alpha=1,z=0):self.obj((x,y,z),(r,0),(0,r),c,alpha,2)
 def line(self,x,y,X,Y,c=W,w=1,alpha=1,z=0):
  self.obj((x,y,z),(X,Y,z),(w,0,0),c,alpha,3)
 def lines(self,p,end,c=W,w=1,alpha=1):self.many(p,end,vec(w,0),c,alpha,3)
 def path(self,p,c=W,w=1,alpha=1):self.lines(p[:-1],p[1:],c,w,alpha)
 def ring(self,x,y,r,c=W,w=1,alpha=1,rot=None,z=0,arc=tau,start=0):
  a=np.linspace(start,start+arc,int(30+abs(arc)*min(48,abs(r)*.15)))
  p=vec(r*np.cos(a),r*np.sin(a))
  if rot is not None:p=p@rot.T
  self.path(p+(x,y,z),c,w,alpha)
 def box(self,p,size,rot=np.eye(3),c=W,alpha=1):
  p=np.asarray(p).reshape(-1,3);size=np.broadcast_to(size,p.shape)
  for i in range(3):
   j=(i+1)%3;k=(i+2)%3
   n=rot[:,i]
   for sign in [-1,1]:
    if np.all(((vec(960,540,1500)-p)@n)*sign<=0):continue
    shade=.32+.61*max(0,n@np.array([-.46,-.81,.36])*sign)
    self.many(p+sign*size[:,i:i+1]*n*.5,size[:,j:j+1]*rot[:,j],size[:,k:k+1]*rot[:,k],np.asarray(c)*shade,alpha,6)
 def image(self,name,x,y,w,h,c=I,alpha=1,z=0,rot=None,uv=(0,0,1,1),k=5,r=0):
  tex=self.pic(name) if isinstance(name,str) else name
  if tex!=self.tex:self.flush();self.tex=tex
  a,b=(w,0),(0,h)
  if rot is not None:a,b=rot[:,0]*w,rot[:,1]*h
  self.obj((x,y,z),a,b,c,alpha,k,uv,r)
 @lru_cache(None)
 def glyph(self,f,ch,res):
  px=res*(2 if self.w>1920 else 1)
  A=self.atlas_size
  ft=self.face_font(f,px);adv=ft.getlength(ch)/px
  l,t,r,b=ft.getbbox(ch,anchor='ls');w=r-l+6;h=b-t+6
  if self.gx+w>=A:self.gx=0;self.gy+=self.gh+2;self.gh=0
  x,y=self.gx,self.gy;self.gx+=w+2;self.gh=max(self.gh,h)
  assert y+h<A,(f,ch,px,y)
  im=Image.new('L',(w,h));ImageDraw.Draw(im).text((3-l,3-t),ch,font=ft,fill=255,anchor='ls')
  self.atlas.write(im.tobytes(),viewport=(x,y,w,h))
  return adv,(l-3+w/2)/px,(t-3+h/2)/px,w/px,h/px,(x/A,y/A,w/A,h/A)
 @lru_cache(30000)
 def layout(self,txt,f,res):
  return compose_line(self,str(txt),f,res)
 def text(self,txt,x,y,size,c=W,f='sc',align=0,alpha=1,track=0,mw=1800,z=0,rot=None,limit=None,colors=None):
  if not txt or alpha<=0:return 0
  txt=str(txt);res=112 if size<60 else 160 if size<115 else 224
  glyphs,w=self.layout(txt,f,res);size=min(size,(mw-track*(len(txt)-1))/w)
  width=w*size+track*(len(txt)-1);pen=-width*align
  for i,(adv,dx,dy,gw,gh,uv) in enumerate(glyphs):
   if limit!=None and i>=limit:break
   if not txt[i].isspace():
    X=pen+dx*size;Y=(dy+.36)*size;co=c if colors is None else colors[i]
    if rot is None:self.obj((x+X,y+Y,z),(gw*size,0),(0,gh*size),co,alpha,4,uv)
    else:self.obj((x,y,z)+rot[:,0]*X+rot[:,1]*Y,rot[:,0]*gw*size,rot[:,1]*gh*size,co,alpha,4,uv)
   pen+=adv*size+track
  return width
