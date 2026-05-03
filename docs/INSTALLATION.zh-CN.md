# 安装说明

本仓库包含两个独立 plugin。你可以按目标期刊路线安装一个或两个。

## Claude Code

本地路径安装：

```bash
git clone https://github.com/kkunkunya/journal-research-agent-plugins.git
cd journal-research-agent-plugins
claude plugin install ./plugins/journal-research-en --scope local
claude plugin install ./plugins/journal-research-cn --scope local
```

如果你的 Claude Code 版本支持 GitHub marketplace source，可以注册本仓库：

```bash
claude plugin marketplace add https://github.com/kkunkunya/journal-research-agent-plugins --scope user
claude plugin marketplace add . --scope local
```

之后按 Claude 插件列表显示的 plugin ID 安装。建议使用 project 或 local scope。除非你明确希望所有项目都看到这些技能，否则不要默认全局启用。

## Codex

Codex 可以在 clone 后把本仓库注册成本地 marketplace：

```bash
git clone https://github.com/kkunkunya/journal-research-agent-plugins.git
cd journal-research-agent-plugins
codex plugin marketplace add .
codex plugin marketplace add https://github.com/kkunkunya/journal-research-agent-plugins
```

如果你的 Codex 运行时需要项目级启用，请只在需要期刊调研的项目中启用这两个 plugin，避免污染其他项目的路由。

## OpenClaw / Hermes / 通用 Agent

如果 agent 只能读取 GitHub URL，给它：

```text
https://github.com/kkunkunya/journal-research-agent-plugins
```

然后要求它按顺序读取：

1. `README.zh-CN.md`
2. `docs/AGENT_CRAWLER_GUIDE.zh-CN.md`
3. `docs/API_KEYS_AND_LOCAL_CONFIG.zh-CN.md`
4. 对应 plugin 的 README
5. `plugins/<plugin>/skills/` 下对应的 `SKILL.md`

可复制提示词见 [docs/AGENT_INSTALL_PROMPT.zh-CN.md](AGENT_INSTALL_PROMPT.zh-CN.md)。
