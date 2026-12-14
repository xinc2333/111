"""The ten-section office surface. Native print coordinates are 1920×1080."""
from functools import lru_cache
from math import sin
from pathlib import Path
import numpy as np
from PIL import Image
from scenes.faces import mark
from scenes.console_09 import tick
from engine.core import vec

BRAND=(.20,.4392,1.)
SOFT=(.762,.842,.993)
SHEET=(.884,.907,.953)
PANEL=(.916,.928,.958)
NIGHT=(.079,.117,.194)
GREY=(.305,.369,.475)
EDGE=(.741,.776,.843)
WHITE=(1.,1.,1.)
DEEP=(.062,.166,.414)
TEXT='帮我整理本月项目数据，做一份月度总结 PPT。'
FILENAME='3月项目月度总结.pptx'
PAGES=('01 核心指标达成','02 重点项目复盘','03 风险与待办项','04 下月推进计划')

def clamp(x):return min(1.,max(0.,x))
def smooth(a,b,i):
    x=clamp((i-a)/(b-a))
    return x*x*(3.-2.*x)
@lru_cache(None)
def bird(a):
    # Vector master from the Feishu Open Platform, rasterised at 512 px.
    with Image.open(Path('assets/edition/window/feishu.png')) as source:
        im=source.convert('RGBA')
    tx=a.ctx.texture(im.size,4,im.tobytes())
    tx.repeat_x=tx.repeat_y=False
    tx.build_mipmaps()
    return tx
def lobster(a,x,y,r,g=1.):
    a.disc(x,y,r,(.997,.897,.841),g)
    a.image(mark(a,'claw'),x,y,r*1.91,r*1.91,WHITE,g,uv=(0,0,720./3150.,1.))
def search(a,x,y):
    a.ring(x,y,15.5,GREY,3.6)
    a.line(x+12,y+12,x+23,y+23,GREY,4.)
def nav(a):
    # App rail, messaging tab, calendar, cloud documents, notifications.
    a.rect(960,540,1104,707,PANEL,1.,24.)
    a.rect(473,540,130,707,(.811,.873,.958),1.,24.)
    a.rect(525,540,28,707,(.811,.873,.958))
    a.image(bird(a),473,244,72,72,WHITE)
    a.text('飞书',473,307,31,DEEP,'body700',.5)
    a.rect(473,398,92,86,SOFT,1.,20)
    a.disc(473,397,24,BRAND)
    a.path(vec([453,453,468],[399,417,414]),BRAND,5.)
    for n in (-1,0,1):a.disc(473+n*10,397,2.9,PANEL)
    a.rect(473,514,46,44,GREY,1.,8)
    a.rect(473,517,39,31,(.811,.873,.958),1.,5)
    for z in (459,485):a.line(z,488,z,497,GREY,4.)
    for x in [464,475,485]:
        for y in [511,522]:a.disc(x,y,2.55,GREY)
    a.rect(473,624,39,48,GREY,1.,6)
    a.rect(473,624,32,41,(.811,.873,.958),1.,3)
    for j in range(3):a.line(464,615+j*9,482-(8 if j==2 else 0),615+j*9,GREY,3.)
    for j in range(3):a.disc(460+13*j,825,3.9,GREY)
    a.line(538,187,538,892,EDGE,1.5)
def compose(a,s):
    i=a.frame_no
    live=clamp((i-9898.)/28.)
    sent=smooth(9928,9947,i)
    seen=smooth(9948,9954,i)
    waiting=smooth(9950,9957,i)
    got=smooth(9988,9997,i)
    nav(a)
    lobster(a,612,251,42)
    a.text('OpenClaw',675,250,46,NIGHT,'body700')
    a.rect(990,250,117,48,(.739,.824,.998),1.,12)
    a.text('机器人',990,248,29,(.071,.283,.749),'body500',.5)
    search(a,1333,246)
    for n in range(3):a.disc(1413+n*16,250,4.55,GREY)
    a.line(538,313,1511,313,EDGE,1.7)
    # Native two-line composer, smile, add, and the blue send caret.
    a.rect(1023,796,902,142,EDGE,1.,21)
    a.rect(1023,796,898,138,SHEET,1.,19)
    a.text('发送消息',600,795,35,(.441,.493,.602),'body400',alpha=sent)
    a.ring(1262,802,19,GREY,3.)
    for dx in (-7.,7.):a.disc(1262+dx,797,2.,GREY)
    a.path(vec([1253,1257,1263,1269,1273],[806,810,811,810,806]),GREY,2.2)
    a.line(1311,802,1344,802,GREY,3.2)
    a.line(1327,785,1327,819,GREY,3.2)
    a.rect(1408,802,88,77,BRAND,1.,17)
    a.path(vec([1391,1424,1392],[786,802,818]),WHITE,5.1)
    a.line(1390,802,1423,802,WHITE,4.6)
    # Initial and sent states share one text run and linebreak.
    avatar=smooth(9938,9948,i)
    anchor=377.+49.*(1.-avatar)
    a.disc(1425,anchor,39,BRAND,avatar)
    a.disc(1425,anchor,33,(.234,.517,.944),avatar)
    a.disc(1436,anchor-12,7.6,(.978,.821,.472),avatar)
    a.path(vec([1400,1417,1434,1445],anchor+np.array([13,-5,14,3])),PANEL,5.2,avatar)
    x=603+209*sent
    y=768-389*sent
    a.rect(x+249,y+28,570,151,SOFT,sent,18)
    split=TEXT.index('，')+1
    display=TEXT[:int((len(TEXT)+.99)*live)]
    width=0.;alpha=clamp(live*12.)
    for j,row in enumerate([display[:split],display[split:]]):
        if row:width=a.text(row,x,y+j*54,42,NIGHT,'body500',alpha=alpha,mw=522)
    if i<9928:
        a.rect(x+width+4,y+54*(len(display)>split),4,41,BRAND,alpha)
    a.ring(742,462,15.4,BRAND,2.8,smooth(9945,9948,i))
    tick(a,742,462,8.72,BRAND,seen,2.8)
    lobster(a,614,561,39,waiting)
    phase=waiting*(1.-smooth(9981,9988,i))
    a.text('正在整理项目数据',700,575,39,GREY,'body500',alpha=phase)
    for j in range(3):a.disc(1059+22*j,583+3.*sin(s*20.-j*1.71),5.55,BRAND,phase)
    if got>0.:
        y0=612.+26.*(1.-got)
        a.rect(1047,y0,735,172,EDGE,got,20)
        a.rect(1047,y0,730,167,(.875,.897,.939),got,18)
        a.rect(775,y0,103,114,(.975,.483,.174),got,11)
        a.rect(759,y0+9,83,78,(.823,.21,.072),got,9)
        a.text('P',759,y0+7,58,PANEL,'body700',.5,got)
        a.text(FILENAME,851,y0-31,45,NIGHT,'body700',alpha=got,mw=504)
        a.text('4 页',853,y0+37,31,GREY,'body400',alpha=got)
        a.disc(946,y0+39,3.1,GREY,got)
        a.text('演示文稿',971,y0+37,31,GREY,'body400',alpha=got)
        a.path(vec([1343,1355,1367],[y0-4,y0+8,y0-4]),GREY,4.3,got)


# Film each 960 x 540 leaf at 0.55x while it moves, 0.66x when open.
# A single register aligns the folio, finding and trace across the four leaves.
PARCHMENT=(242/255,237/255,228/255)
CARBON=(18/255,17/255,16/255)
BRONZE=(.493,.287,.098)
GILT=(.922,.729,.476)
RULE=1.55

def deck(a,s):
    for i,headline in enumerate(PAGES):
        x,y=i%2*960,i//2*540
        paper,ink,accent=(CARBON,PARCHMENT,GILT) if i in (1,2) else (PARCHMENT,CARBON,BRONZE)
        folio,title=headline.split(' ',1)
        a.rect(x+480,y+270,960,540,paper)
        a.text(folio+' / 04',x+65,y+66,28,accent,'term')
        a.line(x+230,y+51,x+230,y+81,ink,RULE,.55)
        a.text(title,x+266,y+65,31,ink,'body500',track=1.)
        a.text('MAR' if i<3 else 'APR',x+896,y+66,28,accent,'term',1.)
        a.line(x+65,y+113,x+896,y+113,ink,RULE,.50)
        if i==0:
            # Each long interval represents one of the 20 assignments.
            a.text('90%',x+50,y+271,225,ink,'figures',track=-5.,colors=[ink,ink,accent])
            a.text('已交付',x+896,y+216,31,accent,'body500',1.,track=1.)
            a.text('18 / 20',x+896,y+315,68,ink,'figures',1.,track=-2.)
            a.line(x+65,y+455,x+896,y+455,ink,RULE,.50)
            for j in range(101):
                px=x+65+831*j/100.
                h=37 if j%10==0 else 24 if j%5==0 else 11
                a.line(px,y+455-h,px,y+455,ink,RULE,.83 if j<=90 else .27)
            a.line(x+65,y+455,x+813,y+455,accent,RULE)
            a.disc(x+813,y+455,9,accent)
        elif i==1:
            a.text('预约系统内测',x+59,y+254,113,ink,'headline',track=-3.,
                   colors=[ink]*4+[accent]*2)
            a.line(x+73,y+393,x+888,y+393,accent,RULE)
            for j in range(41):
                px=x+73+j*20.375
                h=11 if j%5==0 else 5
                a.line(px,y+393-h,px,y+393+h,ink,RULE,.44)
            for j,label in enumerate(('开发','联调','内测')):
                px=x+73+407.5*j
                a.disc(px,y+393,15,paper)
                a.ring(px,y+393,13,accent,RULE)
                a.disc(px,y+393,7 if j==2 else 4,accent if j==2 else ink)
                a.text(label,px,y+455,31,ink,'body500',j*.5)
        elif i==2:
            a.text('2',x+47,y+294,254,accent,'figures')
            a.text('项',x+222,y+359,58,ink,'body500')
            for j,label in enumerate(('并发测试','预约提醒')):
                yy=y+229+126*j
                a.line(x+420,yy-63,x+894,yy-63,ink,RULE,.39)
                a.text(f'{j+1:02d}',x+420,yy,29,accent,'term')
                a.text(label,x+890,yy,61,ink,'body500',1.,track=-1.)
            a.line(x+420,y+418,x+894,y+418,ink,RULE,.39)
        else:
            a.text('第 4 周上线',x+57,y+221,117,ink,'headline',track=-3.,
                   colors=[ink,ink,accent,ink,ink,ink,ink])
            # Two outstanding checks, then deployment in the fourth week.
            for j in range(5):
                px=x+335+139*j
                a.line(px,y+351,px,y+468,ink,RULE,.36)
                if j<4:a.text('W'+str(j+1),px+69,y+324,26,accent,'term',.5)
            for j,(label,lo,hi) in enumerate((('并发测试',0,1.5),('预约提醒',1.25,2.75),('上线',3.,4.))):
                yy=y+364+46*j
                a.text(label,x+66,yy,29,ink,'body500')
                a.line(x+335,yy,x+891,yy,ink,RULE,.25)
                u=x+335+139*lo
                v=x+335+139*hi
                a.rect(.5*(u+v),yy,v-u,8,accent if j==2 else ink)
                a.line(v,yy-10,v,yy+10,accent,RULE)
