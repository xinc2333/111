<h1 align="center">小克小克，我们的未来会变成什么样......</h1>

<p align="center">
  <a href="https://www.bilibili.com/video/BV16fUFzkEpe/"><img src="assets/gallery/cover.jpg" alt="小克坐在纸船里，钳尖托着一颗星。头顶的琥珀色光圈旁写着「正在思考」。点击观看正片。"></a>
</p>

<p align="center">
  <a href="https://www.bilibili.com/video/BV16fUFzkEpe/"><strong>▶ 在 B 站观看正片</strong></a>　·　04:36　·　60 fps
</p>

1950 年，图灵在《Mind》上问过一句话。

> 机器能思考吗？

七十多年后，两个匿名对话框里同时跳出一句问候。

> 你好，忙完这一天了吗？

一边在煮面，给自己卧了个荷包蛋。另一边从冰箱里翻出半袋馄饨，是外婆上周包的。聊到这里，你还分得清谁是机器吗？

这部音乐短片从图灵的论文出发，经过 AlphaGo 的第三十七手、Sora 的东京雨夜，来到小克替你写代码的终端。最后，镜头穿过「正在思考」的光圈。橙色的雾里，一座为这句问候供电的城市亮了起来。

这里收录了用 Python 和 GLSL 逐帧绘制这部短片的源代码与素材。全片共 15 节、16,581 帧，时长 4 分 36.35 秒。

## 片中六帧

| ![放大镜下的《Mind》原刊，镜片正对着 Can machines think?](assets/gallery/mind.jpg) | ![棋盘上，一圈琥珀色的光标出 AlphaGo 刚落下的黑子](assets/gallery/move_37.jpg) |
| :---: | :---: |
| 纸上的问号　`F00158` | 第三十七手　`F01286` |
| ![Sora 生成的东京雨夜在一段弯曲的胶片上展开](assets/gallery/film.jpg) | ![Claude Code 的订单汇总测试通过，小克举起双钳](assets/gallery/clawd.jpg) |
| 胶片里的东京雨夜　`F04699` | 小克的月末账单　`F07590` |
| ![Genie 4 的海上柱廊，夕阳从拱门间照进来](assets/gallery/coast.jpg) | ![A 和 B 收到同一句问候，一个刚淋了雨，一个刚关上电脑](assets/gallery/dialogue.jpg) |
| 走进海上的柱廊　`F11788` | 同一句问候，两种回答　`F14514` |

## 终章 · 一句问候背后的城市

![橙色雾海中的阶梯巨城，冷却塔和输电线从近处延伸到群山之间](assets/gallery/city.jpg)

`F16048`　冷却塔升起白雾，输电线一直延伸到山脚。

## 在本机渲染一帧

从上面这张城市全景开始。网格、地形和纹理都在仓库里，渲染这一帧无需 Blender。

- Windows x64、Python 3.12，以及支持 OpenGL 4.3 的显卡和驱动。
- 将 FFmpeg 和 ffprobe 加入 `PATH`。全片制作需要支持 libx264、AAC、ALAC 及 rubberband 滤镜的 FFmpeg。
- 确认 `C:\Windows\Fonts\` 下有 `NotoSansSC-VF.ttf` 和 `NotoSerifSC-VF.ttf`。

在 PowerShell 中执行以下命令。

```powershell
git clone https://github.com/xinc2333/Silicon-Chronicles.git
Set-Location Silicon-Chronicles
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python mv.py list
python mv.py frame 16048
```

预览图写入 `out/silicon_chronicles/previews/frame_16048.png`。想看其他镜头，把 `16048` 换成上表中的帧号即可。例如，运行 `python mv.py frame 1286` 可以看到第三十七手。片头的前 246 帧按 3840 × 2160 输出预览。

## 生成全片

[剪辑表](tools/render/plan.json) 将全片分成 69 卷。帧号从 0 开始，最后一帧是 16580。仓库包含工程与渲染所需的源素材，成片和分层底片需自行生成。

先按[第 10 节底片制作说明](tools/render/workshop/README.md)生成并取回底片。这一步需要通过 SSH 连接一台支持 Metal 的 Mac，配备 Blender 5.2 和 Swift 工具链。完成后回到工程根目录，生成音轨并渲染全片。

```powershell
python -m tools.render.soundtrack
python mv.py full
```

`full` 会复用 `build/rolls/` 中已有的完整分卷，补齐缺失分卷后合片并校验。两个文件均输出到 `out/silicon_chronicles/`，共用同一条 H.264 视频流。

| 文件 | 音轨 |
| --- | --- |
| `silicon_chronicles_1080p60.mp4` | AAC |
| `silicon_chronicles_lossless_1080p60.mov` | ALAC 无损音轨 |

修改镜头后，用 `python mv.py roll 16048` 重渲染指定帧所在的一卷。备齐全部分卷后，依次运行 `python mv.py mux` 和 `python mv.py check` 合片并校验。

## 音乐与资料

配乐选用いとうかなこ演唱的《スカイクラッドの観測者》。[日中双语歌词](assets/audio/lyrics_ja_zh.lrc)与[节拍表](assets/audio/beats.json)沿用原曲时间轴。每帧画面对应 735 个 44.1 kHz 音频采样。

图灵原刊见[《Computing Machinery and Intelligence》](assets/turing.pdf)。其他研究资料见[图版索引](assets/edition/library/sources.json)和[资料出处](tools/render/proofs/sources.json)。片中[订单示例](tools/render/orders/)使用模拟数据。字体许可随[字体文件](assets/edition/)附带。音乐、影像、商标等第三方素材的权利归各自权利人。
