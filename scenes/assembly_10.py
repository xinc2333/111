"""Typesetting for the four physical surfaces after the toy reveal."""
from .refine import *
from .faces import mark
from .console_09 import tick

PEARL=(.967,.959,.92)
TAR=(.083,.074,.066)
RED=(.842,.116,.045)
SAND=(.949,.815,.598)
def wordmark(a,x,y,w,k):
    a.image(mark(a,'claw'),x,y,w,w*180/787.5,(1.,1.,1.),k)

def send(a,s):
    k=ease(164.956,165.243,s)*(1-ease(166.145,166.365,s))
    if not k:return
    h=ease(165.069,165.414,s)
    posted=ease(165.668,165.816,s)
    z=ease(165.845,166.255,s)
    x=548-251*(1-k)
    y=515
    # Phone display has a fixed scale. Its bezel and the unsent message
    # slide in separately. The blue tick is locked to the server reply.
    a.rect(x+11,y+34,742,604,(.017,.046,.106),.72*k,62)
    a.rect(x,y,741,608,(.432,.479,.537),k,67)
    a.rect(x,y,734,601,(.038,.044,.066),k,64)
    a.rect(x,y,703,574,(.075,.121,.176),k,53)
    a.rect(x,y-220,683,108,(.09,.159,.218),k,42)
    a.path(vec([x-275,x-295,x-275],[y-241,y-221,y-201]),CHALK,4,k)
    a.text('三号棚',x,y-234,38,CHALK,'body700',.5,k)
    a.text('群聊',x,y-193,24,(.535,.724,.816),'body400',.5,k)
    for j in range(3):a.disc(x+257+14*j,y-218,3.1,PEARL,k)
    a.rect(x,y+194,642,94,(.119,.201,.264),k,42)
    a.disc(x+257,y+194,36,(.253,.63,.929),k)
    a.path(vec([x+239,x+275,x+249,x+249,x+239],[y+190,y+177,y+216,y+199,y+190]),CHALK,3.5,k)
    l=x-293+152*posted
    b=y+191-249*posted
    a.rect(x+66,b,498,105,(.095,.396,.655),k*posted,33)
    a.text('发送排练单',l,b-3,48,CHALK,'body500',alpha=k*h)
    if posted:
        tick(a,x+253,b+24,8,CHALK,k*posted,2.3)
        tick(a,x+263,b+24,8,CHALK,k*posted,2.3)
    if z>0:
        a.text('正在输入',x-218,y+68,31,(.718,.808,.913),'body400',alpha=k*z)
        for j in range(3):
            a.disc(x-69+19*j,y+74+5*sin(s*23.-j*1.7),4,CLAY,k*z)
        a.flare(1598,462,445,(.165,.452,1.06),z*k*.59)
        for j in range(6):
            w=(86,174,145,213,129,247)[j]
            a.rect(1472+w/2,395+j*25,w,7,(.591,.791,1.02),k*ease(.115*j,.23+.112*j,z),2)
        a.disc(1751,387,8,(1,.133,.062),k*z)
        a.flare(1751,387,89,(1.,.132,.06),k*z)

def brand(a,s):
    rise=ease(166.339,166.505,s)
    end=1.-ease(167.972,168.187,s)
    r=ease(167.23,167.652,s)
    k=rise*end
    if not k:return
    size=1454+165*(1.-rise)-408*r+19*sin((s-166.45)*3.4)
    wordmark(a,960,471-177*r,size,k)
    # Attachment delivered by the personal assistant
    b=ease(167.325,167.62,s)
    if b<=0:return
    y=625+118*(1-b)
    a.rect(960,y,778,169,(.131,.139,.145),b*k,29)
    border(a,960,y,778,169,29,(.623,.624,.634),b*k*.37)
    a.rect(680,y,81,99,(.848,.213,.122),b*k,9)
    a.text('PDF',680,y+9,28,PEARL,'body700',.5,b*k)
    a.text('三号棚排练单.pdf',777,y-27,48,CHALK,'body500',alpha=k*b)
    a.text('周五   20:00',781,y+37,33,DIM,'body400',alpha=k*b)
    tick(a,1264,y,24,GOOD,b*k,6)

# Illustrative views of separate Rust and build jobs. Each code sample has
# its own file, editing position, activity timing and completion indicator.
MODULES=(
    ('driver.rs','fn compile(unit: Unit) {','    let ir = lower(unit);','    emit(ir, target);','}'),
    ('lexer.rs','match c {',"    b'0'..=b'9' => number(),","    b'+' => Token::Plus,",'    _ => scan(c), }'),
    ('parser.rs','fn parse_expr() -> Expr {','    let lhs = parse_atom();','    infix(lhs, 0)','}'),
    ('include.rs','let header = path.join(name);','if header.is_file() {','    expand(header)?;','}'),
    ('scope.rs','fn enter(&mut self) {','    self.scopes.push(','        Scope::default());','}'),
    ('types.rs','enum Type {','    Int { signed: bool },','    Pointer(Box<Type>),','}'),
    ('enum.rs','for id in constants {','    table.insert(id, n);','    n += 1;','}'),
    ('record.rs','struct Field {','    ty: Type,','    offset: usize,','}'),
    ('layout.rs','fn align(n: u64, a: u64)','    -> u64 {','    (n + a - 1) & !(a - 1)','}'),
    ('link.rs','let objects = collect_ir();','for obj in objects {','    linker.add(obj);','}'),
    ('tests/abi','cargo test --test abi','running 2 tests','test c_struct ... ok','test c_union  ... ok'),
    ('x86_64.s','add_pair:','    movl %edi, %eax','    addl %esi, %eax','    ret'),
    ('aarch64.s','mul_add:','    mul w3, w0, w1','    add w0, w3, w2','    ret'),
    ('riscv64.s','sub_one:','    addi a0, a0, -1','    sext.w a0, a0','    ret'),
    ('libc/string.c','size_t len(const char *p) {','    const char *s = p;','    while (*p) ++p;','    return p - s; }'),
    ('linux-6.9','make ARCH=x86_64','  CC   kernel/sched/core.o','  AR   kernel/built-in.a','  LD   vmlinux'),
)
def tiles(a,s):
    for j,(name,*rows) in enumerate(MODULES):
        x=480*(j%4)+20;y=270*(j//4)+18
        a.rect(x+220,y+116,464,251,(.043,.045,.049),1.,12)
        a.rect(x+220,y+25,461,52,(.113,.086,.069),1.,6)
        a.image('claude',x+18,y+25,32,32,CLAY)
        a.text(name,x+48,y+25,28,PEARL,'term')
        a.text('%02d'%(j+1),x+379,y+24,23,SAND,'term',1)
        a.line(x-9,y+52,x+449,y+52,(.45,.316,.182),1.55)
        k=ease(170.709+.043*j,170.871+.043*j,s)
        if k>0:tick(a,x+419,y+25,11,GOOD,k,3.9)
        progress=2.+2.08*ease(169.769+.043*j,170.697+.044*j,s)
        shades=((.768,.65,.506),(.622,.776,.86),(.922,.552,.364),(.804,.865,.725))
        for n,row in enumerate(rows):
            if progress<n:break
            y0=y+81+42*n
            partial=int(min(1.,progress-n)*len(row))
            a.text(str(1+n),x+7,y0,18,DIM,'term')
            focus=n==int(progress)
            if focus:a.rect(x+235,y0,415,37,(.183,.14,.108),.75)
            color=shades[(j//3+n)%4]
            w=a.text(row[:partial],x+38,y0,23,color,'term',mw=406)
            if focus:a.rect(x+39+w,y0,3,23,SAND)
def team(a,s):
    k=ease(168.198,168.457,s)*(1.-ease(170.361,170.553,s))
    if not k:return
    reveal(a,'Agent Teams',82,211,99,168.205,s,PEARL,'en',k,.248,18,-4.2,568)
    reveal(a,'Claude Opus 4.6',90,331,46,168.353,s,GOLD,'body500',k)
    num=2**sum(s>=t0 for t0 in (168.485,168.764,169.038,169.309))
    a.text(str(num),72,519,171,EM,'body700',alpha=k,track=-6.)
    if num==16:
        a.text('个智能体',310,553,52,PEARL,'body500',alpha=k)
    reveal(a,'协同编写 C 编译器',90,713,55,168.723,s,PEARL,'body500',k,.218)
    f=ease(169.63,169.986,s)*k
    tick(a,111,818,17,GOOD,f,5)
    a.text('Linux 6.9 构建成功',156,817,41,GOOD,'body500',alpha=f)

def plaza(a,s):
    k=ease(170.708,170.989,s)*(1-ease(172.132,172.383,s))
    if k<=0:return
    h=ease(170.801,171.142,s)
    a.text('深圳　/　腾讯大厦',94,578+41*(1.-h),44,PEARL,'body500',alpha=k,track=1.9)
    a.text('排队装',82,724,107,PEARL,'body700',alpha=k)
    a.text('「龙虾」',401,724,107,(1.,.361,.137),'body700',alpha=k)

def announcement(a,s):
    # A facsimile, with the exact published sentence in English.
    k=ease(172.32,172.608,s)*(1.-ease(174.84,174.994,s))
    if k<=0:return
    x=958;y=148+66*(1-k)
    a.text('ANTHROPIC',x,y,45,TAR,'body700',.5,k,6)
    a.line(181,y+69,1739,y+69,TAR,2,k*.74)
    a.text('Project Glasswing',186,y+33,28,TAR,'en',alpha=k)
    a.text('2026.04.07',1734,y+33,26,TAR,'term',1,k)
    reveal(a,'Claude Mythos Preview',x,324,109,172.381,s,TAR,'en',k,.223,34,-3.3,1588,.5)
    v=ease(172.509,172.824,s)
    a.text('为防范网络攻击风险',x,465,55,TAR,'body500',.5,v*k,3.)
    q=ease(172.659,172.945,s)
    z=(1.-q)*35
    a.rect(x,638,1077*q,189,RED,k*q,2.)
    a.text('不向公众开放',x,628,131+z,(1.,.96,.874),'body700',.5,k*ease(.68,.988,q),14.)
    slow=1-ease(173.879,174.055,s)
    a.text('We do not plan to make Claude Mythos Preview generally available',x,803,35,TAR,'en',.5,k*slow*q)
    h=ease(174.009,174.203,s)*k
    if h:
        a.text('Firefox 150',600,810,50,TAR,'body700',.5,h,-1.)
        a.text('修复',820,810,47,TAR,'body500',alpha=h)
        a.text('271',950,803,79,RED,'body700',alpha=h)
        a.text('个安全漏洞',1116,810,47,TAR,'body500',alpha=h)
def split(a,s):
    h=ease(175.002,175.206,s)
    k=h*(1.-ease(176.108,176.273,s))
    if not k:return
    for j,(name,what,c,d) in enumerate([('Fable 5','公开使用',TAR,TAR),('Mythos 5','仅限指定伙伴',PEARL,(1.,.354,.204))]):
        x=480+960*j+(1.-h)*(1-2*j)*57
        a.text(name,x,375,135,c,'en',.5,k,-3.8)
        a.text(what,x,599,75,d,'body700',.5,k,3.)
        a.line(x-232,495,x+232,495,c,1.6,k*.83)
