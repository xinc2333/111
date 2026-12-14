"""Monochrome type plates for the bookbinder. These are editorial designs,
not additional facsimiles. Geometry, cover cloth, foil and lighting are
calculated in the leaf shaders at the shutter samples of each frame.
"""
from functools import lru_cache
from math import cos, pi, sin
from PIL import Image, ImageDraw, ImageFont


@lru_cache(None)
def font(f, size):
    if f.startswith("edition/"):
        f = "assets/" + f
    else:
        f = "C:/Windows/Fonts/" + f
    face = ImageFont.truetype(f, size)
    if 'NotoSerifSC' in f:
        face.set_variation_by_axes([610])
    return face


def plate(index):
    page = Image.new("L", (1224, 1584), 255)
    d = ImageDraw.Draw(page)
    def set_type(y, text, size, f='georgia.ttf', x=638, level=0, align='mm'):
        d.text((x, y), text, font=font(f, size), fill=level, anchor=align)
    def rule(y, a=192, b=1084, w=3, c=0):
        d.line((a, y, b, y), fill=c, width=w)

    if index in (29, 30):
        fluid = index == 29
        for width, inset in ((3, 41), (1, 52), (2, 73)):
            d.rounded_rectangle((inset+48, inset, 1223-inset, 1583-inset),
                                radius=6, outline=22, width=width)
        set_type(186, 'F L U I D    D Y N A M I C S' if fluid else 'N U M B E R    T H E O R Y', 38)
        rule(268)
        set_type(441, 'Navier–Stokes' if fluid else 'L-functions', 115, 'edition/bodonimoda.ttf')
        set_type(590, 'Finite-time blow-up' if fluid else 'The Generalized Riemann Hypothesis',
                 57 if fluid else 46, 'georgiai.ttf')
        # A wave engraving and a family of rising critical ordinates.
        if fluid:
            for row in range(38):
                curve=[]
                for p in range(920):
                    t=p/919
                    h=815+row*7+(76*sin(11*t+.034*row)+31*cos(25*t+.155*row))*sin(pi*t)
                    curve.append((178+p,h))
                d.line(curve,fill=47+row%3*22,width=2)
        else:
            # The zeta zero plate deliberately has a different axis from the
            # hydrodynamics volume. The central scale uses actual ordinates.
            for r in (246,238,226,197,144,103,54):
                d.ellipse((638-r,932-r,638+r,932+r),outline=32 if r>226 else 110,width=2)
            for j in range(120):
                t=j*pi/60
                r=208 if j%10==0 else 218 if j%5==0 else 225
                d.line((638+r*cos(t),932+r*sin(t),638+235*cos(t),932+235*sin(t)),fill=14,width=2)
            for j in range(-2,3):
                x=638+j*95
                d.line((x,671,x,1193),fill=60 if j else 0,width=2 if j else 4)
            rule(932,189,1087,2,62)
            for t in (14.135,21.022,25.011,30.425,32.935,37.586):
                for sign in (-1,1):
                    y=932+sign*5.22*t
                    d.ellipse((631,y-7,645,y+7),fill=0)
            set_type(1224,'Re(s) = ½',44,'georgiai.ttf')
        rule(1278)
        set_type(1373, 'L. Alpöge   ·   T. Buckmaster' if fluid else 'L. Alpöge   ·   Claude', 53)
        set_type(1454, '2 0 2 6', 37)
    elif index == 31:
        # Verified theorem names, not dummy code or fabricated dependency names.
        # See https://math.mit.edu/~drew/grh/ under "What was verified".
        set_type(128, 'L E A N   4', 33, x=117, align='lm')
        set_type(128, '2026.11.20', 35, x=1115, align='rm')
        rule(197,117,1115)
        set_type(334, 'Main.lean', 116, 'edition/ibmplexmono.ttf', x=103, align='lm')
        set_type(492, 'Generalized Riemann Hypothesis', 57, 'georgiai.ttf', x=114, align='lm')
        rule(587,117,1115,2)
        for j, theorem in enumerate(('riemannHypothesis','riemannZeta_eq_zero_re',
                                     'LFunction_ne_zero_of_half_lt_re','LFunction_eq_zero_re',
                                     'LFunction_eq_zero_re_of_isPrimitive')):
            y=713+j*134
            set_type(y,'0'+str(j+1),36,'edition/ibmplexmono.ttf',126,108,'lm')
            set_type(y,theorem,41,'edition/ibmplexmono.ttf',222,0,'lm')
            rule(y+60,117,1115,2,171)
        set_type(1436,'Dirichlet L-functions',47,'georgiai.ttf')
    elif index == 32:
        # Catalogue plate. No substitute paper is attributed to this result.
        set_type(184,'Q U A N T U M    F I E L D    T H E O R Y',36)
        rule(258)
        set_type(442,'Yang–Mills',126,'edition/bodonimoda.ttf')
        set_type(583,'The existence problem',58,'georgiai.ttf')
        for i in range(-14,15):
            for sign in (-1,1):
                p=[]
                for j in range(-110,111):
                    x=j/110
                    p.append((638+390*x,1010+i*15*cos(x*pi/2)+sign*70*sin(5*x+i*.17)))
                d.line(p,fill=23,width=3)
        rule(1331)
        set_type(1424,'RESEARCH   ·   2026',39)
    elif index == 33:
        # The rim is impressed in dark cloth and lit in the shader.
        for w, i in ((4, 48), (1, 59), (3, 83)):
            d.rectangle((i+48, i, 1224-i, 1584-i), outline=49, width=w)
        set_type(199, 'A N T H R O P I C    ·    O P E N A I', 37)
        rule(279, 168, 1105)
        set_type(410, 'Joint Statement', 99, 'edition/bodonimoda.ttf')
        set_type(534, 'Advances in cryptography', 59, 'georgiai.ttf')
        # Guilloche engraving. Counter-rotating lobes cross inside the boss.
        for j in range(21):
            curve=[]
            for i in range(3073):
                angle=i*pi/1536
                r=223+67*cos(11*angle+.084*j)+j*1.9
                curve.append((638+r*cos(angle),941+r*sin(angle)))
            d.line(curve, fill=25+5*j, width=3 if j%5==0 else 2)
        for r in (155,148,128,126,345,353):
            d.ellipse((638-r,941-r,638+r,941+r), outline=40, width=3)
        for j in range(180):
            a=pi*j/90
            r=320 if j%9==0 else 334
            d.line((638+r*cos(a),941+r*sin(a),638+344*cos(a),941+344*sin(a)),fill=20,width=2)
        set_type(944,'§',167,'georgia.ttf')
        rule(1343, 168, 1105)
        set_type(1420, 'D E C E M B E R    5    ·    2 0 2 6', 36)
    elif index == 34:
        # Descriptive index of the December statements_only archive.
        set_type(141, 'L E A N   4', 39, x=111, align='lm')
        set_type(141, '41  FILES', 39, x=1112, align='rm')
        rule(213,111,1112)
        set_type(345,'Formal statements',101,'edition/bodonimoda.ttf',x=97,align='lm')
        set_type(490,'statements_only.tar.gz',49,'edition/ibmplexmono.ttf',114,32,'lm')
        for j, s in enumerate(('Zeta and L-functions','The abc conjecture','Effective Roth','Effective Mordell',
                                'Vojta and Bombieri–Lang','Effective Zilber–Pink')):
            y=673+j*123
            set_type(y,('I','II','III','IV','V','VI')[j],43,'georgia.ttf',121,74,'lm')
            set_type(y,s,54,'georgiai.ttf',241,17,'lm')
            rule(y+60,111,1112,2,164)
        set_type(1439, 'L. Alpöge et al.   ·   December 2026', 48)
    elif index == 35:
        # A single printed contents page replaces twelve separate moving
        # captions. Grouping and order follow the public release notes.
        han='NotoSerifSC-VF.ttf'
        set_type(109, 'OpenAI', 54, x=92, align='lm')
        set_type(110, '2026  /  12', 46, x=1125, align='rm')
        rule(181,92,1125,4)
        set_type(278,'研究手稿目录',90,han,92,0,'lm')
        set_type(423,'超越数论',56,han,95,48,'lm')
        rule(423,378,1125,2,96)
        for j, item in enumerate(('算术张量几何', '张量与霍奇滤过', '周期的代数关系', '沙努尔猜想',
                                  '阿贝尔簇的 Mumford–Tate 猜想', '奇数 ζ 值的代数独立性',
                                  'Leopoldt 与 Gross–Kuzmin 猜想','p 进沙努尔猜想')):
            x=94+476*(j//4)
            h=42 if j<4 else 36
            set_type(530+j%4*94,item,h,han,x,6,'lm')
        set_type(944,'丢番图问题',56,han,95,48,'lm')
        rule(944,435,1125,2,96)
        for j,item in enumerate(('abc 猜想','Vojta 猜想与强 Bombieri–Lang 猜想','混合志村簇的有效 Zilber–Pink 猜想')):
            set_type(1048+84*j,item,43,han,95,6,'lm')
        set_type(1342,'戴德金 ζ 函数',56,han,95,48,'lm')
        rule(1342,493,1125,2,96)
        set_type(1441,'扩展黎曼猜想',43,han,95,6,'lm')
    return page.tobytes()
