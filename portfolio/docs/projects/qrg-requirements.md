---
title: "QRG Requirements"
description: "Regulatory, usability (IEC 62366-1), layout, and QA requirements for authoring laminated benchtop Quick Reference Guides for professional-use IVD molecular assays."
tags:
  - Scientific Technical Writing
  - Quick Reference Guide
  - IVD
  - IEC 62366-1
  - FDA 21 CFR 809.10
  - ISO 18113
  - ISO 20417
---

# QRG Requirements

!!! info "Regulatory Status of a Quick Reference Guide"
    A benchtop Quick Reference Guide (QRG) is **regulated accompanying labeling** under FDA, ISO, and IEC standards.

    Every volume, temperature, warning, and acceptance criterion on a QRG must match the controlled Instructions for Use (IFU) with **zero contradictions**.

## 1. Governing Standards & Scope

| Standard or regulation | Role in benchtop QRG design |
| :--- | :--- |
| **FDA `21 CFR 809.10`** | Governs US IVD labeling consistency, mandatory statutory notices (`IVD`, `Rx only`), and symbols glossary alignment. |
| **`ISO 18113-1/-2:2022`** | Primary international standard for IVD reagent information supplied by the manufacturer (takes precedence over `ISO 20417` for IVDs). |
| **`ISO 20417:2026`** | Horizontal medical device labeling standard reinforcing information as a risk-control measure, cross-format consistency, and label/accompanying-doc durability. |
| **`ISO 15223-1:2021 + Amd 1:2025`** | Standardized graphical symbols (`IVD`, `REF`, `LOT`, temperature limits, consult IFU) so critical notices scan cleanly without clutter. |
| **`IEC 62366-1:2015 + A1:2020`** | Usability engineering standard requiring labeling to mitigate foreseeable use errors on **critical tasks** in the real clinical lab environment. |
| **`ISO 14971`** | Risk management framework linking high-severity use hazards (for example, guanidine + bleach gas generation, carryover contamination, and missed QC failures) to prominent QRG warnings. |

!!! warning "Mandatory Subordination Rule"
    A QRG **supplements** the IFU for trained operators performing routine runs. Every QRG must display a prominent notice instructing users to consult the complete IFU before initial use and for full warnings, limitations, and performance data.

## 2. Mandatory Identification & Document Control Block

Place this compact metadata strip in the header and/or footer of every page so the laminated card stays traceable under a Quality Management System (QMS):

- **Proprietary Assay Name** (exact match to IFU Section 1) and **Document Title** (for example, *Benchtop Quick Reference Guide*).
- **Catalogue Numbers (`REF`)** and **Regulatory Status Symbols** (`IVD`, `Rx only` where applicable).
- **Mandatory Consult-IFU Notice:** *"For routine reference only. Consult the full Instructions for Use (`[IFU Doc ID]`) for complete warnings, precautions, limitations, and performance characteristics."* (Include the `ISO 15223-1` Consult IFU symbol `5.4.3` where appropriate.)
- **Document Control:** Unique QRG Document ID (for example, `QRG-LB-122`), Revision Number, Effective Date (`YYYY-MM-DD` per `ISO 8601`), and parent IFU Revision reference so labs can detect out-of-date bench cards during audits.
- **Page Numbering:** `Page X of Y` using Arabic numerals on every page.
- **Legal Manufacturer & Technical Support Contact** (email/phone/eIFU URL) in the page footer.

## 3. Required Benchtop Content (Critical-Task Focus)

Structure the QRG in strict **chronological bench workflow order**, covering only the high-frequency, high-risk tasks an operator needs at the hood or thermocycler:

### 3.1 Critical Safety & Contamination Controls (Top of Page 1)
- **Immediate Hazards:** Chemical incompatibilities (for example, *Never mix guanidine lysis buffers with bleach*), biohazard/BSL requirements, and required PPE.
- **Contamination & Cold-Chain Rules:** Unidirectional workflow (Pre-PCR → Extraction → Positive Control), cold-block requirement (`2 °C to 8 °C`), and surface decontamination aligned strictly with the cleared IFU and site EHS SOPs (never alter chemical decontamination sequences unilaterally on a QRG without formal IFU change control).

### 3.2 Pre-Run Prep & Master Mix Recipe
- **Reagent Prep & Mixing Rules:** Thaw/aliquot limits, inversion/pipetting counts, centrifugation speed/time, and explicit prohibitions (for example, **Do not vortex**).
- **Master Mix Table:** Exact per-reaction volumes, reagent addition order, overage formula (for example, `N = n + 2` for `n ≤ 48`; `N = n + 4` for `n > 48`), and final reaction volume (`20 µL` mix + `5 µL` RNA = `25 µL`).

### 3.3 Visual Plate / Strip Map & Addition Sequence
- **Graphical 96-Well Plate or 8-Tube Strip Map** clearly marking `NTC`, `HSC`, clinical specimens, and `Positive Control` wells.
- **Strict Addition & Capping Order:** Add `NTC` first (cap immediately) → Clinical specimens & `HSC` → Positive control last (in separate area). Include optical-cap reminders (*Never label tube tops; do not use adhesive film*).

### 3.4 Instrument Setup & Thermal Cycling Profile
- **Validated Instrument & Software Version** (for example, ABI 7500 Fast Dx, SDS `v1.4.1`, `Standard 7500` mode, `25 µL` reaction volume, `Passive Reference: none`).
- **Optical Detector Table:** Target name, reporter dye, and quencher setting.
- **Thermal Cycling Table:** Stage, temperature, duration, cycle count, and **highlighted data-collection step**.

### 3.5 Quality Control Pass/Fail Gate
- **Evaluate Controls First:** Compact pass/fail table listing every required run control (`Positive Control`, `HSC`, `NTC`), expected `+`/`−` pattern, and exact `Ct` cutoffs (for example, `< 40.00 Ct` viral and `< 35.00 Ct` RP).
- **Immediate Failure Action:** One-line rule for what to invalidate and repeat if any control fails.

### 3.6 Result Interpretation Matrix
- **Scannable Call Table:** Every valid/invalid target combination (`+`/`−`), exact clinical report call, and required next action (report vs. repeat RT-PCR / re-extract / request new specimen).

## 4. What to Exclude (Scope Discipline)

Keep the QRG fast to scan by **excluding** material that belongs strictly in the full IFU:

- Epidemiology, disease background, and full assay mechanism prose.
- Full analytical/clinical performance studies (LoD, inclusivity, exclusivity, clinical agreement tables).
- Exhaustive alternate extraction platform tables (reference the primary workflow and point to the full IFU for alternate qualified platforms).
- Bibliography and full regulatory/EUA legal boilerplate.

## 5. Usability, Typography & Physical Print Standards

Design for a gloved operator standing at a biosafety cabinet under fluorescent lab lighting:

- **Length & Format:** Strictly **1 page (single-sided)** or **2 pages (front-and-back single laminated card)** on US Letter (`8.5 × 11 in` portrait or `11 × 8.5 in` landscape) or A4. Never let a benchtop QRG spill onto an awkward Page 3.
- **Writing Style:**
  - Use **imperative, active voice** (*"Pipette 20 µL master mix,"* rather than *"20 µL of master mix should be pipetted"*).
  - Limit each numbered step to **one action** (or at most two closely coupled actions) and **one instruction per sentence**.
  - Bold critical numbers, cutoffs, and negative prohibitions (**Do not vortex**, **`< 40.00 Ct`**).
- **Typography & Contrast:**
  - Clean sans-serif body font (for example, `Inter`, `Source Sans 3`, or `Helvetica`) at **9–10 pt minimum** (never shrink body text below 8.5 pt to force a fit).
  - Use **tabular numerals** (`tabular-nums`) and **SI units** (`µL`, `°C`, `× g`, `min`, `s`) consistently in all tables.
  - High contrast (dark text on white/light-tinted backgrounds); never rely on color alone to convey pass/fail or hazard status; pair color with bold labels (`PASS`, `FAIL`, `WARNING`, `+`/`−`) for color-blind accessibility and B&W printing.
- **Symbols:** Use official `ISO 15223-1` vector/SVG symbols or standard text codes (`IVD`, `REF`, `Rx only`), and avoid Unicode emojis.
- **Lamination & Lab Durability (`ISO 20417:2026`):** Maintain at least `0.5 in` (`12.7 mm`) outer margins so laminated edges seal cleanly without clipping text and cards withstand routine `10%` bleach / `70%` ethanol wipe-downs.

## 6. Pre-Release QA & Traceability Checklist

Run this audit before releasing any QRG alongside an IFU:

- [ ] **1:1 Numerical Parity:** Every volume, temperature, time, speed (`× g`), and `Ct` cutoff matches the parent IFU verbatim.
- [ ] **Zero Contradictions:** No step, warning, or interpretation rule conflicts with or weakens the parent IFU.
- [ ] **Mandatory Notices Present:** `IVD`, `Rx only` (if applicable), `REF`, Consult-IFU disclaimer, Document ID, Revision, parent IFU Revision, and `YYYY-MM-DD` Effective Date appear clearly.
- [ ] **Safety Prominence:** Chemical (guanidine/bleach) and biohazard warnings appear *before* the procedural steps where the hazard occurs.
- [ ] **QC Gate Enforced:** Control acceptance criteria appear *before* the clinical specimen interpretation table.
- [ ] **Active Voice & Scannability:** Every procedural step starts with an imperative verb; no dense prose paragraphs.
- [ ] **Print Proofed:** Exported PDF fits cleanly on **1–2 pages** with zero orphaned headings, clipped tables, or sub-9 pt body text.

<div class="cta-row" markdown="1">
[View Custom QRG (v5) →](custom-qrg.md){ .md-button .md-button--primary }
[Gap Analysis](gap-analysis.md){ .md-button }
[Active-Voice Rewrite](active-voice-rewrite.md){ .md-button }
</div>
