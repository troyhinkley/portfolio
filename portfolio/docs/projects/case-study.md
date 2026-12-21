---
title: "CDC IFU Case Study & Regulatory Gap Analysis"
description: "Independent editorial review and clause-by-clause regulatory gap analysis of the 78-page CDC Influenza SARS-CoV-2 Multiplex Assay EUA IFU (LB-122 Rev 06) against FDA 21 CFR 809.10 and ISO 18113-2:2022."
---
# CDC IFU Case Study &amp; Regulatory Gap Analysis (`LB-122 Rev 06`)

**Independent case study** · CDC Flu SC2 Multiplex Assay · Regulatory &amp; technical writing

This review evaluates the public-domain **CDC Influenza SARS-CoV-2 (Flu SC2) Multiplex Assay EUA IFU (`LB-122 Rev 06`, Effective August 6, 2024, 78 pages)** against commercial **FDA 21 CFR 809.10** and **ISO 18113-2:2022** labeling requirements. It documents what can carry forward as written, what requires restructuring, which commercial gaps need new verification data, and where editorial changes stop pending confirmation from the data owner. This was a self-directed exercise; the CDC did not commission or approve it.

## 1. Executive Summary

Transitioning an Emergency Use Authorization (EUA) IFU to a commercial US/EU **Global Core IFU** requires re-sequencing sections to meet FDA's locked `809.10(b)` order, closing missing commercial validation and labeling elements, and resolving document-control defects accumulated across rapid pandemic revisions.

| Audit Dimension | Source EUA (`LB-122 Rev 06`) | Modernized Global Core IFU |
| :--- | :--- | :--- |
| **Regulatory Basis** | FDA Section 564 EUA (US emergency use only) | Commercial `21 CFR 809.10(b)` + `ISO 18113-1/-2:2022` |
| **Length &amp; Structure** | 78 pages; non-standard section order; 26 pages of screenshot appendices | Streamlined 15-section Markdown IFU with modular reference tables |
| **Compliance Status** | **4 Pass, 6 Restructure, 9 Commercial Gaps** across 19 mapped clauses | All 19 clauses mapped; all 9 commercial gaps flagged with `[SOURCE NEEDED]` |
| **Editorial / QA Defects Found** | **5 verified defects** (count discrepancy, broken page cross-refs, truncated sentence, typos, inconsistent headers) | All 5 defects documented; confirmed typos and broken cross-references fixed, and the page 46 count discrepancy flagged pending data-owner confirmation |

## 2. Clause-by-Clause Regulatory Gap Matrix

Status key: **Pass** (meets commercial requirement) | **Restructure** (data exists in EUA but out of order or incomplete) | **Gap** (missing from EUA; requires new commercial data or regulatory assignment).

| Unified Section | FDA `809.10` / `ISO 18113-2:2022` Requirement | Status in `LB-122 Rev 06` | Source Evidence &amp; Gap Details | Remediation Action |
| :--- | :--- | :---: | :--- | :--- |
| **1. Name &amp; Identification** | `809.10(b)(1)`, `ISO 18113-2 7.2, 5.2.3` | **Restructure** | Cover (p. 1) lists proprietary name and 4 `REF` numbers, but lacks **UDI-DI / UDI-PI** and formal established name | Added established name and `[SOURCE NEEDED]` for commercial UDI-DI |
| **2. Intended Use** | `809.10(b)(2)`, `ISO 18113-2 7.3` | **Restructure** | Page 3 includes full qualitative intended use, matrices, and CLIA high-complexity limit, but is wrapped in EUA emergency-declaration language | Stripped Section 564 EUA language; retained clinical matrices, differential diagnosis purpose, and professional-use scope |
| **3. Summary &amp; Explanation** | `809.10(b)(3)` | **Restructure** | Page 3–4 summarizes epidemiology but omits keyed literature citations and a balanced merits/limitations comparison | Condensed into balanced merits/limitations summary with keyed references |
| **4. Principles of Procedure** | `809.10(b)(4)`, `ISO 18113-2 7.4` | **Pass** | Page 4 clearly describes 5'-nuclease TaqMan rRT-PCR and genomic targets (`N`, `M1`, `NS2`, `RP`) | Converted passive prose to active voice and added target summary table |
| **5a. Reactive &amp; Nonreactive Ingredients** | `809.10(b)(5)(i)`, `ISO 18113-2 7.6` | **Gap** | Pages 5–6 list nmol/volume for primers/probes and copies/µL for SC2PC, but **omit nonreactive ingredients** (buffers, preservatives, stabilizers) | Retained verified reactive specs; flagged missing nonreactive ingredient declarations with `[SOURCE NEEDED]` |
| **5b. Warnings, Residual Risks &amp; Disposal** | `809.10(b)(5)(ii)`, `ISO 18113-2 7.10`, `Part 1 4.8` | **Restructure** | Pages 7, 9–10 include `"For In Vitro Diagnostic Use"`, `"Rx Only"`, guanidine-bleach warning, and BMBL precautions, but lack structured `ISO 14971` residual-risk framing | Consolidated into Section 5.2 with explicit residual-risk and hazardous-waste disposal statements |
| **5c. Reagent Prep &amp; Post-Opening Stability** | `809.10(b)(5)(iii)–(vi)`, `ISO 18113-2 7.8, 7.9` | **Gap** | Pages 10, 13–15 define `≤ −20 °C` unopened storage and 3-week thawed primer/probe stability at `2–8 °C`, but **omit validated post-rehydration shelf life for SC2PC** and formal deterioration indicators | Tabulated verified storage limits; flagged missing SC2PC post-rehydration shelf life with `[SOURCE NEEDED]` |
| **6. Instruments &amp; Cybersecurity** | `809.10(b)(6)`, `ISO 18113-3 7.2.2, 7.9` | **Gap** | Pages 20–23 and Appendices A–B cover ABI 7500 Fast Dx SDS v1.4.1 setup, but **omit instrument cybersecurity / LIS security controls** required in ISO 18113-3:2022 | Summarized instrument parameters in Section 6; flagged cybersecurity reference with `[SOURCE NEEDED]` |
| **7. Specimen Collection &amp; Stability** | `809.10(b)(7)`, `ISO 18113-2 7.11` | **Gap** | Pages 11–12 specify synthetic swabs, VTM/UTM, and IATA UN 3373 shipping, but **delegate specimen hold times to an external CDC webpage** instead of stating validated hours/temperatures in the IFU | Retained swab/media/IATA rules; flagged missing in-document specimen stability times with `[SOURCE NEEDED]` |
| **8a. Procedure &amp; Final Reaction Stability** | `809.10(b)(8)(i)–(iv)`, `ISO 18113-2 7.7, 7.12` | **Restructure** | Pages 6–8, 16–23 provide complete extraction, master mix, plate map, and cycling protocols, but split materials across 3 non-adjacent sections and omit max pre-run plate hold time | Consolidated into sequential Section 8 with clean reagent &amp; cycling tables; flagged pre-run hold time |
| **8b. Calibration &amp; Metrological Traceability** | `809.10(b)(8)(v)`, `ISO 18113-2 7.5` | **Gap** | Qualitative assay (no standard curve), but **no `ISO 17511` metrological traceability statement** for control materials (`SIPC`/`SC2PC`) | Added traceability subsection with `[SOURCE NEEDED]` for WHO/certified reference material linkage |
| **8c. Quality Control** | `809.10(b)(8)(vi)`, `ISO 18113-2 7.13` | **Pass** | Pages 28–29 and 33 clearly define `Combined FluSC2PC`, `HSC`, `NTC`, Ct cutoffs (`< 40.00` / `< 35.00`), and failure actions | Consolidated scattered QC rules (pp. 28–29 &amp; 33) into Section 8.5 |
| **9. Results &amp; Interpretation** | `809.10(b)(9)`, `ISO 18113-2 7.14, 7.15` | **Pass** | Pages 24–31 provide full SDS v1.4.1 analysis steps and 9-row multiplex interpretation matrix | Streamlined into active-voice Section 9 with unified interpretation table |
| **10. Limitations &amp; Interferents** | `809.10(b)(10)`, `ISO 18113-2 7.18` | **Gap** | Pages 33–34 explicitly disclose that **no interference study for common cold medications was performed** (`p. 34`) | Preserved limitation verbatim; flagged commercial `CLSI EP07` interferent study requirement |
| **11. Expected Values (Biological Reference Intervals)** | `809.10(b)(11)`, `ISO 18113-2 7.17`, `Part 1 3.1.9` | **Gap** | **Section completely absent** from `LB-122 Rev 06` | Added Section 11 using ISO-compliant *biological reference interval* terminology |
| **12. Performance Characteristics** | `809.10(b)(12)`, `ISO 18113-2 7.16` | **Restructure** | Pages 35–51 contain rich LoD, FDA Reference Panel, inclusivity, exclusivity, co-infection, extraction bridging, and clinical studies, but **lack a multi-day precision/reproducibility study** | Structured into ISO's 3 sub-clauses (`12.1 Analytical`, `12.2 Clinical`, `12.3 Measuring Interval`); flagged precision study gap |
| **13. Bibliography** | `809.10(b)(13)`, `ISO 18113-2 7.19` | **Gap** | **No formal Bibliography section**; external references (BMBL, CLSI MM13-A, CDC guidelines) appear only as unkeyed inline mentions | Created keyed Section 13 Bibliography |
| **14. Symbols Glossary, Manufacturer &amp; Auth Rep** | `809.10(b)(14), (g)(3)(ii)`, `ISO 18113-2 7.1` | **Gap** | Cover (p. 1) lists CDC Atlanta address and p. 52 lists email support, but **no 4-column `ISO 15223-1` symbols glossary**, **no `EC REP`**, and **no EU IVDR serious-incident reporting notice** | Built compliant 4-column symbols glossary and added `EC REP` `[SOURCE NEEDED]` + EU vigilance notice |
| **15. Document Control &amp; Revision History** | `809.10(b)(15)`, `ISO 18113-2 7.20`, `Part 1 4.7` | **Pass** | Page 1 states Effective Date (`August 6, 2024`) and Page 52 contains a complete Revision History table (`Rev 00`–`06`) | Harmonized dates to `ISO 8601-1` (`YYYY-MM-DD`) and standardized document control block |

## 3. Editorial &amp; QA Defects Caught in Source PDF (`LB-122 Rev 06`)

Direct review of `EUA-CDC-Multiplex-ifu.pdf` surfaced five editorial and quality defects in the agency-authored labeling:

1. **Arithmetic Discrepancy in Clinical Sample Count (Page 46):** The Clinical Evaluation paragraph states *"A total of 104 positive specimens (33 SARS-CoV-2 positive, 30 influenza A positive, 30 influenza B positive) and 11 negative specimens..."* The positive subgroups sum to `93`, and `93 + 11 = 104` *total* specimens. It would be easy to replace "positive" with "total," which would make the sentence read cleanly, but it would also resolve a question the text alone cannot answer. I preserve the original wording in the review record and flag the passage with `[SOURCE NEEDED]` pending confirmation from the data owner.
2. **Broken Internal Page Cross-References (Page 29):** The Results Interpretation Guide directs users to *"See pages 15 and 49 for referral and contact information."* In `LB-122 Rev 06`, Specimen Referral is on **Page 12** and Contact Information is on **Page 52** (stale page numbers left over from an earlier revision).
3. **Truncated Sentence Fragment (Page 10):** Under Warnings and Precautions, a paragraph begins mid-sentence with lowercase *"minimize the risk of cross-contamination between samples, and the inadvertent introduction of nucleases..."* where the opening clause was dropped during PDF layout.
4. **Product Name Typo (Page 46):** The Clinical Evaluation section refers to the *"SARS-CoV-2 Influenza **Multiples** Assay"* instead of *Multiplex Assay*.
5. **Inconsistent Header Dates &amp; Revision Strings (Pages 1–52):** Page 1 displays `LB-122 Rev 06` and `Effective Date: August 6, 2024`, whereas multiple interior headers (e.g., Pages 2, 3, 4, 31, 44–52) render `LB-122 6,` and `Effective Date: August 2024`. Docs-as-code single-sourcing eliminates this class of manual header drift.

### Example Editorial Handoff

I can normalize headings and repair a cross-reference once I know the destination, but I leave changes to the meaning of a claim open until the responsible reviewer supplies evidence.

**Record E-01 · Open**  
**Source** · LB-122 Rev 06, page 46, clinical evaluation summary  
**Observation** · The group description conflicts with the breakdown that follows.  
**Question for the data owner** · Does the group label describe all records or a subset? Please identify the source record that supports the label.  
**Acceptance criterion** · The document owner confirms the category in writing and a second reviewer checks the revised passage against that confirmation.

## 4. Wet-Lab SME &amp; Biosafety Escalations for Commercial Revision

Bench-level molecular biology review also identified two procedural instructions in `LB-122 Rev 06` that require escalation to R&amp;D, EHS, and Regulatory Affairs before commercial release. Companion labeling such as a benchtop QRG must stay aligned with the cleared IFU until those changes are formally approved:

1. **Pulse-Vortexing RNA Positive Controls (`SC2PC` &amp; `Combined FluSC2PC`):** `LB-122 Rev 06` directs analysts to *"pulse-vortex"* rehydrated `SC2PC` and assembled `Combined FluSC2PC` (`10 µL SC2PC + 90 µL extracted 1:10 SIPC`). Vortexing RNA solutions increases foaming, risks nucleic acid shearing, and generates micro-aerosols from high-copy positive controls, creating a false-positive contamination risk in molecular laboratories. **Recommended remediation:** Validate replacing *"pulse-vortex"* with gentle pipetting to mix followed by brief centrifugation (`2,000 × g, 15 s`), then update both the Global Core IFU and benchtop QRG simultaneously.
2. **Direct `10%` Bleach-to-`70%` Ethanol Decontamination Without Water Rinse (Page 10):** `LB-122 Rev 06` states *"Residual bleach should be removed using 70% ethanol."* Applying ethanol directly onto wet sodium hypochlorite can produce chloroform and chlorinated byproducts inside biosafety cabinets and accelerates stainless-steel corrosion. **Recommended remediation:** Coordinate with EHS and Regulatory Affairs to specify an intermediate water wipe (`10% bleach → nuclease-free water → 70% ethanol → RNase AWAY`) consistently across both the IFU and QRG.

<div class="cta-row" markdown="1">
[View All 8 Verbatim Rewrites →](active-voice-audit.md){ .md-button .md-button--primary }
[Quick Reference Guide](guide.md){ .md-button }
</div>
