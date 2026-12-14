"""Optical set 02–04. All changes occur in object coordinates before exposure."""
from scenes.edition import First,Fourth
from scenes.prelude import Prelude,make_shader
from pathlib import Path
from types import FunctionType
from PIL import Image
from moderngl import LINEAR,LINEAR_MIPMAP_LINEAR
from scenes.stock import upload
from scenes.reels import code
def amend(source,match,edit,needed=True):
    if needed and match not in source:raise ValueError(match)
    return source.replace(match,edit)
def plate(ctx,vao):
    if 'fibre4096' in vao.program:
        ctx.stock.use(14);vao.program['fibre4096']=14
    if 'windowNeg' in vao.program:
        ctx.windowneg.use(15);vao.program['windowNeg']=15
    return vao
def stock(ctx):
    ctx.stock=upload(ctx.ctx,Path('assets/edition/stock.png'))
    ctx.stock.repeat_x=ctx.stock.repeat_y=True
    ctx.windowneg=upload(ctx.ctx,Path('assets/edition/home/city.png'))
    ctx.stock.filter=LINEAR_MIPMAP_LINEAR,LINEAR
header='uniform sampler2D fibre4096,windowNeg;\n'
city='''vec3 night=vec3(.039,.033,.031)+dust(p,5.,.52)*.32;
  vec2 datumCity=vec2(.5)+p*vec2(.536,.878)+vec2(.009*sin(T*.48),.003*cos(T*.67));
  vec3 rowCity=textureLod(windowNeg,datumCity,1.52+2.34*S(.047,.62,abs(p.y-.12*p.x))).rgb;
  float dayCity=S(24.112,25.71,T)*(1.-S(31.331,32.72,T));
  night+=rowCity*dayCity*(.43+.33*S(.16,.78,abs(p.x)))*(.31+.69*S(-.37,.101,p.y));'''
def setplate(k):
    s=header+make_shader(k)
    if k=='line':
        s=amend(s,'float fleck=fb(p*39.)*.075+noise(p*728.)*.034+noise(p*vec2(2011,1311))*.025;','''vec3 rag=textureLod(fibre4096,p*vec2(.43,.54)+.5,.14).rgb-.5;
 float fleck=fb(p*39.)*.057+.037+rag.x*.123+rag.y*.069;''')
        s=amend(s,'vec3 c=vec3(.041,.037,.033)+.021*fb(p*7.)+dust(p,4.,.82)*.28;',r'''vec3 c=vec3(.035,.031,.027)+.021*fb(p*7.)+dust(p,4.,.82)*.22;
   // Edge of the rolled emulsion, fixed in the plane of the four pins.
   vec2 tray=rot(a*.37)*q;
   float brim=rounded(tray,vec2(1.435,1.415),.137);
   float spec0=gauss(tray.y+.62*tray.x+.64,.86);
   vec3 relief0=textureLod(fibre4096,.5+tray*.211,.46).rgb;
   float breathe=ramp(11.73,12.42,T)*(1.-ramp(13.76,14.31,T));
   c+=bronze*breathe*(.21*gauss(brim,.0032)+.07*gauss(brim-.024,.0021)+.021*gauss(brim,.047))*(.49+spec0+relief0.b);
   c+=breathe*(1.-S(-.012,.0,brim))*(vec3(.83,.837,.81)*(.022+.017*relief0.g)+vec3(.073,.079,.086)*gauss(tray.x-.42*tray.y+.29+.32*sin(.73*T),.24));
   c+=breathe*ivory*gauss(brim+.018,.003)*spec0*.14;''')
        s=amend(s,'c=mix(c,k,clamp(w,0.,1.));','''float groove=gauss(extent-1.2,.012);
   k+=bronze*.12*groove+ivory*.11*gauss(st.y-st.x*.38+.36,.138);
   k*=.91+.126*textureLod(fibre4096,st*.32+.5,.31).b;
   c=mix(c,k,clamp(w,0.,1.));''')
    if k=='archive' or k=='bridge':
        s=amend(s,'vec3 c=album(p);','vec3 c=album(p); c*=.968+.065*textureLod(fibre4096,vec2(.5)+p*.478,.25).g;',False)
    if k=='bridge':
        s=amend(s,'vec3 night=vec3(.045,.038,.036)+dust(p,5.,.52)*.43;',city)
        s=amend(s,'vec3 c=wood*occlusion*shadow;','''vec2 growth=x*.049+vec2(.487,.536);
 vec3 pores=textureLod(fibre4096,growth,.26).rgb-.5;
 wood*=1.+.052*pores.g+.057*pores.b;
 vec3 c=wood*occlusion*shadow;''')
        s=amend(s,'back+=tone*((','''vec2 localCell=n-cell;
        float distCap=rounded(localCell,vec2(.334),.087);
        float coatCap=gauss(localCell.y+.32*localCell.x+.165,.047)*gauss(localCell.x+.136,.268);
        float lampCap=gauss(length(localCell+vec2(.19,.183)),.028);
        back+=bronze*(.24*gauss(distCap,.017)+.11*gauss(distCap-.047,.012))*(.48+.3*r-.47*localCell.y);
        back+=ivory*(.154*coatCap+.593*lampCap);
        back+=tone*((''')
    return s
routing=FunctionType(Prelude.program.__code__,dict(Prelude.program.__globals__,make_shader=setplate),'program')
class ArchiveFirst(First):
    def __init__(self,width):
        super().__init__(width);stock(self)
    def program(self,k):return plate(self,routing(self,k))
class CabinetFourth(Fourth):
    def __init__(self,width):
        super().__init__(width);stock(self)
    def program(self,k):return plate(self,super().program(k))
    def material(self,k):
        s=header+super().material(k)
        s=amend(s,'vec3 night=vec3(.045,.038,.036)+dust(p,5.,.52)*.43;',city)
        s=amend(s,'return img*cover+reflected*(.44+fresnel)+bg*.092+ivory*dusting;',r'''vec2 view0=vec2(.52,.47)+q*vec2(-.537,.832)+vec2(.047*cos(T*.47),.019*sin(T*.87));
    vec3 transmitted=textureLod(windowNeg,view0,2.87+1.34*gauss(edge,.095)).rgb;
    vec3 ghost=textureLod(windowNeg,view0+vec2(.0031,-.0063),2.16).rgb;
    float rake=gauss(q.x-.38*q.y+.39+.074*sin(1.023*T),.127);
    vec3 coat0=ivory*(.041*rake+.087*gauss(edge+.0033,.0016)*pane);
    vec3 silver=(transmitted*.116+ghost*.037)*(.48+fresnel);
    return img*cover+reflected*(.44+fresnel)+bg*.092+ivory*dusting+silver+coat0;''',k!='report')
        s=amend(s,'float brush=noise(vec2(3194.,376.)*q);','float brush=textureLod(fibre4096,q.yx*.52+.5,.16).b;',False)
        s=amend(s,'(.806+.116*k+n+.083*gauss(p.x+.146,.5)-.084*dot(p,p))','(.736+.116*k+n+.083*gauss(p.x+.146,.5)-.084*dot(p,p)+dot(textureLod(fibre4096,p*.477+.5,.13).rg,vec2(.091,.049)))',False)
        if k=='voices':
            s=amend(s,'vec3 avatar=mix(bg,ceramic*(.75+.42*grazing),1.-S(-aa,aa,tag));','''vec2 fl=face+vec2(.047,.123);
    float facing=gauss(fl.y+.56*fl.x+.191,.172)*gauss(fl.x+.07,.306);
    float occl=gauss(tag+.008,.052);
    vec3 avatar=mix(bg,ceramic*(.695+.42*grazing-.24*occl),1.-S(-aa,aa,tag));
    avatar+=ivory*(.18*facing+.071*gauss(tag+.022,.018))*(1.-distanceFog*.59);''')
            s=amend(s,'avatar+=ivory*.238*streak*person*ground;', 'avatar+=ivory*.238*streak*person*ground; avatar+=ivory*facing*.045*(1.-shape);')
        if k=='interruption':
            s=amend(s,'float brushed=noise(vec2(68.,2155.)*p);','float brushed=textureLod(fibre4096,.5+vec2(p.y,p.x)*.517,.28).b;')
            s=amend(s,'iron+=bronze*.316*','''float turn0=gauss(x-.109+.017*n-.031*sin(.91*T),.059);
    float lathe=gauss(gap-.029,.00081)+.46*gauss(gap-.034,.0011);
    iron+=bronze*(.034*turn0+.119*lathe)*(.49+.61*brushed)*(.63+.22*sin(p.y*8.+n));
    iron+=bronze*.316*''')
            s=s.replace('.009*impact*sin(179.*T)','.0036*impact*sin(78.*T)').replace('.004*impact*sin(134.*T)','.0016*impact*sin(89.*T)')
        return s
def choose(i):
    if i<1625:return ArchiveFirst
    if i<3005:return CabinetFourth
    from tools.compositing.middle.camera import choose as middle
    return middle(i)
