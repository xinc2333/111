"""Shared, world-space build fronts. The depth pass uses the same in-flight geometry."""
import numpy as np
from scenes import coast,voyage
from pathlib import Path
P=Path(__file__).parent

class Blocks(coast.World):
    """Model a second position for each carved vertex, preserving each shared edge."""
    def __init__(self):
        super().__init__()
        self.cage={}
    def ring(self,x,z,profile,kind,div=48,grooves=0):
        super().ring(x,z,profile,kind,div,grooves)
        s=self.buff[-1][:,:3]
        octant=np.arange(div+1)*8./div
        low=np.floor(octant)
        blend=octant-low
        direction=(1-blend)*np.exp(.25j*np.pi*low)+blend*np.exp(.25j*np.pi*(low+1))
        r=np.interp(s[:,1],[.29,.47,.55,3.1,3.32,3.5],[.552,.552,.433,.433,.524,.524])
        q=np.tile(direction,len(profile))*r
        self.cage[len(self.buff)-1]=np.stack((x+q.real,s[:,1],z+q.imag),-1)
    def vault(self,ox,oz,side,width,height,depth,count):
        k=len(self.buff)
        super().vault(ox,oz,side,width,height,depth,count)
        for n in range(k,len(self.buff)):
            p=self.buff[n][:,:3].copy()
            xx=2*side
            z=2-xx
            center=np.array([ox,height,oz])
            q=p-center
            r=np.hypot(q[:,1],q[:,xx])
            a=np.arctan2(q[:,1],q[:,xx])
            phase=a*6/np.pi
            u=np.floor(phase)
            frac=phase-u
            target=width+np.clip((r-width)*1.53-.075,0,.54)
            direction=target*((1.-frac)*np.exp(1j*u*np.pi/6)+frac*np.exp(1j*(u+1)*np.pi/6))
            q[:,xx]=direction.real
            q[:,1]=direction.imag
            q[:,z]=np.sign(q[:,z])*depth
            self.cage[n]=center+q
    def outcrop(self,*args):
        k=len(self.buff)
        super().outcrop(*args)
        for n in range(k,len(self.buff)):
            p=self.buff[n][:,:3]
            if len(p)==88*181:
                v=p.reshape(88,181,3)
                # Barycentric interpolation inside 6 x 12 coarse cells.
                Y,X=np.mgrid[:88,:181]
                l=X//15*15;r=np.minimum(l+15,180)
                b=Y//15*15;t=np.minimum(b+15,87)
                i=((X-l)/15.)[:,:,None]
                j=((Y-b)/np.maximum(t-b,1))[:,:,None]
                self.cage[n]=(v[b,l]*(1-np.maximum(i,j))+v[t,r]*np.minimum(i,j)+
                       v[b,r]*np.maximum(i-j,0)+v[t,l]*np.maximum(j-i,0)).reshape(-1,3)
    def build(self):
        p,i=super().build()
        blank=np.concatenate([self.cage.get(k,b[:,:3]) for k,b in enumerate(self.buff)])
        return np.hstack((p,blank)).astype('f'),i

def evolve(name,src):
    if name=='horizon_11.vert':return src
    shared=(P/'evolve.glsl').read_text('utf8')
    if name=='shore_11.vert':
        shared=shared.split('float net11')[0]
        src=src.replace('void main(){','layout(location=3) in vec3 cage;\nvoid main(){')
        src=src.replace('vec3 p=position;','''float chisel=carving(position);
    vec3 p=mix(cage,position,chisel);''')
        src=src.replace('site=p;face=normal;', '''if(item.x==5.){
        float unfold=smoothstep(.036,.93,chisel);
        p.y=mix(3.611,p.y,unfold);
        p.z=mix(position.z,p.z,unfold);
    }
    site=p;face=normal;''')
    if name=='shore_11.frag':
        src=src.replace('vec3 v=site-eye;','''vec3 v=site-eye;
    float cutFront=carving(site);
    float coat=glaze(site);
    if(tag.x>6.5 && coat<.02+.83*tag.y)discard;
    if(tag.x==5. && cutFront<.07)discard;
    ''')
        src=src.replace('frag=vec4(grade(c),1.);','''vec3 finalTone=grade(c);
    vec3 normal0=dot(flatN,rd)>.0?-flatN:flatN;
    float key=dot(normal0,normalize(vec3(.604,.838,.631)));
    float clay=(.513+.278*key+.067*light+.055*normal0.y)*(.753+.247*ao);
    clay=mix(clay,.644,smoothstep(12.,42.,d));
    vec3 sculpted=vec3(.34+.34*ndl*light+.15*up+.075*ao);
    sculpted+=.14*pow(sunRef,19.);
    vec3 plain=mix(vec3(clay),sculpted,cutFront);
    if(type==5)plain*=.774;
    vec2 planar=abs(normal0.y)>.71?site.xz:(abs(normal0.x)>.7?site.zy:site.xy);
    float coarse=net11(planar/1.24,1.03);
    if(type==0&&site.y>.54&&site.y<3.07)
        coarse=max(coarse,net11(vec2(uv.x*8.,site.y*.874),1.18));
    float sub=net11(planar*3.1,.68);
    float mesh=max(coarse*(1.-.79*cutFront),sub*cutFront*.43);
    plain*=1.-mesh*.718;
    plain=mix(plain,vec3(.768),.08*smoothstep(4.,27.,d));
    // The narrow construction front leaves warm, unpolished stone.
    // Wire is gone before the sun clears the farthest islands.
    plain*=vec3(1.,.91,.793);
    vec3 undercoat=mix(plain,finalTone,.52*smoothstep(23.,39.,buildFrame()));
    vec3 tone=mix(undercoat,finalTone,coat);
    tone+=frontLight(site)*(.77+.23*light);
    frag=vec4(tone,1.);''')
    if name=='horizon_11.frag':
        src=src.replace('if(rd.y<-.004)col=ocean(rd);','''if(rd.y<-.004){
        col=ocean(rd);
        // At the birth of the coastline the first airborne spray diffuses
        // the reflection across the mountain foot, then settles on the sea.
        float spray=(1.-smoothstep(47.,73.,buildFrame()))*smoothstep(-.020,-.004,rd.y);
        if(spray>0.)col=mix(col,sky11(rd),spray);
    }''')
        src=src.replace('frag=vec4(grade(col),1.);','''vec3 born=grade(col);
    float len=-(eye.y+1.46)/min(-.001,rd.y);
    vec3 pos=eye+rd*len;
    float coat=glaze(pos);
    vec2 linear=pos.xz*.498;
    vec2 block=floor(linear);
    float halfCell=step(fract(linear.x),fract(linear.y));
    float phase=hash2(block+.4*halfCell);
    float mesh=net11(linear,1.)+.44*net11(vec2(linear.x-linear.y,linear.y),.7);
    float visible=1.-smoothstep(18.,65.,len);
    vec3 sea=vec3(.601+visible*(.143*(phase-.5)-mesh*.34));
    vec3 sky=vec3(.721-.229*rd.y);
    vec3 base=mix(sea,sky,smoothstep(-.071,.026,rd.y));
    base*=vec3(1.,.92,.821);
    // A single solar front across sky, surf and distant water. There is no
    // step in reflection strength at a fixed elevation of the camera.
    coat=max(coat,smoothstep(18.,35.,buildFrame()));
    frag=vec4(mix(base,born,coat)+frontLight(pos)*visible,1.);''')
    return src.replace('void main(){',shared+'\nvoid main(){')
