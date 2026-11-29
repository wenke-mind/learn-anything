<div align="center">
  <img src="assets/banner.png" alt="learn-anything" width="100%">
</div>

<h1 align="center">learn-anything</h1>

<p align="center">
  <b>把任何陌生领域，学到「能讲、能用、能带走」。</b><br>
  <sub>一个 8 站的 Skill：先画知识地形图，再建直觉、摸机制、串因果、落回人话，<br>最后做一次费曼检验，并亲手挑下一扇门。</sub>
</p>

<p align="center">
  <a href="#快速开始"><b>快速开始</b></a> ·
  <a href="#八站">八站</a> ·
  <a href="#一次真实运行">实例</a> ·
  <a href="#和原文五步的差别">和原文五步的差别</a> ·
  <a href="#目录结构">结构</a> ·
  <a href="#设计取舍">设计取舍</a>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/stations-8-58c4dd?style=flat-square" alt="8 stations">
  <img src="https://img.shields.io/badge/artifacts-4%20HTML-f4d345?style=flat-square" alt="4 artifacts">
  <img src="https://img.shields.io/badge/dependencies-0-4ec9a5?style=flat-square" alt="0 dependencies">
  <img src="https://img.shields.io/badge/agent-DSH%20%C2%B7%20Claude%20%C2%B7%20any-b39dfb?style=flat-square" alt="agent agnostic">
  <img src="https://img.shields.io/badge/license-MIT-8b9aa6?style=flat-square" alt="MIT">
</p>

---

## 它解决什么问题

你收藏了 17 篇「X 入门指南」，真到要用那天，还是打不开局面。不是资料不够，是三个卡点：

| 卡点 | 症状 | 这一站的补丁 |
|---|---|---|
| **提不出问题** | “我对 X 完全没概念”——连不懂什么都不知道 | 第 1 站：知识树 → 问题银行 |
| **说不太出来** | 看着都懂，一合上书就哑 | 第 3 站：亲手拨一次；第 6 站：三道题 |
| **三天就忘** | 当时懂了，回头全散，文件也找不着 | 第 7 站：复习排期 + 一扇门 |

<p align="center">
  <img src="assets/demo.gif" alt="八站产物演示：知识地图 / 动画 / 小游戏 / 时间线 / 记忆宫殿" width="100%">
</p>

> 上面循环播放的五个页面，不是设计稿，是这套流程真实跑出来的产物——全部单文件、零外链、离线可开。

---

## 快速开始

```bash
git clone https://github.com/<you>/learn-anything.git
cp -R learn-anything ~/.dsh/skills/
```

然后新开一个对话，说一句「**我想搞懂 X**」。

Skill 会先问你三件事（拿来干什么 / 什么底子 / 给多少时间），再按 S / M / L 三条路线裁剪——20 分钟只跑 4 站，愿意分几次跑完才走全八站。

> 没装 DSH？`SKILL.md` 是纯 Markdown，任何能读文件的 Agent 都能用；把 `SKILL.md` 连同 `references/` 一起丢给模型即可。

---

## 八站

| # | 站 | 你要解决的事 | 产物 | 过关动作（必须自己说） |
|:-:|---|---|---|---|
| 0 | **立项** Anchor | 我为什么来，逛到哪儿算够 | `00-brief.md` | 一句“学完我要能____” |
| 1 | **地形** Terrain | 这城分几区、有哪些部件、我站在哪 | `01-map.html` `01-glossary.md` | 说出 3 个概念和先后 |
| 2 | **直觉** Intuition | 先看清轮廓（25%） | `02-intuition.html` | 用一句类比讲给外行 |
| 3 | **机制** Mechanism | 走进街区亲手拨开关（50%） | `03-mechanism.html` | 押一个结果并给理由 |
| 4 | **因果** Causality | 这城怎么长成今天这样（75%） | `04-causal.html` | 回答“没有 A 会不会有 B” |
| 5 | **人话** Plain | 用本地话写一份值不值得来的攻略（100%） | `05-notes.md` | 30 秒口头版 + 一条现实结论 |
| 6 | **检验** Test | 关掉导航自己走一遍 | `06-test.md` | 预测 / 反例 / 迁移答对 ≥ 2 |
| 7 | **固化·出发** Expand | 把路线画进脑子，再挑下一座城 | `07-palace.html` | 报 1 扇门 + 说出复习日 |

第 2–5 站是原文的「四步降维法」；**0、1、6、7 是补上的**，理由见 [和原文五步的差别](#和原文五步的差别)。

---

## 一次真实运行

[`examples/js-reverse/`](examples/js-reverse/) 是一次完整走到尾的实例：**爬虫 JS 逆向**。

- 议题本身会过期，流程不会——这正是选它做演示的原因。
- 五个 HTML 都能双击直接交互，不是截图。
- 第 6 站的检验只拿了 **2.6 / 4，没过关**，被打回第 3 站重做。失败记录是刻意留的。

| 产物 | 打开看什么 |
|---|---|
| [`01-map.html`](examples/js-reverse/01-map.html) | 13 节点知识树，点节点出六格，可切「只看最短路径」 |
| [`02-intuition.html`](examples/js-reverse/02-intuition.html) | 45 秒 5 幕动画：一个 sign 参数的一生 |
| [`03-mechanism.html`](examples/js-reverse/03-mechanism.html) | 三关小游戏：雪崩 / 找那一层 / 补环境 |
| [`04-causal.html`](examples/js-reverse/04-causal.html) | 2015→2026 时间线，带一个分叉点和可信度标注 |
| [`07-palace.html`](examples/js-reverse/07-palace.html) | 四间房 + 三扇门，含可复用的提示词 |

---

## 和原文五步的差别

原文（[用 5 个提示词快速读懂陌生领域](https://aihot.news/items/kdrfbyltcdbsi7rix7s8tvb7p)）是一条**输出驱动**的流水线：动画 → 小游戏 → 流程图 → 人话笔记 → 记忆宫殿。它假设你已经知道自己不懂什么、该问什么。

零基础的人做不到这一点。所以补了三站，改写了一步：

| 原文 | 这里 | 性质 |
|---|---|---|
| — | **第 0 站 立项**：先写“不学什么” | 新增 |
| — | **第 1 站 地形**：第一性原理拆知识树 → 问题银行 | **新增，地基** |
| ① 3B1B 动画 | 第 2 站 直觉 | 保留 + 加约束 |
| ② ELI5 小游戏 | 第 3 站 机制 | 保留 + 加约束 |
| ③ 可动 SVG 流程图 | 第 4 站 因果 | 保留 + 加约束 |
| ④ ASD-STE100 笔记 | 第 5 站 人话 | 保留 + 加约束 |
| — | **第 6 站 检验**：预测 / 反例 / 迁移 | 新增 |
| ⑤ 记忆宫殿 | 第 7 站 固化·出发 | **扩写**：从“存起来”到“记得住 + 有下一站” |

三处改写，比新增还重要：

1. **每件产物认领一个 Q#**。问题银行 Q1–Q6 由地图生产，后面四件产物各自标注“我回答哪个 Q”——否则就是四个各说各话的漂亮网页。
2. **加了一层事实审计**。可信度五级（共识 / 主流假说 / 有争议 / 边缘主张 / 未核实）+ 主张台账 + 最强反方演练。AI 生成的东西一旦做成动画，说服力会翻倍，这是唯一能拦住它的东西。
3. **第五步从“归档”改成“复习 + 出发”**。记忆宫殿只是存起来，不等于想得起来。所以配了 D1/D3/D7/D30 排期和一句恢复协议：用户回来说“继续”，先问“上次那个 X 你还记得吗”，答不上就退一站重讲。

---

## 目录结构

```text
learn-anything/
├── SKILL.md                      # 主流程：八站、三原则、状态机、恢复协议
├── references/
│   ├── routing.md                # 按时间/问题类型裁剪路线（S / M / L）
│   ├── concept-tree.md           # 第 1 站方法：七步造树、自查 6 条、反模式
│   ├── prompts.md                # 八站提示词模板（带输出规格 + 验收）
│   ├── artifacts.md              # HTML / 笔记规格与机检
│   ├── truth-audit.md            # 可信度分级、主张台账、幻觉高发区
│   ├── verification.md           # 三类题、0–4 级判分、错题回填
│   ├── retention-expansion.md    # 记忆宫殿、间隔复习、三扇门
│   └── worked-example.md         # 两个跑完的实例
├── assets/
│   ├── banner.png
│   ├── demo.gif
│   └── artifact-shell.html       # 产物骨架：两套配色、面包屑、无障碍
├── scripts/lint_artifact.py      # 产物机检
└── examples/js-reverse/          # 一次完整运行
```

**产物机检**（每个生成的 HTML 都该过一遍）：

```bash
python3 scripts/lint_artifact.py examples/js-reverse/*.html
```

检查项：自动加载型外部请求、未替换的缺口占位符、体积、`lang` / `viewport` / `title`、无障碍与 `prefers-reduced-motion`。

---

## 设计取舍

这套东西不轻，边界说清楚比吹嘘有用。

- **它很重。** 全跑一遍要几小时。所以有 `routing.md` 的裁剪表：20 分钟走 4 站，1–2 小时走 6 站。唯一不许删的是知识树，最低配也要给 10 行文字版。
- **树会歪，而且歪得很自信。** 所以强制拿 2–3 份真实的课程大纲去校准，缺的补、多的标问号。省掉这步，你会得到一棵漂亮但错的树。
- **它防不了幻觉，只能拦住一部分。** 断言必须标级别，无出处标 `[未核实]`，不许用“研究表明”糊过去。
- **它不适合什么。** 只要一个事实答案的，直接答；纯执行任务，别套流程；已经很熟的领域，这套会显得啰嗦。

---

## 致谢

方法原型来自 **卡尔的AI沃茨**：[用 5 个提示词快速读懂陌生领域](https://aihot.news/items/kdrfbyltcdbsi7rix7s8tvb7p)。本仓库在它前面补了知识地形与立项，在后面补了检验与复习，并把五个提示词做成了可执行的流程。

## License

[MIT](LICENSE)
