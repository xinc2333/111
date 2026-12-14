"""Stage the chair, hands, wardrobe and desk for Cycles."""
from pathlib import Path
import shutil
here=Path(__file__).resolve().parent
root=here.parents[2]
build=root/'build/rolls/workshop'
build.mkdir(parents=True,exist_ok=True)
def edit(txt,a,b):
    assert txt.count(a)==1,a
    return txt.replace(a,b)
for src in ('scenes/chair_10.py','assets/edition/head.png','assets/edition/toy.png'):
    shutil.copy2(root/src,build)
s=(root/'scenes/suit.py').read_text('utf8')
s=edit(s,'count=Tailor()','count=Tailor()\n    focusWrist=[]')
s=edit(s,'return count.output(),head','return count.output(),head,focusWrist[0]')
s=edit(s,'        count.sweep([palm(x,0,0) for x in [-.015,.012,.044,.081,.093,.101]],[.022,.023,.024,.021,.016,.005],[.028,.033,.043,.042,.039,.03],skin,3,across,rings=32)',r'''        focusWrist.append(palm(.052,0,-.007))
        # A curved metacarpal arch, then tendons of decreasing elevation.
        x=np.linspace(-.018,.104,65)
        broad=np.interp(x,[-.018,.012,.035,.057,.077,.091,.099,.104],[.025,.03,.036,.04,.041,.039,.032,.017])
        depth=np.interp(x,[-.018,.012,.023,.048,.076,.092,.104],[.019,.018,.019,.018,.014,.011,.003])
        ridge=.0023*np.exp(-((x-.032)/.021)**2)-.0017*np.exp(-((x-.071)/.017)**2)
        p=np.array([palm(a,0,b) for a,b in zip(x,ridge)])
        a=np.linspace(0,2*pi,97)[None,:]
        z=broad[:,None]*np.sign(np.sin(a))*np.abs(np.sin(a))**.82
        h=depth[:,None]*np.sign(np.cos(a))*np.abs(np.cos(a))**.77
        for index in range(4):
            track=(index-1.48)*.02*(.48+.52*np.minimum(x[:,None]/.09,1.))
            h-=.00145*np.exp(-((z-track)/.0035)**2)*np.exp(-((x[:,None]-.068)/.036)**2)*(h<0.)
            h-=.0027*np.exp(-((z-track)/.0074)**2)*np.exp(-((x[:,None]-.088)/.009)**2)*(h<0.)
        h+=.00056*np.exp(-((x[:,None]-.011-.08*z)/.00094)**2)*(h>0.)
        count.patch(p[:,None]+z[...,None]*across+h[...,None]*down,skin,3,True)
        # Tailored double cuff with a rolled edge and two rows of cotton stitching.
        for off in (-.023,-.006):
            count.sweep([wrist+axis*(off+dx) for dx in (-.0009,0.,.0009)],[.0462,.0468,.0462],[.0422,.0427,.0422],cuff,1,rings=72)
        for off in [.008,.011]:
            count.sweep([wrist+axis*(off+dx) for dx in (-.0007,0.,.0007)],[.0448,.0455,.0448],[.0403,.0411,.0403],cuff,1,rings=68)''')
a=s.index('            nail=pts[-1]');b=s.index('        # Knee solved',a)
s=s[:a]+r'''            # Each finger retains the source pose. Taper at the joints and at the nail.
            u0=np.linspace(0,1,51)
            landmarks=np.array([0,.447,.761,1.])
            pts=np.array(pts)
            fingers=np.stack([np.interp(u0,landmarks,pts[:,k]) for k in range(3)],axis=1)
            for _ in range(3):fingers[1:-1]=.25*(fingers[2:]+fingers[:-2])+.5*fingers[1:-1]
            rr=np.interp(u0,[0,.175,.33,.433,.46,.50,.635,.725,.764,.81,.92,.968,.99,1.],[.0113,.0093,.0084,.009,.0085,.0082,.0072,.00755,.0071,.00695,.0064,.005,.003,.0001])
            rr*=([.849,.964,1.01,.964][j])
            rr*=1.-.046*np.exp(-((u0-.464)/.015)**2)-.045*np.exp(-((u0-.77)/.012)**2)
            count.sweep(fingers,rr,rr*.924,skin,3,across,rings=40,power=.89)
            perp=norm(down*cos(ang)-hand*sin(ang))
            nail=fingers[-1]-.0075*tangent-.0059*perp
            aa=np.linspace(-pi*.5,pi*.5,20)[:,None]
            bb=np.linspace(-pi*.5,pi*.5,22)[None,:]
            count.patch(nail+.0059*np.sin(aa)[...,None]*tangent+
                        .0045*(np.cos(aa)*np.sin(bb))[...,None]*across-
                        .00072*(np.cos(aa)*np.cos(bb))[...,None]*perp,(.874,.575,.471),3)
        count.sweep([palm(x,w,z) for x,w,z in [(.016,.019,0),(.03,.032,.005),(.045,.039,.009),(.054,.046,.011),(.063,.05,.015),(.074,.053,.019),(.082,.055,.021),(.09,.055,.023),(.096,.054,.026),(.10,.053,.028),(.102,.052,.029)]],[.015,.0157,.014,.0133,.0121,.012,.0106,.0104,.009,.006,.001],[.016,.0164,.015,.013,.011,.0117,.0104,.01,.009,.007,.001],skin,3,down,rings=48)
''' +s[b:]
(build/'suit.py').write_text(s,'utf8')
c=(root/'scenes/cycles_10.py').read_text('utf8')
c=edit(c,'(data,fac),head=key(s)','(data,fac),head,wristTarget=key(s)')
c=edit(c,'focus=np.dot(eye-(center+.096*forward),orient[:,2])','focus=np.dot(eye-(center+.096*forward),orient[:,2])\n    focus+=(np.dot(eye-wristTarget,orient[:,2])-focus)*.16*r(9634,9676,i)')
c=edit(c,'cam.data.dof.aperture_fstop=5.6','cam.data.dof.aperture_fstop=9.8')
c=edit(c,"material('skin',(.48,.195,.111),.568,grain=912)","material('skin',(.403,.171,.100),.616,grain=684)")
c=edit(c,"base['Subsurface Scale'].default_value=.022","base['Subsurface Scale'].default_value=.0054")
c=edit(c,'sc.cycles.samples=384','sc.cycles.samples=768')
c=edit(c,'sc.cycles.adaptive_min_samples=48','sc.cycles.adaptive_min_samples=96')
c=edit(c,'    return mat',r'''    if name in ('skin','cotton'):
        tuv=add('ShaderNodeTexCoord')
        flake=add('ShaderNodeTexNoise')
        link(tuv.outputs['UV'],flake.inputs['Vector'])
        flake.inputs['Scale'].default_value=47. if name=='skin' else 167.
        flake.inputs['Detail'].default_value=3.7
        ramp=add('ShaderNodeValToRGB')
        ramp.color_ramp.elements[0].position=.27
        ramp.color_ramp.elements[1].position=.73
        for j,amp in enumerate((.87,1.085)):
            ramp.color_ramp.elements[j].color=(*(x*amp for x in c),1.)
        link(flake.outputs[0],ramp.inputs[0]);link(ramp.outputs[0],base['Base Color'])
    return mat''')

for a,b in [
    ('a 0.47-frame','a 0.22-frame'),('shutter=.47','shutter=.22'),
    ('adaptive_threshold=.004','adaptive_threshold=.0032'),
    ('sc.cycles.max_bounces=8','sc.cycles.max_bounces=12\nsc.cycles.transmission_bounces=8'),
    ('sc.world.color=(.074,.094,.15)','sc.world.color=(.053,.048,.042)'),
    ('(.612,.751,1)','(1,.925,.789)'),('(.463,.587,.81)','(.812,.767,.706)'),
    ('(.29,.36,.52,1.)','(.38,.36,.31,1.)'),('(.016,.021,.048)','(.019,.018,.017)'),
    ('(.024,.036,.068)','(.031,.029,.027)'),('(.008,.02,.057)','(.022,.018,.013)'),
    ('(.012,.016,.037)','(.014,.013,.012)'),
    ('    return eye,mat,shift,18*1.125*(1.699-.157*push)', '''    # Recede on a single optical axis. Maintain a complete face throughout.
    reveal=r(161.41,162.88,s)
    eye+=z*.38*reveal
    shift[0]+=.058*reveal
    shift[1]-=.092*reveal
    return eye,mat,shift,18*1.125*(1.699-.157*push)'''),
    ('ob,prev,nxt=make(frames[0])',(here/'dais.py').read_text('utf8')+'\nob,prev,nxt=make(frames[0])'),
    ('    ob.data.update()', '    set_materials(i)\n    ob.data.update()')
]:
    c=edit(c,a,b)
compile(c,'cycles_10.py','exec')
(build/'cycles_10.py').write_text(c,'utf8')
