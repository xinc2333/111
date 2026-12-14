"""Bake bronze stator vents, ceramic insulators and bus clamps with Blender and Metal."""
from pathlib import Path
import bpy, numpy as np, json, hashlib
from mathutils import Vector
from math import sin,cos,pi
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene
sc.render.engine='CYCLES'
cy=bpy.context.preferences.addons['cycles'].preferences
cy.compute_device_type='METAL'
cy.refresh_devices()
for d in cy.devices:d.use=d.type=='METAL'
gpu=[d.name for d in cy.devices if d.use]
assert gpu
sc.cycles.device='GPU'
sc.cycles.samples=192
sc.cycles.use_adaptive_sampling=False
sc.cycles.use_denoising=True
sc.cycles.max_bounces=5
sc.render.resolution_x=sc.render.resolution_y=4096
sc.render.resolution_percentage=100
sc.render.image_settings.file_format='PNG'
sc.render.image_settings.color_mode='RGB'
sc.render.image_settings.color_depth='16'
sc.render.filepath=str(Path('stator.png').resolve())
sc.world=bpy.data.worlds.new('Night')
sc.world.color=(.04,.036,.028)
points=[];faces=[];materials=[]
def punch(x,y,w,h,z,metal,n=0,angle=0):
    if n:
        profile=[(cos(2*pi*j/n+angle),sin(2*pi*j/n+angle)) for j in range(n)]
    else:
        u=.135*min(w,h)/w
        v=.135*min(w,h)/h
        profile=[(-1+u,-1),(1-u,-1),(1,-1+v),(1,1-v),(1-u,1),(-1+u,1),(-1,1-v),(-1,-1+v)]
    start=len(points);n=len(profile)
    shoulder=min(w,h)*.081
    for inset,t in [(0,-.006),(0,z-shoulder*.72),(shoulder,z)]:
        points.extend((x+(w*.5-inset)*a,y+(h*.5-inset)*b,t) for a,b in profile)
    for row in range(2):
        a=start+row*n
        for i in range(n):
            p=a+i;q=a+(i+1)%n
            faces.append((p,q,q+n,p+n));materials.append(metal)
    faces.append(tuple(range(start+2*n,start+3*n)));materials.append(metal)
def screw(x,y,z):
    punch(x,y,.021,.021,z,2,16)
    punch(x,y,.015,.015,z+.004,4,6,.24)
    punch(x,y,.009,.009,z+.0044,0,6,.28)
rng=np.random.default_rng(3559)
punch(0,0,4.1,4.1,.01,0)
for j in range(8):
    for i in range(8):
        x=-1.75+.5*i;y=-1.75+.5*j
        punch(x,y,.489,.489,.044,1)
        punch(x,y,.453,.446,.047,0)
        for dx in [-.212,.212]:
            for dy in [-.206,.206]:screw(x+dx,y+dy,.061)
        for dx in [-.175,.175]:
            punch(x+dx,y,.018,.432,.069,2)
            for k in range(4):punch(x+dx,y-.15+k*.1,.028,.015,.076,4)
        if i<4:
            for k in range(28):
                y0=y-.175+.013*k
                punch(x,y0,.299,.008,.054+.004*sin(k*.53),1 if k%9 else 2)
                if k%4==2:
                    for a in [-1,1]:punch(x+a*.115,y0,.014,.005,.06,3)
            for k in range(10):
                punch(x-.129+k*.0285,y+.2,.019,.009,.057,5 if (i+j+k)%8==1 else 3)
        else:
            for k in range(9):
                x0=x-.13+.0325*k
                punch(x0,y,.025,.38,.056,2 if k%3 else 4)
                for l in range(7):
                    punch(x0,y-.16+l*.053,.031,.011,.061,1 if l%3 else 3)
        for side in [-1,1]:
            x0=x+side*.082
            punch(x0,y-.193,.132,.021,.058,3)
            for k in range(5):punch(x0-.044+.022*k,y-.193,.012,.013,.061,4 if k%4 else 2,12)
        if i>3:
            for dy in [-.081,.081]:
                punch(x,y+dy,.348,.054,.067,1)
                for dx in [-.133,.133]:screw(x+dx,y+dy,.076)
                for dx in np.linspace(-.105,.105,10):
                    punch(x+dx,y+dy,.012,.031,.074,2 if int(215*dx)%4 else 4)
mesh=bpy.data.meshes.new('Stator cladding')
mesh.from_pydata(points,[],faces)
mesh.update()
for j,(color,met,rough) in enumerate([((.007,.005,.004),.46,.51),((.036,.03,.023),.73,.34),
    ((.302,.128,.021),.75,.245),((.12,.103,.081),.88,.31),((.55,.42,.29),.82,.28),((1.,.23,.04),.21,.18)]):
    m=bpy.data.materials.new('Alloy'+str(j));m.use_nodes=True
    node=m.node_tree.nodes.get('Principled BSDF')
    node.inputs['Base Color'].default_value=(*color,1)
    node.inputs['Metallic'].default_value=met
    node.inputs['Roughness'].default_value=rough
    if j==5:
        node.inputs['Emission Color'].default_value=(*color,1.)
        node.inputs['Emission Strength'].default_value=2.7
    mesh.materials.append(m)
mesh.polygons.foreach_set('material_index',np.asarray(materials,dtype='i'))
mesh.calc_loop_triangles()
ob=bpy.data.objects.new('Casing',mesh);sc.collection.objects.link(ob)
bpy.ops.object.camera_add(location=(0.,0.,5.))
cam=bpy.context.object;cam.data.type='ORTHO';cam.data.ortho_scale=4.;sc.camera=cam
for x,y,z,power,w,tone in [(-1.42,1.1,2.1,191.,1.22,(1.,.858,.674)),(2.2,.4,1.57,128.,.77,(1.,.513,.19)),(-.3,-1.8,2.21,85.,1.1,(1.,.91,.78))]:
    bpy.ops.object.light_add(type='AREA',location=(x,y,z))
    lamp=bpy.context.object
    lamp.rotation_euler=Vector((-x,-y,-z)).to_track_quat('-Z','Y').to_euler()
    lamp.data.energy=power;lamp.data.color=tone;lamp.data.size=w
print('Stator',len(mesh.loop_triangles),gpu,flush=True)
bpy.ops.render.render(write_still=True)
info=dict(engine=sc.render.engine,
          samples=sc.cycles.samples,triangles=len(mesh.loop_triangles),vertices=len(points),
          sha256={p.name:hashlib.sha256(p.read_bytes()).hexdigest()
                  for p in (Path(__file__),Path('stator.png'))})
Path('stator.json').write_text(json.dumps(info,indent=2)+'\n',encoding='utf8')
print(info,flush=True)
