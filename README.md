# 100x Better · 妄想式优化

[![Agent Skills](https://img.shields.io/badge/Agent%20Skills-compatible-blue)](https://agentskills.io)

一个跨 AI 客户端通用的 **Agent Skill**：把"优化一下"这类渐进改良请求，升级成终点狂妄、验收具体、质量守底的高倍数优化。

核心信条：**你的期望值就是 AI 的天花板——别拿人类打工的经验给它封顶。**

> 灵感来源：非马log《一段马斯克都在转发的提示词：让AI快100倍》（2026-11-30），源自 xAI Grok Bot 负责人 Lauren Tan（土豆姐）的帖子。原帖四条：快 100 倍 / 删一半代码不破坏功能 / 每个 bug 变测试 / 找出隐式设计假设并证明或推翻。

## 五条铁律

| # | 铁律 | 含义 |
|---|---|---|
| 1 | 终点狂妄 | 先描述完整最终状态，不要缩水 v1 |
| 2 | 验收具体 | 每条狂想配一个可测数字 |
| 3 | 先质疑方案 | 明明有扶梯，别爬楼梯 |
| 4 | 质量守底 | 不破坏功能、不丢数据 |
| 5 | 成本有数 | 按量计费先小范围验证 |

覆盖场景：写代码 / 做设计 / 写内容 / 做自媒体 / 做视频 / 日常工作 / 数据分析。

## 安装

本 Skill 遵循开放的 [Agent Skills 规范](https://agentskills.io/specification)：一个含 `SKILL.md` 的目录，frontmatter 仅需 `name` + `description`。将本仓库的 `100x-better/` 目录整体放到客户端的 skills 目录即可。

- **Claude Code / Claude**：常见约定为放到 `~/.claude/skills/`（个人）或项目的 `.claude/skills/`。
- **Cursor、GitHub Copilot、Gemini CLI、ChatGPT & Codex、VS Code、Roo Code、OpenCode、Kiro 等**：均被官方列为支持 Agent Skills 的客户端；**具体加载路径请以各客户端最新文档为准**（不同版本可能不同，此处不臆造）。
- **WorkBuddy**：放到 `~/.workbuddy/skills/`。

> 该格式由 Anthropic 发起并开放为标准，被上述众多客户端采用。完整支持列表见 <https://agentskills.io/>。

## 用法

装好后，用自然语言即可触发（无需记命令）：

- "用 100x-better 优化 [对象]"
- "帮我把 [流程] 快 100 倍"
- "给我一个妄想式优化提示词"

直接说清数字效果最好："每周 2 小时 → 1 分钟自动跑"。只说"优化一下"会默认目标 10 倍。

它会自动走四步：锁定基线与倍数 → 扶梯检查（先质疑方案）→ 套用妄想提示词模板 → 交一张"现状 / 目标 / 怎么测"对照表。

## 目录结构

```
100x-better/
├── SKILL.md   # Skill 本体（元数据 + 完整指令）
├── README.md  # 本说明
└── LICENSE    # MIT
```

## License

MIT © 2026 Lohaslee
