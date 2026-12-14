"""Display type and caption faces."""
from .faces import face, cases
from .reels import P, ease
from engine.core import Stage

from .faces import Typography
class House:
    def layout(self,txt,f,res):
        return Typography.layout(self,txt,f,res)
    def text(self,s,x,y,size,c=P,f='sc',align=0,alpha=1,track=0,mw=1800,z=0,rot=None,limit=None,colors=None):
        if self.in_caption:
            if f=='sc':size=34;track=1.45
            if f=='mono':track=1.15
        return Stage.text(self,s,x,y,size,c,f,align,alpha,track,mw,z,rot,limit,colors)

def reveal(a,txt,x,y,size,lo,t,co,f,opacity=1.,dur=.261,rise=15.,tracking=0.,width=1800,align=0.):
    k=ease(lo,lo+dur,t)
    if k>0 and opacity>0:
        a.text(txt,x,y+rise*(1-k),size,co,f,align,opacity*k,tracking,mw=width)
