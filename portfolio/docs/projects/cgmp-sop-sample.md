---
title: "cGMP SOP Sample"
description: "De-identified model Standard Operating Procedure and ALCOA+ batch release checklist for analytical QC release of self-amplifying RNA (saRNA) drug substance."
tags:
  - Scientific Technical Writing
  - cGMP SOP
  - Biopharma QC
  - CMC
  - ALCOA+
  - ICH Q6B
---

# Controlled SOP sample: analytical QC release of saRNA drug substance

!!! note "Independent de-identified portfolio sample"
    This Standard Operating Procedure (SOP) is an original, non-proprietary authoring sample demonstrating controlled biopharma documentation structure, ALCOA+ data integrity controls, and Out-of-Specification (OOS) escalation logic. All document identifiers, equipment tags, and acceptance criteria marked `[SITE-SPECIFIC]` are illustrative placeholders with zero employer-confidential data.

## Document Control Block

| Metadata field | Controlled value |
| :--- | :--- |
| **Document ID** | `SOP-QC-RNA-014` (Sample Template) |
| **Version** | `1.0` |
| **Effective date** | `2026-12-26` |
| **Review cycle** | Biennial (`24 months`) or upon analytical method change control |
| **Governing frameworks** | `FDA 21 CFR Part 211` (`Subparts I & J`), `ICH Q2(R2)`, `ICH Q6B`, `FDA Data Integrity (ALCOA+)`, `USP <85>` |
| **Document owner** | Quality Control (Nucleic Acid Analytics) |
| **Required approvers** | Analytical QC Lead, Process Development SME, Quality Assurance (QA) |

---

## 1. Purpose and Scope

This SOP establishes the standardized workflow for receiving, testing, reviewing, and dispositioning **self-amplifying RNA (saRNA) drug substance (DS)** batches (`8–14 kb` constructs) before downstream formulation or toxicology release.

**In scope:** analytical QC testing, raw-data audit trail verification, batch release package assembly, and OOS deviation escalation for purified saRNA DS lots.

**Out of scope:** upstream plasmid linearization, *in vitro* transcription (IVT) batch execution, lipid or nanocarrier drug product complexing, and stability-study pull scheduling.

---

## 2. Roles and Responsibilities

| Role | Accountability |
| :--- | :--- |
| **Manufacturing Associate** | Aliquots representative retained and QC samples using validated RNase-free handling, generates LIMS sample IDs, and logs chain-of-custody handoff. |
| **QC Analyst** | Verifies instrument calibration status, executes release assays, records contemporaneous raw data under ALCOA+ rules, and flags unexpected results immediately. |
| **QC Reviewer (Independent)** | Verifies raw chromatograms, electropherograms, ELISA standard curves, calculation formulas, and audit trails before signing the release checklist. |
| **Quality Assurance (QA)** | Reviews completed batch release packages, opens formal OOS or deviation records when limits fail, and issues final lot disposition (`RELEASED`, `QUARANTINE`, or `REJECTED`). |

---

## 3. Safety, RNase Control, and ALCOA+ Prerequisites

Execute all handling steps inside a certified RNase-free bench area or biosafety cabinet according to site EHS procedures.

!!! warning "RNase Contamination and Cold-Chain Risk"
    Single-stranded saRNA constructs (`8–14 kb`) degrade rapidly upon ambient RNase exposure or repeated freeze-thaw cycles. Keep thawed aliquots on a calibrated `2 °C to 8 °C` cold block, limit samples to `[SITE-SPECIFIC: ≤ 2]` freeze-thaw cycles, and avoid contacting inner tube caps.

Verify every prerequisite before starting analytical testing:

1. **Confirm calibration status:** inspect physical calibration tags and LIMS equipment logs for every analytical instrument (spectrophotometer, Capillary Gel Electrophoresis [CGE], HPLC, plate reader). Quarantine and report any instrument past its calibration due date.
2. **Enforce ALCOA+ data capture:** record entries contemporaneously under unique user logins (`Attributable`, `Legible`, `Contemporaneous`, `Original`, `Accurate`, `Complete`, `Consistent`, `Enduring`, `Available`). Never use shared accounts or backdate entries.
3. **Verify sample chain of custody:** confirm that LIMS entity IDs, printed cryo-labels, lot numbers, storage temperature logs (`≤ −65 °C`), and aliquot counts match the manufacturing transfer form with zero discrepancies.
4. **Confirm reagent qualification:** verify expiration dates, lot numbers, and nuclease-free certifications for every assay kit, reference standard, and diluent.

---

## 4. Analytical Release Testing Panel

Execute the release panel in the order listed below to preserve limited sample volume and detect gross degradation before running labor-intensive assays.

| Step | Quality attribute | Analytical method | Critical control checks | Acceptance criterion |
| :---: | :--- | :--- | :--- | :--- |
| **1** | **Appearance & Clarity** | Visual inspection (black and white background) | Confirm colorless to slightly opalescent liquid, free of visible particulates | Clear, colorless, free of visible particles |
| **2** | **Concentration & A260:A280** | UV-Vis Spectrophotometry (`NanoDrop` or `SoloVPE`) | Blank with exact formulation buffer; run triplicate reads (`%CV ≤ 5%`) | `[SITE-SPECIFIC: Target ± 10%]`; `A260:A280` `1.8–2.2` |
| **3** | **RNA Integrity (% Full-Length)** | Capillary Gel Electrophoresis (`CGE`) or Denaturing Northern Blot | Verify ladder migration, intact reference RNA control, and baseline resolution across `8–14 kb` range | `[SITE-SPECIFIC: ≥ XX% main peak]` |
| **4** | **dsRNA Process Impurity** | Quantitative `dsRNA ELISA` (`J2` or qualified antibody pair) | Verify standard curve `R² ≥ 0.99`, spike recovery (`80–120%`), and blank control | `[SITE-SPECIFIC: ≤ X.X ng dsRNA / µg RNA]` |
| **5** | **5' Capping Efficiency** | LC-MS or qualified cleavage/HPLC assay | Verify capped and uncapped reference standards in each analytical sequence | `[SITE-SPECIFIC: ≥ XX% capped]` |
| **6** | **Residual Protein** | Qualified micro-BCA or fluorescence protein assay | Confirm buffer matrix interference check and standard curve linearity | `[SITE-SPECIFIC: ≤ XX µg/mg RNA]` |
| **7** | **Residual Plasmid DNA** | `qPCR` targeting plasmid backbone | Verify amplification efficiency (`90–110%`), `NTC` clean, and spike control | `[SITE-SPECIFIC: ≤ XX ng DNA / mg RNA]` |
| **8** | **Residual Solvents / Process Profile** | Analytical HPLC (`PATfix` or qualified column) | Confirm system suitability injection repeatability (`%RSD ≤ 2.0%`) and retention window | Conforms to reference profile |
| **9** | **Endotoxin & Bioburden** | `USP <85>` LAL / `USP <61>` (or preclinical screen) | Verify positive product control recovery (`50–200%`) | `[SITE-SPECIFIC: ≤ X.X EU/mg]` |

---

## 5. Step-by-Step Batch Release Review Procedure

### 5.1 Analyst Data Assembly (LIMS / Electronic Notebook)

1. Upload unedited raw instrument export files (`.csv`, `.pdf`, or native binary chromatograms) to the locked LIMS batch record immediately after run completion.
2. Calculate summary statistics using validated, formula-locked templates. Never transcribe values manually between spreadsheets without second-person verification.
3. Verify every system suitability test (SST) criterion before evaluating sample data. If any SST fails, mark the analytical run **Invalid**, document the root cause, and repeat the assay without reporting sample results.
4. Submit the completed analytical summary table and linked raw files for independent QC review.

### 5.2 Independent QC Second-Person Review

1. Cross-check 100% of reported values in the Certificate of Analysis (CoA) draft against original raw instrument outputs.
2. Inspect electronic audit trails for unexpected re-integrations, manual peak adjustments, deleted injections, or timestamp gaps.
3. Confirm that every reagent lot, reference standard ID, and instrument calibration expiration date was valid on the exact date of testing.
4. Route the signed QC review package to QA for lot disposition.

---

## 6. Out-of-Specification (OOS) and Deviation Escalation

!!! danger "Mandatory OOS Freeze Rule"
    Never retest a failing sample or discard original vials to "test into compliance." Preserve all original sample aliquots, dilutions, and instrument vials immediately upon observing an OOS result.

| Event classification | Trigger condition | Immediate action | Required record |
| :--- | :--- | :--- | :--- |
| **Invalid Run (SST Failure)** | System suitability, standard curve, or positive control fails before sample evaluation | Invalidate run, troubleshoot instrument or reagent preparation, and repeat assay | Lab Investigation / LIMS Deviation Note |
| **`Phase I` OOS (Lab Error)** | Sample fails specification with clear, assignable laboratory error (for example, documented pipette malfunction or power loss) | Notify QC Supervisor and QA within `24 hours`, preserve vials, and execute documented `Phase I` checklist | Formal OOS Record (`Phase I`) |
| **`Phase II` OOS (Full Investigation)** | No assignable laboratory error found during `Phase I` review | Place lot in **`QUARANTINE`** immediately, convene cross-functional Manufacturing/QC/QA investigation, and evaluate batch impact | Formal OOS (`Phase II`) + CAPA / Disposition |

---

## 7. Batch Release Review Checklist (QA Sign-Off)

Complete and attach this checklist to every lot disposition package:

- [ ] **Lot identification:** batch ID, construct sequence ID, LIMS entity ID, and storage location match across Manufacturing and QC records.
- [ ] **Instrument and calibration status:** every instrument used during testing carried an active calibration status on the test date.
- [ ] **System suitability verified:** all SST controls, ladders, blanks, and standard curves met method acceptance criteria.
- [ ] **100% raw-data parity:** every summary number on the draft CoA matches original, locked instrument output files.
- [ ] **Audit trail clean:** independent reviewer verified electronic audit trails with zero unexplained manual overrides or missing runs.
- [ ] **OOS and deviations closed:** zero open `Phase I` or `Phase II` OOS investigations or unapproved deviations remain attached to the lot.
- [ ] **Final disposition recorded:** lot status (`RELEASED`, `QUARANTINE`, or `REJECTED`) authorized by QA with dated electronic signature.

---

## 8. Revision History

| Version | Effective date | Author | Summary of changes |
| :---: | :---: | :--- | :--- |
| `1.0` | `2026-12-26` | Troy Hinkley, PhD | Initial release of de-identified model saRNA analytical QC release SOP and ALCOA+ review checklist for portfolio review. |

<div class="cta-row" markdown="1">
[Docs-as-Code Architecture →](docs-as-code-architecture.md){ .md-button .md-button--primary }
[IVD Gap Analysis](gap-analysis.md){ .md-button }
[Custom QRG](custom-qrg.md){ .md-button }
</div>
