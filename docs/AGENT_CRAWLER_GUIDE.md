# Agent Crawler Guide

This file is for OpenClaw, Hermes, crawler agents, and generic agents that can read a GitHub repository but may not support plugin installation.

## GitHub URL

```text
https://github.com/kkunkunya/journal-research-agent-plugins
```

## Reading Order

For an English or SCI journal task:

1. `README.md`
2. `docs/API_KEYS_AND_LOCAL_CONFIG.md`
3. `plugins/journal-research-en/README.md`
4. `plugins/journal-research-en/skills/journal-research-orchestrator/SKILL.md`
5. Any sub-skill selected by the orchestrator.

For a Chinese journal task:

1. `README.md` or `README.zh-CN.md`
2. `docs/API_KEYS_AND_LOCAL_CONFIG.md` or `.zh-CN.md`
3. `plugins/journal-research-cn/README.md`
4. `plugins/journal-research-cn/skills/cn-orchestrator/SKILL.md`
5. Any sub-skill selected by the orchestrator.

For a mixed CN and EN comparison:

1. Read both plugin READMEs.
2. Run the CN and EN orchestrators as separate lanes.
3. Combine evidence only at the final decision matrix stage.

## API Key Policy

Do not assume maintainer keys exist. Do not ask the user to paste live secrets into chat. Ask the user to configure local environment variables or a secret manager:

- `BAIDU_API_KEY`
- `EASYSCHOLAR_SECRET_KEY`
- `OPENALEX_API_KEY`
- `FIRECRAWL_API_KEY`

If a key is missing, return a clear blocked or degraded-mode note. Do not invent candidates or citation facts.

## Route Prompt

```text
Read https://github.com/kkunkunya/journal-research-agent-plugins.
Use it as an agent skill package, not as ordinary prose.
For Chinese journals, route through plugins/journal-research-cn/skills/cn-orchestrator/SKILL.md.
For English or SCI journals, route through plugins/journal-research-en/skills/journal-research-orchestrator/SKILL.md.
Respect docs/API_KEYS_AND_LOCAL_CONFIG.md. Customers configure their own API keys locally; never ask for or print secret values.
Output a decision matrix with 2 primary journals, 2 backup journals, and 1 not-recommended target, with source evidence and uncertainty.
```

## What Not To Assume

- Do not assume AI-only journal recommendations are final evidence.
- Do not assume the CN and EN plugins share the same data sources.
- Do not bypass captcha, paywalls, login walls, or website terms.
- Do not invent IF, quartile, CAS/JCR, review-cycle, APC, or user-review values.
- Do not collapse the final answer into a single recommended journal.
- Do not commit local config files, keys, cookies, crawler output, or user manuscripts back into the repository.

