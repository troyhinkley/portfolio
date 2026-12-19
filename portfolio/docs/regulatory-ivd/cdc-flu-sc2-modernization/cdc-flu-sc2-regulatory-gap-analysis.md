---
title: "Regulatory Gap Analysis — CDC Flu SC2 EUA IFU vs. FDA 21 CFR 809.10 & ISO 18113-2:2022"
description: "Clause-by-clause regulatory gap analysis and editorial QA audit evaluating the 78-page CDC Influenza SARS-CoV-2 Multiplex Assay EUA IFU (LB-122 Rev 06) against commercial FDA 21 CFR 809.10 and ISO 18113-2:2022 requirements."
tags:
  - Regulatory Writing
  - Gap Analysis
  - FDA 21 CFR 809.10
  - ISO 18113
  - IVDR
  - Quality Assurance
  - Portfolio Sample
---

# Regulatory Gap Analysis — CDC Flu SC2 EUA IFU (`LB-122 Rev 06`)

!!! info "Audit Scope & Purpose"
    This gap analysis evaluates the public-domain **CDC Influenza SARS-CoV-2 (Flu SC2) Multiplex Assay EUA IFU (`LB-122 Rev 06`, Effective August 6, 2024, 78 pages)** against the commercial strict-superset standard defined in the [Combined FDA 21 CFR 809.10 + ISO 18113 (2022) Guide](../fda-iso-18113-combined-ivd-labeling-agent-guide.md). It identifies what can be carried forward verbatim, what requires structural conversion, and which commercial compliance gaps require new verification or regulatory data before full 510(k)/IVDR commercialization.

## 1. Executive Summary

Transitioning an Emergency Use Authorization (EUA) IFU to a commercial US/EU **Global Core IFU** is not a copy-edit—it requires re-sequencing sections to meet FDA's locked `809.10(b)` order, closing missing commercial validation and labeling elements, and correcting document-control defects accumulated across rapid pandemic revisions.

| Audit Dimension | Source EUA (`LB-122 Rev 06`) | Modernized Global Core IFU |
| :--- | :--- | :--- |
| **Regulatory Basis** | FDA Section 564 EUA (US emergency use only) | Commercial `21 CFR 809.10(b)` + `ISO 18113-1/-2:2022` |
| **Length & Structure** | 78 pages; non-standard section order; 26 pages of screenshot appendices | Streamlined 15-section Markdown IFU with modular reference tables |
| **Compliance Status** | 9 sections Partially/Fully Met; **6 Commercial Gaps** identified | 100% of required sections mapped; all 6 commercial gaps explicitly flagged via `[PLACEHOLDER]` |
| **Editorial / QA Defects Found** | **5 verified defects** (arithmetic error, broken page cross-refs, truncated sentence, typos, inconsistent headers) | All 5 defects documented and resolved in the modernized draft |

## 2. Clause-by-Clause Regulatory Gap Matrix

Status key: **Pass** (meets commercial requirement) | **Restructure** (data exists in EUA but out of order or incomplete) | **Gap** (missing from EUA; requires new commercial data or regulatory assignment).

| Unified Section | FDA `809.10` / `ISO 18113-2:2022` Requirement | Status in `LB-122 Rev 06` | Source Evidence & Gap Details | Remediation Action |
| :--- | :--- | :---: | :--- | :--- |
| **1. Name & Identification** | `809.10(b)(1)`, `ISO 18113-2 7.2, 5.2.3` | **Restructure** | Cover (p. 1) lists proprietary name and 4 `REF` numbers, but lacks **UDI-DI / UDI-PI** and formal established name | Added established name and `[PLACEHOLDER]` for commercial UDI-DI |
| **2. Intended Use** | `809.10(b)(2)`, `ISO 18113-2 7.3` | **Restructure** | Page 3 includes full qualitative intended use, matrices, and CLIA high-complexity limit, but is wrapped in EUA emergency-declaration language | Stripped Section 564 EUA language; retained clinical matrices, differential diagnosis purpose, and professional-use scope |
| **3. Summary & Explanation** | `809.10(b)(3)` | **Restructure** | Page 3–4 summarizes epidemiology but omits keyed literature citations and a balanced merits/limitations comparison | Condensed into balanced merits/limitations summary with keyed references |
| **4. Principles of Procedure** | `809.10(b)(4)`, `ISO 18113-2 7.4` | **Pass** | Page 4 clearly describes 5'-nuclease TaqMan rRT-PCR and genomic targets (`N`, `M1`, `NS2`, `RP`) | Converted passive prose to active voice and added target summary table |
| **5a. Reactive & Nonreactive Ingredients** | `809.10(b)(5)(i)`, `ISO 18113-2 7.6` | **Gap** | Pages 5–6 list nmol/volume for primers/probes and copies/µL for SC2PC, but **omit nonreactive ingredients** (buffers, preservatives, stabilizers) | Retained verified reactive specs; flagged missing nonreactive ingredient declarations with `[PLACEHOLDER]` |
| **5b. Warnings, Residual Risks & Disposal** | `809.10(b)(5)(ii)`, `ISO 18113-2 7.10`, `Part 1 4.8` | **Restructure** | Pages 7, 9–10 include `"For In Vitro Diagnostic Use"`, `"Rx Only"`, guanidine-bleach warning, and BMBL precautions, but lack structured `ISO 14971` residual-risk framing | Consolidated into Section 5.2 with explicit residual-risk and hazardous-waste disposal statements |
| **5c. Reagent Prep & Post-Opening Stability** | `809.10(b)(5)(iii)–(vi)`, `ISO 18113-2 7.8, 7.9` | **Gap** | Pages 10, 13–15 define `≤ −20 °C` unopened storage and 3-week thawed primer/probe stability at `2–8 °C`, but **omit validated post-rehydration shelf life for SC2PC** and formal deterioration indicators | Tabulated verified storage limits; flagged missing SC2PC post-rehydration shelf life with `[PLACEHOLDER]` |
| **6. Instruments & Cybersecurity** | `809.10(b)(6)`, `ISO 18113-3 7.2.2, 7.9` | **Gap** | Pages 20–23 and Appendices A–B cover ABI 7500 Fast Dx SDS v1.4.1 setup, but **omit instrument cybersecurity / LIS security controls** required in ISO 18113-3:2022 | Summarized instrument parameters in Section 6; flagged cybersecurity reference with `[PLACEHOLDER]` |
| **7. Specimen Collection & Stability** | `809.10(b)(7)`, `ISO 18113-2 7.11` | **Gap** | Pages 11–12 specify synthetic swabs, VTM/UTM, and IATA UN 3373 shipping, but **delegate specimen hold times to an external CDC webpage** instead of stating validated hours/temperatures in the IFU | Retained swab/media/IATA rules; flagged missing in-document specimen stability times with `[PLACEHOLDER]` |
| **8a. Procedure & Final Reaction Stability** | `809.10(b)(8)(i)–(iv)`, `ISO 18113-2 7.7, 7.12` | **Restructure** | Pages 6–8, 16–23 provide complete extraction, master mix, plate map, and cycling protocols, but split materials across 3 non-adjacent sections and omit max pre-run plate hold time | Consolidated into sequential Section 8 with clean reagent & cycling tables; flagged pre-run hold time |
| **8b. Calibration & Metrological Traceability** | `809.10(b)(8)(v)`, `ISO 18113-2 7.5` | **Gap** | Qualitative assay (no standard curve), but **no `ISO 17511` metrological traceability statement** for control materials (`SIPC`/`SC2PC`) | Added traceability subsection with `[PLACEHOLDER]` for WHO/certified reference material linkage |
| **8c. Quality Control** | `809.10(b)(8)(vi)`, `ISO 18113-2 7.13` | **Pass** | Pages 28–29 and 33 clearly define `Combined FluSC2PC`, `HSC`, `NTC`, Ct cutoffs (`< 40.00` / `< 35.00`), and failure actions | Consolidated scattered QC rules (pp. 28–29 & 33) into Section 8.5 |
| **9. Results & Interpretation** | `809.10(b)(9)`, `ISO 18113-2 7.14, 7.15` | **Pass** | Pages 24–31 provide full SDS v1.4.1 analysis steps and 9-row multiplex interpretation matrix | Streamlined into active-voice Section 9 with unified interpretation table |
| **10. Limitations & Interferents** | `809.10(b)(10)`, `ISO 18113-2 7.18` | **Gap** | Pages 33–34 explicitly disclose that **no interference study for common cold medications was performed** (`p. 34`) | Preserved limitation verbatim; flagged commercial `CLSI EP07` interferent study requirement |
| **11. Expected Values (Biological Reference Intervals)** | `809.10(b)(11)`, `ISO 18113-2 7.17`, `Part 1 3.1.9` | **Gap** | **Section completely absent** from `LB-122 Rev 06` | Added Section 11 using ISO-compliant *biological reference interval* terminology |
| **12. Performance Characteristics** | `809.10(b)(12)`, `ISO 18113-2 7.16` | **Restructure** | Pages 35–51 contain rich LoD, FDA Reference Panel, inclusivity, exclusivity, co-infection, extraction bridging, and clinical studies, but **lack a multi-day precision/reproducibility study** | Structured into ISO's 3 sub-clauses (`12.1 Analytical`, `12.2 Clinical`, `12.3 Measuring Interval`); flagged precision study gap |
| **13. Bibliography** | `809.10(b)(13)`, `ISO 18113-2 7.19` | **Gap** | **No formal Bibliography section**; external references (BMBL, CLSI MM13-A, CDC guidelines) appear only as unkeyed inline mentions | Created keyed Section 13 Bibliography |
| **14. Symbols Glossary, Manufacturer & Auth Rep** | `809.10(b)(14), (g)(3)(ii)`, `ISO 18113-2 7.1` | **Gap** | Cover (p. 1) lists CDC Atlanta address and p. 52 lists email support, but **no 4-column `ISO 15223-1` symbols glossary**, **no `EC REP`**, and **no EU IVDR serious-incident reporting notice** | Built compliant 4-column symbols glossary and added `EC REP` placeholder + EU vigilance notice |
| **15. Document Control & Revision History** | `809.10(b)(15)`, `ISO 18113-2 7.20`, `Part 1 4.7` | **Pass** | Page 1 states Effective Date (`August 6, 2024`) and Page 52 contains a complete Revision History table (`Rev 00`–`06`) | Harmonized dates to `ISO 8601-1` (`YYYY-MM-DD`) and standardized document control block |

## 3. Editorial & QA Defects Caught in Source PDF (`LB-122 Rev 06`)

During primary-source verification of `EUA-CDC-Multiplex-ifu.pdf`, five concrete editorial and quality defects were identified—illustrating why human SME/technical-writer QA remains essential even on agency-authored labeling:

1. **Arithmetic Discrepancy in Clinical Sample Count (Page 46):** The Clinical Evaluation paragraph states *"A total of 104 positive specimens (33 SARS-CoV-2 positive, 30 influenza A positive, 30 influenza B positive) and 11 negative specimens..."* However, `33 + 30 + 30 = 93` positive specimens, and `93 + 11 = 104` *total* specimens. The modernized IFU corrects this to report the exact verified subgroup counts (`33 + 30 + 30` positive and `11` negative).
2. **Broken Internal Page Cross-References (Page 29):** The Results Interpretation Guide directs users to *"See pages 15 and 49 for referral and contact information."* In `LB-122 Rev 06`, Specimen Referral is actually on **Page 12** and Contact Information is on **Page 52** (stale page numbers left over from an earlier revision).
3. **Truncated Sentence Fragment (Page 10):** Under Warnings and Precautions, a paragraph begins mid-sentence with lowercase *"minimize the risk of cross-contamination between samples, and the inadvertent introduction of nucleases..."* where the opening clause was accidentally dropped during PDF layout.
4. **Product Name Typo (Page 46):** The Clinical Evaluation section refers to the *"SARS-CoV-2 Influenza **Multiples** Assay"* instead of *Multiplex Assay*.
5. **Inconsistent Header Dates & Revision Strings (Pages 1–52):** Page 1 displays `LB-122 Rev 06` and `Effective Date: August 6, 2024`, whereas multiple interior headers (e.g., Pages 2, 3, 4, 31, 44–52) render `LB-122 6,` and `Effective Date: August 2024`. Docs-as-code single-sourcing eliminates this entire class of manual Word/PDF header drift.

## 4. Wet-Lab SME & Biosafety Escalations for Commercial Revision

In addition to structural and editorial defects, primary-source molecular biology review identified two procedural instructions in `LB-122 Rev 06` that should be escalated to R&D, EHS, and Regulatory Affairs before commercial release—rather than silently altered on companion labeling (like a benchtop QRG), which must maintain 1:1 parity with the cleared IFU:

1. **Pulse-Vortexing RNA Positive Controls (`SC2PC` & `Combined FluSC2PC`):** `LB-122 Rev 06` directs analysts to *"pulse-vortex"* rehydrated `SC2PC` and assembled `Combined FluSC2PC` (`10 µL SC2PC + 90 µL extracted 1:10 SIPC`). Vortexing RNA solutions increases foaming, risks nucleic acid shearing, and generates micro-aerosols from high-copy positive controls—a major false-positive contamination risk in molecular laboratories. **Recommended remediation:** Validate replacing *"pulse-vortex"* with gentle pipetting to mix followed by brief centrifugation (`2,000 × g, 15 s`), then update both the Global Core IFU and benchtop QRG simultaneously.
2. **Direct `10%` Bleach-to-`70%` Ethanol Decontamination Without Water Rinse (Page 10):** `LB-122 Rev 06` states *"Residual bleach should be removed using 70% ethanol."* Applying ethanol directly onto wet sodium hypochlorite can produce chloroform and chlorinated byproducts inside biosafety cabinets and accelerates stainless-steel corrosion. **Recommended remediation:** Coordinate with EHS and Regulatory Affairs to specify an intermediate water wipe (`10% bleach → nuclease-free water → 70% ethanol → RNase AWAY`) consistently across both the IFU and QRG.

## Related Portfolio Deliverables

<div class="cta-row" markdown="1">
[Active-Voice Rewrite Audit (8 Rewrites) →](cdc-flu-sc2-active-voice-rewrites.md){ .md-button .md-button--primary }
[View the QRG v5 PDF](../../projects/guide.md){ .md-button }
</div>
