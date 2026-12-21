---
description: A single Markdown brief rendered for the web and PDF with MkDocs, Pandoc and Typst.
---
# One source, two formats

I maintain the editorial brief below in a single Markdown file. MkDocs includes that file on this page, and Pandoc converts the same text for a Typst print layout (`editorial-brief.pdf`) so both editions stay in sync.

[Compare the PDF edition](../assets/pdf/editorial-brief.pdf){ .md-button .md-button--primary }

<div class="paper" markdown="1">
--8<-- "brief.md"
</div>

## How I check a release

The build stops if a shared file is missing. It recalculates editing metrics, rebuilds the PDF and preview, then checks the generated site for broken internal links and missing assets. The final review is visual. I check page breaks in print and read the web edition at phone width.

[See the project behind the brief →](case-study.md)
