"""Re-fit the existing close-up. Keep all supplied joints, chair and camera timing."""
from pathlib import Path
import shutil

STAGE=Path(__file__).resolve().parents[3]/'build/rolls/workshop'
DEST=STAGE/'bespoke'
DEST.mkdir(exist_ok=True)
for file in ('chair_10.py','head.png','toy.png'):
    shutil.copy2(STAGE/file,DEST/file)

def fit(name,edits):
    s=(STAGE/name).read_text('utf8')
    for a,b in edits:
        assert s.count(a)==1,a
        s=s.replace(a,b)
    (DEST/name).write_text(s,'utf8')

fit('suit.py',[
    ('y=np.linspace(-.042,.481,92)','y=np.linspace(-.042,.46,144)'),
    ('.412,.444,.471,.481]', '.412,.438,.451,.46]'),
    ('.211,.216,.187,.119,.045]', '.211,.212,.157,.084,.044]'),
    # Preserve the original neck endpoints. Fit the intermediate neck
    # surface inside the shirt and just behind the portrait's relief.
    ('[neck-rot[:,1]*.026,neck,neck+rot[:,1]*.035,skull-turn(nod)@v(.031,.076,0)], [.068,.057,.052,.044],[.062,.059,.053,.041],skin,3)',
     '''[neck-rot[:,1]*.026,neck,neck+rot[:,1]*.035,skull-turn(nod)@v(.031,.076,0)],
                 [.052,.043,.038,.031],[.051,.044,.041,.027],(.628,.322,.173),3,rings=67)'''),
    ('angle=np.linspace(-pi,pi,73)[None,:]', 'angle=np.linspace(-pi,pi,172)[None,:]'),
    ('course=np.linspace(0.,1.,10)[:,None]', 'course=np.linspace(0.,1.,39)[:,None]'),
    ('ht=.413+(.075-.019*np.cos(angle))*course+.006*np.sin(pi*course)',
     '''ht=.414+(.067-.013*np.cos(angle))*course+.005*np.sin(pi*course)
    ht+=.0022*np.cos(2.*angle+2.17)*course'''),
    ('reach=.148-.059*course+.006*np.sin(pi*course)',
     '''reach=.146-.066*course+.0038*np.sin(pi*course)
    reach=reach+.0011*np.cos(10.*angle-3.*course)'''),
    ('z0=(.098-.024*course)*np.sin(angle)','z0=(.099-.033*course)*np.sin(angle)'),
    ('mesh=np.linspace(0,1,12)[None,:]','mesh=np.linspace(0,1,54)[None,:]'),
    ('h=np.linspace(.155,.465,24)[:,None]','h=np.linspace(.155,.449,99)[:,None]'),
    ('(.009+.321*(h-.155)),.014)','(.007+.304*(h-.155)),.009+.003*np.sin(2*pi*mesh))'),
    ('h=np.linspace(.114,.445,30)[:,None]','h=np.linspace(.114,.445,105)[:,None]'),
    ('inner=.352*(h-.134)','inner=.308*(h-.134)'),
    ('[.009,.133,.163,.128,.154,.102]', '[.009,.127,.156,.132,.153,.112]'),
    ('.013+.008*np.sin(pi*mesh)', '.016+.012*np.sin(pi*mesh)'),
    ('h=np.linspace(.367,.461,12)', 'h=np.linspace(.367,.432,49)'),
    ('width=(h-.367)*.75','width=(h-.367)*.521'),
    ('.035+.009*mesh),cuff,1)', '.009+.004*mesh),cuff,1)'),
    ('h=np.linspace(.35,.46,19)', 'h=np.linspace(.35,.455,82)'),
    ('zz=side*(.068-.064*f+mesh*(.002+.084*f))',
     '''zz=side*(.058-.049*f+mesh*(.001+.072*f))
        h=h+.007*mesh*f'''),
    ('xx=.169-.038*mesh*f-.053*f**3','xx=.1553-.023*mesh*f-.042*f**3+.002*np.sin(pi*mesh)'),
    ('knot=body(.173,.405,0)','knot=body(.151,.414,0)'),
    ('fold=.938,rings=64','fold=1.48,rings=102'),
    ('k=np.linspace(0,1,96)','k=np.linspace(0,1,177)'),
    ('rr*=1.-.046*np.exp(-((u0-.464)/.015)**2)-.045*np.exp(-((u0-.77)/.012)**2)',
     '''rr*=1.-.064*np.exp(-((u0-.464)/.015)**2)-.062*np.exp(-((u0-.77)/.012)**2)
            rr*=1.+.069*np.exp(-((u0-.386)/.053)**2)-.049*np.exp(-((u0-.833)/.035)**2)'''),
])
fit('cycles_10.py',[
    ("material('cotton',(.72,.701,.644),.73,grain=1190)","material('cotton',(.51,.482,.418),.789,grain=518)"),
    ("material('skin',(.403,.171,.100),.616,grain=684)","material('skin',(.316,.118,.069),.716,grain=488)"),
    ("material('portrait',(.52,.44,.36),.67,grain=1254)]",
     """material('portrait',(.52,.44,.36),.67,grain=1254),
    material('collar shadow',(.217,.078,.042),.798,grain=494)]"""),
    ("xx=[data[:,:3]];tt=[fac];", "idx[(kind==3)&(tone<.661)]=14\n    xx=[data[:,:3]];tt=[fac];"),
    ('base[\'Emission Strength\'].default_value=.19','base[\'Emission Strength\'].default_value=.089'),
    ('base[\'Subsurface Weight\'].default_value=.143','base[\'Subsurface Weight\'].default_value=.268'),
    ('base[\'Subsurface Scale\'].default_value=.0054', 'base[\'Subsurface Scale\'].default_value=.0071'),
    ('(.87,1.085)', '(.728,1.168)'),
    ('cam.data.dof.aperture_fstop=9.8','cam.data.dof.aperture_fstop=6.8'),
    ('loc=(st*head[3:5])@turn(head[9])[:2,:2].T',
     '''register=r(9654,9675,i)
    loc=(st*head[3:5]*(.956+.044*register))@turn(head[9])[:2,:2].T'''),
    ('forward*(.034+head[5]*depth[:,None])','forward*(.062-.028*register+head[5]*depth[:,None])'),
    ('center+.096*forward','center+(.124-.028*register)*forward'),
    ('return mat\nmats=[',"""# Weave and alternating warp remain attached to the original garment UVs.
    if name in ('flannel','jacket','welt','cotton'):
        uu=add('ShaderNodeTexCoord')
        warp=add('ShaderNodeTexWave')
        warp.bands_direction='DIAGONAL'
        warp.inputs['Scale'].default_value=114.
        warp.inputs['Distortion'].default_value=.286
        warp.inputs['Detail'].default_value=1.7
        link(uu.outputs['UV'],warp.inputs['Vector'])
        weft=add('ShaderNodeTexWave')
        weft.bands_direction='Y'
        weft.inputs['Scale'].default_value=96.
        weft.inputs['Distortion'].default_value=.12
        link(uu.outputs['UV'],weft.inputs['Vector'])
        mix=add('ShaderNodeMixRGB')
        mix.blend_type='MULTIPLY';mix.inputs[0].default_value=.86
        link(warp.outputs['Color'],mix.inputs[1]);link(weft.outputs['Color'],mix.inputs[2])
        raised=add('ShaderNodeBump')
        raised.inputs['Distance'].default_value=.00049
        raised.inputs['Strength'].default_value=.293
        link(mix.outputs[0],raised.inputs['Height'])
        link(bump.outputs[0],raised.inputs['Normal'])
        link(raised.outputs[0],base['Normal'])
    return mat
mats=["""),
    ('base[\'Sheen Weight\'].default_value=.103-.083*k','base[\'Sheen Weight\'].default_value=.181-.156*k'),
    ('cam.data.dof.aperture_blades=9','cam.data.dof.aperture_blades=11')
])
