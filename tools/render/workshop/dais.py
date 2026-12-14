# This part is inserted into the supplied Cycles file by prepare.py.
# Coordinates in metres, local v points away from the seated figure.
theta=.586
ex=np.array((cos(theta),0,-sin(theta)))
up=np.array((0,1,0))
ez=np.cross(ex,up)
origin=np.array((.151,0,0))
def loc(u,h,z):return origin+ex*u+up*h+ez*z
def bevel(obj,amt=.004):
    if amt:
        m=obj.modifiers.new('chamfer','BEVEL');m.width=amt;m.segments=4
        m.harden_normals=True
        obj.modifiers.new('normals','WEIGHTED_NORMAL')
    return obj
def block(x,y,z,w,h,d,mat,yaw=0.,rim=.004):
    bpy.ops.mesh.primitive_cube_add(size=1.,location=loc(x,y,z))
    b=bpy.context.object
    b.scale=(w,h,d)
    bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
    b.rotation_euler=(0.,theta+yaw,0.)
    b.data.materials.append(mat)
    return bevel(b,min(rim,.36*min(w,h,d)))
def spindle(x,y,z,radius,height,mat,rim=.002,n=192):
    bpy.ops.mesh.primitive_cylinder_add(vertices=n,radius=radius,depth=height,location=loc(x,y,z))
    b=bpy.context.object
    b.rotation_euler=(pi/2,0.,0.)
    for face in b.data.polygons:face.use_smooth=len(face.vertices)==4
    b.data.materials.append(mat)
    return bevel(b,rim)
def still(x,y,z,w,h,mat,corners,yaw=0.):
    mesh=bpy.data.meshes.new('print')
    pos=loc(x,y,z)
    X=ex*cos(yaw)-ez*sin(yaw)
    points=[pos+X*w*a+up*h*b for a,b in ((-.5,-.5),(.5,-.5),(.5,.5),(-.5,.5))]
    mesh.from_pydata(points,[],[(0,1,2,3)])
    uv=mesh.uv_layers.new()
    for i,(u,v) in enumerate(corners):uv.data[i].uv=(u/850.,1.-v/478.)
    mesh.materials.append(mat)
    attach(bpy.data.objects.new('printed insert',mesh))
def litho(name,tint,energy):
    m=material(name,(.5,.3,.17),.57)
    tree=m.node_tree;bs=tree.nodes.get('Principled BSDF')
    source=tree.nodes.new('ShaderNodeTexImage');source.image=art
    mono=tree.nodes.new('ShaderNodeRGBToBW')
    tree.links.new(source.outputs[0],mono.inputs[0])
    mix=tree.nodes.new('ShaderNodeMixRGB')
    mix.blend_type='MULTIPLY';mix.inputs[0].default_value=1.
    mix.inputs[2].default_value=(*tint,1.)
    tree.links.new(mono.outputs[0],mix.inputs[1])
    tree.links.new(mix.outputs[0],bs.inputs['Base Color'])
    if energy:
        tree.links.new(mix.outputs[0],bs.inputs['Emission Color'])
        bs.inputs['Emission Strength'].default_value=energy
    return m
art=bpy.data.images.load(str(root/'toy.png'))
orange=material('ochre',(.527,.094,.017),.53,grain=620.)
board=material('pulp',(.416,.342,.268),.83,grain=813.)
black=material('carbon',(.014,.012,.012),.43,grain=368.)
ink=material('composite',(.029,.027,.023),.6,grain=441.)
rim=material('bronze',(.53,.301,.117),.256,.845,grain=503.)
pewter=material('aluminium',(.326,.303,.268),.453,.86,grain=671.)
glass=material('smoked acrylic',(.817,.765,.697),.109)
bs=glass.node_tree.nodes.get('Principled BSDF')
bs.inputs['Transmission Weight'].default_value=.966
bs.inputs['IOR'].default_value=1.496
velvet=material('black velvet',(.006,.005,.004),.87,grain=274.)
# A small stone and acrylic plinth, with two separate brass knife edges.
spindle(0.,-.017,0.,.725,.052,glass,.008,288)
spindle(0.,-.049,0.,.722,.012,rim,.003,288)
spindle(0.,-.068,0.,.698,.026,black,.006,288)
spindle(0.,-.082,0.,.711,.005,rim,.001,288)
spindle(0.,-.088,0.,.615,.011,ink,.002,288)
# The supplied miniature package and modelling display, on oblique planes.
yaw=-.269;w=.827;h=1.213;d=.411
x=1.055;z=-.636
block(x,.5*h-.094,z,w,h,d,orange,yaw)
mat=litho('box print',(1.45,.434,.077),.066)
still(x+.501*d*sin(yaw),.5*h-.094,z+.501*d*cos(yaw),w-.014,h-.014,mat,
      [(571,331),(764,331),(778,47),(573,52)],yaw)
for a in [-1,1]:
    block(x+a*(.5*w-.006)*cos(yaw)+.473*d*sin(yaw),.5*h-.094,z-a*(.5*w-.006)*sin(yaw)+.473*d*cos(yaw),.009,h-.011,.003,rim,yaw)
# Left-hand monitor, CAD image from the original context plate.
x=-1.794;z=-1.317;y=.956;w=2.03;h=1.522;yaw=.236
block(x,y,z,w,h,.103,black,yaw,.014)
block(x,y,z+.021,w+.008,h+.008,.009,pewter,yaw,.003)
block(x,.126,z,.166,.431,.187,pewter,yaw,.017)
block(x,-.067,z,.76,.051,.529,pewter,yaw,.013)
mat=litho('display',(.634,.551,.419),.24)
still(x+.052*sin(yaw),y+.022,z+.052*cos(yaw),w-.061,h-.12,mat,
      [(1,211),(244,205),(245,20),(3,3)],yaw)
# Wide, warm-grained craft surface. Carved keycaps and a pen on graph paper.
walnut=material('walnut',(.121,.062,.028),.384,grain=677.)
tree=walnut.node_tree
coord=tree.nodes.new('ShaderNodeTexCoord')
grain=tree.nodes.new('ShaderNodeTexNoise')
mult=tree.nodes.new('ShaderNodeVectorMath');mult.operation='MULTIPLY';mult.inputs[1].default_value=(8.,37.,123.)
tree.links.new(coord.outputs['Generated'],mult.inputs[0])
tree.links.new(mult.outputs[0],grain.inputs[0])
grain.inputs['Scale'].default_value=6.3
grain.inputs['Detail'].default_value=5.
ramp=tree.nodes.new('ShaderNodeValToRGB')
ramp.color_ramp.elements[0].position=.261
ramp.color_ramp.elements[1].position=.733
ramp.color_ramp.elements[0].color=(.032,.019,.012,1.)
ramp.color_ramp.elements[1].color=(.127,.074,.042,1.)
tree.links.new(grain.outputs[0],ramp.inputs[0])
tree.links.new(ramp.outputs[0],tree.nodes.get('Principled BSDF').inputs['Base Color'])
block(0.,-.177,0.,11.,.166,6.,walnut,0.,.014)
block(0.,1.82,-3.166,14.,5.9,.031,velvet)
block(-1.87,-.053,-.322,2.247,.081,.702,ink,0.,.018)
for j in range(5):
    for k in range(17):
        span=(k+.13*(j%3)-8)*.129
        block(-1.87+span,.017+.0036*j,-.32+(j-2)*.134,.118,.075,.119,orange if k==16 and j in (1,2) else board if k<13 and j<4 else black,rim=.016)
block(-1.328,-.079,.565,1.04,.029,.601,board,.13)
for n in range(13):
    block(-1.328+.13*(n-6)*.04,-.063,.565+(n-6)*.04,.918,.0013,.0029,ink,.13,0)
for n in range(7):
    block(-1.328+(n-3)*.14,-.063,.565-.13*(n-3)*.14,.0019,.0016,.53,ink,.13,0)
block(-1.14,-.041,.622,.588,.036,.038,black,-.44,.012)
for j in range(6):
    block(-1.14+(.148+j*.008)*cos(.44),-.041,.622+(.148+j*.008)*sin(.44),.0043,.039,.04,rim,-.44,.0014)
for j in range(2):
    inkpot=spindle(1.378+j*.233,.008,.32+j*.042,.103,.199,ink if j else orange,.009)
    spindle(1.378+j*.233,.118,.32+j*.042,.087,.063,black,.009)
    spindle(1.378+j*.233,.111,.32+j*.042,.088,.016,rim,.002)
for j in range(8):
    p=spindle(1.732,.437-.13*cos(j*2.1),-.439,.019,.904,black,.003,48)
    p.rotation_euler=(-pi/2+.188*cos(j*2.399),0.,-.297*sin(j*2.399))
    p.location+=p.rotation_euler.to_matrix()@Vector((0,0,.296))
spindle(1.732,.196,-.439,.232,.571,ink,.008)
for j in range(5):spindle(1.732,.471-.016*j,-.439,.237,.006,rim,.001)
for j in range(75):
    a=j*2*pi/75
    spindle(1.732+.233*sin(a),.162,-.439+.233*cos(a),.004,.442,pewter,0,8)
# At first the camera sees the subject against a dark unlit stage.
# The same tray, keyboard and packaging are lit up in one continuous stop pull.
openers=[]
for mat in bpy.data.materials:
    if mat in mats or not mat.node_tree:continue
    nt=mat.node_tree; bs=nt.nodes.get('Principled BSDF')
    if not bs:continue
    mute=nt.nodes.new('ShaderNodeBsdfDiffuse')
    mute.inputs['Color'].default_value=(.0024,.002,.0015,1.)
    mix=nt.nodes.new('ShaderNodeMixShader')
    nt.links.new(mute.outputs[0],mix.inputs[1])
    nt.links.new(bs.outputs[0],mix.inputs[2])
    nt.links.new(mix.outputs[0],nt.nodes['Material Output'].inputs[0])
    openers.append(mix.inputs[0])
# Practical strip lights, precisely placed to rake across the brass.
rimlight=panel('display strip',loc(-1.71,.961,.272),loc(0,.7,0),.43,1.642,0.,(1,.727,.391))
pin=panel('pin spot',loc(1.283,1.618,.61),loc(.568,.12,-.339),.356,.318,0.,(1,.792,.548))
def set_materials(i):
    # Vary the sheen, texture roughness and practical illumination of the
    # exact same mesh. The film plate never changes heads or hands.
    k=r(9652,9739,i)
    rimlight.data.energy=37.*k
    pin.data.energy=33.*k
    for op in openers:op.default_value=r(9658,9742,i)**2
    for index in (0,2,3,8):
        base=mats[index].node_tree.nodes.get('Principled BSDF').inputs
        base['Roughness'].default_value=.744-.133*k
        base['Coat Weight'].default_value=.018+.047*k
        base['Coat Roughness'].default_value=.435
        base['Sheen Weight'].default_value=.103-.083*k
    mats[13].node_tree.nodes.get('Principled BSDF').inputs['Coat Weight'].default_value=.088*k
