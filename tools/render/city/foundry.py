"""Bake four orthographic reliefs in the current directory with Blender and Metal.
The die measures 4 × 4 mm. X and Y coordinates use millimetres.
"""
from math import pi,cos,sin
from pathlib import Path
import json,bpy,numpy as np,hashlib
from mathutils import Vector
rng=np.random.default_rng(1688)
s=bpy.context.scene
bpy.ops.object.select_all(action='SELECT')
bpy.ops.object.delete(use_global=False)
s.render.engine='CYCLES'
prefs=bpy.context.preferences.addons['cycles'].preferences
prefs.compute_device_type='METAL'
prefs.refresh_devices()
for d in prefs.devices:d.use=d.type=='METAL'
gpus=[d.name for d in prefs.devices if d.use]
assert gpus
s.cycles.device='GPU'
s.render.resolution_percentage=100
s.render.resolution_x=s.render.resolution_y=4096
s.cycles.samples=192
s.cycles.use_denoising=True
s.cycles.use_adaptive_sampling=False
s.cycles.max_bounces=5
s.cycles.sample_clamp_indirect=4
s.render.image_settings.file_format='PNG'
s.render.image_settings.color_depth='16'
s.render.image_settings.color_mode='RGB'
s.render.film_transparent=False
s.world.use_nodes=True
s.world.node_tree.nodes.get('Background').inputs[0].default_value=(.12,.083,.051,1)
s.view_settings.view_transform='AgX'
mats=[]
for i,(c,w,e) in enumerate([((.051,.039,.031),.38,0),((.19,.149,.107),.31,0),((.53,.249,.064),.25,0),
                           ((.031,.025,.022),.52,0),((.66,.52,.37),.36,0),((1,.21,.014),.24,3.4),
                           ((1.,.72,.4),.19,4.5)]):
    m=bpy.data.materials.new('oxide%02d'%i);m.use_nodes=True
    bs=m.node_tree.nodes.get('Principled BSDF').inputs
    bs['Base Color'].default_value=(*c,1);bs['Metallic'].default_value=.81
    bs['Roughness'].default_value=w
    if e:
        bs['Emission Color'].default_value=(*c,1)
        bs['Emission Strength'].default_value=e
    mats.append(m)
verts=[];faces=[];inks=[]
def prism(x,y,w,h,z,mat,cut=.09):
    a,b=w*.5,h*.5
    d=min(a,b)*cut
    profile=[(-a+d,-b),(a-d,-b),(a,-b+d),(a,b-d),(a-d,b),(-a+d,b),(-a,b-d),(-a,-b+d)]
    lathe(x,y,profile,z,mat)
def lathe(x,y,profile,z,mat):
    a=len(verts);n=len(profile)
    for scale,h in ((1.,-.003),(1.,z*.93),(.965,z)):
        verts.extend((x+u*scale,y+v*scale,h) for u,v in profile)
    for k in range(2):
        for j in range(n):
            b=a+k*n;u=b+j;v=b+(j+1)%n
            faces.append((u,v,v+n,u+n));inks.append(mat)
    faces.append(tuple(range(a+2*n,a+3*n)));inks.append(mat)
def dot(x,y,r,z,mat):
    lathe(x,y,[(cos(a*pi/8)*r,sin(a*pi/8)*r) for a in range(16)],z,mat)
# Top left, a cascade of sealed coolant doors with catch, vent, contacts and OLEDs.
prism(-1,1,2,2,.012,3)
for i in range(4):
    x=-1.75+i*.5
    for j in range(14):
        y=.085+.141*j
        prism(x,y,.468,.135,.045,0)
        prism(x-.037,y,.291,.107,.051,3)
        for u in range(22):
            prism(x-.171+.0126*u,y,.006,.09,.058,1)
        for side in [-1,1]:
            prism(x+side*.208,y,.028,.112,.065,2 if i%2 else 1)
            for h in [-.037,.037]:dot(x+side*.208,y+h,.008,.07,4)
        for l in range(4):
            for h in range(2):
                dot(x+.131+h*.034,y-.039+.026*l,.007,.066,int(rng.choice([3,3,3,2,5,6])))
    for u in [-.239,.239]:prism(x+u,1,.011,1.974,.079,2)
# Top right, buttress / deep slit windows / service gantries.
prism(1,1,2,2,.009,3)
for i in range(32):
    x=.03125+.0625*i
    height=rng.uniform(.022,.081)
    prism(x,1,.058,1.99,height,0 if i%4 else 1)
    prism(x-.022,1,.006,1.99,height+.008,2)
    for j in range(24):
        y=.049+.082*j
        prism(x,y,.041,.07,height+.004,3)
        for k in range(3):
            prism(x,y-.024+.022*k,.032,.008,height+.01,int(rng.choice([0,1,1,2,5,6],p=[.33,.32,.2,.08,.05,.02])))
for y in [.014,.052,.35,.37,1.62,1.74,1.93,1.98]:
    prism(1,y,2,.013,.12,2)
    for x in np.arange(.025,2,.125):prism(x,y,.096,.007,.125,int(rng.choice([1,2,2,5])))
# Lower left, etched memory die, staggered bond pads and bus paths.
prism(-1,-1,2,2,.012,0)
for i in range(8):
    for j in range(8):
        x=-1.875+.25*i;y=-1.875+.25*j
        prism(x,y,.236,.234,.023,2)
        prism(x,y,.224,.223,.024,3)
        for k in range(10):
            t=k*.019
            prism(x-.087+t,y-.024,.007,.142,.027,2 if k%3 else 1)
            prism(x-.087+t,y+.06,.011,.023,.031,4)
            prism(x-.087+t,y+.091,.012,.014,.031,2)
for i in range(27):
    a=.008*i
    prism(-1.71+a,-1.53,.004,.928,.034,2)
    prism(-1.35+a*.5,-1.99+a,.75-a,.004,.037,2)
# Lower right, steam plant piping, inspection hatches and blower heads.
prism(1,-1,2,2,.012,0)
for j in range(16):
    for k in range(19):
        x=.066+k*.104;y=-1.94+j*.125
        prism(x,y,.098,.119,rng.uniform(.018,.048),int(rng.choice([3,1,0])))
for j in range(9):
    x=.037+j*.24
    for k in range(4):
        prism(x+.014*k,-1,.009,1.99,.065,2 if k<2 else 1)
    for k in range(15):prism(x+.019,-.058-.13*k,.068,.014,.067,1)
for i in range(4):
    for j in range(4):
        x=.19+.483*i;y=-.21-.50*j
        for r,h,m in [(.102,.073,1),(.091,.077,2),(.081,.081,0),(.03,.09,4)]:
            dot(x,y,r,h,m)
        for a in np.arange(24)*pi/12:
            dot(x+.068*cos(a),y+.068*sin(a),.0075,.084,1 if int(a*10)%5 else 2)
# Concentric heat-exchanger fins, recessed fasteners and bus link contacts.
for i in range(4):
    for j in range(4):
        x=.19+.483*i;y=-.21-.50*j
        for a in np.arange(64)*pi/32:
            blade=[(r*cos(a+b),r*sin(a+b)) for r,b in ((.028,.08),(.064,.0),(.064,.036),(.028,.118))]
            lathe(x,y,blade,.092,1 if i%2 else 2)
for i in range(8):
    for j in range(8):
        x=-1.875+.25*i;y=-1.875+.25*j
        for a in range(21):
            for d in (-1,1):dot(x+d*.104,y-.09+.009*a,.0022,.041,4)
mesh=bpy.data.meshes.new('Milled brass, four fields')
mesh.from_pydata(verts,[],faces);mesh.update()
for m in mats:mesh.materials.append(m)
mesh.polygons.foreach_set('material_index',np.array(inks,dtype=np.int32))
obj=bpy.data.objects.new('Furnace',mesh);s.collection.objects.link(obj)
mesh.calc_loop_triangles()
print('Metal',gpus,'triangles',len(mesh.loop_triangles),flush=True)
# Orthographic light transport bake and linear surface data share the exact same rays.

bpy.ops.object.camera_add(location=(0,0,5))
cam=bpy.context.object;cam.data.type='ORTHO';cam.data.ortho_scale=4;s.camera=cam
for x,y,z,p,size,c in [(-2.41,2.,2.7,225,2.,(1.,.845,.673)),(2.41,-1.3,1.1,132,1.53,(1.,.524,.235)),(.1,.2,3,76,4,(1.,.895,.714))]:
    bpy.ops.object.light_add(type='AREA',location=(x,y,z))
    ob=bpy.context.object;ob.rotation_euler=Vector((-x,-y,-z)).to_track_quat('-Z','Y').to_euler()
    ob.data.energy=p;ob.data.size=size;ob.data.color=c
s.render.filepath=str(Path('relief.png').resolve())
bpy.ops.render.render(write_still=True)
# Generate a metric height field from the same geometry. The true upper envelope
# of the bevel is sampled at texel centres for tangent-space reconstruction.
Z=np.zeros((4096,4096),'f')
for face in faces:
    if len(face)<=4:continue
    pts=np.array([verts[j] for j in face])
    x0,y0=np.rint(1024*(pts[:,:2].min(0)+2)).astype(int).clip(0,4096)
    x1,y1=np.rint(1024*(pts[:,:2].max(0)+2)).astype(int).clip(0,4096)
    if x1<=x0 or y1<=y0:continue
    patch=Z[y0:y1,x0:x1]
    yy,xx=np.ogrid[y0:y1,x0:x1]
    mask=np.ones_like(patch,dtype=bool)
    for a,b in zip(pts,np.roll(pts,-1,axis=0)):
        mask&=(b[0]-a[0])*((yy+.5)/1024-2-a[1])>=(b[1]-a[1])*((xx+.5)/1024-2-a[0])
    np.maximum(patch,pts[0,2],out=patch,where=mask)
Z=(Z+np.roll(Z,-1,1)+np.roll(Z,1,1)+np.roll(Z,1,0)+np.roll(Z,-1,0))*.2
v,u=np.gradient(Z*144.)
vec=np.stack((-u,-v,np.ones_like(Z)),axis=-1)
vec/=np.linalg.norm(vec,axis=2,keepdims=True)
np.savez_compressed('tooling.npz',normal=np.round((vec*.5+.5)*255).astype('u1'),height=np.round(Z*500000).astype('u2'))
meta=dict(engine=s.render.engine,samples=s.cycles.samples,
    triangles=len(mesh.loop_triangles),vertices=len(verts),sha256={p.name:hashlib.sha256(p.read_bytes()).hexdigest()
            for p in (Path(__file__),Path('relief.png'),Path('tooling.npz'))})
Path('metal.json').write_text(json.dumps(meta,indent=2)+'\n',encoding='utf8')
print(meta,flush=True)
