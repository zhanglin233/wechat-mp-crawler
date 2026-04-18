"""命令行入口。"""

from __future__ import annotations

import argparse

from wechat_crawler.fetch import fetch_article_html


def main() -> None:
    parser = argparse.ArgumentParser(description="微信公众号文章拉取（实验）")
    parser.add_argument(
        "url",
        nargs="?",
        help="单篇文章 URL，如 https://mp.weixin.qq.com/s/xxx",
    )
    parser.add_argument(
        "-o",
        "--output",
        help="将原始 HTML 写入文件路径",
    )
    args = parser.parse_args()
    if not args.url:
        parser.print_help()
        return

    snap = fetch_article_html(args.url)
    if args.output:
        with open(args.output, "w", encoding="utf-8") as f:
            f.write(snap.html)
        print(f"已写入 {args.output} ({len(snap.html)} 字符)")
    else:
        print(snap.html[:2000])
        if len(snap.html) > 2000:
            print("\n... (使用 -o 保存全文)")


if __name__ == "__main__":
    main()
