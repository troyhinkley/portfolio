---
title: "Combined FDA 21 CFR 809.10 + ISO 18113 (2022) — Global IVD Labeling Specification & AI Agent Guide"
description: "Unified strict-superset regulatory requirements, conflict-resolution rules, clause crosswalk, and executable AI agent instructions for authoring dual-compliant US FDA and EU/IMDRF IVD labels and Instructions for Use (IFUs)."
tags:
  - Regulatory Writing
  - FDA
  - 21 CFR 809.10
  - ISO 18113
  - IVDR
  - IVD
  - Global Harmonization
  - AI Agent Instructions
---

# Combined FDA 21 CFR 809.10 + ISO 18113 (2022) — Global IVD Labeling Specification & AI Agent Guide

!!! info "Dual-Purpose Document (Global Harmonization Reference & AI Agent Specification)"
    This specification merges **FDA 21 CFR 809.10** (US) and **ISO 18113-1 through -5:2022 / EN ISO 18113:2024** (EU IVDR / IMDRF) into a single **strict-superset authoring standard**. Use it whenever a commercial IVD product requires a unified **Global Core IFU** or multi-market label that satisfies both US and international regulators simultaneously.

## 1. When to Combine Both Standards (and When Not To)

Maintaining separate US and EU/international IFUs for the same IVD product creates regulatory drift, duplicated translation costs, and CAPA risk. Combining both standards into one harmonized master document is the industry best practice **for commercial IVDs**, but is **legally prohibited** for certain US-only exemptions.

| Scenario | Use Combined Guide? | Rationale |
| :--- | :---: | :--- |
| **Global Commercial IVD Reagent / Kit** (US 510(k)/PMA/De Novo + EU IVDR / IMDRF) | **Yes** | Single Global Core IFU prevents performance-claim drift across markets |
| **Global Commercial IVD Instrument or Integrated System** | **Yes** | Harmonizes FDA `809.10(b)(6)` with ISO 18113-3/-5 (IEC 61010, cybersecurity, UDI) |
| **Global OTC / Self-Testing IVD** (Home use) | **Yes** | Satisfies US lay-language rules alongside ISO 18113-4/-5 lay-user requirements |
| **US-Only RUO (`809.10(c)(2)(i)`) or IUO (`809.10(c)(2)(ii)`)** | **No** | ISO 18113-1 Clause 1 explicitly excludes performance-evaluation/IUO devices; adding clinical IVD sections risks FDA misbranding |
| **US-Only General Purpose Reagent (`809.10(d)`) or ASR (`809.10(e)`)** | **No** | US-specific categories that forbid clinical performance claims; use the [FDA 21 CFR 809.10 Guide](fda-21-cfr-809-10-ivd-labeling-agent-guide.md) |
| **US OTC Drugs-of-Abuse Sample Collection System (`809.10(f)`)** | **No** | Governed by US-specific anonymous mail-in rules (`809.10(f)`); use the FDA-only guide |

## 2. Conflict Resolution & Strict-Superset Rules

Where FDA 21 CFR 809.10 and ISO 18113:2022 differ, the AI agent must apply the **strictest binding rule** from the reconciliation matrix below:

| Area of Potential Conflict | FDA 21 CFR 809.10 Requirement | ISO 18113 (2022) Requirement | Combined Strict-Superset Rule |
| :--- | :--- | :--- | :--- |
| **IFU Section Ordering** | **Legally locked** 15-section order (`809.10(b)(1)`–`(15)`) in one place | Flexible order (Clause 7 topics must be present, not locked in sequence) | **Follow the exact FDA `809.10(b)` 15-section spine** and embed all unique ISO 18113 clauses into the matching FDA sections |
| **Reference Range Terminology** | Section `(b)(11)` titled *"Expected Values"* | `Part 1, 3.1.9 Note 4` discourages *"normal range"* and requires **`biological reference interval`** | Title Section 11 **`Expected Values (Biological Reference Intervals)`** and use *biological reference interval* in body prose |
| **IVD & Prescription Statements** | Exact English verbatim: `"For In Vitro Diagnostic Use"` and `"Rx only"` / `"℞ only"` (or full Caution) | Encourages `ISO 15223-1` `IVD` symbol; lay-friendly `"Only for use outside the body"` for self-testing (`Part 4, 5.5`) | Include **both** the `ISO 15223-1` `IVD` symbol and verbatim `"For In Vitro Diagnostic Use"` (plus `"Rx only"` if Rx, or lay-friendly text if self-testing) |
| **Graphical Symbols Glossary** | Mandatory **4-column** glossary (`809.10(g)(3)(ii)`) + prominent package location notice for standalone symbols | Requires explaining introduced `ISO 15223-1` symbols and safety colors (`Part 1, 4.3`) | Always include FDA's **4-column symbols glossary** (Symbol, SDO Standard & Number, Symbol Title & Ref. No., Explanatory Text) covering all `ISO 15223-1` symbols |
| **Expiry Date Format** | Expiration date required (`(a)(6)(i)`); FDA UDI (`21 CFR 801.18`) uses `YYYY-MM-DD` | `Part 2, 5.7`: `ISO 8601-1` (`YYYY-MM-DD` or `YYYY-MM`). `Part 4, 5.7`: lay-familiar format | **Professional:** Use strict `YYYY-MM-DD` (satisfies both ISO 8601-1 and FDA UDI). **Self-Testing:** Use unambiguous lay format (e.g., `2027-May-01`) alongside UDI |
| **Storage Conditions** | Temperature, light, humidity for unopened and reconstituted product (`(a)(5)`, `(b)(5)(iv)`) | Explicitly bans non-specific phrases open to interpretation (`Part 2/4, 5.6`) | Always provide **exact numeric bounds** (e.g., `2 °C to 8 °C`, `≤ −18 °C`) plus `ISO 15223-1` temperature symbols for both unopened and opened/in-use states |
| **Small Immediate Container Minimum** | Must retain: Name `(a)(1)`, Expiry `(a)(6)(i)`, Manufacturer `(a)(8)`, Lot `(a)(9)` | Must retain: Manufacturer name/logo `(6.2)`, Name/kit ID `(6.3.1)`, Lot `(6.3.2)`, Expiry `(6.7)`, Hazard warnings `(6.8)` | **Retain all 5 on small vials:** Product/Component Name (matching kit ID), Lot/Batch Code, Expiry Date, Manufacturer Name/Logo, and applicable Hazard Pictogram |
| **Liability / Performance Disclaimers** | Regulated under misbranding (`21 U.S.C. 352`) | `Parts 3 & 5, 5.1` explicitly forbid disclaimers incompatible with manufacturer safety/performance obligations | **Prohibit** any blanket "as-is" or safety/performance disclaimer on labels or IFUs |
| **Regional Contacts & Vigilance** | Name and place of business of manufacturer, packer, or distributor (`(a)(8)`, `(b)(14)`) | Single-point street address, technical support phone/web, Authorised Rep (`EC REP`), and EU serious-incident reporting notice | Include full Legal Manufacturer street address, technical support contact, US Distributor (if distinct), and Authorised Rep (`EC REP`) + EU vigilance notice |

## 3. Agent Operating Protocol

!!! danger "Dual-Compliance Hard Guardrails"
    1. **Zero fabricated data:** Never invent concentrations, performance metrics, traceability chains, UDI strings, lot/serial numbers, or citations. Mark every missing verified input with `[PLACEHOLDER: <source required>]`.
    2. **Lock FDA section order (`809.10(b)`):** Do not move sections `(b)(1)`–`(b)(15)` out of order to mirror ISO 18113 numbering.
    3. **Enforce ISO 18113-1 vocabulary:** Use `biological reference interval` (never `"normal range"`), distinguish `analyte` vs. `measurand`, and distinguish `calibration` vs. `calibration verification`.
    4. **Preserve verbatim FDA strings:** Never paraphrase `"For In Vitro Diagnostic Use"`, `"Rx only"` / `"℞ only"`, or the full Rx Caution statement.
    5. **Verify kit-component identity (`ISO 18113-2/-4, 4.2`):** Component names, codes, symbols, and colors must match verbatim across outer labels, immediate labels, and IFU.

### 3.1 Mandatory Pre-Drafting Intake

Before drafting, confirm:

1. **Product Class & ISO Parts:** Professional Reagent (`Part 1 + 2`), Professional Instrument (`Part 1 + 3`), Self-Testing Reagent (`Part 1 + 4`), Self-Testing Instrument (`Part 1 + 5`), or Integrated System (`Part 1 + 2 + 3` or `Part 1 + 4 + 5`).
2. **US Regulatory Status:** Prescription (`Rx only`) vs. Over-the-Counter (OTC).
3. **Target Jurisdictions:** US + EU (requires `EC REP`, CE/IVDR vigilance statement, UDI) and any additional IMDRF markets.
4. **Delivery Mode:** Printed IFU vs. eIFU *(confirm whether national laws allow eIFU for the target user class)*.

## 4. Dual-Compliance Label Requirements (Outer & Immediate)

### 4.1 Combined Reagent Outer & Immediate Container Matrix

| Label Element | FDA 21 CFR 809.10 | ISO 18113-2 / -4 (2022) | Combined Requirement |
| :--- | :--- | :--- | :--- |
| **Product / Component Name & REF** | `(a)(1)` Proprietary + established name | `5.2.1`, `6.3.1`, `4.2` Brand/trade name + catalogue no. + uniform kit component ID | Proprietary + established name, catalogue no. (`REF`), and identical component ID across all labels and IFU |
| **Intended Use** | `(a)(2)` Intended use | `5.4` Abbreviated intended use (must state *"for self-testing"* in Part 4; near-patient if EU) | Concise intended use on outer carton; explicitly note self-testing or near-patient use if applicable |
| **IVD & Rx Statements** | `(a)(4)` `"For In Vitro Diagnostic Use"` + `"Rx only"` (if Rx) | `5.5`, `6.5` `IVD` symbol or text (`"Only for use outside the body"` for Part 4) | `IVD` symbol + `"For In Vitro Diagnostic Use"` (+ `"Rx only"` if Rx; add lay wording for self-testing) |
| **Reactive Ingredients** | `(a)(3)` Established name, concentration/quantity, biological source & activity | *(Covered in IFU `7.6`; outer label requires `5.3` contents)* | Include FDA `(a)(3)` reactive ingredient declaration on outer carton in metric/IU units |
| **Net Quantity / Contents** | `(a)(7)` Weight, volume, count, or test count (matching IFU) | `5.3`, `6.4` Mass, volume, reconstituted volume, count, or test count | Metric net quantity + `Σ` (sufficient for *n* tests) mathematically verified against IFU |
| **Storage & Handling** | `(a)(5)` Unopened & reconstituted/mixed temp, light, humidity | `5.6`, `6.6` Numeric temp/humidity/light/fragility conditions (no vague terms) | Exact numeric ranges (e.g., `2 °C to 8 °C`) + `ISO 15223-1` symbols for unopened and reconstituted/mixed states |
| **Expiry Date & Quality Check** | `(a)(6)` Expiry date `(i)` and/or visual alteration `(ii)` / simple check `(iii)` | `5.7`, `6.7` Earliest component expiry date (`ISO 8601-1` Pro; lay-familiar Self-Test) | Expiry date (`YYYY-MM-DD` for Pro; unambiguous lay date for Self-Test) + deterioration note if applicable |
| **Lot / Batch Traceability** | `(a)(9)` Lot/control number tracing manufacturing history & sub-units | `5.2.2`, `6.3.2` Batch/lot code tracing all kit component lots | `LOT` symbol + lot/batch number enabling full component traceability |
| **UDI (AIDC + HRI)** | `21 CFR 801.20` (companion to `809.10`) | `5.2.3`, `6.3.3` UDI-DI + UDI-PI (lot + expiry) in AIDC (`ISO/IEC 15415`) + HRI | Outer carton bears UDI-DI + UDI-PI (lot + expiry) in both AIDC barcode and HRI text |
| **Warnings & Precautions** | `(a)(4)` `16 CFR part 1500` + product hazards | `5.8`, `6.8` Hazard pictograms + signal word, hazard & precautionary statements | Hazard pictograms on outer/immediate labels; signal words and hazard/precautionary statements on outer label (or IFU if space-constrained) |
| **Manufacturer & Auth Rep** | `(a)(8)` Name & place of business of manufacturer/packer/distributor | `5.1`, `6.2` Name + single-point street address + Authorised Rep (`EC REP`) | Full Legal Manufacturer name & street address + `EC REP` (and US Distributor if distinct) |

### 4.2 Combined Instrument Labels & Markings (`809.10(a)` + `ISO 18113-3/-5 Clause 5`)

- Comply with `IEC 61010-1`, `IEC 61010-2-101`, `IEC 61326-2-6`, and `ISO 15223-1`.
- Include instrument proprietary/established name and model/catalogue number (`REF`), **unique serial number** (`SN`) tracing all functional subassemblies (`809.10(a)(9)(ii)` + `ISO 18113-3/-5, 5.2.2`), `IVD` symbol + `"For In Vitro Diagnostic Use"` (+ `"Rx only"` if Rx), Legal Manufacturer + `EC REP`, and **UDI** (UDI-DI + UDI-PI containing serial number in AIDC + HRI).

## 5. Unified IFU Crosswalk (`809.10(b)` Spine + `ISO 18113:2022` Clauses)

Every dual-compliant Global IFU must follow the **15-section FDA order** below while fulfilling all mapped ISO 18113 clauses:

| Order | Unified Section Heading | FDA `21 CFR 809.10(b)` | ISO 18113-2/-4 (Reagents) | ISO 18113-3/-5 (Instruments) | Key Combined Additions |
| :---: | :--- | :--- | :--- | :--- | :--- |
| **1** | **Proprietary and Established Name** | `(b)(1)` | `7.2` | `7.2.1`, `7.2.2` | Add catalogue no. (`REF`) and **module/software name & version** (for instruments) |
| **2** | **Intended Use / Intended Purpose** | `(b)(2)` | `7.3` | `7.3` | State analyte/measurand, qualitative/quantitative, matrix, clinical purpose, target population, and user class (professional / near-patient / self-testing) |
| **3** | **Summary and Explanation of the Test** | `(b)(3)` | *(Supports `7.3`/`7.4`)* | *(Supports `7.3`/`7.7`)* | Methodology history, keyed references, balanced merits/limitations, differences from prior methods |
| **4** | **Principles of the Procedure** | `(b)(4)` | `7.4` | `7.7` | Concise chemical/biological/physical principles (lay-simplified for Parts 4/5) |
| **5** | **Reagents, Warnings, Preparation & Storage** | `(b)(5)(i)`–`(vi)` | `4.2`, `7.6`, `7.8`, `7.9`, `7.10`, `Part 1 4.5, 4.8` | `7.4`, `7.5`, `7.17`/`7.16` | Include uniform kit component IDs, reactive & nonreactive ingredients, verbatim `"For In Vitro Diagnostic Use"` + `"Rx only"`, `ISO 14971` residual risks, microbiological state, **after-first-opening shelf life**, hazardous waste disposal, and deterioration signs |
| **6** | **Instruments** *(if applicable)* | `(b)(6)(i)`–`(ix)` | *(Cross-ref if system)* | `Clause 6`, `7.6`–`7.19` | Add delivery/site prep, **cybersecurity**, special/STAT functions, shut-down, disposal, cleaning/disinfection, preventive maintenance, and troubleshooting |
| **7** | **Specimen Collection and Preparation** | `(b)(7)(i)`–`(iv)` | `7.11` / `7.10` | *(If system)* | Patient prep, additives/preservatives, specimen interferents, storage/handling/shipping, and lay diagrams (Part 4) |
| **8** | **Procedure, Calibration & Quality Control** | `(b)(8)(i)`–`(vi)` | `7.5`, `7.7`, `7.12`/`7.11`, `7.13`/`7.12` | `7.10`–`7.12` | Include materials provided vs. not provided, exact assay parameters, final reaction stability window, **metrological traceability (`ISO 17511`)**, calibration range, and QC procedures/limits |
| **9** | **Results (Calculation & Interpretation)** | `(b)(9)` | `7.14`/`7.13`, `7.15`/`7.14` | `7.13`, `7.19` *(Part 5)* | Include formula definitions, **worked sample calculation** with significant figures, qualitative/quantitative interpretation, and (for self-testing) **explicit healthcare-provider follow-up instructions** |
| **10** | **Limitations of the Procedure** | `(b)(10)` | `7.18` / `7.17` | `7.9` | Extrinsic factors, interferents, cross-reactivity, hook effect, mandatory confirmatory testing, and cybersecurity/operating boundaries |
| **11** | **Expected Values (Biological Reference Intervals)** | `(b)(11)` | `7.17` / `7.16`, `Part 1 3.1.9` | *(If system)* | Use **biological reference interval** terminology; state how intervals were established and define the biological reference population(s) |
| **12** | **Specific Performance Characteristics** | `(b)(12)` | `7.16` (`7.16.1`–`3`) / `7.15`, `Part 1 Annex A` | `7.8` | Separate **Analytical Performance**, **Clinical Performance**, and **Measuring Interval** vs. reference method in normal/abnormal populations with study data summary |
| **13** | **Bibliography / Literature References** | `(b)(13)` | `7.19` / `7.18` | `Clause 6(i)` | Pertinent scientific references keyed directly to in-text citations |
| **14** | **Symbols Glossary & Manufacturer Information** | `(b)(14)`, `(g)(3)(ii)` | `7.1`, `Part 1 4.3, 4.10` | `7.1`, `Clause 6(k), (t)` | **4-column FDA symbols glossary** covering all `ISO 15223-1` symbols; Legal Manufacturer street address, technical support phone/web, Authorised Rep (`EC REP`), and EU serious-incident reporting notice |
| **15** | **Document Control & Date of Last Revision** | `(b)(15)` | `7.20` / `7.19`, `Part 1 4.7` | `7.20`, `Clause 6(j)` | Document ID, version/revision number, explicitly labeled **Date of Issue / Last Revision (`YYYY-MM-DD`)**, and **Revision History / Summary of Changes** |

## 6. AI Agent Output Template (Dual-Compliant Global IVD IFU)

```markdown
# [Proprietary Name] ([Established Name]) — Instructions for Use

**Catalogue No. (`REF`):** [REF] | **IVD** — **For In Vitro Diagnostic Use** | **Rx only** *(or Self-Testing notice)* | **Version:** [vX.X] | **Date of Last Revision:** [YYYY-MM-DD]

## 1. Proprietary and Established Name
- **Proprietary Name:** [Brand name]
- **Established Name:** [Common or usual name]
- **Catalogue Number (`REF`):** [REF]
- **Compatible Software / Module Version (if applicable):** [Name & vX.X]

## 2. Intended Use / Intended Purpose
[Qualitative/Quantitative] in vitro diagnostic test for [analyte/measurand] in [specimen matrix] as an aid in [clinical purpose] for [target population] intended for [professional laboratory / near-patient / self-testing] use.

## 3. Summary and Explanation of the Test
[Methodology history, keyed citations [1], balanced merits and limitations, differences from referenced prior procedures.]

## 4. Principles of the Procedure
[Concise chemical, physical, physiological, or biological principles.]

## 5. Reagents, Warnings, Preparation, and Storage
### 5.1 Components and Ingredients (`809.10(b)(5)(i)`, `ISO 18113-2 4.2 & 7.6`)
| Kit ID | Component Name | Quantity / Volume | Reactive Ingredients (Conc. / Activity / Source) | Nonreactive Ingredients (Buffers, Preservatives, Stabilizers) |
| :--- | :--- | :--- | :--- | :--- |

### 5.2 Warnings, Precautions, Residual Risks, and Disposal (`809.10(b)(5)(ii)`, `ISO 18113-2 7.10`, `Part 1 4.8`)
- **For In Vitro Diagnostic Use.** **Rx only** *(if prescription)*.
- [16 CFR 1500 & ISO 14971 residual risk warnings, chemical/biological hazards, microbiological/sterility state, hazardous waste disposal.]

### 5.3 Reagent Preparation and Required Treatments (`809.10(b)(5)(iii),(v)`, `ISO 18113-2 7.8`)
[Reconstitution, mixing, dilution, equilibration, or purification steps.]

### 5.4 Storage, Shelf Life After First Opening, and Deterioration Signs (`809.10(b)(5)(iv),(vi)`, `ISO 18113-2 7.9`)
- **Unopened:** Store at `[X °C to Y °C]`, [light/humidity]. Stable until expiry (`YYYY-MM-DD`).
- **After First Opening / Reconstitution:** Store at `[X °C to Y °C]`; use within `[duration]`.
- **Indications of Instability or Deterioration:** [Observable signs.]

## 6. Instruments *(Include if applicable; covers `809.10(b)(6)` & `ISO 18113-3/-5`)*
[Use/function, installation/site prep, operating principles, specs, operating & calibration instructions, cybersecurity, precautions, hazards, shut-down, disposal, cleaning/disinfection, maintenance, troubleshooting.]

## 7. Specimen Collection and Preparation for Analysis
- **Patient Preparation & Collection Precautions:** [...]
- **Additives & Preservatives:** [...]
- **Specimen-Level Interfering Substances:** [...]
- **Storage, Handling, and Shipping:** [...]

## 8. Procedure, Calibration, and Quality Control
### 8.1 Materials Provided
### 8.2 Materials Required but Not Provided
### 8.3 Step-by-Step Assay Procedure
### 8.4 Stability of Final Reaction Material
### 8.5 Calibration and Metrological Traceability (`ISO 17511`)
### 8.6 Quality Control

## 9. Results
### 9.1 Calculation of Unknowns and Worked Sample Calculation
[Formula definitions + step-by-step sample calculation to appropriate significant figures.]
### 9.2 Interpretation of Results and Follow-Up Actions
[Positive/negative/equivocal criteria; for self-testing, explicit instruction to consult a healthcare provider before making medical decisions.]

## 10. Limitations of the Procedure
[Extrinsic factors, interfering substances, cross-reactivity, hook effect, mandatory confirmatory testing.]

## 11. Expected Values (Biological Reference Intervals)
[Biological reference interval(s), how established, and defined biological reference population(s).]

## 12. Specific Performance Characteristics
### 12.1 Analytical Performance Characteristics (`ISO 18113-2 7.16.1`, `Part 1 Annex A`)
### 12.2 Clinical Performance Characteristics (`ISO 18113-2 7.16.2`, `809.10(b)(12)`)
### 12.3 Measuring Interval (`ISO 18113-2 7.16.3`)

## 13. Bibliography
1. [Pertinent reference keyed to in-text citation [1]]

## 14. Symbols Glossary, Manufacturer, and Technical Assistance
### 14.1 Symbols Glossary (`21 CFR 809.10(g)(3)(ii)`, `ISO 15223-1`)
| Symbol | SDO Standard Designation & Title | Symbol Title & Ref. No. | Explanatory Text |
| :--- | :--- | :--- | :--- |

### 14.2 Manufacturer, Authorised Representative, and Support
- **Legal Manufacturer:** [Name, Street, Number, City, Postal Code, Country]
- **US Distributor (if different):** [Name & Address]
- **Authorised Representative (`EC REP`, if EU):** [Name & Address]
- **Technical Assistance:** [Phone / Email / Website]
- **EU Serious Incident Reporting (if EU):** Any serious incident that has occurred in relation to the device shall be reported to the manufacturer and the competent authority of the Member State in which the user and/or the patient is established.

## 15. Document Control and Date of Issuance of Last Revision
- **Document ID:** [DOC-XXXX] | **Version:** [vX.X] | **Date of Last Revision:** [YYYY-MM-DD]

| Version | Date of Issue (`YYYY-MM-DD`) | Summary of Changes (`ISO 18113-1 4.7`) |
| :--- | :--- | :--- |
```

## 7. Pre-Delivery Dual-Compliance Audit Checklist

Before finalizing any Global Core IFU or multi-market label, verify every item:

- [ ] **Commercial eligibility confirmed:** Product is a commercial IVD (not RUO, IUO, GPR, ASR, or US-only OTC drugs-of-abuse mail-in kit).
- [ ] **FDA 15-section spine preserved:** Sections 1–15 appear in one place in exact `21 CFR 809.10(b)` order with all mapped `ISO 18113:2022` clauses embedded.
- [ ] **Verbatim FDA strings intact:** `"For In Vitro Diagnostic Use"` and `"Rx only"` / `"℞ only"` (or full Caution) appear character-for-character alongside `ISO 15223-1` symbols.
- [ ] **ISO 18113-1 terminology enforced:** `"biological reference interval"` used instead of `"normal range"`; `analyte` vs. `measurand` and `calibration` vs. `calibration verification` applied accurately.
- [ ] **No prohibited disclaimers:** Checked against `ISO 18113-3/-5, Clause 5.1`.
- [ ] **UDI, dates, and numeric storage verified:** Outer label has UDI-DI + UDI-PI (AIDC + HRI); dates follow `YYYY-MM-DD` (Pro) or unambiguous lay format (Self-Test); storage bounds are explicit numeric ranges for unopened and after-first-opening states.
- [ ] **Kit & math consistency verified:** Component IDs match verbatim across outer label, immediate labels, and IFU; test count and reagent volumes match IFU math; worked sample calculation uses appropriate significant figures.
- [ ] **4-column symbols glossary & document control complete:** Every standalone symbol has all four `809.10(g)(3)(ii)` columns; manufacturer street address, technical support, `EC REP` (if EU), revision date, and change summary are present.
- [ ] **Zero fabricated data:** Every missing value is explicitly tagged with `[PLACEHOLDER: ...]`.
