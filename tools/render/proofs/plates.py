"""Ink separations for the section 12 bindings and section 13 landscape folios.

The text below is editorial. Body extracts come only from the matching first
pages listed in assets/edition/library/sources.json. LATIN pairs go through the
same HarfBuzz tables as Stage.layout, even on Windows Pillow without RAQM.
"""
import numpy as np
from PIL import Image, ImageDraw, ImageOps
from pathlib import Path
from engine.typecase import font, select, advance, missing, texts
from math import sin,cos,pi
from functools import lru_cache

LIB=Path('assets/edition/library')
K=1.5
SIZE=(2400,1680)
PORT=(1224,1584)
# Source index, scientific field, institutions, title, result, year, semantic diagram.
INK=[
    (21,'算术电路复杂性','Claude   /   OpenAI','VP ≠ VNP','各自给出证明','2026.11','circuit'),
    (15,'代数复杂性','OpenAI','矩阵乘法','方阵乘法指数   ω = 9/4','2026.11','matrix'),
    (17,'组合优化','OpenAI','线性规划','强多项式时间算法','2026.11','lp'),
    (16,'极值组合','OpenAI','向日葵猜想','固定瓣数的指数界','2026.11','sun'),
    (25,'调和分析','OpenAI','挂谷猜想','由波动方程的局部光滑性推出','2026.11','needles'),
    (19,'希尔伯特空间','Claude','不变子空间问题','构造出反例','2026.12','orbit'),
    (12,'微分拓扑','OpenAI   /   Alpöge × Claude','四维光滑庞加莱猜想','构造出反例','2026.12','sphere'),
    (None,'后量子密码','OpenAI   /   Anthropic','密码学联合声明','部分密码算法存在数学弱点','2026.12.05','cipher'),
    (None,'丢番图几何','Levent Alpöge 等 × Claude','abc 与 Vojta 猜想','公开形式化陈述','2026.12.08','abc'),
    (11,'解析数论','OpenAI','扩展黎曼猜想','戴德金 ζ 函数的非平凡零点','2026.12','field'),
    (8,'数论与代数几何','OpenAI','12 份证明手稿','涉及 abc、Vojta 等猜想','2026.12','ledger'),
]
class Plate:
    def __init__(self,k=K,dims=SIZE):
        self.k=k
        self.ink=Image.new('L',dims)
        self.signal=Image.new('L',dims)
    def line(self,pts,w=1.,v=236,hot=False):
        pts=[(round(self.k*x),round(self.k*y)) for x,y in pts]
        ImageDraw.Draw(self.signal if hot else self.ink).line(pts,width=max(1,round(self.k*w)),fill=v,joint='curve')
    def rule(self,x,y,X,Y,w=1.,v=236,hot=False):self.line([(x,y),(X,Y)],w,v,hot)
    def dot(self,x,y,r,v=255,hot=False,open_=False):
        k=self.k
        box=[int(t*k) for t in (x-r,y-r,x+r,y+r)]
        ImageDraw.Draw(self.signal if hot else self.ink).ellipse(box,outline=v,width=max(1,int(k*1.45)),fill=None if open_ else v)
    def label(self,txt,x,y,h,f='lead',maxw=1440,align=0,hot=False,v=255):
        texts.add(txt)
        size=max(120,round(h*self.k*1.6))
        roles=[select(f,c) for c in txt]
        pen=0.
        band=Image.new('L',(size*(len(txt)+2),int(size*2)))
        d=ImageDraw.Draw(band)
        for j,(ch,key) in enumerate(zip(txt,roles)):
            after=txt[j+1] if j+1<len(txt) and roles[j+1]==key else ''
            d.text((size+round(pen),size),ch,fill=v,font=font(key,size),anchor='ls')
            pen+=advance(key,ch,after)*size
        stamp=band.crop(band.getbbox())
        scale=min(h*self.k/size,maxw*self.k/stamp.width)
        w,H=round(stamp.width*scale),round(stamp.height*scale)
        stamp=stamp.resize((w,H),Image.Resampling.LANCZOS)
        at=(round(x*self.k-w*align),round(y*self.k-H*.5))
        (self.signal if hot else self.ink).paste(stamp,at)
    def finish(self):return np.stack([np.asarray(self.ink),np.asarray(self.signal)],axis=-1).tobytes()
    def specimen(self,i,x,y,w,h):
        # Cropping along one of the original body-text columns keeps
        # the equations and proof typography legible at film scale.
        k=self.k
        with Image.open(LIB/f'page_{i:02d}.png') as p:
            a=np.asarray(p.convert('L'))
        y0={21:332,14:520,15:573,17:435,16:400,25:480,19:292,12:385,8:365,11:346}.get(i,322)
        rows,cols=np.where(a[y0:y0+500]<128)
        l,r=max(0,min(cols)-4),min(a.shape[1],max(cols)+4)
        base=Image.fromarray(255-a[y0:y0+int((r-l)*h/w),l:r])
        self.ink.paste(base.resize((round(w*k),round(h*k)),Image.Resampling.LANCZOS),(round(x*k),round(y*k)))
    def diagram(self,kind,x,y,d):
        k=self.k
        def point(X,Y):return x+X*d,y+Y*d
        def segment(a,b,w=1.,v=213,hot=False):self.line([point(*a),point(*b)],min(.96,w),v,hot)
        def circle(X,Y,r,hot=False,v=235):self.dot(*point(X,Y),r*d,v,hot,True)
        def curve(A,B,w=1.,v=198,hot=False):self.line(zip(x+d*A,y+d*B),min(.96,w),v,hot)
        theta=np.linspace(0,2*pi,255)
        if kind=='circuit':
            rows=[1,2,4,8,16]
            for r,n in enumerate(rows):
                for j in range(n):
                    X=(2*j+1-n)/n;Y=.75-r*.375
                    if r:
                        U=(2*(j//2)+1-n//2)/(n//2)
                        segment((X,Y),(U,Y+.375),2,255,hot=(j==n//2))
                    self.dot(*point(X,Y),6 if r<4 else 4,255,r==0 or j==n//2)
            for j in range(7):segment((-.84+j*.28,-.41),(.65-j*.28,-.75),.8,74)
        if kind=='matrix':
            for j in range(3):
                # Orthographic projection; row and column rules recede
                # under the contact dots instead of a filled matrix tile.
                for row in range(12):
                    a=.084*row+.13*j-.14
                    b=.04*row-.94+.47*j
                    segment((a,b),(a-.924,b+.44),.8,92)
                    segment((a-.168*row,b),(a-.168*row+.924,b+.44),.8,74)
                for i in range(12):
                    for m in range(12):
                        X=.084*(i-m)+.13*j
                        Y=.04*(m+i)-.94+.47*j
                        a=i==7 if j==0 else m==5 if j==1 else i==7 and m==5
                        self.dot(*point(X-.14,Y),4.7 if a else 2.2,255 if a else 214,a)
        if kind=='lp':
            V=np.array([[.18,-.91],[.67,-.55],[.89,-.06],[.46,.67],[-.51,.84],[-.89,.28],[-.81,-.42],[.18,-.91]])
            for i in range(15):
                q=.061*i
                W=V*(1.-.32*q)+np.array([-.32,.41])*q
                curve(W[:,0],W[:,1],1.4,220 if i in [0,14] else 133)
            for p in V[:-1]:segment(p,p*.708+np.array([-.29,.371]),1.4)
            segment(V[1],V[2],3,244,True);segment(V[2],V[3],3,244,True)
            self.dot(*point(*V[2]),11,255,True)
        if kind=='sun':
            for j in range(13):
                a=j*pi*2/13
                for h in [.024,.044,.069,.102,.129,.155]:
                    X,Y=(1+np.cos(theta))*.476,h*np.sin(theta)
                    curve(X*cos(a)-Y*sin(a),Y*cos(a)+X*sin(a),.95,181 if h<.15 else 242,j==4)
            self.dot(x,y,13.4,255,True)
        if kind=='needles':
            for j in range(107):
                a=j*pi/107
                r=.42*np.sin(7*a)+.17*np.cos(2*a)
                x0=r*np.cos(a);y0=r*np.sin(a)
                segment((x0-.86*sin(a),y0+.86*cos(a)),(x0+.86*sin(a),y0-.86*cos(a)),1.25,146,j%8==0)
            circle(0,0,1.)
        if kind=='orbit':
            for j in range(34):
                a=j*.121
                X=.94*np.sin(theta)
                Y=.94*np.cos(theta)*(.48+.36*np.sin(a*3.))
                curve(X*cos(a)-Y*sin(a),Y*cos(a)+X*sin(a),1.2,204,j in [3,23])
            segment((-.91,.86),(.88,-.8),2,255,True)
        if kind=='sphere':
            # S^3 at the equator of S^4. Each fibre of the Hopf projection
            # (z,w) = (cos(v)e^it, sin(v)e^i(t+phi)) is projected from R^4.
            # Draw back-to-front in a rotated chart with segment occlusion.
            ca,sa=cos(.942),sin(.942)
            segs=[]
            t=np.linspace(0.,2*pi,93)
            for ring,v in enumerate((.667,.282)):
                for j in range(37):
                    phase=2*pi*j/37.
                    depth=.436/(1.-sin(v)*np.sin(t+phase))
                    X=depth*cos(v)*np.cos(t)
                    Y=depth*cos(v)*np.sin(t)
                    Z=depth*sin(v)*np.cos(t+phase)
                    U=ca*Y-sa*Z;V=sa*Y+ca*Z
                    P=np.stack([X*.934+U*.358,U*.934-X*.358],axis=1)
                    for i in range(len(t)-1):
                        segs.append((V[i],P[i],P[i+1],ring,j))
            for z,a,b,r,j in sorted(segs,key=lambda g:g[0]):
                strength=max(67,min(243,164+int(z*144)+21*r))
                thick=.97+(z+.63)*.78
                segment(a,b,thick,strength,j in (2,3,16,27))
            circle(0,0,.957,False,153)
            circle(0,0,.984,False,74)
        if kind=='lattice':
            # Yang–Mills lattice plaquettes. Lines indicate parallel transport.
            axes=np.array([[.84,-.36],[-.66,-.43],[0.,1.08]])*.563
            project=lambda a:tuple(np.dot(np.asarray(a)/2.-1.,axes))
            for i in range(5):
                for j in range(5):
                    for l in range(5):
                        p=np.array((i,j,l))
                        for e in np.eye(3,dtype=int):
                            if max(p+e)<=4:segment(project(p),project(p+e),1.4,124+l*17)
                        self.dot(*point(*project(p)),1.9)
            for i in range(2):
                loop=[(i,0,3),(i+1,0,3),(i+1,0,2),(i,0,2),(i,0,3)]
                for a,b in zip(loop,loop[1:]):segment(project(a),project(b),4.42,255)
        if kind=='cipher':
            for j in range(25):
                X=(.69+j*.012+.069*np.sin(24*theta+j*.17))*np.cos(theta)
                Y=(.69+j*.012+.069*np.sin(24*theta+j*.17))*np.sin(theta)
                curve(X,Y,1.3,209,j%5==1)
            circle(0,0,.58)
            circle(0,0,.52,True)
            self.label('存在',x,y,75,'book',185,.5,True)
        if kind=='abc':
            for i in range(-5,6):
                Y=np.linspace(-1,1,157)
                X=.96*Y**2-.46+i*.085
                curve(X,Y,1.3,202,i==0)
                for j in range(-5,6):
                    v=j/5.
                    self.dot(*point(.96*v*v-.46+i*.085,v),2.5)
            segment((-.88,.5),(.88,-.77),2.2,240,True)
            circle(0,0,.795)
        if kind=='field':
            for i in range(28):
                X=.92*np.cos(theta)
                Y=.25*np.sin(theta)+i*.052-.694
                curve(X,Y,1.2,188,i in [4,14])
            segment((0.,-1.03),(0.,1.03),2.,255,True)
            for j in range(6):self.dot(*point(0.,.672-.26*j),5.,255,True)
def layout(i):
    p=Plate()
    src,field,issuer,name,result,year,shape=INK[i]
    p.rule(115,183,1486,183,.88)
    p.rule(115,974,1486,974,.85)
    p.label(issuer,117,130,20,'term',794)
    p.label(field,1124,130,20,'book',309,1)
    p.label(year,1486,130,19,'figures',306,1)
    # Registration crosses mark the four extents of the copper plate.
    for x in (115,1486):
        for y in (183,974):
            p.rule(x-9,y,x+9,y,.82)
            p.rule(x,y-9,x,y+9,.82)
    if i==0:
        p.label(name,109,407,185,'lead',959,hot=True)
        p.label(result,116,604,94,'headline',885)
        p.rule(116,692,987,692,.88)
        p.specimen(21,116,739,383,171)
        p.specimen(14,545,739,438,171)
        p.diagram(shape,1257,511,225.)
        p.label('无数的平行线',1251,827,20,'book',393,.5)
    elif i==1:
        p.label(name,117,362,175,'lead',744)
        p.label('方阵乘法指数',117,511,20,'headline',744)
        p.label('ω = 9/4',117,639,177,'roman',622,hot=True)
        p.rule(117,762,793,762,.88)
        p.specimen(src,118,800,634,76)
        p.diagram(shape,1188,560,267.)
    elif i==2:
        p.diagram(shape,1215,572,317.)
        p.label(name,118,372,157,'lead',762)
        p.label(result,118,563,94,'headline',791,hot=True)
        p.rule(118,666,864,666,.88)
        p.specimen(src,118,711,655,94)
    elif i==3:
        p.diagram(shape,383,539,303.)
        p.label(name,744,387,148,'lead',762,hot=True)
        p.label(result,747,580,96,'headline',737)
        p.rule(745,669,1482,669,.88)
        p.specimen(src,744,711,651,88)
    elif i==4:
        p.label(name,116,377,151,'lead',724)
        p.label('由波动方程的',118,537,20,'body500',710)
        p.label('局部光滑性推出',118,638,97,'headline',704,hot=True)
        p.rule(116,743,792,743,.88)
        p.specimen(src,118,786,627,81)
        p.diagram(shape,1149,556,298.)
    elif i==5:
        p.label(name,736,359,129,'lead',771)
        p.rule(739,665,1479,665,.88)
        p.diagram(shape,396,541,285.)
        p.label(result,741,548,115,'headline',729,hot=True)
        p.specimen(src,741,716,655,82)
    elif i==6:
        p.label(name,117,361,118,'lead',1004)
        p.label(result,118,563,96,'headline',856,hot=True)
        p.rule(117,661,915,661,.88)
        p.specimen(src,117,718,645,79)
        p.diagram(shape,1229,659,239.)
    elif i==7:
        # The rose engine is engraved in the right margin. Fade the inner
        # edge before the letterforms rather than cutting a rectangular gap.
        t=np.linspace(0.,2.*pi,1441)
        for j in range(45):
            r=188.+j*4.16+21.*np.sin(29.*t+j*.19)+6.*np.sin(71.*t+j*.17)
            p.line(zip(1206.+r*np.cos(t),556.+.837*r*np.sin(t)),
                   w=.81,v=196 if j%8==0 else 116,hot=j%8==0)
        fade=np.clip((np.arange(p.ink.width)/p.k-950.)/173.,0.,1.)
        for plane in (p.ink,p.signal):
            y0,y1=round(196*p.k),round(933*p.k)
            mask=(np.asarray(plane)[y0:y1]*fade).astype('uint8')
            plane.paste(Image.fromarray(mask),(0,y0))
        p.label(name,121,273,20,'body500',466)
        p.label('部分密码算法',117,415,96,'headline',605)
        p.label('存在',714,415,96,'headline',195)
        p.label('数学弱点',117,631,211,'lead',946,hot=True)
        p.label('呼吁加快向后量子密码迁移',120,797,20,'headline',1321)
    elif i==8:
        p.label(name,118,365,138,'lead',1333,hot=True)
        p.label(result,120,552,95,'headline',783)
        p.rule(118,644,850,644,.88)
        p.label('statements_only.tar.gz',121,696,19,'figures',718)
        p.label('Vojta and Bombieri–Lang',119,742,20,'term',727)
        p.diagram(shape,1232,683,211.)
    elif i==9:
        p.diagram(shape,389,550,265.)
        p.label(name,711,351,127,'lead',781)
        p.label('戴德金 ζ 函数的',718,500,20,'headline',748)
        p.label('非平凡零点',718,602,99,'headline',729,hot=True)
        p.rule(718,698,1471,698,.88)
        p.specimen(src,718,742,635,74)
    elif i==10:
        p.label('12',117,391,218,'figures',333,hot=True)
        p.label('份证明手稿',484,385,151,'lead',808)
        p.label(result,488,536,20,'headline',827)
        p.rule(117,608,1481,608,.88)
        for j in range(12):
            x=157+j*116
            p.label(str(j+1).zfill(2),x,665,20,'figures',104,.5,j in (8,9,11))
            p.specimen(j,x-43,709,85,113)
    return p.finish()
def cover(i):
    p=Plate(2.,PORT)
    D=round(PORT[0]/2)
    middle=D/2
    if i in (29,30):
        for d in (20,26,38):
            p.line([(d,d),(D-d,d),(D-d,792-d),(d,792-d),(d,d)],w=1.7 if d==26 else .85)
        p.label('流体力学' if i==29 else '解析数论',middle,101,20,'book',510,.5)
        p.rule(89,144,523,144)
        p.label('Navier–Stokes' if i==29 else 'L-functions',middle,231,96,'roman',495,.5)
        p.label('无外力三维方程' if i==29 else '广义黎曼猜想',middle,317,20,'book',488,.5)
        p.diagram('orbit' if i==29 else 'field',middle,515,140)
        p.label('2026.11',middle,712,22,'figures',352,.5)
    elif i==31:
        p.label('Main.lean',56,109,96,'figures',500)
        p.rule(58,185,554,185,w=.95)
        p.label('广义黎曼猜想',58,244,20,'headline',502)
        p.label('Dirichlet L-functions',60,310,20,'italic',511)
        for j,l in enumerate(['riemannHypothesis','riemannZeta_eq_zero_re','LFunction_ne_zero_of_half_lt_re','LFunction_eq_zero_re','LFunction_eq_zero_re_of_isPrimitive']):
            p.rule(57,388+68*j,555,388+68*j,.72,147)
            p.label(f'{j+1:02d}',58,421+68*j,15,'figures',27,v=161)
            p.label(l,103,421+68*j,19,'figures',440)
        p.rule(58,729,554,729)
    elif i==32:
        p.label('Existence of Pure',middle,101,20,'term',462,.5)
        p.label('Yang–Mills Theory',middle,176,96,'roman',492,.5)
        p.label('OpenAI',middle,244,20,'italic',428,.5)
        p.rule(89,281,523,281)
        p.diagram('lattice',middle,477,151)
        p.label('Four-dimensional gauge theory',middle,683,25,'roman',448,.5)
        p.label('2026',middle,723,21,'italic',357,.5)
    elif i==28:
        p.label('Levent Alpöge',middle,200,96,'roman',490,.5)
        p.label('Claude',middle,325,106,'italic',490,.5)
        p.rule(89,420,523,420)
        p.label('广义黎曼猜想',middle,490,20,'book',470,.5)
    return p.ink.tobytes()
@lru_cache(None)
def ink_array():
    return b''.join(layout(k) for k in range(len(INK)))
@lru_cache(None)
def paper_array():
    return b''.join(Image.open(LIB/f'page_{k:02d}.png').tobytes() for k in range(28))+b''.join(cover(i) for i in range(28,33))
