# Journal Research Agent Plugins

一套用于“先选期刊，再写论文”的中英文期刊调研 Agent 插件包。

![期刊调研插件封面](assets/journal-research-plugins-cover.png)

本仓库打包两个相互独立的学术选刊插件：

- `journal-research-cn`：中文期刊路线，覆盖国内目录、等级标签、小木虫类投稿反馈、官方刊号/出版身份核验。
- `journal-research-en`：英文 / SCI 路线，覆盖 OpenAlex、Crossref、dblp、B!SON、arXiv、Google Scholar 类探索、LetPub 画像、二级权威核验和掠夺刊风险筛查。

核心流程很简单：先生成候选池，再做来源核验，再做风险筛查，最后输出 `2 主投 + 2 备投 + 1 不建议` 的决策矩阵。中文和英文拆成两个插件，是因为它们的数据源、反爬边界、评价体系和排序逻辑确实不一样。

## 为什么做这个

很多学生和早期研究者会在论文快写完时才问 AI“我该投哪个期刊”。这个顺序是反的。选刊应该发生在实验和写作方案锁死之前，因为目标期刊会影响方法选择、格式、周期、风险和审稿难度。

这套插件不是替代导师判断，也不是保证录用。它把“投稿前期刊调研”这件事变成可重复、可审计、可由 Agent 执行的工作流。

## 包含内容

```text
plugins/
  journal-research-cn/
    skills/
      cn-orchestrator/
      cn-discover-by-catalog/
      cn-discover-by-paper/
      easyscholar-rank/
      muchong-cn-journal-review/
      nppa-validator/
  journal-research-en/
    skills/
      journal-research-orchestrator/
      ai-journal-match/
      openalex-explore/
      crossref-validator/
      dblp-cs-explore/
      bison-oa-explore/
      arxiv-preprint-explore/
      google-scholar-explore/
      letpub-sci-journal-review/
      journal-authority-check/
      predatory-risk-check/
```

两个插件各自能装、各自能卸。它们可以在流程上互相提示，但不依赖隐藏的共享状态。

## 快速开始

```bash
git clone https://github.com/kkunkunya/journal-research-agent-plugins.git
cd journal-research-agent-plugins
cp examples/local-config.example.txt local-config.txt
# 在 local-config.txt 填你自己的 key，然后只导出需要的环境变量。
claude plugin install ./plugins/journal-research-en --scope local
claude plugin install ./plugins/journal-research-cn --scope local
```

Codex、OpenClaw、Hermes 和只会读取 GitHub 的 crawler agent，请看：

- [安装说明](docs/INSTALLATION.zh-CN.md)
- [API key 与本地配置](docs/API_KEYS_AND_LOCAL_CONFIG.zh-CN.md)
- [Agent 读取指南](docs/AGENT_CRAWLER_GUIDE.zh-CN.md)
- [Agent 安装提示词](docs/AGENT_INSTALL_PROMPT.zh-CN.md)

English docs:

- [English README](README.md)
- [Installation](docs/INSTALLATION.md)
- [API keys and local config](docs/API_KEYS_AND_LOCAL_CONFIG.md)
- [Agent crawler guide](docs/AGENT_CRAWLER_GUIDE.md)
- [Agent install prompt](docs/AGENT_INSTALL_PROMPT.md)

## API key 策略

本公开仓库不携带维护者自己的 API key、token、cookie 或私有 endpoint。客户需要在自己的本地环境配置自己的 key。

支持的本地变量名：

- `BAIDU_API_KEY`：中文论文反推期刊路径中的百度学术类 adapter。
- `EASYSCHOLAR_SECRET_KEY`：easyScholar 等级画像 adapter。
- `OPENALEX_API_KEY`：OpenAlex polite pool，可选；没有时走允许的匿名访问。
- `FIRECRAWL_API_KEY`：可选 crawler 兜底。

请从 [examples/local-config.example.txt](examples/local-config.example.txt) 复制本地配置。不要提交填好 key 的文件。

## Agent 兼容性

这个发布包面向：

- Claude Code plugin 安装。
- Codex 本地 marketplace 注册与项目会话启用。
- OpenClaw / Hermes 这类只能读取 GitHub 仓库 URL 的 agent。
- 不能直接安装插件、但能读取 `SKILL.md` 和 references 的通用 crawler agent。

crawler agent 请从 [docs/AGENT_CRAWLER_GUIDE.zh-CN.md](docs/AGENT_CRAWLER_GUIDE.zh-CN.md) 开始读。

## 建议 GitHub Topics

`agent-plugin`, `ai-agents`, `claude-code`, `codex`, `openclaw`, `hermes`, `academic-writing`, `journal-selection`, `literature-research`, `research-workflow`

## License

MIT. See [LICENSE](LICENSE).

