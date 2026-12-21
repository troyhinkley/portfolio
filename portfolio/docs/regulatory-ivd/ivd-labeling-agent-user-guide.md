---
title: "User Guide: Using the IVD Labeling Specifications & AI Agent Guides"
description: "Practical instructions for using the FDA 21 CFR 809.10, ISO 18113 (2022), and Dual-Compliant Combined Markdown specifications with AI coding/writing agents and inside a Material for MkDocs portfolio."
tags:
  - Regulatory Writing
  - User Guide
  - AI Agent Instructions
  - IVD
  - Material for MkDocs
---

# User Guide: Using the IVD Labeling Specifications & AI Agent Guides

!!! info "About This Guide"
    This guide explains how to select, feed, and audit the three IVD regulatory specification files in this suite, whether you are using them as an **AI agent instruction set** (in Cline, Cursor, Claude, Gemini, or ChatGPT) or publishing them on a **Material for MkDocs** technical writing portfolio.

## 1. Choosing the Right Specification File

Select the specification that matches your target regulatory market and product status:

| Target Market / Use Case | Specification File to Load | Why |
| :--- | :--- | :--- |
| **US-Only Commercial IVD**, or **RUO / IUO / GPR / ASR** | [FDA 21 CFR 809.10 Guide](fda-21-cfr-809-10-ivd-labeling-agent-guide.md) | Enforces FDA's mandatory 15-section `809.10(b)` order, exact statutory statements (`Rx only`, RUO, IUO, ASR), and `809.10(g)` symbols glossary |
| **EU / IMDRF / International Only** (Non-US) | [ISO 18113 (2022) Guide](iso-18113-2022-ivd-labeling-agent-guide.md) | Routes cleanly across Parts 1–5 (Professional vs. Self-Testing; Reagents vs. Instruments), UDI-DI/PI, IVDR alignment, and ISO 18113-1 terminology |
| **Global / Multi-Market Commercial IVD** (US + EU / IMDRF) | [Combined FDA + ISO 18113 Guide](fda-iso-18113-combined-ivd-labeling-agent-guide.md) | Reconciles both standards into a single strict-superset document using FDA's mandatory section order while embedding all ISO 18113:2022 clauses |

!!! warning "Never Use the Combined Guide for RUO, IUO, GPR, or ASR Products"
    **ISO 18113-1:2022 (Clause 1)** explicitly excludes devices for performance evaluation (IUO), and US categories such as Research Use Only (`809.10(c)(2)(i)`), General Purpose Reagents (`809.10(d)`), and Analyte Specific Reagents (`809.10(e)`) strictly prohibit clinical diagnostic or performance claims. Always use the **FDA-only guide** for those categories.

## 2. How to Use These Files with an AI Agent

Each specification file is engineered to act as a **deterministic system prompt / skill file** that prevents AI agents from reordering statutory sections, paraphrasing legally mandated wording, or hallucinating analytical performance numbers.

### 2.1 Step 1: Gather Your Verified Source Inputs

AI agents must never invent regulatory or scientific data. Before prompting, assemble whatever verified inputs you have from your technical documentation:

- **Product identity:** Proprietary name, established/generic name, catalogue number (`REF`), and UDI-DI (if assigned).
- **Regulatory profile:** Commercial IVD vs. RUO/IUO/ASR, Prescription (`Rx only`) vs. OTC/self-testing, and target markets (US, EU, global).
- **Reagent / instrument specs:** Component list, reactive ingredient concentrations/activities, nonreactive ingredients (buffers, preservatives), storage/stability limits (unopened and in-use), and software/firmware version (for instruments).
- **Assay workflow & performance:** Specimen types, step-by-step protocol, calibration/QC rules, worked calculation formula, biological reference intervals, analytical/clinical performance summaries, and risk-file residual risks (`ISO 14971`).

!!! tip "Drafting Early in Product Development"
    You do not need every final validation number to start. Because all three guides enforce a **zero-hallucination guardrail**, the agent will insert explicit `[PLACEHOLDER: <exact source data required>]` tags wherever verified inputs are missing, turning the draft into an actionable gap-analysis template for your R&D and Regulatory Affairs teams.

### 2.2 Step 2: Attach the Specification File to Your Agent

Load **one** specification file into the agent's context window using the method appropriate to your tool:

- **VS Code + Cline / Cursor:** Reference the file directly in your prompt (e.g., `@fda-21-cfr-809-10-ivd-labeling-agent-guide.md`) or place it inside your project's `.clinerules/` or `.cursor/rules/` folder.
- **Claude Projects / Custom GPTs / Gemini Gems:** Upload the chosen `.md` file as a permanent Knowledge / System Instruction file.
- **One-Off Chat Session:** Attach the `.md` file alongside your source notes (e.g., assay SOP, verification report, or SDS) in the same message.

### 2.3 Step 3: Prompt the Agent for Drafting or Auditing

Use a scoped prompt that names the deliverable type (IFU, outer container label, immediate container label, or compliance audit) and points to your source material:

```markdown
Using the attached specification (`fda-iso-18113-combined-ivd-labeling-agent-guide.md`),
draft a dual-compliant (US FDA + EU/ISO 18113-2:2022) Instructions for Use (IFU)
for a professional-use, prescription (Rx only) quantitative RT-qPCR assay kit.

Source inputs:
- [Attach or paste assay SOP, component table, and validation summary]

Instructions:
1. Complete the Mandatory Pre-Drafting Intake first and list any missing inputs.
2. Follow the exact mandatory section sequence in the specification.
3. Insert `[PLACEHOLDER: ...]` for any unprovided data; do not estimate or invent values.
4. Run the Pre-Delivery Compliance Audit Checklist at the end and report pass/gap status.
```

#### Auditing an Existing Draft

```markdown
Audit the attached draft IFU against `fda-21-cfr-809-10-ivd-labeling-agent-guide.md`.
Output a gap table listing: (1) CFR citation, (2) requirement, (3) current status
(Pass / Partial / Missing / Non-Compliant), and (4) exact remediation wording.
```

### 2.4 Step 4: Human SME & Regulatory Review

Treat the agent's output as a **structured first draft** that requires SME and regulatory review before release:

1. Search the draft for `[PLACEHOLDER:` and replace every token with verified data from controlled Quality Management System (QMS) records.
2. Verify all **verbatim mandatory statements** character-for-character against Section 2 of the FDA guide (or the Combined guide).
3. Confirm that every reagent volume and test count on the outer label matches the IFU procedure mathematically.
4. Route the finalized document through formal Design Control / Regulatory Affairs / Quality Assurance sign-off.

## 3. Deploying on Material for MkDocs

All four files in this suite are pre-formatted for **Material for MkDocs** with standard YAML frontmatter (`title`, `description`, `tags`), `##` / `###` heading depth compatible with `toc_depth: 2`, native `admonition` callouts, `pymdownx.tasklist` checkboxes, and raw-HTML-free tables.

### 3.1 Required `mkdocs.yml` Extensions

Ensure these built-in extensions are enabled in your `mkdocs.yml`:

```yaml
markdown_extensions:
  - admonition
  - tables
  - toc:
      permalink: true
      toc_depth: 2
  - pymdownx.superfences
  - pymdownx.tasklist:
      custom_checkbox: true
```

### 3.2 Recommended Navigation Structure

Place all four `.md` files in a dedicated subfolder (for example, `docs/regulatory-ai-specs/`) and register them in `mkdocs.yml`:

```yaml
nav:
  - Regulatory AI Specs:
      - User Guide: regulatory-ai-specs/ivd-labeling-agent-user-guide.md
      - FDA 21 CFR 809.10: regulatory-ai-specs/fda-21-cfr-809-10-ivd-labeling-agent-guide.md
      - ISO 18113 (2022): regulatory-ai-specs/iso-18113-2022-ivd-labeling-agent-guide.md
      - Combined Global (FDA + ISO): regulatory-ai-specs/fda-iso-18113-combined-ivd-labeling-agent-guide.md
```

## 4. Portfolio Presentation Tips

- **Lead with the User Guide:** Setting this guide as the entry page gives hiring managers immediate context on *why* these regulatory specifications are structured for execution.
- **Pair with a Live Sample:** Link a sample IFU generated using one of these specifications (such as an RT-qPCR assay IFU) to demonstrate end-to-end docs-as-code regulatory authoring.
- **Highlight the Conflict Resolution:** Point reviewers to Section 2 of the [Combined FDA + ISO 18113 Guide](fda-iso-18113-combined-ivd-labeling-agent-guide.md), which reconciles statutory US section ordering with ISO 18113:2022 terminology and UDI rules is a hallmark of senior IVD technical writing.
