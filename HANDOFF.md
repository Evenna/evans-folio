# EVANS 作品集排版 — 交接文档

最后更新：2026-12-01 21:40　｜　维护：Hermes（profile: yiwen）

> 新对话第一句念这句就能接着干：
> **「读 /root/evans-folio/HANDOFF.md，接着做 Evans 作品集排版」**
>
> 已发布：**https://evenna.github.io/evans-folio/**（7 页横滑预览）
> PDF：**https://evenna.github.io/evans-folio/EVANS-folio-2026.pdf**
> 技能：`evans-folio-layout`（本 profile 技能库 creative/ 下，提到「Evans 作品集」会自动加载）

---

## 一、这是什么

张一文（清华美院信息艺术设计系 · 艺术与科技 · 2026 届，导师付志勇）毕设 **Evans（随身 AI 助手）** 的
**7 页 A4 横版作品集**。一张纯 HTML 文件 + 一套图片，`@page { size: A4 landscape }`，
浏览器里直接打印就是成品 PDF，不用 Indesign。

- 页面尺寸：297 × 210 mm（横版），边距 `pad` = 上 13 / 右 16 / 下 11 / 左 16 mm
- 底色 `#060606`，主文字 `#EDEBE8`，强调红 `#FF3A2E`，中文思源黑体 / 英文 Inter
- 风格：黑底、极简、无衬线小字、细分割线、红色作唯一强调色

### 七页结构（`index.html` 里按 `<!-- ==== NN 名字 ==== -->` 分块）

| # | 页面 | 内容 |
|---|------|------|
| 01 | 封面 | EVANS logo、简介、职责 01–04、标签、张一文+导师信息、右侧机身大图 |
| 02 | 项目概述 Overview | 问题、三维分析框架、设计目标 |
| 03 | 系统架构 Architecture | 七层认知架构、三层记忆、分寸感引擎、得体卸载 |
| 04 | 界面与思维可视化 Interface | 双屏界面、WebGL 三维链路截帧、思维链、深夜场景 |
| 05 | 硬件设计 Hardware | 外观、实物原型、结构图 |
| 06 | 九帧生活 · 十二个命题 Scenarios | 9 帧生活照片墙（sc1–9）、十二命题清单、八维人格条、四个数字 |
| 07 | 工程实现 Implementation | 技术栈、12 个体验场景、反思与后续 |

---

## 二、现在的状态：排版已完成，7 页全部填满，还没对外发布过

用 `measure.py` 实测（每页「最底部内容」到「版面下边距 199mm」的余量，越小越满）：

```
p1 bottom=210mm gapPad=-11mm  cover-right    封面（图铺满，正常）
p2 bottom=199mm gapPad=-0.0mm  tail          满
p3 bottom=199mm gapPad=-0.0mm  DIV           满
p4 bottom=199mm gapPad=-0.0mm  DIV           满
p5 bottom=199mm gapPad=-0.0mm  DIV           满
p6 bottom=199mm gapPad=-0.0mm  facts         满
p7 bottom=199mm gapPad=-0.0mm  closing       满
BROKEN: []   ERRORS: []
```

**本轮改完的事（排版重做的第二版）：**
1. 第 6 页整页重做，从「拼贴 + 8 张小卡」改成**九帧生活照片墙 + 十二命题清单 + 八维人格条 + 四个数字**。
   照片墙用 `evans-home/deck/assets/sc1–9.png`（真·生活场景实拍图，9 帧错落排列，宽高比例交错），
   已转成 `assets/sc1–9.jpg` 进仓库。
2. 第 4 页补上 **WebGL 三维链路**：从 `src/cot` 的 three.js 页面用 Playwright 等动画跑到 ~42 s 再截帧
   （`grab3d_full.py` → `frames3d_full/`），抠底、提亮、加粗线宽后输出 `assets/exp_chain3d.jpg`，
   放在第 4 页图片带第一位（原来那格是静态思维链图）。
3. 全部 7 页重新配平，`flow` 弹性铺满 + 间隙 3–5mm 均匀，每页贴到 199mm。
4. PDF 重导：15 MB（`exp_chain3d` 用 JPEG 而不是 PNG，省了 2.5 MB）。

---

## 三、文件地图（都在 `/root/evans-folio/`）

| 路径 | 作用 |
|------|------|
| `index.html` | **唯一源文件**。全部 HTML+CSS 内联，35 KB，改排版只改这一个文件 |
| `assets/` | 页面实际引用的 29 张图，已压成 2200px 宽 JPEG，共 3.8 MB |
| `assets-src/` | 原始 PNG（44 MB），**不进仓库**，重新压图时用 |
| `EVANS-folio-2026.pdf` | 当前成品 PDF（7 页） |
| `measure.py` | **排版体检脚本**：量每页内容底部到版面底边的余量、查图裂、查 JS 报错，并给 7 页截图到 `pv2/` |
| `makepdf.py` | HTML → PDF（Playwright，297×210mm，print background） |
| `pv2/` | 最近一次体检的 7 张 2x 截图（p1–p7.png） |
| `pv/`、`pv2/` | `pv2/` 是最近一次体检的 7 张 2x 截图；`pv/` 是 11-28 旧图，可忽略 |
| `src/` | **285 MB 素材源库**（论文、竞品调研、原项目代码、`me`/`cot` 等嵌套仓），只在本机，**不进仓库**，需要找原始素材时来这里翻 |

### 两条命令（都在 `/root/evans-folio` 下跑）

```bash
# 排版体检：打印每页底部余量 + 报错 + 重出 7 张截图
PLAYWRIGHT_BROWSERS_PATH=/root/.cache/ms-playwright python3 measure.py

# 重新导出 PDF
PLAYWRIGHT_BROWSERS_PATH=/root/.cache/ms-playwright python3 makepdf.py
```

**判断标准**：`gapPad` 在 0–7mm 之间算满；`BROKEN: []` 和 `ERRORS: []` 必须为空。
**不要**靠 `vision_analyze` 一次读全 7 张图去检查排版——那会把几十 MB 图片塞进一个请求，直接爆上下文
（上次就是这么把会话撑爆重置的）。先看 `measure.py` 的数字，只对**有问题的那一页**单独看图。

---

## 四、还剩什么

- [x] 已发布到 GitHub Pages，用户看过第 1 版；本版（照片墙 + 3D 链路）待她确认。
- [x] 第 6 页底部差 6.6mm → 版面容器加 `.flow`（纵向弹性铺满），现在到底。
- [x] 横向溢出 / 文字裁切体检：新增 `check_overflow.py`（量每页元素是否越出版心左右边、是否被 overflow 裁掉文字、是否超页面底边）。当前唯一提示是封面 `cover-right` 裁 5px，属故意出血，忽略。
- [x] 12 张场景卡是**黑底文字卡**（内容不到画面 3%），缩小就是黑块 → 已从第 6 页撤掉，只留名字清单；要用卡就单张放大到 ≥100mm 宽。
- [ ] 封面简介、第 2 页文案是否要再改（用户没提，别自己动）。
- [ ] 是否要并进作品集主仓（`Evenna/me`）或其他投递用途（PDF 投递 / 打印）。

---

## 五、坑（踩过的，别再踩）

1. **一次塞太多图进请求 → 上下文爆掉，会话会被系统重置。** 排版检查用 `measure.py` 的数字，看图只单页看。
2. `measure.py` 里 `.gapToPadBottom_mm` 为负 = 内容顶到了下边距之外，不一定是错（封面图铺满就是 -11mm）。
3. 图片压成 JPEG 后 `index.html` 里引用必须是 `assets/xxx.jpg`，**不要再改回 .png**（`assets/` 里已经没有 png 了）。
4. PDF 必须 `print_background=True` + `emulate_media("print")`，否则黑底会变白。
5. 用户要求：**改只改她点名的地方**，别顺手"优化"其他页；她说过好的设计原样保留。
6. 汇报口径：第一句「做完/没做完 + 链接」，大白话，不解释技术细节。

---

## 六、发布 / 仓库

- 本机目录：`/root/evans-folio/`（git 仓库，origin = `github.com/Evenna/evans-folio`）
- 预览：`https://evenna.github.io/evans-folio/`（GitHub Pages，main 分支根目录）
- 推送：`cd /root/evans-folio && HOME=/root git push origin main`
  （凭据在 `/root/.git-credentials`，**HOME 必须是 /root**，用 profile home 会报 could not read Username）
- 提交身份：`-c user.name=Evenna -c user.email=evenna@users.noreply.github.com`

## p5 手机端（2026-12-02 新增）

- 全 deck 从 7 页变 **8 页**：05 手机端是插在「界面与思维可视化」(04) 和「硬件设计」(06) 之间的**白纸图纸页**（`.page.paper`），其余 7 页仍黑底。
- 素材：`mobile_shots/` 里是 `shot_mobile.py` 截的 14 张真机界面（静态服 + MOCK 兜底，不需要起 FastAPI）；`prep_mobile.py` 提亮后写 `assets/m_*.jpg`。
- 版式：三块手机（各 52mm 宽）+ 编号注记 + 右栏（导语／六模块索引／关系图谱卡／数据概览）+ 底部刻度轴（01 佩戴端→02 云端→03 手机端→04 家属）。
- 页脚与 `.no` 全部按 8 页重编号，PDF 文件名 `EVANS-folio-2026.pdf`。
- 后续可加：GPT/gpt-image 手持手机品牌图（她提过，还没做）。


## p5 v2 重做（2026-12-02 晚，用户反馈"没参考我给的三张图"）
- 三张参考图的共同语言：**白纸+细网格**、**硬边不等大图片沿一条斜线阶梯排列**、**细虚线引出线**、**竖排中文标签**、**沿轴倾斜的 PHASE 编号**、**轴测线稿+尺寸标注**。原 p5 用的是圆角手机框+投影+横轴，属于 App 卡片语言，不算参考。
- 现在的 p5：`build_p5.py` 生成 `frag/page5_v2.html`（**别再手改 index.html 里的 p5，改脚本再重跑并 splice**）。
- 轴 = 一天的时间轴 06:00→22:00，`x(h) = 16 + (h-6)*(189/16)`，y = 192 − 0.297(x−16)；每小时短刻度、双小时长刻度+数字。
- 三块屏挂在 08:15 / 13:45 / 20:10 的节点上（= 早/午/夜三条叙事），宽 42/46/48mm，底边 = 轴 y − 4mm，靠 `loc()` 换算成 `.pstage` 局部坐标（`.pstage` 原点 = 版心 16/13mm，**内联 left/top 若写死绝对值会偏移 16/13mm**，已踩过）。
- 竖排标签放截图右侧 +6.2mm；第三块右边没空位，必须放左侧（否则压到右栏+轴测）。
- 时间文字放在**轴下方** +4.6mm，放上方会以 −16.6° 抬升撞到截图底边（红点会被深色屏吞掉）。
- 右下 `pmini`：手机 + 两张浮卡的小拼贴（参考图 3 的语言），shadow 要轻（rgba .15），否则像贴纸。
- 排版自检脚本：`/tmp/ov.py`（两两 bbox 相交检测，比肉眼/模型评审靠谱）+ `/tmp/m5c.py`（mm 定位表）。
