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

这部音乐短片从图灵的论文出发，经过 AlphaGo 的第三十七手、Sora 的东京雨夜，来到小克替你写代码的终端。片尾，镜头穿过「正在思考」的光圈，沿着机柜和芯片一路下探。等镜头拉远，整座机房缩成一块晶体。成千上万块晶体拼出一个输入框，逐字打出图灵当年的提问。

这里收录了用 Python 和 GLSL 逐帧绘制这部短片的源代码与素材。全片共 15 节、16,581 帧，时长 4 分 36.35 秒。

## 在本机渲染一帧

可以先看晶体阵列的第 16136 帧。这一帧用 OpenGL 绘制，仓库已包含所需的模型代码和纹理，无需安装 Blender。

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
python mv.py frame 16136
```

预览图写入 `out/silicon_chronicles/previews/frame_16136.png`。换用帧号 `1286` 可以看到第三十七手，`16226` 是晶体拼成的输入框，`16528` 是图灵原文。片头的前 246 帧按 3840 × 2160 输出预览。

## 生成全片

[剪辑表](tools/render/plan.json) 将全片分成 69 卷。帧号从 0 开始，最后一帧是 16580。仓库包含工程与渲染所需的源素材，成片和分层底片需自行生成。

先按[第 10 节底片制作说明](tools/render/workshop/README.md)生成并取回底片。这一步需要通过 SSH 连接一台支持 Metal 的 Mac，配备 Blender 5.2 和 Swift 工具链。两种分辨率共用这批底片和同一条音轨。

### 1080p60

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

### 4K60 MOV

只看一帧 4K 预览，可直接执行 `python -m tools.render.render_4k frame 16136`。若要生成全片，请先备齐第 10 节底片，再执行以下命令。

```powershell
python -m tools.render.soundtrack
python -m tools.render.render_4k parallel --workers 2
python -m tools.render.render_4k mux
python -m tools.render.render_4k check
```

原生 3840 × 2160 分卷缓存在 `build/rolls_4k/`。显存不足时可用 `--workers 1`。合片输出 `out/silicon_chronicles/silicon_chronicles_lossless_4K60.mov`，视频为 H.264，音轨为 ALAC。校验会核对 16,581 帧的时间戳、83 个章节、片尾淡出和原始音轨采样。

如已生成 1080p60 MP4，可运行 `python -m tools.render.render_4k check-paper`，对照检查 01:15 和 01:31 附近纸张的亮度变化。重渲染单卷用卷号，例如 `python -m tools.render.render_4k roll 12`。

## 音乐与资料

配乐选用いとうかなこ演唱的《スカイクラッドの観測者》。[日中双语歌词](assets/audio/lyrics_ja_zh.lrc)与[节拍表](assets/audio/beats.json)沿用原曲时间轴。每帧画面对应 735 个 44.1 kHz 音频采样。

图灵原刊见[《Computing Machinery and Intelligence》](assets/turing.pdf)。其他研究资料见[图版索引](assets/edition/library/sources.json)和[资料出处](tools/render/proofs/sources.json)。片中[订单示例](tools/render/orders/)使用模拟数据。字体许可随[字体文件](assets/edition/)附带。音乐、影像、商标等第三方素材的权利归各自权利人。
