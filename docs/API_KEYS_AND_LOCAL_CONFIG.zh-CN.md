# API key 与本地配置

## 策略

本仓库刻意不携带维护者 API key、客户凭据、cookie 或私有 endpoint。

每个客户都需要在自己的本地环境配置自己的 key。插件可以检查 key 是否存在，但不能打印 key 的值。

## 本地模板

使用：

```bash
cp examples/local-config.example.txt local-config.txt
$EDITOR local-config.txt
source local-config.txt
```

`local-config.txt` 已被 `.gitignore` 忽略。

## 变量

| 变量 | 使用位置 | 是否必需 |
|---|---|---|
| `BAIDU_API_KEY` | `journal-research-cn:cn-discover-by-paper` | 百度学术类论文反推期刊路径需要 |
| `EASYSCHOLAR_SECRET_KEY` | `journal-research-cn:easyscholar-rank` | easyScholar 等级画像需要 |
| `OPENALEX_API_KEY` | `journal-research-en:openalex-explore` | 可选，用于改善 OpenAlex polite pool |
| `CROSSREF_MAILTO` 或 `JOURNAL_RESEARCH_MAILTO` | Crossref / OpenAlex 礼貌元数据请求 | 可选但推荐 |
| `FIRECRAWL_API_KEY` | crawler 兜底技能 | 可选，仅 crawler 服务兜底时需要 |

## macOS Keychain 选项

部分脚本也支持 macOS Keychain service：

```bash
security add-generic-password -a "$USER" -s baidu -w "your-baidu-key"
security add-generic-password -a "$USER" -s easyscholar -w "your-easyscholar-key"
security add-generic-password -a "$USER" -s openalex -w "your-openalex-key"
```

不要把 key 值粘贴进提示词、README、GitHub issue、日志或截图。

## Provider 说明

- 中文论文反推路径缺少 `BAIDU_API_KEY` 时应返回 blocked，而不是伪造候选。
- easyScholar 等级查询不得打印或写入 `EASYSCHOLAR_SECRET_KEY`。
- OpenAlex 可在允许时匿名调用，但 key 能改善额度和礼貌访问。
- LetPub、小木虫、NPPA、目录路径可能遇到反爬或验证码。技能应返回人工 URL 或升级说明，不绕过验证码。
