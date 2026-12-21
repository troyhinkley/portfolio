"""Check external HTTP(S) links across the built site and standalone publications page.

Run from /Users/troyhinkley/Website/portfolio:
    python3 scripts/check_external_links.py
"""
from __future__ import annotations

import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

HEADERS = {
    "User-Agent": "Mozilla/5.0 (compatible; troyhinkley-link-checker/1.0)",
}
TIMEOUT_SEC = 15


class LinkCollector(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.urls: set[str] = set()

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        attr_map = dict(attrs)
        rel = (attr_map.get("rel") or "").lower()
        if tag == "link" and any(r in rel for r in ("preconnect", "dns-prefetch")):
            return
        href = attr_map.get("href")
        if href and href.startswith(("http://", "https://")):
            if "troyhinkley.com" not in href:
                self.urls.add(href)


def collect_links(portfolio_dir: Path) -> dict[str, list[str]]:
    url_sources: dict[str, list[str]] = {}
    targets = list((portfolio_dir / "site").rglob("*.html"))
    pub_html = portfolio_dir.parent / "publications" / "index.html"
    if pub_html.is_file():
        targets.append(pub_html)

    for html_file in sorted(targets):
        parser = LinkCollector()
        parser.feed(html_file.read_text(encoding="utf-8"))
        rel = html_file.relative_to(portfolio_dir.parent).as_posix()
        for url in sorted(parser.urls):
            url_sources.setdefault(url, []).append(rel)
    return url_sources


def check_url(url: str) -> tuple[bool, str]:
    for method, extra_headers in (("HEAD", {}), ("GET", {"Range": "bytes=0-0"})):
        req = Request(url, headers={**HEADERS, **extra_headers}, method=method)
        try:
            with urlopen(req, timeout=TIMEOUT_SEC) as resp:
                code = resp.status
                return (200 <= code < 400, f"HTTP {code}")
        except HTTPError as err:
            if method == "HEAD" and err.code in (403, 405, 400):
                continue
            return (False, f"HTTP {err.code} {err.reason}")
        except URLError as err:
            return (False, f"URL error: {err.reason}")
        except Exception as err:
            return (False, f"Error: {err}")
    return (False, "Request failed")


def main() -> int:
    portfolio_dir = Path(__file__).resolve().parent.parent
    url_sources = collect_links(portfolio_dir)
    if not url_sources:
        print("No external links found.")
        return 0

    broken = 0
    for url in sorted(url_sources):
        ok, status = check_url(url)
        mark = "OK  " if ok else "FAIL"
        print(f"[{mark}] {status:16s} {url}")
        if not ok:
            broken += 1
            print(f"       referenced in: {', '.join(url_sources[url])}")

    print(f"\nChecked {len(url_sources)} unique external link(s); {broken} failed.")
    return 1 if broken else 0


if __name__ == "__main__":
    raise SystemExit(main())
