"""The solo, bars 122–139, with an embedded realtime 3D world."""
from .balance import *
from .studies import tide
from . import questions_11 as research
from .voyage import Coast,power
from .chair_10 import r

class Lens:
    def __init__(self,a,base):
        self.a,self.base,self.program=a,base,base.program
        self.program['seascape']=11
        self.world=Coast(a)
    def render(self,vertices):
        a=self.a
        if 193.071<a.t<200.525:self.world.draw(a.t)
        self.base.render(vertices=vertices)

def pad(a,s):
    k=ease(193.22,193.636,s)*(1.-ease(198.775,199.282,s))
    if k<=0:return
    for i,name in enumerate(['left','up','down','right']):
        g=power(name,s)
        x=1636.+[-98.,0.,0.,98.][i]
        y=803.+[0.,-96.,0.,0.][i]+g*6+23*(1-k)
        shade=(.028,.036,.042)
        tint0=tint((.169,.192,.211),(1.16,.376,.067),g)
        a.rect(x,y+7.-5*g,83,83,shade,.934*k,16)
        if g:a.flare(x,y,179,EM,.55*k*g)
        a.rect(x,y,83,83,tint0,(.814+.186*g)*k,16)
        border(a,x,y,83,83,16,CHALK,.68*k,2.)
        v=vec([0,0,-17,0,17],[19,-19,-3,-19,-3])
        angle=(-pi*.5,0.,pi,pi*.5)[i]
        a.path(vec(x+v[:,0]*cos(angle)-v[:,1]*sin(angle),y+v[:,0]*sin(angle)+v[:,1]*cos(angle)),P,5.3,k)
    aim=ease(193.589,193.966,s)*k
    a.disc(960,540,5.2,(.061,.047,.032),aim*.566)
    a.disc(960,540,3.4,P,aim)
    for i in range(4):
        dx,dy=cos(i*pi/2),sin(i*pi/2)
        a.line(960+dx*11,540+dy*11,960+dx*21,540+dy*21,P,2.2,aim*.885)
    h=ease(193.856,194.273,s)*(1.-ease(196.495,197.099,s))
    if h:
        a.text('Genie 4',89,170,118,P,'en',alpha=h,track=-3.1)
        a.text('实时交互世界模型',94,293,41,P,'body500',alpha=h,track=1.63)
        a.line(95,362,95+273*h,362,GOLD,2.24,h)

class Observatory(House,Typography,Reel):
    native=1920
    cuts=[10593,10938,11283,11541,11628,11800,11973,12059]

    dates=[(10593,5355),(10612,5400),(10904,5441),(10938,5470),(11083,5507),(11114,5540),(11251,5571),(11283,5610),(12059,5633)]
    date_track=[(5330,20260609),(5400,20260810),(5470,20260903),(5540,20260908),(5610,20261027),(5690,20261100)]
    def samples(self,i):return 12 if 11585<=i<12018 else 9
    def shot(self,i):return 'solo' if i<11541 else 'world'
    def material(self,k):
        study=code('studies/research.glsl').split('vec3 render(')[0]
        src=code('studies/sea.glsl')
        section=src[src.index('float swell'):src.index('vec3 filament')]
        return '\n'.join([code('studies/matrix.glsl'),study,section,code('hinge_10.glsl'),code('observatory.glsl')])
    def program(self,k):
        if k not in self.nodes:
            vao=Reel.program(self,k)
            self.nodes[k]=vao if k=='solo' else Lens(self,vao)
        return self.nodes[k]
    def title(self,s):
        if s<193.83:research.draw(self,s)
        if 193.1<s<199.44:pad(self,s)
        if s>199.973:tide.water(self,s)
