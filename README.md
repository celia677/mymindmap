![Uploading mindmap-demo.gif…]()
# mymindmap · 中英对照思维导图生成 Skill

**Bilingual Mind Map Generator — 把课件/笔记/教材一键变成可交互的「中英对照 + 白话解释」思维导图，并部署成可分享的在线链接。**

---

## 这是什么？ / What is this?

一个沉淀了多轮个性化排版偏好的 **WorkBuddy Skill**，输入一份学习资料（PPT / Word / PDF / 图片 / 文本），它就能自动整理成一份**中英对照 + 一句白话解释**的可交互思维导图（基于 markmap），并部署成任何人点开就能看的在线链接。

A WorkBuddy skill that turns study materials (PPT / Word / PDF / images / text) into an interactive **bilingual (Chinese + English) mind map with plain-language explanations**, built on markmap, and deployed as a shareable online link.

## 效果演示 / Demo

下面是成品《全球营销管理 · 中英对照知识脑图》的逐章展开动画：

![思维导图展开动画](mindmap-demo.gif)

> 在线成品链接（Live demo）：`https://marketing-mindmap-15201.app.workbuddy.host/?sharecode=ZHX4I2KVBG`

## 核心特性 / Features

- **中英对照**：每个知识点「中文一行 + 英文一行」，英文放在中文正下方换行。
  Bilingual: each knowledge point is one Chinese line + one English line right below it.
- **一句白话解释**：每个知识点下方挂一句通俗解释，一看就懂。
  Plain-language: a one-sentence plain explanation under every point.
- **可交互**：支持缩放、拖拽、折叠/展开，附带「▶ 播放展开动画」按钮，逐章自动展开。
  Interactive: zoom, pan, fold/unfold, plus a "play unfolding animation" button.
- **自动英文对齐断行**：英文过长时自动拆成两行，宽度对齐中文行。
  Auto line-wrapping for long English to match the Chinese line width.
- **在线分享**：最终交付一个可直接打开的网址，不是本地文件。
  Delivered as a shareable URL, not a local file.

## 排版偏好 / Design Preferences

这套偏好是用户多轮确认后的最终口径，Skill 会**默认遵守**：

| 偏好 | 说明 |
|------|------|
| 中英对照格式 | 英文在中文**正下方**（非同行、非括号、非子节点） |
| 白话解释 | 每个知识点一条，生活化、一句话说清 |
| 不要星级 | 完全不用 ⭐ 重要度标记 |
| 英文对齐断行 | 英文超中文 1.3 倍宽度时均衡拆两行 |
| 主题配色 | 绿色系为主，避开蓝、红 |
| 删除出处标注 | 去掉 `ch19p9` / `Slide X` 等页码小字 |
| 布局选择 | 开工前先问用户：竖列 or 左右分列 |
| 纯中文资料 | 资料本身是纯中文时，只输出中文（不硬造英文） |

## 文件结构 / File Structure

```
mymindmap/
├── SKILL.md                        # Skill 主文件（核心工作流 + 排版偏好）
├── scripts/
│   ├── convert_ppt.py              # 老式 .ppt → .pptx + 逐页导出 PNG（WPS COM）
│   └── wrap_en.py                  # 英文对齐断行脚本
└── references/
    ├── golden-example.md           # 黄金样例（成品格式参考）
    ├── play-button.md              # 播放展开动画按钮注入实现
    └── ppt-convert.md              # 老式 ppt 转换说明
```

## 安装 / Installation

1. 把整个 `mymindmap` 文件夹放到 WorkBuddy 的用户技能目录：
   `C:\Users\<你的用户名>\.workbuddy\skills\mymindmap\`
2. 重启或刷新 WorkBuddy，Skill 即生效。
3. 之后对 WorkBuddy 说「把这个资料做成中英对照思维导图」即可触发。

## 使用 / Usage

直接对 WorkBuddy 说：

- 「把这份 PPT 做成中英对照思维导图」
- 「整理成脑图并给一个能直接打开的链接」
- 「按我上次那套排版要求做脑图」

Skill 会先问你布局（竖列 / 左右分列），再自动完成提取、整理、生成、部署全流程。

## 环境依赖 / Dependencies

- **markmap**（`@markmap/cli` v1.1.2，Node ≥ 22）—— 生成交互式思维导图
- **markitdown**（Python）—— 提取 .pptx/.docx 等文本
- **WPS Office + pywin32** —— 老式 `.ppt` 需先转 `.pptx`（可选，仅处理 `.ppt` 时需要）

## License

MIT
