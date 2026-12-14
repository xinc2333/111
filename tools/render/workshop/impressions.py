"""Ink registered to the photograph, calculation, optical soundtrack and medal."""
from math import pi
import numpy as np
from scenes.faces import logo
from engine.core import vec
from .plates import B, BRASS, ORANGE, INK, CINNABAR, cubic, expo, clamp

WHITE = (1., 1., 1.)


def register(a, x, y, r, c, k):
    a.line(x-r, y, x+r, y, c, .96, k)
    a.line(x, y-r, x, y+r, c, .96, k)


def contact(a, s):
    lift = expo(134.78, 135.16, s)
    alpha = lift*(1.-cubic(137.056, 137.39, s))
    if alpha:
        a.image('openai', 157, 222, 103, 103, WHITE, alpha)
        a.text('ChatGPT', 225, 220+31*(1.-lift), 134, B, 'lead', alpha=alpha,
               track=-4.6, mw=475)
        u = expo(134.934, 135.39, s)
        a.text('对话式图像生成', 105, 345, 20, B, 'body500', alpha=alpha*u, track=2.2)
        a.line(299, 345, 299+328*u, 345, BRASS, 1., .68*alpha*u)
        register(a, 627, 345, 7., BRASS, alpha*u)
        # The two exposure instructions enter in sequence. The writing
        # point travels along the leader into the border of the actual print.
        for j, (lo, txt) in enumerate(((135.082, '将合照转为手绘风格。'),
                                       (136.404, '增添细雨。'))):
            entry = expo(lo, lo+.32, s)
            if not entry:
                continue
            write = clamp((s-lo)/.254)
            y = 509+124*j
            ink = alpha*entry
            mark = 107.+47.*entry
            a.text(f'0{1+j}', 105, y, 17, BRASS, 'term', alpha=ink)
            a.text(txt, mark, y, 20, B, 'body500', alpha=ink, track=1.5,
                   limit=int(write*(len(txt)+.98)))
            tip = 108+504*expo(lo+.13, lo+.63, s)
            a.line(108, y+36, tip, y+36, BRASS, .95, .59*ink)
            x = 108+504*cubic(lo+.17, lo+.59, s)
            strike = ink*(1.-cubic(lo+.61, lo+.82, s))
            a.flare(x, y+36, 61, ORANGE, .76*strike)
            a.disc(x, y+36, 2.45, ORANGE, strike)
            register(a, 612, y+36, 6, B, .84*ink*write)
    m = expo(137.48, 137.8, s)*(1.-cubic(138.78, 139.123, s))
    if m:
        a.text('ChatGPT   /   首周生成超过', 761, 113, 20, B, 'term', .5, m, 1.5)
        a.text('张图像', 761, 790, 20, B, 'body500', .5, m, 4.)
        for sign in (-1, 1):
            x = 761+sign*(77+281*m)
            a.line(761+sign*77, 790, x, 790, BRASS, 1., m*.79)
            register(a, x, 790, 5, BRASS, m)


def evolve(a, s):
    k = expo(139.109, 139.504, s)*(1.-cubic(142.956, 143.396, s))
    if not k:
        return
    a.text('AlphaEvolve', 86, 218+31*(1.-k), 125, B, 'lead', alpha=k, track=-4., mw=540)
    label = k*expo(139.349, 139.72, s)
    a.text('4 × 4 复数矩阵相乘', 97, 347, 20, B, 'term', alpha=label, track=1.)
    # The two brackets are the operands. Row and column contract at the
    # same pace as the 49 beads above the two result readouts.
    times = (139.803, 141.659)
    calc = cubic(139.39, 141.87, s)
    for j, left in enumerate((112., 397.)):
        rise = expo(139.38+.175*j, 139.91+.175*j, s)
        if not rise:
            continue
        ink = k*rise
        for side in (-1, 1):
            x = left+84+side*99
            a.path(vec([x-13*side, x, x, x-13*side], [435, 435, 626, 626]), B, 1., ink*.78)
        for i in range(16):
            row, col = divmod(i, 4)
            x, y = left+21+42*col, 467+42*row
            active = (col if j else row) == min(int(calc*4), 3)
            tone = B if active else BRASS
            h = ink*(.97 if active else .39)
            # Four engraved lozenges per row, never solid filled cells.
            a.path(vec([x-9, x, x+9, x, x-9], [y, y-9, y, y+9, y]), tone, .9, h)
            if active:
                for z in (-4, 0, 4):
                    a.line(x-5+z/2, y+5+z/2, x+5+z/2, y-5+z/2, tone, .85, h)
    a.text('×', 339, 530, 20, B, 'term', .5, label)
    a.text('乘法次数', 98, 785, 20, B, 'body500', alpha=label, track=2.)
    a.line(233, 785, 601, 785, BRASS, .95, .63*label)
    register(a, 601, 785, 6., BRASS, label)
    for j, t in enumerate(times):
        x = 962+616*j
        rise = expo(t, t+.34, s)
        ink = k*rise
        a.text(('1969', '2025')[j], x, 82, 18, B, 'term', .5, ink, 2.)
        a.text(str(49-j), x, 785+23*(1.-rise), 192, ORANGE if j else B,
               'figures', .5, ink, -9.)
    mark = expo(141.48, 141.983, s)
    if mark:
        x = 1131+278*mark
        a.line(1131, 785, x, 785, BRASS, 1., k*mark)
        a.path(vec([x-13, x, x-13], [775, 785, 795]), BRASS, 1., k*mark)
        a.text('打破 56 年纪录', 1270, 743, 20, B, 'body500', .5,
               k*expo(141.786, 142.12, s), 1.4)


def reel(a, s):
    k = expo(143.938, 144.26, s)*(1.-cubic(146.989, 147.422, s))
    if not k:
        return
    a.text('Veo 3', 93, 222+39*(1.-k), 209, B, 'lead', alpha=k, track=-8.6, mw=548)
    h = k*expo(144.059, 144.435, s)
    a.text('视频与音频', 105, 399, 20, B, 'body500', alpha=h, track=2.)
    a.line(245, 399, 245+388*h, 399, BRASS, .95, .72*h)
    u = expo(144.248, 144.622, s)
    a.text('同步生成', 96, 526+33*(1.-u), 132, ORANGE, 'lead', alpha=k*u, track=-4.2)
    # Same sample clock as the interpolated photographic strip. One
    # transfer tick per four film frames, with a perforation every sixteen.
    pos = clamp((s-143.12)*41.8/191.)
    for j in range(49):
        x = 107+j*8.14
        a.line(x, 654, x, 654-(14 if j%4==0 else 6), BRASS, .91, h*(.94 if j<=48*pos else .37))
    x = 107+48*8.14*pos
    a.line(x, 629, x, 662, B, 1., h)
    a.text(f'{int(pos*191)+1:03d} / 192', 632, 646, 17, BRASS, 'term', 1., h)


def scores(a, s, gold):
    """The two dated sheets share register; the final empty tick folds away."""
    accent = CINNABAR if gold else (.237, .216, .184)
    for y in (289, 297):
        a.line(223, y, 1697, y, INK, .98, .88 if y==289 else .56)
    a.text('IMO', 221, 211, 110, INK, 'roman', track=-3.2)
    a.text('国际数学奥林匹克', 512, 236, 20, INK, 'body700', track=3.)
    a.text('2025' if gold else '2024', 1697, 235, 20, accent, 'term', 1., track=2.)
    if not gold:
        a.text('回顾', 1589, 235, 19, INK, 'body500', 1., track=2.)
    if gold:
        logo(a, 'gemini', 235, 378, 235, 1.)
        a.text('Deep Think', 501, 385, 20, INK, 'term', track=.5)
        a.text('研究版', 688, 385, 19, INK, 'body500', track=1.)
    else:
        a.text('AlphaProof + AlphaGeometry 2', 231, 377, 20, INK, 'term', track=.6)
    times = [152.461+i*.404 if gold else 149.128+i*.346 for i in range(4)]
    if gold:
        times.append(154.598)
    total = 0
    # Individual ruled marks are part of the stock. The ink drags down
    # into each ruling, turning seven hatch lines into seven awarded points.
    for j in range(6):
        x = 235+j*131
        h = expo(times[j], times[j]+.256, s) if j<len(times) else 0.
        total += 7*(h>.5)
        a.line(x, 735, x+101, 735, INK, .91, .61)
        a.line(x, 731, x, 739, INK, .93, .79)
        a.text(str(j+1).zfill(2), x, 773, 16, INK, 'term', alpha=.82)
        a.text('7' if h else '—', x+101, 773-7*(1.-h), 20, accent, 'term', 1., h or .51)
        for m in range(7):
            d = clamp(7*h-m)
            if d:
                xx = x+8+12.5*m
                a.line(xx, 725, xx+12*d, 725-21*d, accent, 1., .98)
    a.text(str(total), 221, 549, 211, accent, 'lead', track=-9.)
    a.text('/ 42', 493, 602, 20, INK, 'term')
    h = expo(times[-1]+.13, times[-1]+.5, s)
    a.text('6 题解出 5 题' if gold else '6 题解出 4 题', 638, 493, 20, INK,
           'body500', alpha=h, track=1.6)
    a.text('达到金牌线' if gold else '银牌水平', 630, 595+15*(1.-h), 91, accent,
           'lead', alpha=h, track=-3., mw=455)
    # Fine radial graduations remain registered to the incuse medal when
    # it emerges from the paper. Every tenth division is a longer stroke.
    t = np.arange(180)*pi/90
    r = np.where(np.arange(180)%10, 252., 260.)
    co, si = np.cos(t), np.sin(t)
    a.lines(vec(1384+244*co, 561+244*si), vec(1384+r*co, 561+r*si), accent, .93, .71)
