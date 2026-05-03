# Installation

This repository contains two independent plugins. Install one or both depending on your target journals.

## Claude Code

Local path install:

```bash
git clone https://github.com/kkunkunya/journal-research-agent-plugins.git
cd journal-research-agent-plugins
claude plugin install ./plugins/journal-research-en --scope local
claude plugin install ./plugins/journal-research-cn --scope local
```

Marketplace-style registration, if your Claude Code version supports GitHub marketplace sources:

```bash
claude plugin marketplace add https://github.com/kkunkunya/journal-research-agent-plugins --scope user
claude plugin marketplace add . --scope local
```

Then install the plugin IDs shown by your Claude plugin list. Use project or local scope rather than global scope unless you intentionally want these skills visible in every project.

## Codex

Codex can read this repository as a local marketplace after cloning:

```bash
git clone https://github.com/kkunkunya/journal-research-agent-plugins.git
cd journal-research-agent-plugins
codex plugin marketplace add .
codex plugin marketplace add https://github.com/kkunkunya/journal-research-agent-plugins
```

If your Codex runtime uses explicit project enablement, enable the plugins only for the project that needs journal targeting. Keep them disabled elsewhere to avoid unnecessary routing noise.

## OpenClaw / Hermes / Generic Agents

If the agent can only read a GitHub URL, give it:

```text
https://github.com/kkunkunya/journal-research-agent-plugins
```

Then instruct it to read:

1. `README.md`
2. `docs/AGENT_CRAWLER_GUIDE.md`
3. `docs/API_KEYS_AND_LOCAL_CONFIG.md`
4. the relevant plugin README
5. the relevant `SKILL.md` files under `plugins/<plugin>/skills/`

Use [docs/AGENT_INSTALL_PROMPT.md](AGENT_INSTALL_PROMPT.md) as the copyable route prompt.
