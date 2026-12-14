"""The camera for each scored negative in chapters 03–08."""
from scenes import prelude
from types import FunctionType
from .winter import Winter

CHALK=(247/255,247/255,248/255)

def glass_dates():
    # Dial position follows the first fully legible exposure of each plate.
    marks=prelude.dates[:-4].tolist()
    marks.extend([(1467,prelude.AT[16]),(1483,prelude.AT[17]),(1514,prelude.AT[17]+15)])
    marks.extend(prelude.dates[-2:].tolist())
    return prelude.np.asarray(marks)

class Glass(Winter):
    legend=FunctionType(prelude.Prelude.legend.__code__,dict(vars(prelude),dates=glass_dates()),
                        'legend',None,prelude.Prelude.legend.__closure__)
    def front_label(self,*args):
        from .matrix import rail
        rail(self,*args)
    def future(self,t):
        from .matrix import build
        build(self,t)
    def image(self,name,x,y,w,h,c=(1.,1.,1.),*args,**kw):
        if name=='openai':
            c=CHALK
        return super().image(name,x,y,w,h,c,*args,**kw)
    def text(self,s,x,y,size,c=prelude.P,f='sc',*args,**kw):
        if s=='ChatGPT':
            c=CHALK
        elif y==646 and s in ('Can','machines','think?'):
            x={'Can':138,'machines':293,'think?':465}[s]
            f,size='mono',20
            kw.update(align=.5,track=1.2)
        return super().text(s,x,y,size,c,f,*args,**kw)

def choose(i):
    if i<1329:return Winter
    if i<1625:return Glass
    if i<3005:
        from .screen import Circuit
        return Circuit
    if i<6454:
        from .town import choose as middle
        return middle(i)
    if i<7316:
        from .sea import choose as last
        return last(i)
    raise ValueError(i)
