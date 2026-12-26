---
title: "Gap Analysis"
description: "Independent editorial review and clause-by-clause regulatory gap analysis of the 78-page CDC Influenza SARS-CoV-2 Multiplex Assay EUA IFU (LB-122 Rev 06) against FDA 21 CFR 809.10 and ISO 18113-2:2022."
---
# Gap Analysis

**Independent case study** · CDC Flu SC2 Multiplex Assay · Scientific technical writing

This review evaluates the public-domain **CDC Influenza SARS-CoV-2 (Flu SC2) Multiplex Assay EUA IFU (`LB-122 Rev 06`, Effective August 6, 2024, 78 pages)** against commercial **FDA 21 CFR 809.10** and **ISO 18113-2:2022** labeling requirements. It documents what can carry forward as written, what requires restructuring, which commercial gaps need new verification data, and where editorial changes stop pending confirmation from the data owner. This was a self-directed exercise; the CDC did not commission or approve it.

## 1. Executive Summary

Transitioning an Emergency Use Authorization (EUA) IFU to a commercial US/EU **Global Core IFU** requires re-sequencing sections to meet FDA's locked `809.10(b)` order, closing missing commercial validation and labeling elements, and resolving document-control defects accumulated across rapid pandemic revisions.

| Audit dimension | Source EUA (`LB-122 Rev 06`) | Recommended commercial IFU target |
| :--- | :--- | :--- |
| **Regulatory Basis** | FDA Section 564 EUA (US emergency use only) | Commercial `21 CFR 809.10(b)` + `ISO 18113-1/-2:2022` |
| **Length &amp; Structure** | 78 pages; non-standard section order; 26 pages of screenshot appendices | Streamlined 15-section Markdown IFU with modular reference tables |
| **Compliance Status** | **4 Pass, 6 Restructure, 9 Commercial Gaps** across 19 mapped clauses | Map all 19 clauses; flag all 9 commercial gaps with `[SOURCE NEEDED]` |
| **Editorial / QA Defects Found** | **5 verified defects** (count discrepancy, broken page cross-refs, truncated sentence, typos, inconsistent headers) | Document all 5 defects; fix confirmed typos and broken cross-references, and flag the page 46 count discrepancy pending data-owner confirmation |

## 2. Editorial &amp; QA Defects Caught in Source PDF (`LB-122 Rev 06`)

Direct review of the public [FDA EUA IFU PDF (`LB-122 Rev 06`)](https://www.fda.gov/media/139743/download) surfaced five editorial and quality defects in the agency-authored labeling:

1. **Arithmetic Discrepancy in Clinical Sample Count (Page 46):** The Clinical Evaluation paragraph states *"A total of 104 positive specimens (33 SARS-CoV-2 positive, 30 influenza A positive, 30 influenza B positive) and 11 negative specimens..."* The positive subgroups sum to `93`, and `93 + 11 = 104` *total* specimens. It would be easy to replace "positive" with "total," which would make the sentence read cleanly, but it would also resolve a question the text alone cannot answer. I preserve the original wording in the review record and flag the passage with `[SOURCE NEEDED]` pending confirmation from the data owner.
2. **Broken Internal Page Cross-References (Page 29):** The Results Interpretation Guide directs users to *"See pages 15 and 49 for referral and contact information."* In `LB-122 Rev 06`, Specimen Referral is on **Page 12** and Contact Information is on **Page 52** (stale page numbers left over from an earlier revision).
3. **Truncated Sentence Fragment (Page 10):** Under Warnings and Precautions, a paragraph begins mid-sentence with lowercase *"minimize the risk of cross-contamination between samples, and the inadvertent introduction of nucleases..."* where the opening clause was dropped during PDF layout.
4. **Product Name Typo (Page 46):** The Clinical Evaluation section refers to the *"SARS-CoV-2 Influenza **Multiples** Assay"* instead of *Multiplex Assay*.
5. **Inconsistent Header Dates &amp; Revision Strings (Pages 1–52):** Page 1 displays `LB-122 Rev 06` and `Effective Date: August 6, 2024`, whereas multiple interior headers (for example, Pages 2, 3, 4, 31, and 44–52) render `LB-122 6,` and `Effective Date: August 2024`. Docs-as-code single-sourcing eliminates this class of manual header drift.

## 3. Procedural Items Flagged for SME &amp; EHS Review

Bench-level molecular biology review also flagged two procedural instructions in `LB-122 Rev 06` for discussion with R&amp;D, EHS, and Regulatory Affairs during commercial transition. Because companion labeling must stay aligned with the cleared IFU, neither change should be made unilaterally without formal validation and change control:

1. **Mixing Method for RNA Positive Controls (`SC2PC` &amp; `Combined FluSC2PC`):** `LB-122 Rev 06` instructs analysts to *"pulse-vortex"* rehydrated `SC2PC` and assembled `Combined FluSC2PC` (`10 µL SC2PC + 90 µL extracted 1:10 SIPC`). While pulse-vortexing is common validated IFU practice, high-copy positive controls can foam or aerosolize during vigorous mixing. **SME review question:** Confirm with R&amp;D whether gentle pipetting plus brief centrifugation (`2,000 × g, 15 s`) is an acceptable validated alternative for commercial labeling, and keep the IFU and benchtop QRG aligned.
2. **Bleach-to-Ethanol Surface Decontamination Sequence (Page 10):** `LB-122 Rev 06` states *"Residual bleach should be removed using 70% ethanol."* Wiping residual sodium hypochlorite directly with ethanol can accelerate stainless-steel corrosion and generate trace chlorinated byproducts inside biosafety cabinets. **EHS review question:** Confirm with EHS and Regulatory Affairs whether commercial labeling should specify an intermediate water wipe (`10% bleach → nuclease-free water → 70% ethanol → RNase AWAY®`) across both the IFU and QRG. *(Note: The current independent portfolio QRG v5 illustrates the water-rinse option alongside an instruction to follow site SOPs; a planned v6 update harmonizes the QRG text directly with the cleared IFU and adds an ISO 8601 Effective Date.)*

## 4. Clause-by-Clause Regulatory Gap Matrix

Status key: **Pass** (meets commercial requirement) | **Restructure** (data exists in EUA but out of order or incomplete) | **Gap** (missing from EUA; requires new commercial data or regulatory assignment).

| Unified section | FDA `809.10` / `ISO 18113-2:2022` requirement | Status in `LB-122 Rev 06` | Source evidence and gap details | Recommended remediation |
| :--- | :--- | :---: | :--- | :--- |
| **1. Name &amp; Identification** | `809.10(b)(1)`, `ISO 18113-2 7.2, 5.2.3` | **Restructure** | Cover (p. 1) lists proprietary name and 4 `REF` numbers, but lacks **UDI-DI / UDI-PI** and formal established name | Add established name and `[SOURCE NEEDED]` placeholder for commercial UDI-DI |
| **2. Intended Use** | `809.10(b)(2)`, `ISO 18113-2 7.3` | **Restructure** | Page 3 includes full qualitative intended use, matrices, and CLIA high-complexity limit, but is wrapped in EUA emergency-declaration language | Strip Section 564 EUA language; retain clinical matrices, differential diagnosis purpose, and professional-use scope |
| **3. Summary &amp; Explanation** | `809.10(b)(3)` | **Restructure** | Page 3–4 summarizes epidemiology but omits keyed literature citations and a balanced merits/limitations comparison | Condense into balanced merits/limitations summary with keyed references |
| **4. Principles of Procedure** | `809.10(b)(4)`, `ISO 18113-2 7.4` | **Pass** | Page 4 clearly describes 5'-nuclease TaqMan rRT-PCR and genomic targets (`N`, `M1`, `NS2`, `RP`) | Convert passive prose to active voice and add target summary table |
| **5a. Reactive &amp; Nonreactive Ingredients** | `809.10(b)(5)(i)`, `ISO 18113-2 7.6` | **Gap** | Pages 5–6 list nmol/volume for primers/probes and copies/µL for SC2PC, but **omit nonreactive ingredients** (buffers, preservatives, stabilizers) | Retain verified reactive specs; flag missing nonreactive ingredient declarations with `[SOURCE NEEDED]` |
| **5b. Warnings, Residual Risks &amp; Disposal** | `809.10(b)(5)(ii)`, `ISO 18113-2 7.10`, `Part 1 4.8` | **Restructure** | Pages 7, 9–10 include `"For In Vitro Diagnostic Use"`, `"Rx Only"`, guanidine-bleach warning, and BMBL precautions, but lack structured `ISO 14971` residual-risk framing | Consolidate into Section 5.2 with explicit residual-risk and hazardous-waste disposal statements |
| **5c. Reagent Prep &amp; Post-Opening Stability** | `809.10(b)(5)(iii)–(vi)`, `ISO 18113-2 7.8, 7.9` | **Gap** | Pages 10, 13–15 define `≤ −20 °C` unopened storage and 3-week thawed primer/probe stability at `2–8 °C`, but **omit validated post-rehydration shelf life for SC2PC** and formal deterioration indicators | Tabulate verified storage limits; flag missing SC2PC post-rehydration shelf life with `[SOURCE NEEDED]` |
| **6. Instruments &amp; Cybersecurity** | `809.10(b)(6)`, `ISO 18113-3 7.2.2, 7.9` | **Gap** | Pages 20–23 and Appendices A–B cover ABI 7500 Fast Dx SDS v1.4.1 setup, but **omit instrument cybersecurity / LIS security controls** required in ISO 18113-3:2022 | Summarize instrument parameters in Section 6; flag cybersecurity reference with `[SOURCE NEEDED]` |
| **7. Specimen Collection &amp; Stability** | `809.10(b)(7)`, `ISO 18113-2 7.11` | **Gap** | Pages 11–12 specify synthetic swabs, VTM/UTM, and IATA UN 3373 shipping, but **delegate specimen hold times to an external CDC webpage** instead of stating validated hours/temperatures in the IFU | Retain swab/media/IATA rules; flag missing in-document specimen stability times with `[SOURCE NEEDED]` |
| **8a. Procedure &amp; Final Reaction Stability** | `809.10(b)(8)(i)–(iv)`, `ISO 18113-2 7.7, 7.12` | **Restructure** | Pages 6–8, 16–23 provide complete extraction, master mix, plate map, and cycling protocols, but split materials across 3 non-adjacent sections and omit max pre-run plate hold time | Consolidate into sequential Section 8 with clean reagent &amp; cycling tables; flag pre-run hold time |
| **8b. Calibration &amp; Metrological Traceability** | `809.10(b)(8)(v)`, `ISO 18113-2 7.5` | **Gap** | Qualitative assay (no standard curve), but **no `ISO 17511` metrological traceability statement** for control materials (`SIPC`/`SC2PC`) | Add traceability subsection with `[SOURCE NEEDED]` for WHO/certified reference material linkage |
| **8c. Quality Control** | `809.10(b)(8)(vi)`, `ISO 18113-2 7.13` | **Pass** | Pages 28–29 and 33 clearly define `Combined FluSC2PC`, `HSC`, `NTC`, Ct cutoffs (`< 40.00` / `< 35.00`), and failure actions | Consolidate scattered QC rules (pp. 28–29 &amp; 33) into Section 8.5 |
| **9. Results &amp; Interpretation** | `809.10(b)(9)`, `ISO 18113-2 7.14, 7.15` | **Pass** | Pages 24–31 provide full SDS v1.4.1 analysis steps and 9-row multiplex interpretation matrix | Streamline into active-voice Section 9 with unified interpretation table |
| **10. Limitations &amp; Interferents** | `809.10(b)(10)`, `ISO 18113-2 7.18` | **Gap** | Pages 33–34 explicitly disclose that **no interference study for common cold medications was performed** (`p. 34`) | Preserve limitation verbatim; flag commercial `CLSI EP07` interferent study requirement |
| **11. Expected Values (Biological Reference Intervals)** | `809.10(b)(11)`, `ISO 18113-2 7.17`, `Part 1 3.1.9` | **Gap** | **Section completely absent** from `LB-122 Rev 06` | Add Section 11 using ISO-compliant *biological reference interval* terminology |
| **12. Performance Characteristics** | `809.10(b)(12)`, `ISO 18113-2 7.16` | **Restructure** | Pages 35–51 contain rich LoD, FDA Reference Panel, inclusivity, exclusivity, co-infection, extraction bridging, and clinical studies, but **lack a multi-day precision/reproducibility study** | Structure into ISO's 3 sub-clauses (`12.1 Analytical`, `12.2 Clinical`, `12.3 Measuring Interval`); flag precision study gap |
| **13. Bibliography** | `809.10(b)(13)`, `ISO 18113-2 7.19` | **Gap** | **No formal Bibliography section**; external references (BMBL, CLSI MM13-A, CDC guidelines) appear only as unkeyed inline mentions | Create keyed Section 13 Bibliography |
| **14. Symbols Glossary, Manufacturer &amp; Auth Rep** | `809.10(b)(14), (g)(3)(ii)`, `ISO 18113-2 7.1`, `ISO 15223-1:2021 + Amd 1:2025` | **Gap** | Cover (p. 1) lists CDC Atlanta address and p. 52 lists email support, but **no 4-column `ISO 15223-1` symbols glossary**, **no Authorized Representative**, and **no EU IVDR serious-incident reporting notice** | Build compliant 4-column symbols glossary per `ISO 15223-1:2021 + Amd 1:2025` (region-neutral Authorized Rep symbol) and add Authorized Rep `[SOURCE NEEDED]` + EU vigilance notice |
| **15. Document Control &amp; Revision History** | `809.10(b)(15)`, `ISO 18113-2 7.20`, `Part 1 4.7` | **Pass** | Page 1 states Effective Date (`August 6, 2024`) and Page 52 contains a complete Revision History table (`Rev 00`–`06`) | Harmonize dates to `ISO 8601-1` (`YYYY-MM-DD`) and standardize document control block |

<div class="cta-row" markdown="1">
[View All 8 Verbatim Rewrites →](active-voice-rewrite.md){ .md-button .md-button--primary }
[Quick Reference Guide](custom-qrg.md){ .md-button }
</div>
