# 安全策略

## 凭据

本仓库不应包含维护者自己的 API key、客户 key、token、cookie、私有 endpoint 或本地运行密钥。

客户应在自己的本地环境配置凭据，例如环境变量、shell profile、macOS Keychain 或自己的密钥管理系统。

不要提交：

- `.env` 或 `.env.*`
- 已填好 key 的 `local-config.txt`
- private key
- cookie 或浏览器会话导出
- 付费服务 token
- 客户数据、未公开论文、私有审稿记录

## 支持的本地变量

- `BAIDU_API_KEY`
- `EASYSCHOLAR_SECRET_KEY`
- `OPENALEX_API_KEY`
- `FIRECRAWL_API_KEY`

见 [docs/API_KEYS_AND_LOCAL_CONFIG.zh-CN.md](docs/API_KEYS_AND_LOCAL_CONFIG.zh-CN.md)。

## 报告方式

如果你发现仓库中出现真实密钥、私有 endpoint 或客户数据，请先轮换受影响密钥，再向仓库 owner 私下报告。不要把 live secret 粘贴到公开 issue。

