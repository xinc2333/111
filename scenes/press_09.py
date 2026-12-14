"""Small engravings on the loose sheets in the closing archive."""
from .console_09 import *
def etchings(a):
    rng=np.random.default_rng(4129)
    for i in range(8):
        x=240+480*(i%4)
        y=270+540*(i//4)
        line=(.052,.067,.089)
        oxide=(.611,.173,.053)
        if i%3==1:line=(.022,.201,.292)
        def path(u,v,color=line,w=1.5,g=1.):
            a.path(vec(x+u*142,y+v*131),color,w,g)
        a.rect(x,y,435,518,line,.94,1)
        a.rect(x,y,432,515,PAPER,1,1)
        a.rect(x,y,417,502,line,.54)
        a.rect(x,y,414,499,PAPER)
        a.line(x-181,y-181,x+181,y-181,line,1.83,.844)
        a.text('0'+str(i+1),x-183,y-209,24,oxide,'term',alpha=.91)
        a.text('I II III'.split()[i%3],x+182,y-208,21,line,'term',1)
        for j in range(5):
            u=x-179
            for k in range(12):
                w=12+31*rng.random()
                if u+w>x+182:break
                a.rect(u+.5*w,y+166+14.*j,w,4,line,rng.uniform(.28,.81))
                u+=w+rng.uniform(3.,8.)
        t=np.linspace(0.,math.tau,402)
        if i in (0,6):
            a.text('?',x,y-18,352,line,'en',.5)
            a.ring(x,y-4,143,oxide,1.71,.67)
        if i==1:
            for j in range(14):
                theta=math.tau*j/14
                path(.49*np.cos(t)+.524*cos(theta),.49*np.sin(t)+.524*sin(theta),line,2.,.87)
            a.ring(x,y,137,oxide,2.42,.88)
        if i==2:
            for j in range(32):
                z=(j-16)/16
                u=t/2.48-1.263
                v=.65*z+.879*np.sin(4.4*u+z*2.1)*np.exp(-1.501*(u*u+z*z))
                path(u,v,oxide if j%11==0 else line,1.97,.9)
        if i==3:
            for j in range(21):
                b=j*2.399
                r=.971*math.sqrt((j+2.)/23)
                path(.21*np.cos(t)+r*cos(b),.21*np.sin(t)+r*sin(b),line,1.39)
                a.disc(x+142*r*cos(b),y+131*r*sin(b),3.73,oxide)
            for j in range(9):
                path(np.cos(t*3.)*.938,np.sin(t*4.+j*.34)*.922,line,1.38,.39)
        if i==4:
            for j in range(19):
                b=j*.052
                path((.73+.219*np.cos(3*t+b))*np.cos(t*2.),(.73+.244*np.cos(3*t+b))*np.sin(t*2.),oxide if j%6==0 else line,2.1,.899)
        if i==5:
            for j in range(31):
                u=j*.198
                path(np.cos(t)*cos(u),np.sin(t)*.86+.35*sin(u)*np.cos(t),line,1.45,.77)
            a.ring(x,y,145,oxide,3.)
        if i==7:
            p=np.arange(899)
            r=np.sqrt(p/901.)
            good=(p%13==0)
            a.sparks(vec(x+146*r*np.sin(p*2.39996),y+137*r*np.cos(p*2.39996)),5.3,line,.81,1)
            a.path(vec(x+146*r[good]*np.sin(p[good]*2.39996),y+137*r[good]*np.cos(p[good]*2.39996)),oxide,2.31,.86)
