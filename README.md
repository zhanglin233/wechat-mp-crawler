# wechat-mp-crawler

独立仓库：用于实验与实现**微信公众号公开文章**的采集与归档（与 `ths_script` 主项目解耦）。

## 使用前提与合规

- 微信对自动化访问有风控；批量、高频抓取可能触发验证或封禁。
- 仅建议采集**你有权使用的内容**（自有公众号通过官方接口、或已获授权、或个人学习范围内的公开单链）。
- 实现前请自行确认《微信公众平台服务协议》及适用法律；本仓库不提供规避风控的方案。

## 推荐技术路线（按场景）

1. **自有公众号**：优先使用 [微信公众平台](https://mp.weixin.qq.com/) **开发者文档**中的合法接口获取素材与图文（需 `appid` / `secret` 与服务器配置）。
2. **单篇公开链接**（`https://mp.weixin.qq.com/s/...`）：可用 HTTP 客户端拉取 HTML，或使用 Playwright 处理动态内容；需处理编码、反爬与页面变更。
3. **订阅列表 / 搜索**：无稳定公开 API，第三方入口易变，不建议作为生产唯一数据源。

## 本地开发

```bash
cd wechat-mp-crawler
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -e .

# 示例：拉取单篇 HTML 前 2000 字预览，或 -o 保存全文
wechat-crawler "https://mp.weixin.qq.com/s/xxxx"
wechat-crawler "https://mp.weixin.qq.com/s/xxxx" -o /tmp/article.html
```

## 与主项目的关系

本目录为**单独 Git 仓库**，不包含在 `ths_script` 内。在 GitHub/GitLab 上新建空仓库后：

```bash
cd /project/wechat-mp-crawler
git init
git add .
git commit -m "chore: initial wechat mp crawler scaffold"
git remote add origin <你的新仓库 SSH 或 HTTPS 地址>
git push -u origin main
```

## 目录说明

```
src/wechat_crawler/   # 包代码
  cli.py              # 命令行入口（占位）
  fetch.py            # 拉取与解析（待实现）
requirements.txt
```
