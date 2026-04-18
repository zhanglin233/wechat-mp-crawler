"""
单篇 mp.weixin.qq.com 文章拉取（占位实现）。

实现时请：
- 使用合规频率与 User-Agent；
- 处理 403/验证页；
- 解析规则随微信改版可能失效，需维护选择器。
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Optional

import httpx


@dataclass
class ArticleSnapshot:
    url: str
    title: Optional[str]
    html: str


def fetch_article_html(url: str, timeout: float = 30.0) -> ArticleSnapshot:
    """
    拉取文章页原始 HTML（不做复杂解析）。
    url 示例: https://mp.weixin.qq.com/s/xxxx
    """
    headers = {
        "User-Agent": (
            "Mozilla/5.0 (compatible; WechatArticleFetcher/0.1; +https://example.com/bot)"
        ),
    }
    with httpx.Client(headers=headers, follow_redirects=True, timeout=timeout) as client:
        resp = client.get(url)
        resp.raise_for_status()
        text = resp.text
    # 标题可用 BeautifulSoup 解析 <title> 或 og:title，此处占位
    return ArticleSnapshot(url=url, title=None, html=text)
