"""Shared coordinates for the connector, horizon and R1 mark."""
from .studio import *
import cv2
from functools import lru_cache

AZURE=(.269,.508,1.155)
FOAM=(.763,.899,1.093)
def artwork(name):
    p=LOGOS/(name+'_alpha.png')
    return np.array(Image.open(p).convert('L'))
@lru_cache(1)
def distance():
    bit=(artwork('deepseek')>127).astype('uint8')
    f=cv2.distanceTransform(bit,cv2.DIST_L2,5)-cv2.distanceTransform(1-bit,cv2.DIST_L2,5)
    return ((f-.5*np.sign(f))/len(f)).astype('f2')

def sampler(c):
    d=distance()
    field=c.texture((len(d),len(d)),1,d.tobytes(),dtype='f2')
    field.repeat_x=field.repeat_y=False
    return field

def lateral(s):
    return ease(115.044,115.788,s)
def posture(s):
    dt=s-113.317
    k=ease(112.296,113.715,s)
    h=ease(113.21,113.974,s)
    finish=ease(113.954,114.726,s)
    side=lateral(s)
    slide=ease(117.238,117.869,s)
    x=1175.-215*k-473.*side-182.*slide
    y=891.-576*h+28.*finish-10.*side+73.*slide
    diameter=1155.-432.*h-44.*finish-98.*side-91*slide
    angle=-.195*(1-h)+.043*sin(6.2*dt)*(1-finish)
    return x,y,diameter,angle

def particles():
    rng=np.random.default_rng(13012025)
    # Two fans of fine droplets leave the surface as the tail breaks free.
    blocks=[]
    for n,x,y,lo,hand,scale in [(510,1351.,407.,113.192,1,1.),(280,829.,483.,113.299,-1,.74),
             (346,590.,516.,113.45,-1,.51),(271,1411.,510.,113.453,1,.49)]:
        r=rng.random((n,7))
        size=.89+5.4*r[:,5]**5
        blocks.append([x+152*(r[:,0]-.5),y+33*(r[:,1]-.5),
                       (.71*r[:,0]+.61*r[:,2]-.21)*hand*718*scale,
                       -scale*(262.+948*r[:,3]),lo+.263*r[:,4],size,.7*r[:,6]+.25])
    return np.concatenate(blocks,axis=1)
DROPS=particles()

def breakwater(a,s):
    if s<113.191 or s>114.64:return
    x,y,vx,vy,lo,d,k=DROPS
    u=s-lo
    pos=vec(x+vx*u,y+vy*u+1100.*u*u)
    f=np.clip(19.*u,0,1)*np.clip((.93-u)*3.7,0,1)*np.clip((588.-pos[:,1])/135.,0,1)
    good=f>.005
    if not good.any():return
    f=(f*k)[good];p=pos[good];r=d[good]
    a.sparks(p,r*3.9,AZURE,.61*f,2)
    a.sparks(p,r,FOAM,f,1)
    trail=vec(vx[good],vy[good]+2200*u[good])
    a.lines(p,p-trail*.009,FOAM,r*.57,f*.71)
