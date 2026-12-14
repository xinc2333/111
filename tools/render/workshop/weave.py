"""Detailed surface pass for the two hands already present in the source take.
Do not change skeleton, joint locations, finger endpoints, camera or timing."""
from pathlib import Path
import shutil

STAGE=Path(__file__).resolve().parents[3]/'build/rolls/workshop/bespoke'
DEST=STAGE.parent/'grip'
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
   ('x=np.linspace(-.018,.104,65)','x=np.linspace(-.018,.104,184)'),
   ('a=np.linspace(0,2*pi,97)','a=np.linspace(0,2*pi,225)'),
   ('count.patch(p[:,None]+z[...,None]*across+h[...,None]*down,skin,3,True)',
    '''# Palm pads, creases and the slightly hollow plane between them.
        fingerskin=skin if sign>0 else (.721,.371,.209)
        length=x[:,None]
        def mound(anchor,width,across,side):
            return np.exp(-((length-anchor)/width)**2-((z-across)/side)**2)
        pad=.0067*mound(.047,.032,.021,.014)+.0038*mound(.042,.046,-.024,.014)
        pad-=.0053*mound(.054,.021,-.001,.014)
        pad+=.0021*mound(.021,.012,.012,.014)
        pad-=.0016*mound(.035,.006,.017,.018)
        for k in range(4):
            pad+=.0043*mound(.084+.0038*np.cos(k),.011,(k-1.51)*.02,.0087)
        for along,hinge,width,drop in [
            (.074-.119*z-7.*z*z,.00112,.025,.0014),
            (.059+.232*z-4.*z*z,.00110,.028,.0012),
            (.043+.212*z+.007*np.cos(z*92.),.00078,.017,.0007),
            (.018-.021*z+.003*np.sin(z*107.),.00118,.018,.0016),
            (.023+.117*z+.003*np.sin(z*107.),.00078,.015,.0007)]:
            pad-=.51*drop*np.exp(-((length-along)/hinge)**2-(z/width)**4)
        pad-=.00051*np.exp(-((z-.006-11.9*(length-.045)**2)/.00089)**2-((length-.041)/.032)**4)
        h+=pad*np.tanh(np.maximum(0.,h)*281.)
        count.patch(p[:,None]+z[...,None]*across+h[...,None]*down,fingerskin,3,True)'''),
   ('u0=np.linspace(0,1,51)','u0=np.linspace(0,1,126)'),
   ('count.sweep(fingers,rr,rr*.924,skin,3,across,rings=40,power=.89)',
    '''rr*=.946+.042*np.cos(8.*u0+j*.45)
            for b in (.175,.415,.484,.739,.802):
                rr*=1.-.046*np.exp(-((u0-b)/.0087)**2)
            pad=.8+.31*np.exp(-((u0-.281)/.133)**2)+.19*np.exp(-((u0-.607)/.111)**2)
            pad+=.22*np.exp(-((u0-.886)/.074)**2)
            count.sweep(fingers,rr,rr*.964*pad,fingerskin,3,across,rings=64,power=.936)'''),
   ('skin,3,down,rings=48)','fingerskin,3,down,rings=112)')
])
fit('cycles_10.py',[
   ("if name=='skin' or name=='nail':","if name in ('skin','nail','distant hand'):"),
   ("if name in ('skin','cotton'):","if name in ('skin','cotton','distant hand'):"),
   ("material('collar shadow',(.217,.078,.042),.798,grain=494)]",
    """material('collar shadow',(.217,.078,.042),.798,grain=494),
    material('distant hand',(.172,.073,.047),.693,grain=692)]"""),
   ("idx[(kind==3)&(tone<.661)]=14","idx[(kind==3)&(tone<.661)]=14\n    idx[(kind==3)&(tone>.69)&(tone<.754)]=15"),
   ("material('skin',(.316,.118,.069),.716,grain=488)","material('skin',(.284,.129,.084),.627,grain=798)"),
   ("cam.data.dof.aperture_fstop=6.8","cam.data.dof.aperture_fstop=5.4"),
])
