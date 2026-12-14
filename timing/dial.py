from .score import *
from datetime import date
from math import pi,floor
from atelier.film import ease,lerp
HOT=(0.,0.,1.);INK=(1.,0.,0.);SOFT=(0.,1.,0.)
yr=[(0,1950,0),(AT[3],1958,31),(AT[4],1969,30),(AT[5],1970,11),(AT[6]-13,1984,AT[6]-AT[5]-13),(AT[6]+3,1986,14),(AT[7],1989,24),(AT[8],1997,32),(AT[9],2009,37),(AT[10],2012,26),(AT[11],2016,25),(AT[14],2017,14),(AT[15],2018,13),(AT[16],2019,12),(AT[17],2020,12),(AT[18]-3,2022,26)]
mo=[(AT[18],20221130),(AT[24],20230100),(AT[26],20230216),(AT[27],20230217),(AT[28],20230314),(AT[32],20230407),(AT[34],20230718),(AT[36],20231206),(AT[40]-6,20231200),(2612+112,20240215),(2612+304,20240513),(2612+440,20240912),(2612+562,20241008),(2612+603,20241009),(3308,20241022),(AT[50],20241125),(AT[52],20250120),(AT[55],20250224),(AT[58],20250319),(AT[59],20250325),(AT[60],20250514),(AT[61],20250721),(AT[63],20250807),(AT[64],20260129),(AT[65],20260205),(AT[66],20260407),(AT[66]+51,20260421),(AT[67],20260609),(AT[68],20260810),(AT[69],20260903),(AT[69]+55,20260908),(AT[70],20261027),(AT[72]+81,20261120),(AT[82],20261123),(AT[83],20261127),(AT[84],20261202),(AT[85],20261204),(AT[86],20261205),(AT[87],20261208)]
def day(value):return date(value//10000,value//100%100,max(1,value%100)).toordinal()
def month(value):return value//10000*12+value//100%100-1
def pos(i):
    if AT[5]<=i<AT[6]-10:
        # Continuous position of the needle in the larger, two-year winter engraving.
        age=8*(i-AT[5])/(AT[6]-AT[5])
        return 1970+2*sum(ease(n-.37,n+.37,age) for n in range(1,8))
    h=1950
    for at,t,w in yr[1:]:
        if i<at:return lerp(h,t,ease(at-w,at,i))
        h=t
    return h
def state(i,track=mo):
    v=track[0][1]
    for at,next_v in track[1:]:
        if at>i:
            return v,month(v),day(v)
        v=next_v
    return v,month(v),day(v)
def dial(a,i,opacity=1.):
    op=opacity*ease(24,56,i)*(1-ease(6505,6583,i))
    if op<=0:return
    h=pos(i)
    v,m,d=state(i,getattr(a,'date_track',mo))
    expand=ease(AT[18],AT[18]+19,i);daily=ease(AT[72]+83,AT[74]+14,i) if v%100 else 0.
    # A source dated to a month has adjacent months, never fictitious days.
    x0=340.;y=960.
    def fade(x):return op*(1-ease(195,258,abs(x-x0)))
    for j in range(-25,25):
        x=x0+j*10.
        a.line(x,y,x+10,y,SOFT,1.35,fade(x+5)*.68)
    if expand<1:
        for j in range(floor(h*12)-22,floor(h*12)+23):
            x=x0+(j/12-h)*146
            ht=22 if j%12==0 else 12 if j%3==0 else 6
            a.line(x,y-ht,x,y,INK if j%12==0 else SOFT,1.8 if j%12==0 else 1.24,fade(x)*(.94 if j%3==0 else .62)*(1-expand))
            if j%12:continue
            focus=1-ease(2.,98.,abs(x-x0));s=25+9*focus
            a.text(str(j//12),x,y+35,s,SOFT,'mono',.5,fade(x)*.78*(1-focus)*(1-expand),1.8)
            a.text(str(j//12),x-51*expand,y+35,s,HOT,'mono',.5,fade(x)*focus*(1-expand),1.8)
    for days,ph,value in ((False,expand*(1-daily),m),(True,daily,d)):
        if ph<=0:continue
        for j in range(floor(value)-2,floor(value)+4):
            x=x0+159*(j-value)
            count=12 if days else 10
            for b in range(count):
                tx=x+159*b/count
                ht=22 if b==0 else 12 if b==count//2 else 6
                a.line(tx,y-ht,tx,y,INK if b==0 else SOFT,1.8 if b==0 else 1.24,fade(tx)*ph*(.92 if ht>6 else .62))
            f=1-ease(115.,152.,abs(x-x0))
            a.text('%02d'%(date.fromordinal(j).day if days else j%12+1),x,y+35,25,SOFT,'mono',.5,.83*fade(x)*ph*(1-f),1.8)
    if expand:
        label=f'{v//10000:04}.{v//100%100:02}'+(f'.{v%100:02}' if v%100 else '')
        a.text(label,x0,y+35,29,HOT,'mono',.5,expand*op,1.42)
    a.line(x0,y-35,x0,y+8,HOT,2.5,op)
    a.rect(x0,y-35,8,8,HOT,op,a=pi*.25)
