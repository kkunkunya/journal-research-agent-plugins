# API Keys And Local Config

## Policy

This repository intentionally ships no maintainer API keys, no customer credentials, no cookies, and no private endpoints.

Each customer must configure their own keys locally. The plugins should verify that a key exists before using a paid or quota-limited provider, but they must not print the key value.

## Local Template

Use:

```bash
cp examples/local-config.example.txt local-config.txt
$EDITOR local-config.txt
source local-config.txt
```

`local-config.txt` is ignored by `.gitignore`.

## Variables

| Variable | Used by | Required |
|---|---|---|
| `BAIDU_API_KEY` | `journal-research-cn:cn-discover-by-paper` | Required for Baidu Scholar style paper-reverse discovery |
| `EASYSCHOLAR_SECRET_KEY` | `journal-research-cn:easyscholar-rank` | Required for easyScholar rank profiles |
| `OPENALEX_API_KEY` | `journal-research-en:openalex-explore` | Optional, improves polite pool access |
| `CROSSREF_MAILTO` or `JOURNAL_RESEARCH_MAILTO` | Crossref / OpenAlex polite metadata requests | Optional but recommended |
| `FIRECRAWL_API_KEY` | crawler fallback skills | Optional, only needed for crawler-service fallback |

## macOS Keychain Option

Some scripts also support macOS Keychain service names:

```bash
security add-generic-password -a "$USER" -s baidu -w "your-baidu-key"
security add-generic-password -a "$USER" -s easyscholar -w "your-easyscholar-key"
security add-generic-password -a "$USER" -s openalex -w "your-openalex-key"
```

Do not paste key values into prompts, README files, GitHub issues, logs, or screenshots.

## Provider Notes

- Chinese paper-reverse discovery blocks instead of fabricating candidates when `BAIDU_API_KEY` is missing.
- easyScholar rank lookup blocks instead of printing or embedding `EASYSCHOLAR_SECRET_KEY`.
- OpenAlex can run anonymously when allowed, but a key may improve quota and etiquette.
- LetPub, Muchong, NPPA, and catalog paths may hit anti-bot or captcha boundaries. The skills return manual URLs or escalation instructions instead of bypassing captcha.
