"""The goban is the registration grid for every photographic layer."""
import numpy as np
from math import sin,cos,pi
from atelier.film import P, A, N, vec, rz, rx, ease, lerp, go
GOLD=(.944,.66,.38)
HOT=(1.54,.43,.094)
Y=np.arange(-9,10,dtype='f')
J,K=np.meshgrid(Y,Y)
J=J.flatten()
K=K.flatten()
endpoints=np.array(go[:36],'f')
fibre=np.linspace(0.,1.,48,dtype='f')[None,:,None]
dye=np.where((np.arange(36)%3==0)[:,None],P,HOT)
var=np.random.default_rng(2017).uniform(.16,.99,36)
codes=np.random.default_rng(2022).uniform(0.,1.,(96,32))
dusk=(.123,.103,.084)

def filaments(a,t,origin,r,pitch):
    factor=ease(23.295,23.575,t)*(1.-ease(24.126,24.57,t))
    if factor<=0:return
    # The common start point is the 37th move on the board.
    v=np.clip((t-23.286-var*.236)*2.58,0.,1.)[:,None,None]*fibre
    p=origin+(r[:,0]*5)*pitch
    q=origin+np.c_[endpoints,np.zeros(36)]@r.T*pitch
    curvature=r[:,2]*(114.+var[:,None]*178.)-r[:,1]*(74.+var[:,None]*105.)
    arc=p+(q[:,None,:]-p)*v+curvature[:,None,:]*(4*v*(1-v))
    progress=(t-23.367)*1.93-var*.58
    power=.28+.61*np.exp(-((v[:,:,0]-progress[:,None])/.14)**2)
    mask=(v[:,1:,0]>.001)*factor
    a.lines(arc[:,:-1].reshape(-1,3),arc[:,1:].reshape(-1,3),np.repeat(dye,47,axis=0),1.36,(power[:,1:]*mask).flatten())
    x=np.clip(progress,0.,v[:,-1,0])[:,None]
    hot=p+(q-p)*x+curvature*4*x*(1-x)
    a.sparks(hot,46,dye,.29*factor)
    a.sparks(hot,4.4,dye,.97*factor,1)
    a.sparks(p,196,HOT,.41*factor)
    a.ring(*p[:2],22.,HOT,2.,factor,r,p[2])

def leaves(a,t,origin,r,pitch,n,fade):
    if n<1.001 or fade<=0:return
    w=19*pitch
    # Print the edges in batches so each layer can arrive continuously between frames.
    index=np.arange(int(np.ceil(n-1)),dtype='f')
    corners=np.array([[-.5,-.5,0.],[.5,-.5,0],[.5,.5,0],[-.5,.5,0]],'f')@r.T*w
    planes=origin-vec(0,index*4.58,0)
    image=planes[:,None,:]+corners[None,:,:]
    tint=np.where((index%6==0)[:,None],HOT,GOLD)
    density=np.clip(n-index-1,0.,1.)*fade
    density*=.72+.28*np.cos(t*8.+index*.24)
    a.many(planes,w*r[:,0],w*r[:,1],dusk,.064*density)
    a.lines(image.reshape(-1,3),np.roll(image,-1,axis=1).reshape(-1,3),np.repeat(tint,4,axis=0),1.27,np.repeat(density*.46,4))
    # Ground edges on the side facing us. The broad reflection travels over
    # the continuous side of the stack, crossing the dark spacing shims.
    l=image[:,3]; h=image[:,2]
    a.lines(l,h,(.095,.065,.043),4.08,density)
    bevel=np.array([0.,-1.28,0.])
    a.lines(l+bevel,h+bevel,(.93,.724,.491),.97,density*.8)
    pos=.48+.33*np.cos(4.2*t+index*.007)
    mid=l+(h-l)*pos[:,None]
    for b in (.12,.056,.017):
        a.lines(mid-r[:,0]*(w*b)+bevel,mid+r[:,0]*(w*b)+bevel,P,1.89,.22*density)
    a.lines(l,h,(.043,.029,.017),1.4,density*.71)
    # Engraved contact points on the leading edge.
    bars=image[:,3:4,:]+r[:,0]*np.linspace(.018,.976,32)[None,:,None]*w
    a.lines(bars.reshape(-1,3),(bars+r[:,0]*(.013*w)).reshape(-1,3),np.repeat(tint,32,axis=0),1.51,
            (density[:,None]*codes[:len(planes)]).flatten())
    contour=planes[-1]+corners
    a.lines(contour,np.roll(contour,-1,axis=0),HOT,2.54,fade*density[-1])
    flare=ease(24.962,25.213,t)*(1.-ease(25.322,25.849,t))
    if flare>.001:
        idx=min(len(planes)-1,int(len(planes)*ease(25.025,25.605,t)))
        q=image[idx]
        a.lines(q[2:3],q[3:4],HOT,2.75,flare)
        a.sparks(q[2:],96,HOT,.36*flare)
        a.sparks(np.linspace(q[2],q[3],33),109,HOT,.188*flare)

def paper_title(a,t):
    """Attention Is All You Need, set over the 2017–2020 transition."""
    # The left edge of the moving board uncovers the words in reading order.
    # Set both lines at the same optical width. The amber line picks up
    # the light of move 37 just as its first connections leave the board.
    out=ease(25.359,25.628,t)
    if t<=23.06 or out>=1:return
    meta=ease(23.097,23.411,t)*(1.-ease(24.155,24.471,t))
    a.text('Transformer',98,113,35,GOLD,'en',alpha=meta,track=.65)
    a.line(333,113,333+57*meta,113,GOLD,1.44,meta*.68)
    a.text('自注意力',411,113,30,GOLD,'sc',alpha=meta,track=3.6)
    for line,face,size,y,start,ink in [
            ('Attention','en',134,257,23.09,P),
            ('Is All You Need','it',82,388,23.214,(1.19,.435,.173))]:
        glyphs,width=a.layout(line,face,200 if size>100 else 104)
        tracking=(578.-width*size)/(len(line)-1)
        x=95.
        for ch,glyph in zip(line,glyphs):
            k=(x-95)/578.
            u=ease(start+.174*k,start+.298+.174*k,t)
            a.text(ch,x,y+(1.-u)*29-out*16,size,ink,face,alpha=u*(1-out))
            x+=glyph[0]*size+tracking

def build(a,t):
    # At the start of this projection the 361 anchors coincide with the shader.
    pitch0=1080./24.18
    lift=ease(24.026,24.587,t)
    unroll=ease(25.392,26.159,t)
    matrix=ease(23.923,24.026,t)*(1-ease(25.523,25.942,t))
    pitch=lerp(pitch0,37.3,lift)
    def layers(x):
        return 1.+11*ease(24.17,24.40,x)+36*ease(24.56,24.837,x)+48*ease(24.952,25.18,x)
    n=layers(t)
    # The last lamina becomes the input slot. Close the spacers from top
    # to bottom first, so the moving lid never exposes an empty lower storey.
    if hasattr(a,'front_label'):
        q=max(0.,min(1.,(t-25.333)/.517))
        n=1.+(n-1.)*(1.-q*q*(3.-2.*q))
    # Continuous motion, discrete model annotations. Keep the printed layer
    # count correct even while the next stack is only partially unfolded.
    key=a.frame_no/60
    count=12 if key<24.563 else 48 if key<24.962 else 96
    incline=1.064*lift+.046*sin(5.3*t)*lift
    turn=.152*lift-.26*ease(24.69,25.88,t)
    r=rx(incline*(1-unroll))@rz(turn*(1-unroll))
    org=vec(lerp(1198.68,1138.,lift)+38.*sin((t-24.1)*2.1)*lift,522.72+171.*lift,0.)
    top=org-vec(0,(n-1.)*4.58,0)
    width=lerp(19.*pitch,1132.,unroll)
    height=lerp(19.*pitch,125.,unroll)
    top=top*(1-unroll)+vec(960.,573.,0.)*unroll
    if unroll<1.:
        leaves(a,t,org,rx(incline)@rz(turn),pitch,n,1.-ease(25.338,25.744,t))
        opacity=ease(23.923,24.026,t)
        b=lerp(0.,38.,unroll)
        # The copper tray unfolds into the input field. Its thickness is
        # strongest at a grazing angle and vanishes as it faces the camera.
        depth=lift*(1-unroll)
        for dy,body in ((8.,(.055,.036,.026)),(6.,(.57,.329,.162)),(4.,(.21,.122,.068)),(1.8,(.705,.509,.336))):
            a.obj(top+vec(0.,dy*depth,0.),width*r[:,0],height*r[:,1],body,opacity*depth,0,r=b)
        a.obj(top,width*r[:,0],height*r[:,1],(.275,.249,.215),opacity,0,r=b)
        a.obj(top,(width-3)*r[:,0],(height-3)*r[:,1],(.092+.037*unroll,.082+.042*unroll,.074+.049*unroll),opacity,0,r=b)
        if matrix>0:
            dx=r[:,0]*width/19.
            dy=r[:,1]*height/19.
            grid=top+dx*J[:,None]+dy*K[:,None]
            strength=(.103+.87*(.5+.5*np.cos(.109*J*K+t*3.17))**6)*(.85+.14*np.sin(t*13.+J))
            tint=np.where(((K==0)|(J==5))[:,None],HOT,np.where(((J-K)%2==0)[:,None],P,GOLD))
            # Recessed dichroic tiles, each with a shadowed lip and one
            # burnished edge. Keep the marked point at the 37th intersection.
            sheen=np.exp(-((J+.37*K-9.1*np.sin(2.97*t))*.31)**2)
            a.many(grid,dx*.84,dy*.84,(.038,.03,.024),.82*matrix)
            a.lines(grid-dx*.4+dy*.4,grid+dx*.4+dy*.4,GOLD,1.42,matrix*(.20+.45*sheen))
            a.lines(grid+dx*.39-dy*.4,grid+dx*.39+dy*.4,GOLD,1.19,matrix*(.12+.31*sheen))
            a.many(grid,dx*.61,dy*.61,tint,strength*matrix)
            a.lines(grid-dx*.29-dy*.30,grid+dx*.29-dy*.30,P,1.61,matrix*(.16+.46*sheen))
            a.many(grid,dx*.88,dy*.88,P,.092*sheen*matrix)
            a.sparks(grid,pitch*1.35,tint,matrix*strength*.26)
            anchor=top+5*dx
            a.ring(*anchor[:2],.42*pitch,HOT,1.37,matrix*.79,r,anchor[2])
            a.sparks(anchor,pitch*2.63,HOT,.37*matrix)
        # A glint crosses the near rail and comes to rest under the caret.
        handoff=ease(25.4,25.712,t)*(1.-ease(26.03,26.158,t))
        if handoff:
            far=top+r[:,1]*(.5*height-3.)
            path=r[:,0]*width
            p=far+path*(.39-.836*ease(25.524,26.094,t))
            a.lines(far-.45*path,far+.45*path,GOLD,1.39,.77*handoff)
            a.sparks(p,101,HOT,.58*handoff)
            a.sparks(p,11,P,.82*handoff)
        filaments(a,t,top,r,pitch)
    paper_title(a,t)
    if 23.386<t<24.235:
        f=ease(23.386,23.562,t)*(1.-ease(24.035,24.235,t))
        a.text('Can',99,646,44,P,'it',alpha=f)
        a.text('machines',196,646,44,GOLD,'it',alpha=f)
        a.text('think?',402,646,44,P,'it',alpha=f)
        # The two bright paths end on the same noun in Turing's opening line.
        for j,x in enumerate([138,465]):
            u=np.linspace(0,ease(23.399+j*.085,23.837+j*.08,t),42)
            curve=vec(x+(293-x)*u,612-231*u*(1.-u),0.)
            a.path(curve,HOT,1.72,f)
            a.sparks(curve[-1],7,HOT,f,1)
            a.sparks(curve[-1],62,HOT,.49*f)
    alpha=ease(24.235,24.395,t)*(1-ease(25.313,25.632,t))
    if hasattr(a,'front_label'):
        a.front_label(t,org,rx(incline)@rz(turn),pitch,n)
    elif alpha>0:
        model={12:'GPT',48:'GPT-2',96:'GPT-3'}[count]
        y=645+19*(1.-alpha)
        a.text(model,95,y,87,P,'en',alpha=alpha,track=-1.2)
        a.line(409,y-30,409,y+30,GOLD,1.58,alpha*.65)
        a.text(str(count),455,y,87,HOT,'en',alpha=alpha)
        a.text('层',575,y+12,35,P,'sc',alpha=alpha)
    if t>25.535:
        a0=ease(25.871,26.227,t)
        if t>=26.159:
            a.rect(960,573,1132,125,(.275,.249,.215),1.,38)
            a.rect(960,573,1129,122,(.129,.124,.123),1.,38)
        # Logo, empty field and city windows remain on the same axis for the first lyric.
        a.image('openai',769,341+18*(1-a0),92,92,P,a0)
        a.text('ChatGPT',849,335+18*(1-a0),82,P,'sans',alpha=a0)
        arrow=ease(25.94,26.32,t)
        a.disc(1458,573,37,P,arrow)
        a.line(1458,591,1458,555,N,4.,arrow)
        a.line(1443,570,1458,555,N,4.,arrow)
        a.line(1473,570,1458,555,N,4.,arrow)
        cursor=arrow*(1.-ease(26.454,26.514,t)+ease(26.825,26.881,t))
        a.rect(449,573,3.6,56,EMIT,cursor)
EMIT=(1.33,.557,.22)
