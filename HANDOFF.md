# EVANS 作品集排版 — 交接文档

最后更新：2026-12-01 18:15　｜　维护：Hermes（profile: yiwen）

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
| 04 | 界面与思维可视化 Interface | 双屏界面、思维链可视化（3 张 4K 界面图） |
| 05 | 硬件设计 Hardware | 外观、实物原型、结构图 |
| 06 | 场景矩阵与展演装置 Scenarios | 12 张场景卡、3 张场景照片、8 维人格向量条、五步装置动线 |
| 07 | 工程实现 Implementation | 技术栈、12 个体验场景、反思与后续 |

---

## 二、现在的状态：排版已完成，7 页全部填满，还没对外发布过

用 `measure.py` 实测（每页「最底部内容」到「版面下边距 199mm」的余量，越小越满）：

```
p1 bottom=210mm gapPad=-11mm  cover-right     封面（图铺满，正常）
p2 bottom=199mm gapPad=-0.0mm  tail           满
p3 bottom=199mm gapPad=-0.0mm  DIV            满
p4 bottom=199mm gapPad=-0.0mm  DIV            满
p5 bottom=195.9mm gapPad=3.1mm DIV            基本满
p6 bottom=199mm gapPad=-0.0mm  steps          满（已加 .flow）
p7 bottom=199mm gapPad=-0.0mm  tail           满
BROKEN: []   ERRORS: []
```

**本轮（上一次对话）改完的四件事：**
1. 第 2、6、7 页下半屏大片空白 → 版面容器加 `.flow` 类（纵向弹性铺满），三页现在到底。
2. 第 6 页 12 张场景卡文字太小 → 放大字重/字号，现在 2 倍图下可读。
3. 封面简介压到右侧机身图 → 左栏宽度收到 52%，图片从 52% 起，不再重叠。
4. 场景数量前后不一致（15 / 16）→ 全站统一为 **15 个体验场景 / 12 张场景卡**（12 卡是精选，15 是全集，两处措辞已分开写清）。

**PDF 已导出**：`EVANS-folio-2026.pdf`（4.4 MB，7 页，A4 横版，由 HTML 打印生成）。
根目录那个旧的 `EVANS-folio.pdf`（36 MB，11-28 的版本）是**历史稿，已作废**。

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

- [ ] **拿给用户看过没有**：本轮四项修完后还没发过链接，用户还没确认这版可以定稿。
- [x] 第 6 页底部差 6.6mm → 版面容器加 `.flow`（纵向弹性铺满），现在到底。
- [x] 横向溢出 / 文字裁切体检：新增 `check_overflow.py`（量每页元素是否越出版心左右边、是否被 overflow 裁掉文字、是否超页面底边）。当前唯一提示是封面 `cover-right` 裁 5px，属故意出血，忽略。
- [ ] 第 6 页 12 张场景卡缩略图偏黑，若嫌看不清可换更亮的截图。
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