#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
if [ -d "$PWD/.venv/bin" ]; then
  export PATH="$PWD/.venv/bin:$PATH"
fi
assets=docs/assets
mkdir -p build
python3 - <<'PY'
from pathlib import Path
before, after = [len(s[2:].split()) for s in Path("content/snippets/edit.md").read_text().splitlines() if s.startswith("> ")]
Path("content/snippets/counts.md").write_text(f"The edit went from **{before} words to {after}**, a **{100*(before-after)/before:.1f}%** reduction.\n")
PY
cat content/templates/layout.typ > build/brief.typ
pandoc content/snippets/brief.md -t typst >> build/brief.typ
typst compile build/brief.typ "$assets/pdf/editorial-brief.pdf"
typst compile --ppi 72 content/templates/social.typ "$assets/images/social.png"
python3 -m mkdocs build --strict
# Append standalone /publications/ page to sitemap.xml and refresh sitemap.xml.gz
python3 - <<'PY'
import gzip
from datetime import date
from pathlib import Path

mkdocs_txt = Path("mkdocs.yml").read_text(encoding="utf-8")
site_url = next(
    line.split("site_url:", 1)[1].strip()
    for line in mkdocs_txt.splitlines()
    if line.strip().startswith("site_url:")
)
sitemap = Path("site/sitemap.xml")
xml = sitemap.read_text(encoding="utf-8")
pub_url = site_url + "publications/"
if pub_url not in xml:
    entry = f"    <url>\n         <loc>{pub_url}</loc>\n         <lastmod>{date.today().isoformat()}</lastmod>\n    </url>\n</urlset>"
    xml = xml.replace("</urlset>", entry)
    sitemap.write_text(xml, encoding="utf-8")
    Path("site/sitemap.xml.gz").write_bytes(gzip.compress(xml.encode("utf-8")))
PY
python3 scripts/check.py
# Sync built MkDocs site to repository root without touching preserved files/dirs
rsync -a --delete \
  --exclude='.git' \
  --exclude='.gitignore' \
  --exclude='.vscode' \
  --exclude='.well-known' \
  --exclude='.DS_Store' \
  --exclude='CNAME' \
  --exclude='robots.txt' \
  --exclude='citations.csv' \
  --exclude='portfolio' \
  --exclude='publications' \
  site/ ../
