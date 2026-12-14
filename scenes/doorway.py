"""Full-length song, section 05. All intervals use the master 60 Hz clock."""
from .voices import Voices
from .reels import *
from .diorama import Town
from math import sin,cos,pi
from . import workspace
def after_message(a,t):
    if t<51.06:workspace.slack(a,min(t,50.067),1.-ease(50.124,50.265,t))

class Doorway(Voices):
    cuts=[3005,3350,3718,4040,4385]
    dates=[(3005,AT[32]-24),(3056,AT[32]),(3302,AT[33]),(3350,AT[34]),(3676,AT[36]-25),(3718,AT[36]),(4040,AT[38]),(4385,AT[40]-27)]
    def samples(self,i):
        if 3668<=i<=3693:return 22
        fast=any(l<=i<h for l,h in [(3005,3100),(3180,3350),(3350,3420),(3488,3545),(3676,3793),(4016,4110),(4187,4385)])
        return 10 if fast else 7
    def shot(self,i):return 'mail' if i<3350 else 'local' if i<3718 else 'prism' if i<4040 else 'printshop'
    def panel_draw(self,i):
        if i<3350:return after_message
        if i<3718:
            from .laptop import screen
            return screen
        from .drawing import sketch
        return sketch
    def material(self,kind):
        if kind=='mail':
            chat=super().material('workspace').replace('vec3 render(vec2 p){','vec3 groupchat(vec2 p){')
            return chat+code('local.glsl').split('vec3 notebook')[0]+code('mail.glsl')
        city=code('bridge.glsl').split('vec3 city(vec2 p)')[1].split('vec3 render(vec2 p)')[0]
        common='vec3 city(vec2 p)'+city+code('binding.glsl')+code('computer.glsl').split('vec3 voices')[0]
        if kind=='printshop':
            return common+code('lens_05.glsl')+code('prism.glsl').split('vec3 render(vec2 p)')[0]+code('printshop.glsl')
        return common+code('lens_05.glsl')+code(kind+'.glsl')
    def program(self,kind):
        if kind in self.nodes:return self.nodes[kind]
        base=super().program(kind)
        if kind=='mail':self.nodes[kind]=Town(self,base)
        if kind=='printshop':
            from .library import PressPlate
            self.nodes[kind]=PressPlate(self,base)
        return self.nodes[kind]
    def title(self,t):
        if self.kind=='mail':invitations(self,t)
        elif self.kind=='local':
            from .laptop import typeface
            typeface(self,t)
        else:
            from .drawing import caption
            caption(self,t)

def invitations(a,t):
    if not 51.125<t<55.398:return
    f=fade(t,51.125,55.007,.353,.531)
    if hasattr(a,'town_type'):a.town_type(t,f)
    else:
        a.words('斯坦福',104,161,46,51.19,t,GOLD,'sc',f,4.3,.335,.046,24)
        a.words('AI 小镇',91,299,119,51.227,t,P,'display',f,-1.,.327,.059,22)
        a.text('Smallville',103,406,41,GOLD,'it',alpha=f*ease(51.48,51.937,t),track=1.44)
        a.line(105,477,105+344*ease(51.42,52.053,t),477,GOLD,1.3,f*.49)
        a.words('25 位 AI 居民',102,564,43,51.507,t,P,'sc',f,1.63,.227,.019)
        a.words('12 人收到邀请',102,651,43,51.998,t,P,'sc',f,1.63,.227,.019)
        a.words('5 人如约而至',101,759,58,53.246,t,(1.255,.55,.209),'sc',f,1.17,.263,.033)
    fly=ease(50.84,53.93,t);arr=ease(52.772,55.42,t)
    yaw=.94-.71*fly-.22*arr
    tilt=1.02-.378*fly-.531*arr
    d=38.2-10.6*fly-20.51*arr-6.86*ease(55.331,56.075,t)
    xaxis=vec(cos(yaw),0.,-sin(yaw))
    axis=vec(sin(yaw)*cos(tilt),sin(tilt),cos(yaw)*cos(tilt))
    up=np.cross(axis,xaxis)
    base=vec(960+234.36*(1-ease(53.467,55.749,t)),540+1080*(-.064+.031*arr))
    def project(x,y,z):
        v=vec(x,y-1.06-.46*arr,z-1.27-.78*arr)
        mag=1259.28/(d-v@axis)
        return vec((v@xaxis)*mag,-(v@up)*mag)+base
    if t<53.582:
        for j,(dx,dz) in enumerate([(0,-1),(1,0),(-1,-1),(-1,1),(1,1),(-2,0),(1,-1),(-1,0),(0,-2),(2,0),(1,2),(-1,-2)]):
            born=51.461+j*.052
            k=ease(born,born+.864,t)
            g=fade(t,born,born+1.48,.135,.301)
            if g<.002:continue
            u=np.linspace(max(0,k-.771),k,26)
            coords=project(7.323*dx*u,4.169+np.sin(pi*u)*(4.43+.37*(j%4)),1.32+(7.18*dz-1.32)*u)
            a.lines(coords[:-1],coords[1:],GOLD,1.81,np.linspace(.0,g*.885,25))
            x,y=coords[-1,:2]
            if y<66 or y>866: g*=ease(0,69,min(y,929-y))
            size=(29+36*sin(k*pi)+9*(j%3))*g
            if size<1:continue
            angle=-.363*dx*cos(pi*k)
            a.flare(x,y,size*2.98,EM,.74*g)
            a.rect(x,y,size,.682*size,P,g,size*.044,a=angle)
            flap=vec(np.array([-.48,0,.48]),np.array([-.303,.018,-.303]))@rz(angle).T*size+vec(x,y)
            a.path(flap,(.487,.244,.089),1.532,g)
            a.disc(x,y,.084*size,(.942,.124,.051),g)
    if t>52.671:
        for j in range(5):
            k=min(1.,max(.0,(t-52.481-.248*j)/2.26))
            g=ease(.076,.227,k)*(1-ease(.728,.864,k))
            if g<.001:continue
            s=0 if j==4 else (-1 if j%2==0 else 1)
            x=s*(4.54+.854*j)*(1.-ease(-.11,.928,k))
            z=3.61+s*.279-2.26*ease(.684,1.,k)
            if j==4:x=-.29*sin(pi*k);z=10-8.71*k
            pos=project(x,1.56+.085*sin(9*t+j),z)
            size=min(41.,698./d)
            a.flare(*pos[:2],size*3.16,EM,g*.56)
            a.text('♥',*pos[:2],size,(1.57,.213,.045),'ui',.5,g)
