from .assembly_10 import *
BLUE=(.365,.742,1.)
SLATE=(.127,.181,.239)
WHITE=(.985,.984,1.)
def deck(a,s):
    # Each page is typeset once in a quadrant. Pages turn in the perspective pass.
    for j,(era,label,headline,detail) in enumerate([
        ('1950     —     2026','AI 编年史','机器能思考吗？',''),
        ('1950','图灵测试','机器能思考吗？','一场只靠文字进行的对话'),
        ('2022','ChatGPT','面向公众开放','在对话中提问与写作'),
        ('2026','OpenClaw','个人智能体','于日常对话中交付任务')]):
        x,y=j%2*960,j//2*540
        light=j%2==1
        paper=PEARL if light else (.069,.056,.049)
        ink=TAR if light else PEARL
        hot=RED if light else (1.1,.354,.116)
        a.rect(x+480,y+270,960,540,paper)
        a.line(x+68,y+123,x+890,y+123,ink,2,.36)
        a.text(era,x+66,y+76,43,hot,'term')
        a.text('0'+str(j+1),x+886,y+76,35,ink,'term',1)
        a.text(label,x+60,y+243,105,ink,'body700',track=-4.)
        a.text(headline,x+70,y+362,43,hot,'body500')
        if j:
            a.text(detail,x+70,y+455,27,ink,'body400')
            if j==1:a.text('?',x+768,y+314,337,RED,'en',.5)
            if j==2:a.image('openai',x+753,y+309,234,234,PEARL)
            if j==3:a.image(mark(a,'claw'),x+753,y+309,235,235,WHITE,uv=(0,0,.229,1))
        else:
            u=np.linspace(0,2*pi,91)
            for n in range(32):
                h=n*.074
                v=118+34*np.sin(3*u+2*h)
                a.path(vec(x+713+v*np.cos(u)+67*cos(h),y+313+.89*v*np.sin(u)+56*sin(h*2.)),tint(hot,SAND,n/32),1.95,.91)
            for n in range(58):
                a.line(x+69+n*8,y+470,x+69+n*8,y+470-(31 if n%8==0 else 14),ink,2,.78)

def plane(a,x,y,scale,ink):
    # Fold the lines of the Telegram send glyph around its centre.
    def edge(px,py,w):a.path(vec(x+np.array(px)*scale,y+np.array(py)*scale),ink,w*scale,1.)
    edge([-24,23,13,-5,-24],[-3,-21,21,5,-3],4)
    edge([-6,17],[4,-16],3)
    edge([-6,-5,3],[4,18,11],3)

def chat(a,s):
    arrived=ease(167.546,168.067,s)
    live=ease(164.869,165.323,s)
    sent=ease(165.483,165.782,s)
    ready=ease(165.737,165.883,s)
    bg=(.047,.088,.145)
    a.rect(960,540,1108,711,(.267,.361,.451),1,58)
    a.rect(960,540,1104,707,SLATE,1,56)
    a.rect(960,545,1102,458,bg,1,0)
    # Small paper planes, constellations and envelopes on the chat wallpaper.
    for i in range(9):
        for j in range(4):
            x=465+119*i+36*(j%2);y=372+109*j+10*sin(3*i+j)
            col=(.092,.156,.221)
            if (3*i+j)%5<2:plane(a,x,y,.75,col)
            elif (i+j)%2:
                border(a,x,y,43,30,6,col,1.,2.4)
                a.path(vec([x-20,x,x+20],[y-12,y+3,y-12]),col,2)
            else:
                z=np.linspace(0,2*pi,11)+.22*i
                l=np.array([23,11]*5+[23])
                a.path(vec(x+l*np.cos(z),y+l*np.sin(z)),col,2.3)
            a.disc(x+42,y+24,3,col)
    a.path(vec([485,462,485],[228,249,270]),BLUE,5.3)
    a.disc(552,250,34,(.107,.628,.934))
    plane(a,552,250,.9,WHITE)
    a.text('Telegram',606,247,35,BLUE,'body500')
    a.text('OpenClaw',960,231,42,WHITE,'body700',.5)
    a.text('机器人',960,278,26,(.643,.722,.789),'body400',.5)
    a.disc(1417,249,52,bg)
    a.image(mark(a,'claw'),1417,249,94,94,WHITE,uv=(0,0,.229,1))
    a.disc(1451,283,12,SLATE)
    a.disc(1451,283,9,GOOD)
    # Composer and outgoing message share one physical line of text.
    a.rect(915,833,907,84,bg,1,44)
    a.disc(1427,833,40,(.124,.609,.922));plane(a,1427,833,.97,WHITE)
    a.text('消息',514,831,38,(.562,.652,.711),'body400',alpha=sent)
    msg='制作一份 AI 编年史演示文稿'
    n=min(len(msg),int(1.+len(msg)*live))
    top=830.-sent*362.-65.*arrived
    xx=510.+221.*sent
    a.rect(1073,top+7,783,138,(.13,.388,.573),sent,42)
    wd=a.text(msg[:n],xx,top-7,49,WHITE,'body500',alpha=ease(164.742,164.948,s),mw=687)
    a.rect(xx+wd+5,top-4,3,52,BLUE,1.-sent)
    a.text('21:06',1322,top+44,23,(.688,.841,.99),'body400',1,sent)
    for j in range(2):tick(a,1361+j*14,top+45,9,BLUE if j else WHITE,ready,3)
    wait=ready*(1.-arrived)
    if wait:
        a.rect(529,637,151,83,SLATE,wait,42)
        for j in range(3):a.disc(494+35*j,639+7*cos(16.*s-j*1.8),9,BLUE,wait)
    if arrived:
        x=846;y=620.+92*(1.-arrived);f=arrived
        a.rect(x,y,781,199,SLATE,f,39)
        a.disc(598,y,61,(.922,.271,.129),f)
        a.rect(555,y+4,94,98,(.724,.172,.059),f,9)
        a.text('P',554,y,60,WHITE,'body700',.5,f)
        a.text('AI 编年史.pptx',695,y-34,55,WHITE,'body700',alpha=f)
        a.text('4 页   ·   2.6 MB',698,y+38,31,(.605,.732,.841),'body400',alpha=f)
        a.text('21:07',1163,y+61,23,DIM,'body400',1,f)
        tick(a,1144,y-25,19,GOOD,f,6)

def deliver(a,s):
    show=ease(166.16,166.462,s)
    lift=ease(167.162,167.65,s)
    k=show*(1.-ease(168.926,169.241,s))
    if not k:return
    x=1389.-47.*lift
    y=356.-204.*lift
    wordmark(a,x,y,674-285*lift,k)
    a.text('于日常对话中交付任务',x,y+172.-71.*lift,54.-21.*lift,
           PEARL,'body500',.5,k*ease(166.218,166.496,s),2.3-lift)

def opus(a,s):
    glow=ease(169.126,169.422,s)
    end=1.-ease(172.09,172.392,s)
    k=glow*end
    if k<=0:return
    icon=97.-19.*(1.-glow)
    x=108.-43.*(1.-glow)
    a.flare(x+43,227,164,(1.,.49,.21),.184*k)
    a.image('claude',x+43,227,icon,icon,(1.154,.512,.286),k,rot=rz(.448*(1.-glow)))
    a.text('Claude Opus 4.6',x+117,229,64,PEARL,'en',alpha=k,track=-1.6,mw=444)
    a.text('Agent Teams',x,332,75,SAND,'en',alpha=k*ease(169.261,169.663,s),track=-2.1)
    g=ease(169.733,170.121,s)
    a.line(x,409,x+492*g,409,SAND,1.7,k*g*.63)
    if g>0:
        a.text('16',x-12,526+29*(1.-g),151,EM,'body700',alpha=k*g,track=-6.)
        a.text('个智能体',x+202,542+29*(1.-g),62,PEARL,'body500',alpha=k*g)
        reveal(a,'协同编写 C 编译器',x,663,61,169.903,s,PEARL,'body500',end,.287)
        report=getattr(a,'build_report',None)
        ok=(report(s) if report else ease(171.171,171.423,s))*end
        tick(a,x+20,782,17,SAND if report else GOOD,ok,6)
        a.text('Linux 6.9 构建成功',x+64,780,47 if report else 42,SAND if report else GOOD,'body500',alpha=ok)

def press(a,s):
    # The announcement and its application occupy separate leaves. Their
    # dates remain visible together when the timeline advances to April 21.
    left,right=539,1381
    preview=ease(172.292,172.577,s)*(1.-ease(174.765,175.031,s))
    fire=ease(173.369,173.689,s)*preview
    intro=ease(174.91,175.115,s)
    june=intro*(1.-ease(176.323,176.516,s))
    if preview>0:
        a.image('claude',left,232,76,76,CLAY,preview)
        a.text('Project Glasswing',left,338,58,SAND,'en',.5,preview,-.46)
        a.text('Claude Mythos',left,457,98,PEARL,'en',.5,preview,-2.3,mw=727)
        a.text('Preview',left,563,97,PEARL,'en',.5,preview,-2.)
        a.text('为防范网络攻击风险',left,663,39,PEARL,'body500',.5,preview*ease(172.509,172.723,s),.4)
        a.text('暂不向公众开放',left,737,49,SAND,'body500',.5,preview*ease(172.543,172.775,s),3.1)
        a.text('2026.04.07',left,815,25,SAND,'term',.5,preview*.78,1.9)
        if fire>0:
            a.text('Mozilla',right,255,60,TAR,'en',.5,fire,1.2)
            a.text('Firefox 150',right,401,106,TAR,'en',.5,fire,-3.2)
            a.text('修复该模型协助发现的',right,532,47,TAR,'body500',.5,fire,1.5)
            a.text('271',right-157,664,115,(.68,.21,.071),'body700',.5,fire,-4.)
            a.text('个安全漏洞',right+113,675,57,TAR,'body500',.5,fire)
            a.text('2026.04.21',right,815,25,TAR,'term',.5,fire*.76,1.9)
    if june<=0:return
    for j,(x,name,what,color) in enumerate([(left,'Fable 5','面向公众开放',PEARL),(right,'Mythos 5','仅限指定伙伴',TAR)]):
        logo_col=CLAY if j==0 else (.637,.209,.069)
        a.image('claude',x-85,278,68,68,logo_col,june)
        a.text('Claude',x+43,278,58,color,'en',.5,june,-1.)
        a.text(name,x,462+32*(1.-intro),133,color,'en',.5,june,-3.5,mw=706)
        a.text(what,x,684+11*(1.-intro),62,color,'body500',.5,june,3.)
        a.text('2026.06.09',x,815,25,color,'term',.5,june*.81,1.9)

def printing(a,s):
    if s<169.4:deliver(a,s)
    if 169.12<s<172.4:opus(a,s)
    if s>172.27:press(a,s)
