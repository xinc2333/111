"""Active edges of the stack emerging from the Go board."""
from scenes import layers
from scenes.layers import vec,np,pi,sin,cos
from types import FunctionType

def snap(a,b,t):
    k=max(0.,min(1.,(t-a)/(b-a)))
    return k*k*k*4 if k<.5 else 1.-4*(1.-k)**3

def plates(a,t,origin,r,pitch,n,fade):
    if n<=1.001 or fade<.0001:return
    # Short edges are as thick as the front rail, even at a glancing angle.
    size=19*pitch
    index=np.arange(int(np.ceil(n-1)),dtype='f')
    delta=vec(0,-1,0)
    faces=origin+vec(0,-4.58*index,0)
    rise=np.clip(n-index-1,0.,1.)*fade
    L=faces+(.5*size)*(r[:,1]-r[:,0])
    R=L+size*r[:,0]
    P=R-size*r[:,1]
    T=L-size*r[:,1]
    # Refractive bond, inner contact shadow, brass spacer and front cut.
    off=r[:,1]*3.7
    a.many(faces,r[:,0]*size,r[:,1]*size,(.095,.082,.068),.036*rise)
    for u,v in [(L,R),(R,P),(T,L)]:
        a.lines(u+off,v+off,(.15,.132,.11),2.4,.84*rise)
        a.lines(u,v,(.074,.060,.048),4.32,.997*rise)
        a.lines(u+delta*1.25,v+delta*1.25,(.864,.676,.475),.97,rise*(.36+.34*np.cos(index*.115+t*1.8)**2))
        a.lines(u+delta*.58,v+delta*.58,(.46,.34,.21),.78,.57*rise)
        a.lines(u-delta*1.15,v-delta*1.15,(.259,.221,.174),1.14,.83*rise)
    # Small anisotropic flares remain in the camera reflection as the stack moves.
    x=.514+.298*np.cos(4.566*t+index*.0184)
    mag=.24+.71*np.cos(.025*index-.98*t)**4
    ion=np.where((index%12==11)[:,None],layers.HOT,(.89,.797,.67))
    for b,s in [(.128,.142),(.06,.24),(.019,.57),(.005,.79)]:
        m=L+(R-L)*x[:,None]+delta*.98
        a.lines(m-r[:,0]*(size*b),m+r[:,0]*(size*b),ion,1.87,mag*rise*s)
    side=L+(T-L)*(.309+.086*np.cos(.0167*index-1.75*t))[:,None]+delta*.86
    a.lines(side-r[:,1]*43,side+r[:,1]*43,ion,1.72,rise*.59)
    bars=L[:,None,:]+r[:,0]*np.linspace(.022,.966,32)[None,:,None]*size
    a.lines(bars.reshape(-1,3),(bars+r[:,0]*(.011*size)).reshape(-1,3),np.repeat(ion,32,axis=0),1.65,
            (rise[:,None]*layers.codes[:len(rise)]*.832).flatten())
    # Vertical bus bars and ferrules occupy machined grooves in the glass.
    for left,right in [(L,R),(T,L),(R,P)]:
        bars=left[:,None,:]+(right-left)[:,None,:]*np.array([.019,.046,.954,.981])[None,:,None]
        c=bars.reshape(-1,3)
        fac=rise.repeat(4)
        a.lines(c,c+delta*4.63,(.116,.078,.046),6.82,fac)
        a.lines(c,c+delta*4.63,(.85,.553,.247),4.42,fac*.72)
        a.lines(c-1.24*r[:,0],c+delta*4.63-1.24*r[:,0],(.909,.823,.673),1.09,fac*.73)
    ix=np.arange(0,len(index),12)
    a.lines(L[ix],R[ix],(.99,.47,.127),1.94,rise[ix]*.68)
    a.lines(L[ix],T[ix],(.98,.62,.275),1.85,rise[ix]*.68)
    track=(t-24.13)*1.73
    u=np.linspace(.011,.989,56)[None,:,None]
    wire=L[ix,None,:]+u*(R[ix]-L[ix])[:,None,:]
    d=track-u[:,:,0]-.123*ix[:,None]-1.2*np.floor((track-.123*ix[:,None])/1.2)
    sparks=rise[ix,None]*np.exp(-(d/.072)**2)
    a.sparks(wire,vec_size(28,sparks),layers.HOT,.72*sparks.flatten())
    a.sparks(wire,vec_size(4.5,sparks),layers.HOT,.94*sparks.flatten(),1)
    top=np.array([L[-1],R[-1],P[-1],T[-1],L[-1]])
    a.path(top,layers.HOT,2.4,rise[-1])
    a.path(top+delta*2.35,layers.P,.91,rise[-1]*.83)

def vec_size(n,x):
    return np.full(x.size,n,dtype='f')

def kinetics(a,b,t):
    # Each rail is engraved as the next group of plates rises. All three
    # legends have reached their own shelves by F1484. No change to the
    # platen closing motion starting at F1520.
    if abs(a-24.026)<.0005:return snap(24.016,24.39,t)
    if abs(a-24.170)<.0005:return snap(24.056,24.214,t)
    if abs(a-24.560)<.0005:return snap(24.221,24.474,t)
    if abs(a-24.952)<.0005:return snap(24.486,24.718,t)
    if abs(a-25.392)<.001:
        u=min(1.,max(0.,(t-25.638)/.521))
        return u*u*(3.-2.*u)
    if abs(a-25.338)<.001:return snap(25.69,25.837,t)
    if abs(a-25.523)<.001:return snap(25.696,25.962,t)
    return snap(a,b,t)

def book(a,t):
    if not 23.06<t<25.622:return
    lift=snap(24.064,24.534,t)
    off=snap(25.325,25.622,t)
    leave=(1.-.19*lift)*(1.-off)
    baseline=251-13*lift-16*off
    # The two rows sit on one shared measure throughout the wipe.
    for line,font,size,y,start,tint in [('Attention','en',154,0,23.09,layers.P),
                       ('Is All You Need','it',94,135,23.214,(1.19,.435,.173))]:
        glyphs,w=a.layout(line,font,224 if size>114 else 160)
        track=(574.-w*size)/(len(line)-1)
        x=94.
        for char,glyph in zip(line,glyphs):
            edge=start+.174*(x-94)/574.
            k=layers.ease(edge,edge+.298,t)
            a.text(char,x,baseline+y+21*(1.-k),size,tint,font,alpha=k*leave)
            x+=size*glyph[0]+track
    meta=layers.ease(23.097,23.411,t)*(1.-off)
    a.text('Transformer',100,110,19,layers.GOLD,'mono',alpha=meta,track=1.2)
    a.line(264,110,264+86*meta,110,layers.GOLD,.96,meta*.76)
    a.text('自注意力',372,110,20,layers.GOLD,'grotesk',alpha=meta,track=2.1)

models=(('GPT',12,24.103),('GPT-2',48,24.331),('GPT-3',96,24.595))

def depth_rule(a,t,n):
    # Each ruled spacing is one physical plate. Hold the last reading when
    # the press closes so none of the three labels ever slides backwards.
    ink=snap(24.228,24.388,t)*(1.-snap(25.33,25.558,t))
    if ink<=0:return
    height=n if t<25.333 else 96
    divisions=np.arange(97,dtype='f')
    x=100+divisions*5.35
    high=np.where(divisions%12==0,25,np.where(divisions%6==0,15,9))
    a.line(x[0],682,x[-1],682,layers.GOLD,.92,.68*ink)
    a.lines(vec(x,682-high),vec(x,x*0+682),layers.GOLD,.96,.82*ink)
    tip=x[0]+height*5.35
    a.line(x[0],682,tip,682,layers.HOT,1.34,ink)
    for name,number,start in models:
        k=snap(start,start+.117,t)*ink
        if k<=0:continue
        px=x[number]
        latest=number==96
        tone=layers.HOT if latest else layers.P
        a.line(px,644,px,701,tone,1.,k)
        a.text(str(number),px-3,572+13*(1.-k),118,tone,'mono',.5,k,-6.)
        a.text('层',px+69,603,19,tone,'grotesk',alpha=k)
        a.text(name,px,730,19,layers.GOLD,'mono',.5,k,1.1)

def rail(a,t,org,r,pitch,n):
    # Overlaid engraved brass rails touch the actual front face. Keep each
    # denomination in place as its successor is assembled above it.
    right=r[:,0]
    down=vec(0,1,0)
    spin=np.column_stack([right,down,r[:,2]])
    length=pitch*19
    depth_rule(a,t,n)
    for j,(name,number,on) in enumerate(models):
        k=snap(on,on+.123,t)*(1.-snap(25.405,25.59,t))
        if j>0:k*=snap(models[j-1][1]+6,models[j-1][1]+11,n)
        if k<=0:return
        walk=min(n,number)
        center=org+.5*length*r[:,1]-down*(walk-6.97)*4.58
        # Thin inlaid witness marks bisect each new family of laminations.
        # Their centres share the actual front plane, even during the roll.
        a.lines(center-right*291,center+right*291,layers.GOLD,.94,.82*k)
        a.obj(center,right*178,down*35,(.661,.419,.226),k)
        a.obj(center,right*176,down*33,(.057,.052,.046),k)
        for d in [-1,1]:
            hole=center+right*(d*75)
            a.obj(hole,right*5,down*5,(.80,.643,.42),k,1)
            a.obj(hole,right*2,down*2,(.179,.124,.092),k,1)
        a.text(name,*center[:2],20,layers.P,'mono',.5,k,1.1,rot=spin,z=center[2])

build=FunctionType(layers.build.__code__,dict(vars(layers),leaves=plates,ease=kinetics,paper_title=book))
