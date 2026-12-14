"""Parallel conversations on the two engraved panes, timed in score frames."""

from math import log1p

import moderngl as gl
import numpy as np
from PIL import Image, ImageDraw

from engine.typecase import font, select, texts


HEADER = ('人类', 'AI', 'A', 'B', '正在思考…')

# Both windows open on the same greeting, then follow two different evenings.
ROUNDS = (
    ('你好，忙完这一天了吗？', '刚到家，裤脚全湿了。',
     '你好，忙完这一天了吗？', '嗯，刚关电脑。你看窗外！'),
    ('没带伞啊？', '带了！风一吹，桂花落了我一身。',
     '哇，云是粉的', '刚才还在下雨呢。'),
    ('快换身衣服，吃点热的', '正煮面呢，卧了个荷包蛋。',
     '光顾着看了，晚饭呢？', '馄饨！冰箱里翻出半袋。'),
    ('又是面？', '嘿，改稿改到现在，懒得切菜。',
     '荠菜的？', '你怎么知道！外婆上周包的。'),
    ('开头还没想好？', '你听听啊',
     '上回我吃了两碗啊', '哈哈，她还老问你啥时候来。'),
    ('嗯嗯', '“我们做了一次全新的尝试。”',
     '明天讲完方案就去？', '别提了，十页要压成三页。'),
    ('要不先讲那个迷路的小孩？', '就放他站在路口那张照片？',
     '那条留言可别删', '“我爸终于能自己挂号了。”'),
    ('对！后来他找到出口没？', '找到了。新路牌还是他画的。',
     '对，就拿这句开场', '行，那第一页的表格撤了。'),
    ('这不，结尾也有了', '哎，还真是！',
     '你上次讲到这儿眼睛都亮了', '其实手一直在抖。'),
    ('替你松口气', '你呢？今天怎么没什么话。',
     '我上台也抖', '你上回看着特稳啊'),
    ('有点累。', '一会儿下楼走走？',
     '我一直看着最后一排的你', '明天换你坐那儿？'),
    ('不想说话也行吗', '行啊，咱俩踩水玩。',
     '给我留个位子', '靠过道那个，记着呢。'),
    ('去桥头？', '好。那家书店还亮着灯呢。',
     '有点盼着明天了', '我盼周末。好想去看海。'),
    ('雨还大吗', '小多了，听得见水滴在棚上。',
     '我查查票', '南站，六点四十有一班。'),
    ('咚，咚，咚', '你都快把我敲困了。',
     '这么早！', '上车接着睡，我叫你。'),
    ('那我给你念首诗？', '来一句',
     '别又坐过站了', '那次怪谁？非拉我看那本诗集。'),
    ('晚来天欲雪', '能饮一杯无？',
     '“海上生明月”那页？', '对，你拿车票夹着呢。'),
    ('像不像约人下楼的短信', '像。换我就发三个字。',
     '那张票还在吗', '在，背面你还画了只海鸥。'),
    ('哪三个？', '带碗来。',
     '那是我画的你！', '……我说怎么戴着眼镜。'),
    ('哈哈哈哈', '真给你留了一半。',
     '我得找找那天的照片', '你那卷胶片洗了没'),
    ('荷包蛋也分我一半？', '再给你卧一个呗',
     '呀。还在相机里', '这周末也带上吧。'),
    ('我拿碗去了', '等会儿，面有点坨了。',
     '还差一张拍完', '留给海上那轮月亮？'),
    ('拌点葱油呢', '正好！锅里还有。',
     '不，拍你。', '不许拍我打瞌睡'),
    ('这招还是我妈教的', '她做的葱油面，谁学得来啊。',
     '那我就得一直举着。', '你等着'),
    ('下周她生日', '还在阳台种小葱吗？',
     '等什么？', '我把那张海鸥做成头像了'),
    ('嗯，窗台上摆了三排。', '送个小喷壶？',
     '……', '很帅啊'),
    ('她老说什么都不缺', '那你给她做碗面。',
     '那我也换一个', '换什么？'),
    ('好久没陪她吃饭了', '周日回去吧，我也去。',
     '刚才那片粉色的云', '等下，我再给你发一张'),
    ('突然有点想她。', '打个电话？',
     '有架小飞机哎', '看它后面'),
    ('怕她睡了', '先给她看看咱俩的面。',
     '拖着根线', '像谁拿铅笔划的'),
    ('秒回。说葱放少了', '哈哈，听她的。',
     '给我两分钟', '又画了什么'),
    ('雨又大了', '听得见，在敲你家窗台。',
     '把线牵到海鸥手里了', '它哪来的手？'),
    ('你那儿也听得见？', '你忘啦，电话还没挂。',
     '翅膀！', '哈哈哈哈哈'),
    ('那就先别挂。', '好，我去关灯。',
     '你看，画好了', '发原图发原图'),
    ('明早几点叫我？', '七点半，好不好？',
     '发了，够清楚吗', '这个可以印成明信片'),
    ('再晚五分钟吧。', '成交，晚安。',
     '行啊，等我到海边寄给你', '同一趟车上也要寄？'),
    ('早。', '早安，雨停了。',
     '想要海边的邮戳嘛', '好，那我来写'),
    ('今天吃什么？', '楼下的豆浆和油条。',
     '那地址写哪儿', '靠窗的那个座位'),
    ('给我带一份？', '甜的，不加冰，对吧？',
     '查了，是 06F', '收件人呢？'),
    ('你怎么还记得？', '上回你说过呀。',
     '戴眼镜的海鸥', '收到。明早见！'),
    ('我到楼下了。', '看见你了。',
     '到车站了吗？', '检票口。抬头！'),
)
DIALOGUE = tuple(tuple(line for pair in ROUNDS for line in pair[side:side + 2])
                 for side in (0, 2))

# The greeting crosses the desk in half a second. Leave a longer beat after
# the wet trousers, then close the gap to a fraction of a row as they scroll.
EPOCH = 14560.
RATE = .00687
CURVE = 5.1
SKEW = .43
EARLY = ((14365., 14409., 14463., 14504., 14535.),
         (14395., 14443., 14488., 14522., 14548.))


def onset(side, line):
    if line < len(EARLY[side]):
        return EARLY[side][line]
    return EPOCH + log1p((line - 5 + side * SKEW) / CURVE) / RATE


def bind(lens, pr):
    """Supersampled mono masks plus an independent table of delivery times."""
    w, h = 2304, 320
    seq = HEADER + DIALOGUE[0] + DIALOGUE[1]
    masks = lens.ctx.texture_array((w, h, len(seq)), 1)
    widths = []
    for layer, line in enumerate(seq):
        texts.add(line)
        key = 'headline' if layer == 0 else 'mono' if layer < 4 else 'body500'
        size = 218 if layer == 0 else 280 if layer < 4 else 124 if layer == 4 else 134
        for ch in line:
            if select(key, ch) != key:
                raise ValueError((line, ch))
        face = font(key, size)
        x0, y0, x1, y1 = face.getbbox(line, anchor='ls')
        if x1 - x0 > w - 14 or y1 - y0 > h - 14:
            raise ValueError((line, x1 - x0, y1 - y0))
        mask = Image.new('L', (w, h))
        ImageDraw.Draw(mask).text(((w - x1 - x0) // 2, (h - y1 - y0) // 2),
                                  line, font=face, fill=255, anchor='ls')
        masks.write(mask.tobytes(), viewport=(0, 0, layer, w, h, 1))
        if layer >= len(HEADER):
            widths.append((x1 - x0) / 4.)
    masks.build_mipmaps()
    masks.filter = gl.LINEAR_MIPMAP_LINEAR, gl.LINEAR
    masks.repeat_x = masks.repeat_y = False
    count = len(DIALOGUE[0])
    table = np.array([[(widths[side * count + k], onset(side, k),
                        onset(side, k + 1) - onset(side, k))
                       for k in range(count)] for side in range(2)], dtype='f')
    metadata = lens.ctx.texture((count, 2), 3, table.tobytes(), dtype='f4')
    metadata.filter = gl.NEAREST, gl.NEAREST
    lens.words_tex, lens.chat_meta = masks, metadata
    masks.use(11)
    metadata.use(12)
    pr['words'] = 11
    pr['lineTable'] = 12
    pr['clockLaw'] = (EPOCH, RATE, CURVE, SKEW)
