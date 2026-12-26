---
title: "Docs-as-Code Architecture"
description: "Architecture and automated QA reference for troyhinkley.com: single-source Markdown, MkDocs Material, Typst print PDFs, Vale Google Style Guide linting, cspell domain checks, and Python verification gates."
tags:
  - Docs-as-Code
  - MkDocs Material
  - Typst
  - Vale
  - cspell
  - Python QA
  - Diataxis
---

# Docs-as-Code Architecture & Automated QA Pipeline

This reference documents the live single-source publishing architecture powering **troyhinkley.com** (`github.com/troyhinkley/portfolio`) and its companion print-PDF workflow. Every toolchain component, automated check, and build invariant described here runs directly in `build.sh` or its companion verification scripts.

## 1. Design Goals & Diataxis Structure

Regulated and technical documentation breaks down when web pages, PDFs, tables, and headers drift apart across manual edits. In the [CDC Flu SC2 Gap Analysis](gap-analysis.md), manual authoring across revisions produced stale internal page cross-references (`Pages 15 and 49` instead of `12 and 52`) and mismatched revision headers (`LB-122 Rev 06` versus `LB-122 6,`).

This repository eliminates manual drift through four engineering principles:

1. **Single-source authoring:** reusable passages, selected publications, and audit metrics live in modular Markdown snippets (`content/snippets/`) rather than duplicated copy.
2. **Dual-channel publishing:** web HTML (`MkDocs Material`) and print-ready vector PDFs (`Typst`) build deterministically from version-controlled plain text.
3. **Automated style and domain gates:** `build.sh` runs `Vale` (Google Developer Documentation Style Guide) and `cspell` (custom molecular biology dictionary) before compiling HTML, failing the build on any alert or unknown term.
4. **Strict build and link invariants:** any missing internal anchor, wrong canonical URL, broken asset path, or unexpected public PDF fails the build immediately.

| Diataxis quadrant | Portfolio implementation | Target audience |
| :--- | :--- | :--- |
| **How-to guides** | [Custom QRG](custom-qrg.md) (`CDC-Flu-SC2-QRG-v5.pdf`) | Gloved bench analysts executing time-critical assay steps |
| **Reference** | [QRG Requirements](qrg-requirements.md) and this architecture reference | Regulatory affairs, QMS reviewers, and documentation engineers |
| **Explanation** | [Gap Analysis](gap-analysis.md) and [Active-Voice Rewrite](active-voice-rewrite.md) | Hiring managers evaluating regulatory judgment and editorial rationale |

---

## 2. Repository & Build Topology

```text
portfolio/
├── mkdocs.yml                  # Strict build config, nav, pymdownx.snippets
├── .vale.ini                   # Google Developer Documentation Style Guide ruleset
├── cspell.json                 # Custom molecular biology spell-check config
├── dictionary.txt              # Domain vocabulary (saRNA, RT-qPCR, CLSI, CGE, etc.)
├── build.sh                    # Deterministic end-to-end lint + build + QA + deploy sync
├── content/
│   ├── snippets/               # Single-source Markdown inclusions (audit, publications)
│   └── templates/              # Typst layout & OpenGraph social card templates
├── docs/
│   ├── index.md                # Portfolio landing page
│   ├── projects/               # Source pages routed cleanly to top-level URLs
│   ├── assets/pdf/             # Verified public PDF inventory (QRG + Resume)
│   └── stylesheets/            # Shared light-mode design tokens
├── overrides/main.html         # Unified header, subbar, and desktop PDF viewer modal
└── scripts/
    ├── routes.py               # MkDocs hook flattening /projects/* -> /* URLs
    ├── check.py                # Offline HTML, canonical, anchor, sitemap & PDF QA gate
    └── check_external_links.py # Outbound DOI and FDA/regulator link checker
```

---

## 3. Deterministic Build Pipeline (`build.sh`)

Every site build executes six sequential stages under `set -euo pipefail`, halting on the first alert or defect (and mirrored in `.github/workflows/ci.yml` on every push to `main`):

| Stage | Command or module | What it enforces |
| :---: | :--- | :--- |
| **1. Word-count parity** | `python3 scripts/verify_word_counts.py` | Verifies exact original, rewritten, and percentage-reduction metrics in `content/snippets/active-voice-audit.md` (`1,102 → 571` words, `48%` overall) so narrative claims never drift. |
| **2. Social card asset** | `typst compile content/templates/social.typ` | Compiles deterministic vector OpenGraph preview cards from Typst templates. |
| **3. Style and spelling gates** | `vale docs/ content/snippets/` and `cspell "docs/**/*.md" "content/snippets/*.md"` | Enforces Google Developer Documentation Style Guide rules and custom biology spell-checking across all pages and single-source snippets, halting the build on any alert or unknown term. |
| **4. Strict static build** | `python3 -m mkdocs build --strict` | Rejects unresolved snippet paths (`check_paths: true`), broken relative links, and invalid Markdown extensions. |
| **5. Sitemap synchronization** | Sitemap post-processor | Injects the standalone `/publications/` bibliography app into `sitemap.xml` and refreshes `sitemap.xml.gz`. |
| **6. Offline HTML and asset QA** | `python3 scripts/check.py` | Parses every built HTML page to verify canonical URLs, internal anchors, `alt` text, sitemap parity, and exact public PDF allowlisting. |

---

## 4. Automated Quality Gates

### 4.1 Style & Terminology Linting (`Vale` + `cspell`)

Prose rules live directly in version control (`portfolio/.vale.ini` and `portfolio/styles/Google/`):

```ini
StylesPath = styles
MinAlertLevel = warning
Packages = Google

[*.md]
BasedOnStyles = Vale, Google
Vale.Spelling = NO
Google.Acronyms = NO
Google.Headings = NO
Google.FirstPerson = NO
Google.We = NO
Google.Colons = NO
Google.Ellipses = NO
```

- **Active voice and clarity:** `Vale` flags Latin abbreviations, passive or wordy constructions, optional plurals, and punctuation errors directly inside `build.sh`. Rules incompatible with personal portfolio prose or verbatim regulatory quotes (`Google.FirstPerson`, `Google.We`, `Google.Colons`, and `Google.Ellipses`) are explicitly turned off in version control rather than ignored manually.
- **Domain terminology control:** `cspell.json` pairs standard English spell-checking with `dictionary.txt` covering molecular biology, IVD standards, and analytical chemistry terms so scientific accuracy passes cleanly without suppressing real typos.

### 4.2 Offline Site Integrity Verification (`scripts/check.py`)

Before syncing output to the GitHub Pages deployment root, `scripts/check.py` parses every generated HTML document using Python's `HTMLParser` and enforces five hard invariants:

1. **Canonical URL exactness:** every `index.html` must declare `<link rel="canonical">` matching its live `https://troyhinkley.com/...` URL.
2. **Zero dead internal links or fragments:** every internal `href`, `src`, and `#anchor` target must resolve to an existing built file and DOM `id`.
3. **Accessibility compliance:** every `<img>` tag must include an `alt` attribute.
4. **Sitemap completeness:** `sitemap.xml` must match the exact set of public HTML pages plus `/publications/`.
5. **Public PDF allowlist:** only explicitly approved PDFs (`CDC-Flu-SC2-QRG-v5.pdf` and `troy-hinkley-resume.pdf`) may exist in the public build tree. This rule prevents accidental exposure of draft or tailored resume files.

### 4.3 Companion Print-PDF Verification (`verify_pdfs.py`)

Outside the static-site build, local Typst deliverables (resumes and cover letters compiled from shared Typst libraries) pass through a dedicated macOS `PDFKit` verification script (`verify_pdfs.py`) before distribution:

| QA check | Automated assertion |
| :--- | :--- |
| **Page budget** | Enforces `1 page` for cover letters and `2 pages` for resumes. |
| **Character integrity** | Scans extracted selectable text for zero `U+FFFD` replacement glyphs and zero soft-hyphen (`U+00AD`) copy-paste corruption. |
| **Clickable URI annotations** | Verifies every required `mailto:`, portfolio, LinkedIn, and GitHub link is embedded as a live PDF URI annotation. |
| **Metadata and timeline hygiene** | Confirms non-empty PDF `Title` metadata, fixed header subtitle, and verified dates with no leftover template strings. |

---

## 5. Verification Command Reference

Run the complete local verification suite before pushing any change:

```bash
# 1. Run deterministic lint (Vale + cspell) + Typst + strict MkDocs build + check.py QA gate
bash portfolio/build.sh

# 2. Verify external DOI and regulatory source URLs on demand
python3 portfolio/scripts/check_external_links.py
```

<div class="cta-row" markdown="1">
[View Source Repository on GitHub ↗](https://github.com/troyhinkley/portfolio){ .md-button .md-button--primary target="_blank" rel="noopener" }
[Custom QRG](custom-qrg.md){ .md-button }
[Gap Analysis](gap-analysis.md){ .md-button }
</div>
