"""Cycles pass for the supplied articulated chair, tailored suit and head.

Run from project root, or stage this file with chair_10.py, suit.py and
head.png in a render directory. Example for a Metal host
  blender -b --factory-startup -P scenes/cycles_10.py -- 9580:9794
The stored plates have a straight alpha channel, a 0.47-frame shutter and the
same focal length, lens shift and optical axis as the live projection.
"""
from pathlib import Path
import bpy,sys,math,numpy as np
from mathutils import Vector,Matrix
from functools import lru_cache
from math import sin,cos,pi
work=Path(__file__).resolve().parent
sys.path.insert(0,str(work))
from suit import key,norm,r,bump,turn,grid
from chair_10 import pose
root=work if (work/'head.png').exists() else work.parent/'assets/edition'
out=root/'cycles_10'
out.mkdir(parents=True,exist_ok=True)
argv=sys.argv[sys.argv.index('--')+1:]
if ':' in argv[0]:frames=range(*map(int,argv[0].split(':')))
else:frames=list(map(int,argv[0].split(',')))
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene
sc.render.engine='CYCLES'
prefs=bpy.context.preferences.addons['cycles'].preferences
prefs.compute_device_type='METAL'
prefs.refresh_devices()
for dev in prefs.devices:dev.use=dev.type=='METAL'
print([(dev.name,dev.type,dev.use) for dev in prefs.devices])
sc.cycles.device='GPU'
sc.render.resolution_x,sc.render.resolution_y=2560,1440
sc.render.resolution_percentage=100
sc.render.image_settings.file_format='PNG'
sc.render.image_settings.color_mode='RGBA'
sc.render.image_settings.color_depth='16'
sc.render.image_settings.compression=18
sc.render.film_transparent=True
sc.render.use_persistent_data=True
sc.render.use_motion_blur=True
sc.render.motion_blur_shutter=.47
sc.render.fps=60
sc.cycles.use_denoising=True
sc.cycles.samples=384
sc.cycles.adaptive_threshold=.004
sc.cycles.adaptive_min_samples=48
sc.cycles.max_bounces=8
sc.cycles.diffuse_bounces=4
sc.cycles.glossy_bounces=5
sc.cycles.sample_clamp_indirect=6.
sc.view_settings.view_transform='AgX'
sc.view_settings.look='AgX - Medium High Contrast'
sc.view_settings.exposure=-1.26
sc.world=bpy.data.worlds.new('Sky')
sc.world.color=(.074,.094,.15)
def attach(obj):
    sc.collection.objects.link(obj)
    return obj
def panel(name,p,focus,w,h,power,col):
    light=bpy.data.lights.new(name,'AREA')
    light.energy=power
    light.color=col
    light.shape='RECTANGLE';light.size=w;light.size_y=h
    ob=attach(bpy.data.objects.new(name,light))
    ob.location=p;ob.rotation_euler=(Vector(focus)-Vector(p)).to_track_quat('-Z','Y').to_euler()
    return ob
# Single warm source, broad window bounce and a tiny catch light in the eyes.
keylight=panel('sun through window',(1.8,1.62,-1.72),(0,.68,0),.91,1.38,340,(1,.402,.133))
panel('skylight',(-.27,2.48,.55),(-.03,.76,.06),1.5,1.8,125,(.612,.751,1))
panel('desk lamp',(1.9,1.55,1.3),(.19,.88,0),1.36,.83,155,(1,.848,.676))
panel('left card',(-1.98,1.2,1.12),(0,.5,.21),.47,1.38,61,(.463,.587,.81))
panel('low bounce',(-.3,-.42,1.54),(.01,.36,.01),1.2,.49,15,(1,.571,.298))
cam=attach(bpy.data.objects.new('portrait',bpy.data.cameras.new('portrait')))
cam.rotation_mode='QUATERNION';sc.camera=cam
cam.data.sensor_width=36
cam.data.dof.use_dof=True
cam.data.dof.aperture_fstop=5.6
cam.data.dof.aperture_blades=9
def material(name,c,rough,metal=0,grain=0):
    mat=bpy.data.materials.new(name)
    mat.use_nodes=True
    tree=mat.node_tree;add=tree.nodes.new
    link=tree.links.new
    bs=tree.nodes.get('Principled BSDF')
    base=bs.inputs
    base['Base Color'].default_value=(*c,1.)
    base['Roughness'].default_value=rough
    base['Metallic'].default_value=metal
    if name in ('worsted','jacket','cotton','silk','welt','flannel'):
        base['Sheen Weight'].default_value=.102 if name!='silk' else .21
        base['Sheen Tint'].default_value=(.29,.36,.52,1.)
        base['Sheen Roughness'].default_value=.69
        base['Specular IOR Level'].default_value=.196
    if name=='skin' or name=='nail':
        base['Subsurface Weight'].default_value=.143
        base['Subsurface Scale'].default_value=.022
        base['Subsurface Radius'].default_value=(.61,.185,.087)
    if name=='silk':
        geo=add('ShaderNodeTexCoord')
        vec=add('ShaderNodeVectorMath');vec.operation='MULTIPLY'
        vec.inputs[1].default_value=(5.5,34.,1.)
        link(geo.outputs['UV'],vec.inputs[0])
        dots=add('ShaderNodeTexVoronoi');dots.inputs['Randomness'].default_value=0
        dots.inputs['Scale'].default_value=1.
        link(vec.outputs[0],dots.inputs[0])
        col=add('ShaderNodeValToRGB')
        col.color_ramp.elements[0].position=.074
        col.color_ramp.elements[0].color=(.69,.671,.586,1)
        col.color_ramp.elements[1].position=.145
        col.color_ramp.elements[1].color=(*c,1)
        link(dots.outputs[0],col.inputs[0]);link(col.outputs[0],base['Base Color'])
    if name=='portrait':
        tex=add('ShaderNodeTexImage')
        tex.image=bpy.data.images.load(str(root/'head.png'))
        tex.interpolation='Cubic'
        link(tex.outputs['Color'],base['Base Color'])
        link(tex.outputs['Alpha'],base['Alpha'])
        link(tex.outputs['Color'],base['Emission Color'])
        base['Emission Strength'].default_value=.19
        base['Specular IOR Level'].default_value=.097
    if grain>0:
        coord=add('ShaderNodeTexCoord')
        tx=add('ShaderNodeTexNoise')
        # Stable weave, registered in the garment UVs, even during motion.
        link(coord.outputs['UV' if name in ('flannel','jacket','welt','cotton') else 'Generated'],tx.inputs['Vector'])
        tx.inputs['Scale'].default_value=grain
        tx.inputs['Detail'].default_value=3.0
        tx.inputs['Roughness'].default_value=.58
        bump=add('ShaderNodeBump')
        bump.inputs['Strength'].default_value=.453 if name!='skin' else .263
        bump.inputs['Distance'].default_value=.00112
        link(tx.outputs[0],bump.inputs['Height'])
        link(bump.outputs[0],base['Normal'])
        if name in ('flannel','jacket','welt','cotton','skin','upholstery','leather'):
            variation=add('ShaderNodeValToRGB')
            variation.color_ramp.elements[0].position=.29
            variation.color_ramp.elements[1].position=.71
            contrast=.46 if name in ('flannel','jacket','welt') else .214
            for d,f in enumerate([1.-contrast,1.+contrast]):
                variation.color_ramp.elements[d].color=(*(x*f for x in c),1.)
            link(tx.outputs['Fac'],variation.inputs[0])
            link(variation.outputs[0],base['Base Color'])
    return mat
mats=[
    material('jacket',(.016,.021,.048),.778,grain=235),
    material('cotton',(.72,.701,.644),.73,grain=1190),
    material('welt',(.024,.036,.068),.683,grain=178),
    material('silk',(.008,.02,.057),.51,grain=762),
    material('skin',(.48,.195,.111),.568,grain=912),
    material('nail',(.527,.241,.163),.387),
    material('button',(.352,.215,.071),.276,.77),
    material('leather',(.016,.012,.011),.381,grain=482),
    material('flannel',(.012,.016,.037),.765,grain=269),
    material('brushed aluminum',(.146,.148,.153),.312,.91,grain=502),
    material('rubber',(.007,.009,.012),.55),
    material('upholstery',(.026,.021,.02),.484,grain=367),
    material('piping',(.105,.072,.039),.419,grain=494),
    material('portrait',(.52,.44,.36),.67,grain=1254)]
def lens(s):
    prog=r(160.23,162.48,s)
    spin=r(160.29,161.475,s)
    push=r(160.322,161.513,s)
    aim=np.array([.22+.128*(1.-push),.619+.399*(1.-push),0.])
    phi=.128+.458*prog+.187*(1.-prog)
    eye=aim+np.array([sin(phi),.04+.135*prog,cos(phi)])*(1.09+(2.86-1.09)*push)
    z=norm(eye-aim);x=norm(np.cross([0,1,0],z));y=np.cross(z,x)
    bank=.097*sin(pi*spin)-.109*(1.-spin)
    mat=np.stack([x*cos(bank)-y*sin(bank),x*sin(bank)+y*cos(bank),z],axis=1)
    shift=np.array([-.283+.165*r(161.701,162.868,s),.02+.112*push])
    shift-=np.array([.476,.094])*(1.-r(160.456,160.965,s))
    shift-=np.array([.062,.166])*(1.-r(160.594,161.021,s))
    return eye,mat,shift,18*1.125*(1.699-.157*push)
@lru_cache(1)
def sphereGrid():
    a,b=np.meshgrid(np.linspace(0,2*pi,49),np.linspace(-pi*.5,pi*.5,31))
    return np.stack([np.cos(a)*np.cos(b),np.sin(b),np.sin(a)*np.cos(b)],axis=-1).reshape(-1,3), grid(31,49).reshape(-1,3)
@lru_cache(1)
def faceGrid():
    u,v=np.meshgrid(np.linspace(-1,1,193),np.linspace(-1,1,193))
    u=u.flatten();v=v.flatten()
    # Relief, fixed in the coordinates of the supplied photograph. Temples,
    # orbital hollows and bridge matter when the grazing light changes.
    depth=.72*np.sqrt(np.maximum(.001,1.-(u*1.109)**2-.93*v*v))
    for x,y,wx,wy,z in [(.411,-.113,.113,.087,.32),(.356,.021,.107,.193,.172),
                          (.145,.134,.104,.059,-.065),(.447,.145,.087,.057,-.043),
                          (.318,-.563,.162,.139,.182),(.07,-.201,.192,.197,.086),
                          (.337,-.353,.234,.078,.088),(-.487,-.098,.119,.15,.093)]:
        depth+=z*np.exp(-((u-x)/wx)**2-((v-y)/wy)**2)
    return np.stack([u,v],axis=1),depth,grid(193,193).reshape(-1,3)
@lru_cache(5)
def geometry(i):
    s=i/60;u=s-160.339
    (data,fac),head=key(s)
    eye,orient,shift,focal=lens(s)
    data=data.copy();fac=fac.reshape(-1,3)
    kind=data[:,9].astype(int);tone=data[:,6]
    idx=np.select([kind==1,kind==4,kind==3,kind==2,tone>.17,tone<.136],
                  [1,3,4+(tone>.84),np.where(tone>.36,6,7),2,8],default=0)
    xx=[data[:,:3]];tt=[fac];mm=[idx[fac[:,0]]];uv=[data[:,[11,10]]]
    base=len(data)
    cushion=.102+.529*r(.123,.741,u)+.138*bump(u,.479,.213)+.058*bump(u,.825,.146)-.027*bump(u,1.068,.11)
    chair=np.array(pose(s,True,cushion=cushion))
    pos,faces=sphereGrid()
    pp=np.sign(pos[None,:,:])*np.abs(pos[None,:,:])**chair[:,None,12:13]
    pp*=chair[:,None,3:6]
    for d,a,b in [(11,1,2),(10,0,2),(9,0,1)]:
        c=np.cos(chair[:,d:d+1]);j=np.sin(chair[:,d:d+1])
        pp[:,:,a],pp[:,:,b]=c*pp[:,:,a]-j*pp[:,:,b],j*pp[:,:,a]+c*pp[:,:,b]
    points=(pp+chair[:,None,:3]).reshape(-1,3)
    xx.append(points)
    uv.append(np.zeros((len(points),2)))
    tt.append((faces[None,:,:]+base+len(pos)*np.arange(len(chair))[:,None,None]).reshape(-1,3))
    mm.append(np.repeat(np.where(chair[:,13]==2,9,np.where(chair[:,13]==3,11+(chair[:,6]>.2),10)),len(faces)))
    base+=len(points)
    st,depth,headfac=faceGrid()
    center=np.array(head[:3])
    forward=norm(eye-center);right=norm(np.cross([0,1,0],forward));up=np.cross(forward,right)
    loc=(st*head[3:5])@turn(head[9])[:2,:2].T
    fp=center+loc[:,:1]*right+loc[:,1:]*up+forward*(.034+head[5]*depth[:,None])
    xx.append(fp);tt.append(headfac+base)
    mm.append(np.full(len(headfac),13));uv.append(st*.5+.5)
    focus=np.dot(eye-(center+.096*forward),orient[:,2])
    return tuple(np.ascontiguousarray(arr,dtype=t) for arr,t in zip([np.vstack(xx),np.vstack(tt),np.concatenate(mm),np.vstack(uv)],['f','i','i','f'])),(eye,orient,shift,focal,focus)
def make(i):
    (v,f,m,uv),_=geometry(i)
    mesh=bpy.data.meshes.new('tailored')
    mesh.vertices.add(len(v));mesh.vertices.foreach_set('co',v.ravel())
    mesh.loops.add(f.size);mesh.loops.foreach_set('vertex_index',f.ravel())
    mesh.polygons.add(len(f));mesh.polygons.foreach_set('loop_start',np.arange(0,f.size,3,dtype='i'))
    for mat in mats:mesh.materials.append(mat)
    mesh.polygons.foreach_set('material_index',m)
    mesh.polygons.foreach_set('use_smooth',np.ones(len(f),dtype='?'))
    mesh.uv_layers.new().data.foreach_set('uv',uv[f.ravel()].ravel())
    mesh.update()
    ob=attach(bpy.data.objects.new('travelling chair',mesh))
    ob.cycles.use_deform_motion=True
    ob.shape_key_add(name='basis')
    prev=ob.shape_key_add(name='open shutter')
    nxt=ob.shape_key_add(name='close shutter')
    for t in (-1,0,1):
        for ch,active in [(prev,-1),(nxt,1)]:
            ch.value=float(t==active)
            ch.keyframe_insert('value',frame=t+2)
    return ob,prev,nxt
ob,prev,nxt=make(frames[0])
for i in frames:
    dest=out/f'{i}.png'
    if dest.exists():continue
    for d in (-1,0,1):
        (verts,_,_,_),(eye,orient,shift,focal,focus)=geometry(i+d)
        target=(prev,ob.data.shape_keys.key_blocks[0],nxt)[1+d]
        target.data.foreach_set('co',verts.ravel())
        cam.location=eye;cam.rotation_quaternion=Matrix(orient.tolist()).to_quaternion()
        cam.data.lens=focal;cam.data.shift_x=-shift[0]*.5
        cam.data.shift_y=-shift[1]*.28125;cam.data.dof.focus_distance=focus
        for attr in ('rotation_quaternion','location'):cam.keyframe_insert(attr,frame=2+d)
        for attr in ('shift_x','shift_y','lens'):cam.data.keyframe_insert(attr,frame=2+d)
        cam.data.dof.keyframe_insert('focus_distance',frame=2+d)
    keylight.data.energy=256+496*r(160.35,161.274,i/60)+226*bump(i/60,160.691,.23)
    ob.data.update()
    sc.frame_set(2)
    sc.render.filepath=str(out/f'{i}.new.png')
    bpy.ops.render.render(write_still=True)
    Path(sc.render.filepath).replace(dest)
    print('PLATE',i,flush=True)
