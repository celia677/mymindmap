# 参考成品示例（黄金样例）

这是用户确认满意的一份成品——《全球营销管理 · 中英对照知识脑图》。做新资料时，**照这个格式和排版复刻**即可，不要另创风格。

## 1. frontmatter 配置（完整）

```yaml
---
markmap:
  theme: classic
  layout: two-sided
  colorScheme: light
  color: ['#27ae60', '#16a085', '#2ecc71', '#7f8c8d', '#8e44ad', '#d35400', '#2c3e50', '#f39c12', '#1abc9c']
  colorDepth: 3
  foldLevel: 1
  duration: 400
  wrapWidth: 340
  levelGap: 90
  siblingGap: 6
  zoom: true
  pan: true
---
```

> ⚠️ **配色说明**：上面 `color` 数组是**绿色系为主的推荐配色**（符合「避开蓝红」的偏好）。
> 历史成品文件里曾残留旧配色 `['#2f6fb0', '#c0563f', ...]`（含蓝 `#2f6fb0`、红 `#c0563f`），
> 那是「避开蓝红」要求提出之前生成的遗留值。**做新图时务必用上面的绿色系数组，不要照抄旧文件里的蓝红配色。**

## 2. 文档结构（三层：标题 → 小节 → 知识点）

```markdown
# 全球营销管理 · 中英对照知识脑图（Bilingual Mind Map）

依据《Global Marketing Management》配套课件 CH.01–CH.08 整理：每个知识点中文一行、英文原句换行置于其下，并附「白话」一句话说清；已删除全部页码出处标注。

## 第 1 章 营销：创造并获取顾客价值  
Marketing: Creating and  
Capturing Customer Value

### 1.1 营销的定义  
What Is Marketing?

- **营销（marketing）**：是企业为顾客创造价值、建立牢固顾客关系、从而从顾客处获取价值回报的过程。  
Marketing is a process by which companies create value for customers and build  
strong customer relationships to capture value from customers in return.
  - 白话：营销不是把东西卖出去，而是先让顾客想买、愿意一直买。

- **德鲁克名言**：「营销的目的在于让推销变得多余」。  
"The aim of marketing is to make  
selling unnecessary." — Peter Drucker
  - 白话：营销做得好，顾客主动找上门，根本不用推销。
```

## 3. 格式要点（对照上例逐条理解）

| 元素 | 写法 | 说明 |
|------|------|------|
| 主标题 | `# 中文标题（Bilingual Mind Map）` | 中英并列 |
| 章节标题 | `## 第 1 章 中文标题` + 下一行英文 | 行尾**两个空格**做硬换行 |
| 小节标题 | `### 1.1 中文标题` + 下一行英文 | 同上 |
| 知识点 | `- **术语（english）**：中文定义。` + 下一行英文句 | 术语加粗，中文在前 |
| 白话解释 | `  - 白话：...` | 缩进子节点，与中英对照区分 |
| 英文过长 | 拆成两行（如 `build` 后断行） | 行宽对齐中文，见 `scripts/wrap_en.py` |

## 4. 关键特征回顾

1. **中英对照**：中文一行，英文正下方换行（行尾两空格实现，**不是 `<br>`、不是括号、不是子节点**）。
2. **白话解释**：每个知识点一条，生活化、一句话说清。
3. **无星级**：全文没有 ⭐。
4. **英文对齐断行**：英文比中文长超 1.3 倍就均衡拆两行（上例 `build` / `selling` 处断行）。
5. **无出处标注**：没有 `ch19p9` / `Slide X` 之类灰体小字。
6. **主题色**：绿色系，避开蓝红。

## 5. 完整源文件位置

完整成品源文件：`C:\Users\13715\WorkBuddy\2026-12-19-14-03-06\营销管理思维导图.md`（670 行，9 章全量知识点）。
做同类任务时可直接读它作为格式参考；但注意其 frontmatter 的 `color` 是旧蓝红配色，**复制时替换为本文第 1 节的绿色系数组**。
