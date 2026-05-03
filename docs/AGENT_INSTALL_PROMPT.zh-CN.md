# Agent 安装提示词

把下面这段复制给可以读取 GitHub 仓库的 agent。

```text
你要安装或模拟读取这套期刊调研 agent plugins：
https://github.com/kkunkunya/journal-research-agent-plugins

目标：
用于论文写作前的 P0 期刊定位。不要把它当成普通文献综述工具。

先读：
1. README.zh-CN.md
2. docs/API_KEYS_AND_LOCAL_CONFIG.zh-CN.md
3. docs/AGENT_CRAWLER_GUIDE.zh-CN.md

路由：
- 中文期刊任务：读 plugins/journal-research-cn/README.md，再读 plugins/journal-research-cn/skills/cn-orchestrator/SKILL.md。
- 英文 / SCI 期刊任务：读 plugins/journal-research-en/README.md，再读 plugins/journal-research-en/skills/journal-research-orchestrator/SKILL.md。
- 中英文混合任务：CN 与 EN 分成两条 lane 执行，只在最终决策矩阵合并。

安全：
客户自己在本地配置 API key。不要索要或打印 live key 值。如果必需 key 缺失，报告 blocked 或降级模式。

输出：
返回 2 主投 + 2 备投 + 1 不建议的决策矩阵，包含来源证据、不确定性和后续核验项。
```

