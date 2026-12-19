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
typst compile --ppi 60 build/brief.typ "$assets/images/brief.png"
typst compile --ppi 72 content/templates/social.typ "$assets/images/social.png"
python3 -m mkdocs build --strict
python3 scripts/check.py
# Sync built MkDocs site to repository root without touching preserved files/dirs
rsync -a --delete \
  --exclude='.git' \
  --exclude='.gitignore' \
  --exclude='.well-known' \
  --exclude='.DS_Store' \
  --exclude='CNAME' \
  --exclude='robots.txt' \
  --exclude='citations.csv' \
  --exclude='Resume_Troy_Hinkley_PhD_Technical_Writer_AI_Training_2026-11.pdf' \
  --exclude='portfolio' \
  --exclude='publications' \
  site/ ../
