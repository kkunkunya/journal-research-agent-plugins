# journal-research-en

English journal research toolkit for the **P0 journal targeting** stage.

This plugin handles the SCI / engineering / CS / physics / business / social-science route. Chinese journal reputation and domestic catalog checks live in `journal-research-cn`.

## Skills

| Skill | Job-search analogy | Purpose |
|---|---|---|
| `journal-research-en:journal-research-orchestrator` | Career coach | Top-level English-route orchestrator: research direction -> candidate pool -> profile -> risk screen -> decision matrix. |
| `journal-research-en:ai-journal-match` | Boss Zhipin AI matcher | Title + abstract -> 5-10 English candidate journals. Adapter pattern: JANE first, then Springer / Elsevier / Wiley / IEEE. |
| `journal-research-en:openalex-explore` | Public labor-market index | Cross-disciplinary source aggregation through OpenAlex Works/Sources. |
| `journal-research-en:crossref-validator` | Employer registration lookup | ISSN / DOI metadata validation through Crossref polite pool. |
| `journal-research-en:dblp-cs-explore` | CS venue directory | dblp venue search for CS / software / AI, enriched with OpenAlex ISSN lookup. |
| `journal-research-en:bison-oa-explore` | OA-friendly job board | B!SON OA-only journal suggestions with APC / Plan-S / DOAJ fields. |
| `journal-research-en:arxiv-preprint-explore` | Preprint alumni tracker | arXiv sample -> OpenAlex publication-source backtracking. |
| `journal-research-en:google-scholar-explore` | Cross-check desk | Google Scholar venue-frequency wrapper with OpenAlex fallback. |
| `journal-research-en:letpub-sci-journal-review` | Kanzhun (看准网) | LetPub one-stop profile: IF / quartile / CiteScore / SJR / peer-review weeks / APC / OA / user reviews. |
| `journal-research-en:journal-authority-check` | Registry verification | MJL / Scopus CiteScore / SJR / DOAJ secondary-source verification when JCR / CAS partition is unavailable. |
| `journal-research-en:predatory-risk-check` | Anti-fraud blacklist | DOAJ whitelist + Think.Check.Submit. + Beall archive + abnormal APC pattern detection + LetPub warning list. |

## P0 Flow

```text
Research direction / title / abstract
  -> Explore: OpenAlex / JANE / dblp / B!SON / arXiv / Google Scholar
  -> Validate: Crossref + LetPub + journal-authority-check
  -> Risk: predatory-risk-check
  -> Decision matrix: 2 primary + 2 backup + 1 not recommended
```

Exploration adapters only generate candidate pools. Final recommendations must still pass verification and risk screening.

## Collaboration With `journal-research-cn`

- English-route decisions stay here.
- Chinese journal reputation is delegated to `journal-research-cn:muchong-cn-journal-review`.
- The English orchestrator may mention the CN plugin as a cross-plugin follow-up, but it should not hard-wire a CN runtime dependency.

## Shared Assets

- `_shared/journal_identity.py` - full English-route dataclasses for journal identity, evidence, and candidate journals.
- `_shared/encoding_utils.py` - UTF-8/BOM normalization only.
- `_shared/issn_resolver.py` - ISSN <-> LetPub journal_id helpers.
- `_shared/showjcr_offline_db/` - reserved for the ShowJCR offline snapshot when present.

## Methodology (inlined)

Core P0 journal-targeting principles (originally from cognition layer, now inlined to keep this plugin self-contained):

- ==Pick the journal before running experiments==. Choosing the venue first locks in format, methodology emphasis, review difficulty, and timeline. Journal targeting should consume 1/4 to 1/3 of the project effort.
- ==AI recommendations must be re-verified== against authoritative sources (LetPub for SCI, Muchong for CN). AI metadata can be stale.
- Three-layer flow: explore -> validate -> risk-screen. Exploration only generates candidates; never feeds final recommendations directly.
- Decision matrix output: 2 primary + 2 backup + 1 not-recommended. Never output a single "you should submit to X" verdict.
- Common pitfalls: only looking at IF without review cycle; ignoring user-review evidence; choosing a single journal with no backup.

## Install

```bash
git clone https://github.com/kkunkunya/journal-research-agent-plugins.git
cd journal-research-agent-plugins
claude plugin install ./plugins/journal-research-en --scope local
```

For Codex, OpenClaw, Hermes, and crawler-style agents, see the repository-level `docs/` folder.

## Roadmap

| Priority | Skill | Status |
|---|---|---|
| P0 | `journal-research-orchestrator` | Migrated during PLAN-1 |
| P0 | `ai-journal-match` | Migrated during PLAN-1; JANE adapter remains the first implemented path |
| P0 | `openalex-explore` | Added in PLAN-2 |
| P0 | `crossref-validator` | Added in PLAN-2 |
| P0 | `dblp-cs-explore` | Added in PLAN-2 |
| P0 | `bison-oa-explore` | Added in PLAN-2 |
| P0 | `arxiv-preprint-explore` | Added in PLAN-2 |
| P0 | `google-scholar-explore` | Added in PLAN-2 |
| P0 | `letpub-sci-journal-review` | Migrated during PLAN-1 |
| P1 | `journal-authority-check` | Migrated during PLAN-1 |
| P2 | `predatory-risk-check` | Migrated during PLAN-1 |
