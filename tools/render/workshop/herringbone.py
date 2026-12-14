"""Generate matching cloth and hand-detail scenes with five shared frames."""
from pathlib import Path
import shutil

STAGE=Path(__file__).resolve().parents[3]/'build/rolls/workshop'

def part(s,lo,hi,patch):
    start=s.index(lo)
    return s[:start]+patch+'\n'+s[s.index(hi,start):]

def tailor(source):
    build=STAGE/source
    target=STAGE/'cloth'/source
    target.mkdir(exist_ok=True,parents=True)
    for name in ('chair_10.py','head.png','toy.png'):
        shutil.copy2(build/name,target/name)
    s=(build/'suit.py').read_text('utf8')
    s=part(s,'    ht=.414+','    for side in (-1,1):','''    # Turned cotton shirt collar. Round it over where it meets the neck.
    throat=np.maximum(0.,np.cos(angle))
    ht=.412+(.069-.005*np.cos(angle))*course+.004*np.sin(pi*course)
    ht+=.0023*np.cos(4.*angle+2.17)*course
    ht-=.0046*(1.-throat)*course
    reach=.124-.065*course+.0078*np.sin(pi*course)
    reach=reach+.0011*np.cos(10.*angle-3.*course)
    x0=reach*np.cos(angle)+.016*course
    z0=(.097-.034*course)*np.sin(angle)
    def onDress(xx,yy,zz):return np.stack(np.broadcast_arrays(xx,yy,zz),-1)@rot.T+seat
    count.patch(onDress(x0,ht,z0),cuff,1,True)
    seam=onDress(x0[-1],ht[-1],z0[-1])
    count.sweep(seam,.0018,.002,cuff,1,guide=rot[:,1],rings=12)
    # Rolled wool interlining. Its body and top edge sit on the shirt.
    q=np.linspace(0.,1.,37)[:,None]
    phi=np.linspace(.627,2*pi-.627,185)[None,:]
    rise=.414+.047*q-.0021*np.sin(4.*phi)*q-.009*np.maximum(np.cos(phi),0.)**5
    sideZ=(.131-.046*q+.0043*np.sin(pi*q))*np.sin(phi)
    collarX=(.134-.051*q)*np.cos(phi)+.021*q
    arc=onDress(collarX,rise,sideZ)
    count.patch(arc,lapel)
    count.sweep(arc[-1],.002,.0021,lapel,guide=rot[:,1],rings=15)
    count.sweep(arc[-4],.00073,.00077,wool,guide=rot[:,1],rings=9)''')
    s=part(s,'        k=np.linspace(0,1,177)','        axis=norm(wrist-elbow)','''        k=np.linspace(0,1,233)
        def sleeve(x):
            return start+(elbow-start)*(2*x)+2*(wrist-2*elbow+start)*.5*(x-.5+math.sqrt((x-.5)**2+.0026))
        radii=np.interp(k,[0,.006,.018,.038,.061,.093,.126,.251,.419,.484,.549,.77,.89,1],
                          [.011,.03,.047,.064,.075,.082,.086,.082,.067,.069,.065,.057,.053,.051])
        kernel=np.exp(-(np.arange(-7,8)/3.34)**2)
        radii=np.convolve(np.pad(radii,7,mode='edge'),kernel/kernel.sum(),mode='valid')
        points=np.array([sleeve(i*1.098-.142) for i in k])
        along=norm(np.gradient(points,axis=0))
        side=norm(np.cross(along,(0,0,1)))
        up=np.cross(side,along)
        th=np.linspace(0.,2*pi,179)[None,:]
        d=k[:,None]
        cross=np.sin(th)*sign
        bias=1.73*np.cos(2*th+.4)+.78*np.sin(3*th+1.3*d)
        dart=d-.149-.031*np.cos(th+.317)
        crease=.021*np.sin(5.*th+9.*d)*np.exp(-((d-.23)/.158)**2)
        crease+=.021*np.sin(11.*th-4.*d)*np.exp(-((d-.26)/.193)**2)
        crease+=.07*np.sin(42.*d+bias+.54*np.sin(20*d))*np.exp(-((d-.55)/.184)**2)
        crease+=.058*np.sin(69.*d+3.*np.cos(th))*np.exp(-((d-.843)/.131)**2)
        crease-=.023*np.exp(-(dart/.0044)**2)
        crease+=.011*np.exp(-((dart-.005)/.006)**2)
        crease-=.016*np.exp(-((np.cos(th)-.059-.144*d)/.033)**2)
        crease+=.058*np.exp(-((d-.314-.073*np.cos(th+.7))/.018)**2)*np.maximum(0.,cross)
        crease-=.026*np.exp(-((d-.337-.073*np.cos(th+.7))/.022)**2)*np.maximum(0.,cross)
        ray=np.cos(th)[...,None]*side[:,None]+.924*np.sin(th)[...,None]*up[:,None]
        arms=points[:,None]+ray*(radii[:,None]*(1.+crease))[...,None]
        count.patch(arms,wool,0,True)
        # Follow the cap seam in the moving garment's own coordinates.
        def trace(t0):
            z=(t0+.031*np.cos(th[0]+.317))*(len(k)-1.)
            l=z.astype(int);j=np.arange(len(l))
            p=arms[l,j]+(z-l)[:,None]*(arms[l+1,j]-arms[l,j])
            return p+ray[l,j]*.00042
        count.sweep(trace(.154),.00091,.00104,lapel,guide=along[34],rings=10)
        count.sweep(trace(.16),.00049,.00064,wool,guide=along[34],rings=8)
        for idx in (41,131):
            count.sweep(arms[24:121,idx],.00077,.00084,lapel,guide=(0.,0.,1.),rings=10)''')
    assert s.count('xx=.1553-.023*mesh*f-.042*f**3+.002*np.sin(pi*mesh)')==1
    s=s.replace('xx=.1553-.023*mesh*f-.042*f**3+.002*np.sin(pi*mesh)','xx=.1553-.023*mesh*f-.052*f**3+.002*np.sin(pi*mesh)')
    (target/'suit.py').write_text(s,'utf8')
    s=(build/'cycles_10.py').read_text('utf8')
    for a,b in [
        ("warp.inputs['Scale'].default_value=114.","warp.inputs['Scale'].default_value=64."),
        ("warp.inputs['Distortion'].default_value=.286","warp.inputs['Distortion'].default_value=.54"),
        ("weft.inputs['Scale'].default_value=96.","weft.inputs['Scale'].default_value=114."),
        ("raised.inputs['Strength'].default_value=.293","raised.inputs['Strength'].default_value=.419"),
        ("raised.inputs['Distance'].default_value=.00049","raised.inputs['Distance'].default_value=.0011"),
        ("material('jacket',(.019,.018,.017),.778,grain=235)","material('jacket',(.026,.024,.022),.80,grain=177)"),
        ("material('cotton',(.51,.482,.418),.789,grain=518)","material('cotton',(.361,.342,.306),.84,grain=391)"),
        ("material('welt',(.031,.029,.027),.683,grain=178)","material('welt',(.047,.044,.041),.731,grain=152)"),
        ("link(raised.outputs[0],base['Normal'])","""link(raised.outputs[0],base['Normal'])
        # Twill in the albedo as well as the microfacet normal. The dark
        # thread and the lit thread are diffuse, not specular plastic.
        if name in ('jacket','welt'):
            plies=add('ShaderNodeMixRGB');plies.blend_type='MULTIPLY'
            plies.inputs[0].default_value=.68
            yarn=add('ShaderNodeValToRGB')
            yarn.color_ramp.elements[0].position=.08
            yarn.color_ramp.elements[1].position=.787
            for j,factor in enumerate((.34,2.47)):
                yarn.color_ramp.elements[j].color=(factor,factor,factor,1.)
            link(mix.outputs[0],yarn.inputs[0])
            link(yarn.outputs[0],plies.inputs[2]);link(variation.outputs[0],plies.inputs[1])
            link(plies.outputs[0],base['Base Color'])
        if name in ('cotton','welt','jacket'):
            contact=add('ShaderNodeAmbientOcclusion')
            contact.inputs['Distance'].default_value=.06
            contact.samples=5
            tint=add('ShaderNodeMixRGB');tint.blend_type='MULTIPLY'
            tint.inputs[0].default_value=.79
            link(base['Base Color'].links[0].from_socket,tint.inputs[1])
            link(contact.outputs['Color'],tint.inputs[2]);link(tint.outputs[0],base['Base Color'])""")
    ]:
        assert s.count(a)==1,a
        s=s.replace(a,b)
    (target/'cycles_10.py').write_text(s,'utf8')

if __name__=='__main__':
    for layer in ('bespoke','grip'):tailor(layer)
