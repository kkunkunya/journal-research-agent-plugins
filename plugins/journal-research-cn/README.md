# journal-research-cn

Chinese journal research toolkit for the **P0 journal targeting** stage.

This plugin handles the Chinese domestic route: catalog discovery, paper-sample reverse discovery, domestic rank labels, Chinese-author submission feedback, and official identity validation paths that avoid VIP/CNKI anti-bot traps by default.

## Skills

| Skill | Job-search analogy | Purpose |
|---|---|---|
| `journal-research-cn:cn-orchestrator` | Domestic application advisor | Main P0 Chinese-route router: A catalog path, B paper-reverse path, rank/community profile, and decision matrix. |
| `journal-research-cn:cn-discover-by-catalog` | Official shortlist browsing | Discover candidate journals by PKU / CSSCI / CSCD / CSTPCD catalogs plus ncpssd subject recall. |
| `journal-research-cn:cn-discover-by-paper` | Reverse lookup from similar papers | Discover candidate journals from Baidu Scholar paper samples and venue frequency. |
| `journal-research-cn:easyscholar-rank` | Rank-label profile | Pull easyScholar `officialRank` / `customRank` profile and normalized domestic catalog labels. |
| `journal-research-cn:muchong-cn-journal-review` | Maimai anonymous reviews | Real Chinese-author submission experiences from Muchong: review speed, page fees, editor habits, and visible comment evidence. |
| `journal-research-cn:nppa-validator` | Official ID check | Query NPPA/publication identity pages for CN number and official host/publisher fields; returns manual URL on captcha. |

## A/B Route

```text
User input
  |
  +-- Subject name ------------------> A: cn-discover-by-catalog
  |                                      4 catalog PDFs + ncpssd subject recall
  |
  +-- Research direction / keywords --> B: cn-discover-by-paper
  |                                      Baidu Scholar papers -> venue frequency
  |
  +-- Known journal / ISSN ----------> Profile layer directly
  |
  +-- CN number / legality ----------> nppa-validator on demand

Profile layer:
  easyscholar-rank + muchong-cn-journal-review

Decision:
  2 primary + 2 backup + 1 not recommended
```

## Tool Priority

| Layer | Primary tool | Fallback / boundary |
|---|---|---|
| Catalog PDFs | `download_catalogs.sh` + `parse_catalogs.py` | CSTPCD is best-effort; use easyScholar field fallback when mirror fails |
| ncpssd subject recall | GBK expression + base64 landing URL + `/searchHandler/search` JSON rows | HTML parser remains a fallback; orchestrator falls back to paper path on empty/error |
| Paper reverse discovery | Baidu Scholar API scripts copied into this plugin | Requires `BAIDU_API_KEY` env or Keychain service `baidu` |
| Rank profile | easyScholar open API | Requires `EASYSCHOLAR_SECRET_KEY` env or Keychain service `easyscholar` |
| Community evidence | Muchong curl + iconv GBK path | Firecrawl/browser only for anti-bot or GUI fallback |
| Official legality | NPPA public page | Return `captcha_required` and manual URL; do not bypass captcha |

## Collaboration With `journal-research-en`

- SCI / English journal profiles stay in `journal-research-en`.
- English-route orchestration may refer users here when the target is a Chinese journal.
- `muchong-cn-journal-review` is physically owned by this plugin; it is not a symlink or bridge back to the old suite.

## Shared Assets

- `_shared/journal_identity.py` - simplified Chinese-route dataclasses for ISSN/CN/catalog labels and community evidence.
- `_shared/encoding_utils.py` - GBK / GB2312 / GB18030 decoding helpers for Muchong-style pages.
- `_shared/issn_resolver.py` - ISSN <-> Muchong jid helpers.
- `_shared/adapter_utils.py` - shared request, key lookup, rate limit, and CandidateJournal JSON helpers.

## Methodology (inlined from cognitive layer)

P0 期刊调研 = 投稿前的"先选期刊再定方向"。投稿调研应占整个流程 1/4 到 1/3。

中文期刊路线四步：
1. AI 缩范围：研究方向 + 学位/发表要求 → 5 个候选
2. 小木虫核实：审稿周期、版面费、投稿人真实反馈
3. 等级目录确认：北大核心、CSSCI、CSCD、CSTPCD
4. 锁定 2 主投 + 2 备选 + 1 不建议

常见误区：只看影响因子不看审稿周期；忽略评论区真实反馈；只选一个期刊没备选；先做完实验再找期刊导致方向不匹配。AI 推荐结果必须拿去 LetPub/小木虫逐一核实——AI 期刊信息可能过时。

## Install

```bash
git clone https://github.com/kkunkunya/journal-research-agent-plugins.git
cd journal-research-agent-plugins
claude plugin install ./plugins/journal-research-cn --scope local
```

For Codex, OpenClaw, Hermes, and crawler-style agents, see the repository-level `docs/` folder.

## Roadmap

| Priority | Skill | Status |
|---|---|---|
| P0 | `muchong-cn-journal-review` | Migrated during PLAN-1; curl + iconv GBK path remains primary |
| P0 | `cn-orchestrator` | Implemented during PLAN-3 |
| P0 | `cn-discover-by-catalog` | Implemented during PLAN-3 |
| P0 | `cn-discover-by-paper` | Implemented during PLAN-3 |
| P0 | `easyscholar-rank` | Implemented during PLAN-3 |
| P0 | `nppa-validator` | Implemented during PLAN-3 |
