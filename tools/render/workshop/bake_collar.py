"""Render subpixel material mattes for the collar contact shadow."""
from functools import lru_cache
import importlib.util
import sys
import numpy as np
import cv2,moderngl as gl
from scenes.suit import grid,r
from tools.render.workshop.contact import lens,mesh,FIRST,END,FILE
import hashlib,json

from .sunset import DST as BASE
@lru_cache(6)
def suit(layer):
    folder=BASE/layer
    spec=importlib.util.spec_from_file_location('garment',folder/'suit.py')
    mod=importlib.util.module_from_spec(spec)
    sys.path.insert(0,str(folder))
    try:spec.loader.exec_module(mod)
    finally:sys.path.pop(0)
    return mod
class Matte:
    def __init__(self):
        c=self.c=gl.create_standalone_context(require=430)
        self.prog=c.program(vertex_shader="""#version 430
        uniform mat3 orientation;
        uniform vec3 eye;
        uniform vec2 origin;
        uniform float factor;
        in vec3 co;
        in float sel;
        in vec2 coords;
        out vec2 uv;
        flat out int skin;
        void main(){
          vec3 v=orientation*(co-eye);
          float w=-v.z;
          vec2 pos=origin*w+v.xy*vec2(factor,-factor);
          gl_Position=vec4(pos/512.-w,.027*w*w,w);
          uv=coords;
          skin=int(sel+.01);
        }""",fragment_shader="""#version 430
        in vec2 uv;
        flat in int skin;
        uniform sampler2D picture;
        out vec2 coverage;
        void main(){
          if(skin==2&&texture(picture,uv).r<.5)discard;
          coverage=vec2(skin>0?1.:0.,skin==1?1.:0.);
        }""")
        d=3072
        self.fb=c.framebuffer([c.renderbuffer((d,d),2)],c.depth_renderbuffer((d,d)))
        c.enable(gl.DEPTH_TEST)
        self.fb.use()
        source=cv2.imread(str(BASE/'desk'/'head.png'),-1)
        alpha=source[:,:,3]
        self.alpha=c.texture((alpha.shape[1],alpha.shape[0]),1,alpha.tobytes())
        self.alpha.repeat_x=self.alpha.repeat_y=False
        self.alpha.build_mipmaps()
        self.alpha.use(0)
        u,w=np.meshgrid(np.linspace(0,1,193),np.linspace(0,1,193))
        self.uv=np.column_stack([u.ravel(),w.ravel()])
        self.tri=grid(193,193)
    def part(self,vertices,faces):
        c=self.c
        vb=c.buffer(np.asarray(vertices,dtype='f').tobytes())
        ib=c.buffer(np.asarray(faces,dtype='i').tobytes())
        va=c.vertex_array(self.prog,[(vb,'3f 1f 2f','co','sel','coords')],index_buffer=ib)
        va.render()
        va.release(); vb.release(); ib.release()
    def draw(self,i,layer):
        (vertices,idx),head,_=suit(layer).key(i/60.)
        center,nod,eye,orient,shift,focal,_=lens(i)
        assert np.max(np.abs(head[:3]-center))<.00001
        self.prog['orientation'].write(orient.astype('f').tobytes())
        self.prog['eye'].value=tuple(eye)
        self.prog['origin'].value=tuple(np.array([1280.,720.])+np.array([1280.,-720.])*shift)
        self.prog['factor'].value=focal*2560/36
        self.fb.clear(0.,0.,0.,1.,depth=1.)
        self.part(np.column_stack([vertices[:,:3],vertices[:,9]==3,vertices[:,10:12]]),idx)
        self.part(np.column_stack([mesh(i,self.uv*1254),np.full(len(self.uv),2.),self.uv]),self.tri)
        buf=self.fb.read(components=2,alignment=1)
        raw=np.frombuffer(buf,'uint8').reshape(3072,3072,2)
        return cv2.resize(raw,(1024,1024),interpolation=cv2.INTER_AREA)
    def frame(self,i):
        # The hand refinement makes no change to this region. During the
        # last registered wardrobe overlap match the actual plate blend.
        name='coat' if i<=9638 else 'hands' if i<9643 else 'edge' if i<9652 else 'fall' if i<9670 else 'far' if i<9687 else 'desk'
        if 9676<=i<=9686:
            f=r(9675,9687,i)
            return cv2.addWeighted(self.draw(i,'far'),1.-f,self.draw(i,'desk'),f,0.)
        return self.draw(i,name)

def bake():
    m=Matte()
    tmp=FILE.with_suffix('.stage.npz')
    np.savez_compressed(tmp,**{str(i):m.frame(i) for i in range(FIRST,END)})
    tmp.replace(FILE)
    report=dict(first=FIRST,last=END-1,frames=END-FIRST,
                sha256=hashlib.sha256(FILE.read_bytes()).hexdigest(),
                shape=[1024,1024,2],samples=9)
    (BASE/'collar.json').write_text(json.dumps(report,indent=2)+'\n','utf8')
    print(report)
if __name__=='__main__':bake()
