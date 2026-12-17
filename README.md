# 100x Better · 妄想式优化

[![Agent Skills](https://img.shields.io/badge/Agent%20Skills-compatible-blue)](https://agentskills.io)

一个跨 AI 客户端通用的 Agent Skill。它把"优化一下"这种没头没尾的请求，变成一个目标明确、结果能测的高倍数优化任务。

核心信条：**你觉得 AI 能做到什么程度，它就做到什么程度。** 拿人的经验给它划上限，它就老老实实待在那条线里。

> 灵感来自非马log《一段马斯克都在转发的提示词：让AI快100倍》（2026-11-30）。源头是 xAI Grok Bot 负责人 Lauren Tan（土豆姐）的帖子，原始四条：快 100 倍、删一半代码还不坏功能、每个 bug 变成自动化测试、找出所有隐式设计假设逐个验证。

## 六条铁律

| # | 铁律 | 具体做法 |
|---|---|---|
| 1 | 终点往大了定 | 先写出你真正想要的最终状态，别上来就给自己留个缩水版 |
| 2 | 验收写清楚 | 每条目标配一个能测的数字，"更快""更好"这种不算 |
| 3 | 先质疑方案 | 旁边有扶梯就别爬楼梯，有更简单的做法就换掉 |
| 4 | 别把东西做坏 | 功能、数据、体验，优化完都得还在 |
| 5 | 算清楚成本 | 按量付费的 API，先小范围试过再看账单 |
| 6 | 标准拉满 | 别将就中庸方案，也别闭门造车。动手前联网搜顶级、优质且适合的公开参考，标明来源；再把可用性、视觉质感、交互细节、性能、可维护性、创新性六个维度逐一审视，持续迭代到没有明显短板 |

覆盖写代码、做设计、写内容、做自媒体、做视频、日常工作、数据分析七个场景。

## 安装

这个 Skill 用的是开放的 Agent Skills 格式：一个装着 `SKILL.md` 的文件夹，frontmatter 里 `name` 和 `description` 两个字段就够。把仓库里的 `100x-better/` 整个文件夹放进客户端的 skills 目录就行。

- **Claude Code / Claude**：常见位置是 `~/.claude/skills/`（个人）或项目的 `.claude/skills/`。
- **Cursor、GitHub Copilot、Gemini CLI、ChatGPT & Codex、VS Code、Roo Code、OpenCode、Kiro 等**：官方都列进了支持名单。各自的加载路径不一样，也可能跟着版本变，以它们最新的文档为准。
- **WorkBuddy**：放到 `~/.workbuddy/skills/`。

这个格式最早由 Anthropic 提出，后来开放成标准，上面那些客户端都在用。完整名单见 <https://agentskills.io/>。

## 用法

装好之后直接说话，不用记命令：

- "用 100x-better 优化 [对象]"
- "帮我把 [流程] 快 100 倍"
- "给我一个妄想式优化提示词"

最好把数字说清楚，比如"每周 2 小时变成 1 分钟自动跑"。只说"优化一下"，它会按 10 倍处理。

它先弄清现状和目标倍数，再看这个方案该不该做，然后套用提示词模板，最后给你一张对照表，写清现状、目标、测法。

## 目录结构

```
100x-better/
├── SKILL.md          # Skill 本体（元数据 + 完整指令）
├── scripts/
│   └── verify.py     # 验伪器：喂对照表，机器判定 PASS/FAIL
├── README.md         # 本说明
└── LICENSE           # MIT
```

v2.0 起，验伪不再靠自觉：把对照表写成 `claims.json`，跑 `python3 scripts/verify.py claims.json`，测法模糊、方向偷换、没跑回归、没有反面证据——任一项都会让整体 FAIL。格式见脚本顶部注释。

## License

MIT © 2026 Lohaslee
