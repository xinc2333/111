"""Stage six registered foreground layers under a moving sunset gobo on Metal."""
from pathlib import Path
import shutil
ROOT=Path(__file__).resolve().parents[3]
SRC=ROOT/'build/rolls/workshop'
DST=SRC/'window'
LAYERS={'coat':('cloth/bespoke',9599,9639),'hands':('cloth/grip',9634,9643),
        'edge':('selvedge',9643,9652),'fall':('grip',9652,9670),
        'far':('bespoke',9665,9687),'desk':('',9676,9774)}

# The ambient pass supplies only the light under the moving slat shadow.
# Each tuple stores the starting pose for mesh construction, then [first, end).
AMBIENT={'hands':(9634,9635,9643),'edge':(9643,9643,9652),'fall':(9634,9652,9654)}
FILES=('chair_10.py','suit.py','head.png','toy.png','cycles_10.py')

def ambient(layer,pose):
    source=SRC/LAYERS[layer][0]
    target=DST/'ambient'/layer
    target.mkdir(exist_ok=True,parents=True)
    for name in FILES:
        if name!='cycles_10.py':
            shutil.copy2(source/name,target/name)
    script=(source/'cycles_10.py').read_text('utf8')
    assert script.count('make(frames[0])')==1
    script=script.replace('make(frames[0])',f'make({pose})')
    compile(script,'cycles_10.py','exec')
    (target/'cycles_10.py').write_text(script,'utf8')

LIGHT="""
# The original trajectory, shape keys and focal pull are preserved. This
# off-camera practical casts real shadows over the supplied sleeve and seat.
sunset=panel('low burn',loc(3.26,1.168,1.589),loc(.09,.83,0.),.092,.028,0.,(1.,.235,.041))
fillBurn=panel('wrap',loc(1.063,1.282,-1.436),loc(-.16,.86,0.),.967,.527,0.,(1.,.241,.051))
blockers=[]
flag=material('opaque practical',(.008,.007,.006),.985)
for idx in range(-10,11):
    slat=block(1.529,.921+.101*idx,.264,.034,.037,2.98,flag,0.,.0006)
    slat.visible_camera=False
    slat.visible_diffuse=False
    slat.visible_glossy=False
    slat.visible_transmission=False
    blockers.append((slat,.921+.101*idx))
def illuminate(frame):
    # Components in the practical are evaluated in the animation clock.
    u=(frame-9621.)/60.
    light=r(9620.,9625.,frame)*(1.-r(9671.,9725.,frame))
    hot=math.exp(-((u-.096)/.079)**2)
    flutter=.095*math.sin(23.*u+.461)+.054*math.cos(33.1*u)+.024*math.sin(72.*u-1.)
    strength=light*(1.+1.73*hot+flutter)
    sunset.data.energy=2306.*strength
    fillBurn.data.energy=337.*strength
    keylight.data.energy*=1.-.72*light
    sunset.data.color=(1.,.221+.418*hot,.041+.146*hot)
    fillBurn.data.color=(1.,.194+.261*hot,.032+.107*hot)
    lift=r(9620.,9711.,frame)
    sunset.location=loc(3.26,1.067+1.034*lift,1.589)
    for slat,level in blockers:
        slat.location.y=level+.052*lift
    for v in openers:v.default_value=r(9666.,9743.,frame)**2
"""
def set_up(layer,source,target=None):
    target=target if target is not None else DST/layer
    target.mkdir(parents=True,exist_ok=True)
    for name in ('suit.py','chair_10.py','head.png','toy.png'):
        shutil.copy2(SRC/source/name,target/name)
    c=(SRC/source/'cycles_10.py').read_text('utf8')
    def edit(a,b):
        nonlocal c
        assert c.count(a)==1,a
        c=c.replace(a,b)
    edit("block(0.,1.82,-3.166,14.,5.9,.031,velvet)",
         "block(0.,1.82,-3.166,14.,5.9,.031,velvet).visible_camera=False")
    edit("mute=nt.nodes.new('ShaderNodeBsdfDiffuse')","mute=nt.nodes.new('ShaderNodeBsdfTransparent')")
    edit("mute.inputs['Color'].default_value=(.0024,.002,.0015,1.)","mute.inputs['Color'].default_value=(1.,1.,1.,1.)")
    edit('ob,prev,nxt=make(frames[0])',LIGHT+'\nob,prev,nxt=make(frames[0])')
    edit('    ob.data.update()', '    illuminate(i)\n    ob.data.update()')
    edit('sc.cycles.max_bounces=12','sc.cycles.transparent_max_bounces=36\nsc.cycles.max_bounces=12')
    if layer in ('far','desk'):
        # As the macro lens backs away, the stage trucks slide into place.
        # Each object is opaque throughout. Keep the desk out of the window.
        edit("mute=nt.nodes.new('ShaderNodeBsdfTransparent')","mute=nt.nodes.new('ShaderNodeBsdfDiffuse')")
        edit("mute.inputs['Color'].default_value=(1.,1.,1.,1.)","mute.inputs['Color'].default_value=(.003,.0027,.0023,1.)")
        edit('# A small stone and acrylic plinth','''tracks=[]
marked=set(bpy.context.scene.objects)
def truck(start,end,offset):
    objs=set(bpy.context.scene.objects)-marked
    marked.update(objs)
    for o in objs:
        if o.type!='MESH':continue
        tracks.append((o, o.location.copy(), start,end,Vector(offset)))
# A small stone and acrylic plinth''')
        for tag,move in (
            ('# The supplied miniature package','truck(9661.,9687.,(0.,-.841,0.))'),
            ('# Left-hand monitor','truck(9684.,9733.,3.17*ex)'),
            ('# Wide, warm-grained','truck(9679.,9728.,-3.23*ex)'),
            ('block(-1.87,-.053,-.322','truck(9661.,9687.,(0.,-.841,0.))'),
            ('for j in range(2):\n    inkpot','truck(9687.,9732.,-2.981*ex)'),
            ('# At first the camera','truck(9684.,9733.,3.17*ex)')):
            edit(tag,move+'\n'+tag)
        edit('    for v in openers:v.default_value=r(9666.,9743.,frame)**2','''    for v in openers:v.default_value=r(9661.,9729.,frame)**1.391
    for slat,_ in blockers:
        a=1.-.99997*r(9692.,9725.,frame)
        slat.scale=(a,a,1.)
        slat.visible_shadow=frame<9725
    for piece,base,start,end,offset in tracks:
        for delta in (-1,0,1):
            piece.location=base+offset*(1.-r(start,end,frame+delta))
            piece.keyframe_insert('location',frame=2+delta)''')
    compile(c,'cycles_10.py','exec')
    (target/'cycles_10.py').write_text(c,'utf8')
if __name__=='__main__':
    for layer,(source,first,end) in LAYERS.items():set_up(layer,source)
    for layer,(pose,first,end) in AMBIENT.items():ambient(layer,pose)
