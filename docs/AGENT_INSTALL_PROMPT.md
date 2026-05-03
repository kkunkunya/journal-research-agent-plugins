# Agent Install Prompt

Copy this prompt into an agent that can read GitHub repositories.

```text
You are installing or emulating the journal research agent plugins from:
https://github.com/kkunkunya/journal-research-agent-plugins

Goal:
Use the package to run P0 journal targeting before paper writing. Do not treat it as a generic literature review tool.

Read first:
1. README.md
2. docs/API_KEYS_AND_LOCAL_CONFIG.md
3. docs/AGENT_CRAWLER_GUIDE.md

Route:
- Chinese journal task: read plugins/journal-research-cn/README.md, then plugins/journal-research-cn/skills/cn-orchestrator/SKILL.md.
- English / SCI journal task: read plugins/journal-research-en/README.md, then plugins/journal-research-en/skills/journal-research-orchestrator/SKILL.md.
- Mixed task: run CN and EN as separate lanes, then merge only at the final decision matrix.

Security:
Customers configure their own API keys locally. Never ask for or print live key values. If a required key is missing, report blocked or degraded mode.

Output:
Return a decision matrix: 2 primary journals, 2 backup journals, and 1 not-recommended target. Include source evidence, uncertainty, and follow-up checks.
```

