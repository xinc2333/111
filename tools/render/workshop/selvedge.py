"""Interpolate the sewing pattern in object coordinates, before the shutter opens."""
from pathlib import Path
import shutil

STAGE=Path(__file__).resolve().parents[3]/'build/rolls/workshop'

def replace(s,old,new):
    assert s.count(old)==1,old
    return s.replace(old,new)

def main():
    src=STAGE/'cloth/grip'
    base=STAGE/'grip'
    dst=STAGE/'selvedge'
    dst.mkdir(exist_ok=True,parents=True)
    for name in ('chair_10.py','head.png','toy.png'):
        shutil.copy2(src/name,dst/name)
    s=(src/'suit.py').read_text('utf8')
    b=(base/'suit.py').read_text('utf8')
    # Both neck bands share identical polar coordinates on the same neck.
    old=b[b.index('    ht=.414+'):b.index('    count.patch(np.stack([x0,ht,z0]')]
    old=old.replace('ht','h1').replace('x0','x1').replace('z0','z1')
    s=replace(s,'    def onDress(',old+'''    bridge=r(9642,9652,s*60.)
    thread=.003+.997*(1.-bridge)
    def toFit(a,b):return a+(b-a)*bridge
    x0=toFit(x0,x1)
    z0=toFit(z0,z1)
    ht=toFit(ht,h1)
    def onDress(''')
    s=replace(s,'count.sweep(seam,.0018,.002,cuff','count.sweep(seam,.0018*thread,.002*thread,cuff')
    s=replace(s,'    arc=onDress(collarX,rise,sideZ)','''    # Return the facing to the inner side of the lapel.
    arc=onDress(collarX*(1.-.306*bridge),rise-.044*bridge,sideZ*(1.-.303*bridge))''')
    s=replace(s,'-.052*f**3','-(.052-.01*bridge)*f**3')
    # Retain the complete fine topology on all shutter samples. Sample the old
    # arm at the same longitudinal distance and polar angle on its own mesh.
    old=b[b.index('        k=np.linspace(0,1,177)'):b.index('        axis=norm(wrist-elbow)')]
    old=old.replace('count.sweep','coarse.sweep')
    s=replace(s,'        count.patch(arms,wool,0,True)','''        high=k.copy()
        coarse=Tailor()
'''+old+'''        low=coarse.data[0][:,:3].reshape(177,103,3)
        x=high[:,None]*176
        y=th*(102/(2*pi))
        j=np.minimum(x.astype(int),175);i=np.minimum(y.astype(int),101)
        u0=(x-j)[...,None];v0=(y-i)[...,None]
        p00=low[j,i]
        p01=low[j,i+1]
        p10=low[j+1,i]
        p11=low[j+1,i+1]
        target=np.where(u0+v0<1.,p00+u0*(p10-p00)+v0*(p01-p00),
                        p11+(1.-u0)*(p01-p11)+(1.-v0)*(p10-p11))
        k=high
        arms=toFit(arms,target)
        count.patch(arms,wool,0,True)''')
    s=replace(s,'return p+ray[l,j]*.00042','return p+ray[l,j]*(.00042-.0013*bridge)')
    s=replace(s,'trace(.154),.00091,.00104,','trace(.154),.00091*thread,.00104*thread,')
    s=replace(s,'trace(.16),.00049,.00064,','trace(.16),.00049*thread,.00064*thread,')
    s=replace(s,'arms[24:121,idx],.00077,.00084,','arms[24:121,idx]-ray[24:121,idx]*(bridge*.001),.00077*thread,.00084*thread,')
    (dst/'suit.py').write_text(s,'utf8')
    # Use one surface and one path-tracing pass. Both BSDFs are evaluated
    # against exactly the same UVs, normals, lighting and shutter samples.
    c=(src/'cycles_10.py').read_text('utf8')
    old=(base/'cycles_10.py').read_text('utf8')
    m=old[old.index('def material('):old.index('    return mat\nmats=[')]
    m=replace(m,'def material(name','def previous(mat,name')
    m=replace(m,'    mat=bpy.data.materials.new(name)\n    mat.use_nodes=True\n','')
    m=replace(m,"bs=tree.nodes.get('Principled BSDF')","bs=add('ShaderNodeBsdfPrincipled')")
    props=old[old.index('mats=[\n'):old.index('\ndef lens(s):')].splitlines()[1:]
    calls=['    ('+str(i)+','+props[i].strip()[len('material('):] for i in [0,1,2,8]]
    c=replace(c,'def lens(s):',m+'''    return bs

finish=[]
for slot,name,tint,roughness,grain in [
'''+('\n'.join(calls)).replace('grain=','')+'''
]:
    mat=mats[slot]
    tree=mat.node_tree
    a=tree.nodes.get('Principled BSDF')
    b=previous(mat,name,tint,roughness,grain=grain)
    if slot in (0,2,8):
        b.inputs['Roughness'].default_value=.744
        b.inputs['Coat Weight'].default_value=.018
        b.inputs['Coat Roughness'].default_value=.435
        b.inputs['Sheen Weight'].default_value=.181
    mix=tree.nodes.new('ShaderNodeMixShader')
    tree.links.new(a.outputs[0],mix.inputs[1])
    tree.links.new(b.outputs[0],mix.inputs[2])
    tree.links.new(mix.outputs[0],tree.nodes['Material Output'].inputs[0])
    finish.append(mix.inputs[0])

def lens(s):''')
    c=replace(c,'    set_materials(i)','    set_materials(i)\n    for socket in finish:socket.default_value=r(9642,9652,i)')
    compile(c,'cycles_10.py','exec')
    (dst/'cycles_10.py').write_text(c,'utf8')
if __name__=='__main__':main()
