#!/usr/bin/env python3
"""Rewrite the post list in blog/index.html from the Substack RSS feed.

Usage: python3 scripts/update_blog.py [feed-url-or-file]

Only the lines between the posts:start and posts:end markers are replaced.
If the feed cannot be read or holds no posts, the page is left untouched and
the script exits with an error, so a bad fetch never empties the blog.
"""
import html
import pathlib
import re
import sys
import urllib.request
import xml.etree.ElementTree as ET
from email.utils import parsedate_to_datetime

FEED = "https://shishirumesh.substack.com/feed"
PAGE = pathlib.Path(__file__).resolve().parent.parent / "blog" / "index.html"
MAX_POSTS = 20
MARKERS = re.compile(r"(<!-- posts:start[^>]*-->\n)(.*?)([ \t]*<!-- posts:end -->)", re.S)


def read_feed(source):
    if not source.startswith(("http://", "https://")):
        return pathlib.Path(source).read_bytes()
    request = urllib.request.Request(source, headers={"User-Agent": "Mozilla/5.0 (compatible; site-feed-reader)"})
    with urllib.request.urlopen(request, timeout=30) as response:
        return response.read()


def render(item):
    title = (item.findtext("title") or "").strip()
    link = (item.findtext("link") or "").strip()
    summary = re.sub(r"<[^>]+>", "", item.findtext("description") or "").strip()
    if not title or not link.startswith("https://"):
        return None
    lines = ["              <li>", f'                <a href="{html.escape(link, quote=True)}">',
             f"                  <h3>{html.escape(title)}</h3>"]
    if summary:
        lines.append(f"                  <p>{html.escape(summary)}</p>")
    try:
        when = parsedate_to_datetime(item.findtext("pubDate") or "")
        lines.append(f'                  <time datetime="{when:%Y-%m-%d}">{when.day} {when:%B %Y}</time>')
    except (TypeError, ValueError):
        pass
    lines += ["                </a>", "              </li>"]
    return "\n".join(lines)


def main():
    source = sys.argv[1] if len(sys.argv) > 1 else FEED
    root = ET.fromstring(read_feed(source))
    posts = [p for p in (render(i) for i in root.iter("item")) if p][:MAX_POSTS]
    if not posts:
        sys.exit("No posts found in the feed; blog/index.html left unchanged.")
    page = PAGE.read_text(encoding="utf-8")
    if not MARKERS.search(page):
        sys.exit("Post markers not found in blog/index.html.")
    updated = MARKERS.sub(lambda m: m.group(1) + "\n".join(posts) + "\n" + m.group(3), page)
    if updated != page:
        PAGE.write_text(updated, encoding="utf-8")
        print(f"Updated blog/index.html with {len(posts)} post(s).")
    else:
        print("Blog is already up to date.")


if __name__ == "__main__":
    main()
