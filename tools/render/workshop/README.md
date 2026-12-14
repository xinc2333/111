# 第 09、10 节的镜头与底片

[合成相机](camera.py) 负责纸面、手办、窗景和桌面界面。第 10 节需要预先生成底片。请先安装工程根目录的 Python 依赖，在根目录用 PowerShell 依次执行下列命令。

## 生成场景和领口遮罩

本机需要 OpenGL 4.3。脚本依次生成基础场景、近景、手部、衣料、袖山过渡和窗光，检查动作与网格配准，然后将 145 帧双通道领口遮罩打包到 `assets/edition/window/collar.npz`。

```powershell
python -m tools.render.workshop.prepare
python -m tools.render.workshop.tailor
python -m tools.render.workshop.weave
python -m tools.render.workshop.herringbone
python -m tools.render.workshop.selvedge
python -m tools.render.workshop.registration
python -m tools.render.workshop.registration --selvedge
python -m tools.render.workshop.sunset
python -m tools.render.workshop.bake_collar
```

## 渲染并取回底片

本机需能使用 `ssh` 和 `scp`。将示例中的 `render-mac` 换成自己的 SSH 主机别名。渲染机需要支持 Metal 的 Mac、安装在“应用程序”目录的 Blender 5.2 和可执行 `swiftc` 的 Swift 工具链。

```powershell
$env:RENDER_HOST = 'render-mac'
python -u -m tools.render.workshop.ten_dispatch --upload --run --fetch --check
python -u -m tools.render.workshop.vapor_dispatch --run --fetch --check
```

渲染机在 `~/silicon-chronicles/workshop` 中按帧续算。中断后可重新执行对应命令。更改场景、贴图或着色器后，请将 [ten_dispatch.py](ten_dispatch.py) 中的 `REMOTE` 指向新的空目录，避免复用已有帧。

| 底片 | 帧号（从零计，含首尾） | 张数 | 本地目录 |
| --- | --- | ---: | --- |
| 环境光 | 9635–9653 | 19 | `assets/edition/chair` |
| 前景 | 9599–9773，六层局部重叠 | 196 | `assets/edition/window` |
| 体积云 | 9599–9773 | 175 | `assets/edition/window/vapor` |

每张 PNG 为 2560 × 1440、RGBA16。脚本校验 SHA-256、帧号和像素格式，清单保存在 `build/rolls/workshop/window`。保留底片和清单后，可仅用 `--check` 在本机复查。全部通过后，按[工程说明](../../../README.md)合片。

第 9773 帧作为照片进入[办公界面](office.py)。消息和月报使用演示数据。[飞书开放平台图标](https://lf-package-cn.feishucdn.com/obj/feishu-static/lark/open/website/favicon-logo.svg)栅格化为 512 × 512 像素的 `assets/edition/window/feishu.png`。
