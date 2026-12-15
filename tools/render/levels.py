"""Two shadow cascades, a 3-D steam pass and a time-resolved camera shutter."""
from functools import lru_cache
import moderngl as gl, numpy as np, cv2
from .forge import ASSETS, P, lens, geometry, CHIMNEYS
from .city.compute import Engine
from scenes.reels import vs

def matrix(eye,axes,f):
    b=np.eye(4);b[:3,:3]=axes;b[:3,3]=-axes@eye
    return np.array([[1.125*f,0,0,0],[0,2*f,0,0],[0,0,1.000034,-.024],[0,0,1,0]])@b

def lightspace(center,r):
    d=np.array([.17,.88,.44]);d/=np.linalg.norm(d)
    v=np.cross([0,0,1],d);v/=np.linalg.norm(v)
    b=np.eye(4)
    b[:3,:3]=np.array([v,np.cross(d,v),-d])/np.array([[r],[r],[r*2.6]])
    b[:3,3]=-b[:3,:3]@center
    return b

@lru_cache(None)
def city():return Engine().build()

def write(pr,k,m):pr[k].write(np.asarray(m.T,dtype='f').tobytes())
def read(name):return (P/name).read_text('utf8')
def texture(c,x):
    t=c.texture((x.shape[1],x.shape[0]),3,x.tobytes(),alignment=1)
    t.build_mipmaps()
    t.filter=gl.LINEAR_MIPMAP_LINEAR,gl.LINEAR
    t.anisotropy=8.
    return t

class District:
    def __init__(self,a,composite):
        c=self.ctx=a.ctx
        self.a,self.composite=a,composite
        self.program=composite.program
        self.stage=pg=c.program(vertex_shader=read('industry.vert'),fragment_shader=read('industry.frag'))
        pg['nearSun']=14;pg['farSun']=15;pg['atlas']=13;pg['dieNormal']=8;pg['stator']=16
        # Supersample the geometry buffers separately from temporal integration.
        sz=(a.w*3//2,a.h*3//2)
        self.color=c.texture(sz,4,dtype='f2')
        self.speed=c.texture(sz,2,dtype='f2')
        pg['raster']=sz
        self.fb=c.framebuffer([self.color,self.speed],c.depth_renderbuffer(sz))
        terrain=c.program(vertex_shader=read('city/range.vert'),fragment_shader=read('city/range.frag'))
        terrain['raster']=sz
        terrain['land']=12
        self.land=c.texture((4096,384),4,(ASSETS/'metropolis'/'range.f16').read_bytes(),dtype='f2')
        self.land.use(12)
        # Polar grid. Wrap the seam at each latitude, including its normals.
        start=np.arange(383*4096,dtype='u4')
        end=start+1
        end[4095::4096]-=4096
        triangles=np.column_stack((start,end,start+4096,start+4096,end,end+4096))
        self.ridges=c.vertex_array(terrain,[],c.buffer(triangles))
        self.fog=c.texture((a.w//2,a.h//2),4,dtype='f2')
        self.weather=c.texture((a.w//2,a.h//2),4,dtype='f2')
        self.fogfb=c.framebuffer([self.fog,self.weather])
        self.program['atmosphere']=7
        for tex in [self.color,self.speed,self.fog,self.weather]:
            tex.repeat_x=tex.repeat_y=False
        smoke=c.program(vertex_shader=vs,fragment_shader=read('city/vapor.frag'))
        self.vapor=c.vertex_array(smoke,[])
        smoke['source']=4;smoke['turbulence']=3
        smoke['chimneys'].write(np.array(CHIMNEYS,'f').tobytes())
        from scipy.ndimage import gaussian_filter
        noise=gaussian_filter(np.random.default_rng(346).normal(size=(96,96,96)),1.13,mode='wrap')
        self.cloud=c.texture3d((96,96,96),1,np.clip(127+noise*465,0,255).astype('u1').tobytes())
        self.cloud.use(3)
        atlas=ASSETS/'metropolis'
        self.metal=texture(c,cv2.imread(str(atlas/'relief.png'))[::-1,:,::-1])
        self.stator=texture(c,cv2.imread(str(atlas/'stator.png'))[::-1,:,::-1])
        self.stator.use(16)
        with np.load(atlas/'tooling.npz') as data:self.normal=texture(c,data['normal'])
        self.metal.use(13);self.normal.use(8)
        self.parts=[]
        for k,values in city().parts.items():
            p,i=geometry(k)
            pts,tri=c.buffer(p),c.buffer(i)
            instances=c.buffer(values)
            vao=c.vertex_array(pg,[(pts,'3f 3f 3f 3f','point','axis','metal','grade0'),
                (instances,'4f 4f 4f /i','location','dimensions','surface')],tri)
            r=np.max(np.abs(p[:,:3]),axis=0)
            bound=np.linalg.norm(values[:,4:7]*r,axis=1)
            if k=="convoy":bound+=10.  # include carriage motion along the viaduct
            if k=="shuttle":bound+=9.
            bound[values[:,11]!=0]+=1.6  # sweep of the six probe heads
            self.parts.append((k,vao,values,instances,bound))
        self.maps=[]
        c.enable(gl.DEPTH_TEST)
        c.disable(gl.BLEND)
        pg['passID']=1
        # Static civil works cast into both maps, independent of camera visibility.
        # Moving rotors receive the warehouse shadows, without baked-in blade ghosts.
        pg['F']=15077.
        for name,center,r in [('shadowA',[0.,-31.,9.],42.),('shadowB',[0.,0.,5.],163.)]:
            tex=c.depth_texture((4096,4096));tex.compare_func='<='
            tex.repeat_x=tex.repeat_y=False
            fb=c.framebuffer(depth_attachment=tex)
            fb.use();fb.clear(depth=1.)
            B=lightspace(center,r)
            write(pg,name,B);write(pg,'projection',B)
            for k,vao,v,buf,bounds in self.parts:
                if k not in ('field','fibre','node','rotor','tendon','bead','route','cascade','convoy','shuttle'):vao.render(instances=len(v))
            self.maps.append((tex,fb))
        for j,(t,fb) in enumerate(self.maps):t.use(14+j)
        pg['passID']=0
        self.centre=None
    def negative(self,f):
        c=self.ctx;stage=self.stage
        eye,basis,focus=lens(f)
        write(stage,'projection',matrix(eye,basis,focus))
        write(stage,'nextP',matrix(*lens(f+1.)))
        stage['eye']=tuple(eye);stage['F']=f
        write(self.program,'viewAxes',basis)
        self.program['optical']=focus
        self.program['altitude']=eye[2]
        self.program['vantage']=tuple(eye)
        c.enable(gl.DEPTH_TEST)
        c.disable(gl.BLEND)
        self.fb.use();self.fb.clear(.0,.0,.0,1200.,depth=1.)
        land=self.ridges.program
        write(land,'projection',matrix(eye,basis,focus))
        write(land,'nextP',matrix(*lens(f+1.)))
        land['eye']=tuple(eye)
        self.ridges.render()
        for k,vao,values,buf,bound in self.parts:
            # Sphere-cone test in camera space, including the whole swept rotor.
            if k=='field':
                vao.render(instances=1);continue
            d=(values[:,:3]-eye.astype('f'))@basis.astype('f').T
            x,y,z=d.T
            m=(z+bound>.0)&(np.abs(x)<.896*z/focus+1.81*bound)&(np.abs(y)<.506*z/focus+1.35*bound)
            if k in ('station','drum','spire','rackbank','insulator'):
                # Keep the outlying communities up to their actual ridgeline.
                # A short range cutoff swept a circular edge across the valley.
                m&=(z<452.)
            if not np.any(m):continue
            use=values[m];buf.write(use);vao.render(instances=len(use))
        c.disable(gl.DEPTH_TEST)
        self.color.build_mipmaps(max_level=7)
        self.color.use(4);self.speed.use(5)
        self.fogfb.use();self.fogfb.clear()
        smoke=self.vapor.program
        write(smoke,'basis',basis)
        smoke['eye']=tuple(eye);smoke['moment']=f;smoke['focal']=focus
        self.vapor.render(vertices=3)
        self.fog.use(6);self.weather.use(7)
        self.a.f0.use()
    def render(self,vertices):
        f=self.a.frame_no
        if 15030<=f<16195:
            if self.centre!=f:
                self.negative(f)
                self.centre=f
            self.program['centre']=float(f)
        self.composite.render(vertices=3)
