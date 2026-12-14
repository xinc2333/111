"""Contact light on a registered wearer and the existing shirt, before print."""
import cv2
import numpy as np
from pathlib import Path
from math import sin,cos,pi
from scenes.suit import norm,turn,r,v,bump,delay

# The same lens and pose as in the six registered Cycles passes. Only
# project landmarks to position a light flag. No pixel reprojection.
def lens(i):
    s=i/60.;u=s-160.339
    release=r(.018,.734,u)
    impact=delay(u,.546,12.4,5.41)-r(.546,.804,u)
    roll=r(.267,1.633,u)
    cx=.392*(1.-roll)
    bend=-.236+.871*release+.104*impact-.027*bump(u,1.31,.31)+.011*sin(6*u)
    slump=.045*r(.25,.73,u)-.012*impact
    seat=v(cx-.026-.055*release,.605-slump-.014*bump(u,.73,.134),0)
    nod=bend+.379*delay(u,.14,5.81,4.96)-.245*delay(u,.824,6.7,4.16)-.033*cos(u*7.35)
    neck=seat+turn(bend)@v(.009,.449,0)
    center=neck+turn(nod)@v(.033+.019*release,.171+.029*release,0.)
    prog=r(160.23,162.48,s)
    spin=r(160.29,161.475,s)
    push=r(160.322,161.513,s)
    aim=np.array([.22+.128*(1.-push),.619+.399*(1.-push),0.])
    phi=.128+.458*prog+.187*(1.-prog)
    eye=aim+np.array([sin(phi),.04+.135*prog,cos(phi)])*(1.09+(2.86-1.09)*push)
    z=norm(eye-aim);x=norm(np.cross([0,1,0],z));y=np.cross(z,x)
    bank=.097*sin(pi*spin)-.109*(1.-spin)
    orient=np.stack([x*cos(bank)-y*sin(bank),x*sin(bank)+y*cos(bank),z],axis=1)
    shift=np.array([-.283+.165*r(161.701,162.868,s),.02+.112*push])
    shift-=np.array([.476,.094])*(1.-r(160.456,160.965,s))
    shift-=np.array([.062,.166])*(1.-r(160.594,161.021,s))
    reveal=r(161.41,162.88,s)
    eye+=z*.38*reveal
    shift[0]+=.058*reveal
    shift[1]-=.092*reveal
    focal=18*1.125*(1.699-.157*push)
    register=r(9654,9675,i)
    return center,nod,eye,orient,shift,focal,register

def mesh(i,uv):
    center,nod,eye,orient,shift,focal,register=lens(i)
    forward=norm(eye-center);right=norm(np.cross([0,1,0],forward));up=np.cross(forward,right)
    st=(np.asarray(uv,np.float64)-627.)/np.array([627.,-627.])
    loc=(st*np.array([.157,.156])*(.956+.044*register))@turn(.68*nod-.13)[:2,:2].T
    u,w=st.T
    # Only the section of the relief at the jaw contributes to this matte.
    depth=.72*np.sqrt(np.maximum(.001,1.-(u*1.109)**2-.93*w*w))
    depth+=.182*np.exp(-((u-.318)/.162)**2-((w+.563)/.139)**2)
    depth+=.088*np.exp(-((u-.337)/.234)**2-((w+.353)/.078)**2)
    points=center+loc[:,:1]*right+loc[:,1:]*up+forward*(.062-.028*register+.083*depth[:,None])
    return points

def markers(i,uv):
    _,_,eye,orient,shift,focal,_=lens(i)
    screen=(mesh(i,uv)-eye)@orient
    sensor=np.array([1280.,720.])+np.array([1280.,-720.])*shift
    return sensor+focal*2560/36*screen[:,:2]*np.array([-1.,1.])/screen[:,2:]

JAW=[(351,864),(389,889),(430,937),(473,987),(541,1021),(613,1056),(687,1092),(748,1108),(806,1116),(862,1110),(913,1093),(942,1057)]

FILE=Path(__file__).resolve().parents[3]/'assets/edition/window/collar.npz'
FIRST,END=9629,9774

def s(a,b,w):
    z=np.clip((w-a)/(b-a),0.,1.)
    return z*z*(3.-2.*z)
def shade(i,rgba):
    if not FIRST<=i<END:return
    K=r(9628,9639,i)
    line=markers(i,JAW)
    x0,y0=line.min(axis=0);x1,y1=line.max(axis=0)
    W=x1-x0
    left=max(0,int(x0-W*.07));top=max(0,int(y0-W*.22))
    right=int(x1+W*.19);bottom=int(y1+W*.42)
    local=rgba[top:bottom,left:right]
    fg=local[...,:3].astype('f')*(1./65535.)
    yy,xx=np.ogrid[top:bottom,left:right]
    T=(xx-x0)/W
    jaw=np.interp(xx,line[:,0],line[:,1])
    jaw=cv2.GaussianBlur(jaw,(0,1),sigmaX=W*.031)
    D=(yy-jaw)/W
    low=cv2.GaussianBlur(fg,(0,0),W*.021)
    q=markers(i,[(424,1033),(447,1041),(476,1068),(502,1086)])-[left,top]
    uv=np.rint(q).astype('i')
    base=np.median(low[uv[:,1],uv[:,0]],axis=0)
    # Red is coverage of the head and neck together. Green tracks only
    # the neck sweep, even where it intersects the relief. The cloth
    # occludes both and thus remains outside the contact correction.
    with np.load(FILE,allow_pickle=False) as source:
        mask=source[str(i)][top:bottom,left:right].astype('f')/255.
    normal=cv2.GaussianBlur(mask[:,:,0],(0,0),.89)
    ring=cv2.GaussianBlur(mask[:,:,1],(0,0),W*.032)
    lean=r(9650,9666,i)
    exposure=s(-.037-.081*lean,.075-.139*lean,D)
    spread=s(.006,.629-.246*lean,T)*(1.-s(.94,1.047,T))
    penumbra=1.-s(.276,.392,D)
    w=K*normal*np.maximum(spread*exposure,s(.025,.404,ring))*penumbra

    zz=s(.47,.942,T)
    light=s(-.004,.137,D)
    ambient=.884-.042*s(.161,.605,T)+.041*zz
    falloff=.29*np.exp(-((D-.009)/.040)**2)+.259*s(.13,.265,D)
    B,G,R=base
    # Neck fill uses the same skin reflectance and the same flash as this plate.
    accent=np.stack([B*(.26+.548*light),G*(.602+.30*light),R*(.964+.11*light)],axis=-1)
    intensity=ambient-.107*s(.416,.615,T)+.09*s(.674,.923,T)
    intensity=intensity+.139*np.exp(-((T-.944)/.067)**2)*s(.021,.113,D)
    lit=accent*intensity[...,None]*(1.-falloff[...,None])
    diffuse=R*np.exp(-((D+.091)/.048)**2)
    lit+=diffuse[...,None]*[.184,.225,.218]
    contact=.195*np.exp(-((T-.57)/.23)**2)*s(.007,.157,D)
    lit*=1.-contact[...,None]
    grain=np.clip(fg-cv2.GaussianBlur(fg,(0,0),.91),-.028,.028)
    shade=lit+.684*grain*(1.-s(.006,.312,ring)[...,None])
    col=fg+w[...,None]*(shade-fg)
    local[:,:,:3]=np.clip(col*65535.+.5,0.,65535.)
