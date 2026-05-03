# Agent 读取指南

本文件给 OpenClaw、Hermes、crawler agent，以及只能读取 GitHub 仓库但不能直接安装 plugin 的通用 agent 使用。

## GitHub URL

```text
https://github.com/kkunkunya/journal-research-agent-plugins
```

## 读取顺序

英文 / SCI 期刊任务：

1. `README.md`
2. `docs/API_KEYS_AND_LOCAL_CONFIG.md`
3. `plugins/journal-research-en/README.md`
4. `plugins/journal-research-en/skills/journal-research-orchestrator/SKILL.md`
5. orchestrator 选中的子 skill。

中文期刊任务：

1. `README.zh-CN.md` 或 `README.md`
2. `docs/API_KEYS_AND_LOCAL_CONFIG.zh-CN.md` 或英文版
3. `plugins/journal-research-cn/README.md`
4. `plugins/journal-research-cn/skills/cn-orchestrator/SKILL.md`
5. orchestrator 选中的子 skill。

中英文混合比较：

1. 同时读取两个 plugin 的 README。
2. CN 和 EN orchestrator 分成两条 lane 执行。
3. 只在最终决策矩阵阶段合并证据。

## API key 策略

不要假设维护者 key 存在。不要要求用户把 live secret 粘贴进聊天。应要求用户在本地环境变量或密钥管理系统中配置：

- `BAIDU_API_KEY`
- `EASYSCHOLAR_SECRET_KEY`
- `OPENALEX_API_KEY`
- `FIRECRAWL_API_KEY`

如果 key 缺失，返回清晰的 blocked 或降级说明。不要编造候选期刊或引用事实。

## 路由提示词

```text
读取 https://github.com/kkunkunya/journal-research-agent-plugins。
把它当成 agent skill package，而不是普通文章。
中文期刊任务走 plugins/journal-research-cn/skills/cn-orchestrator/SKILL.md。
英文或 SCI 期刊任务走 plugins/journal-research-en/skills/journal-research-orchestrator/SKILL.md。
遵守 docs/API_KEYS_AND_LOCAL_CONFIG.zh-CN.md：客户自己在本地配置 API key，不要求、不打印 secret 值。
输出 2 主投 + 2 备投 + 1 不建议的决策矩阵，并附来源证据与不确定性。
```

## 不要假设

- 不要把 AI 直接推荐当最终证据。
- 不要假设 CN 和 EN plugin 使用同一套数据源。
- 不要绕过验证码、付费墙、登录墙或网站规则。
- 不要编造 IF、分区、CAS/JCR、审稿周期、APC、用户评论。
- 不要把最终结果压缩成“只推荐一个期刊”。
- 不要把本地配置、key、cookie、crawler 输出或用户论文提交回仓库。

