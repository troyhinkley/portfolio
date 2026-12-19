---
title: "FDA 21 CFR 809.10 — IVD Labeling Specification & AI Agent Guide"
description: "Complete regulatory requirements, verbatim mandatory statements, statutory section ordering, and executable AI agent instructions for drafting FDA-compliant In Vitro Diagnostic (IVD) labels and Instructions for Use (IFUs) under 21 CFR 809.10."
tags:
  - Regulatory Writing
  - FDA
  - 21 CFR 809.10
  - IVD
  - IFU
  - AI Agent Instructions
---

# FDA 21 CFR 809.10 — IVD Labeling Specification & AI Agent Guide

!!! info "Dual-Purpose Document (Portfolio Reference & AI Agent Specification)"
    This document functions both as a structured regulatory reference to **21 CFR 809.10** (*Labeling for in vitro diagnostic products*, eCFR verified December 2026) and as an executable instruction set for an AI authoring agent tasked with drafting, reviewing, or auditing US IVD labels and package inserts (Instructions for Use, or IFUs).

## 1. Agent Operating Protocol

When instructed to draft, edit, or audit an IVD label or package insert (IFU) under **21 CFR 809.10**, the agent must execute the intake check below before generating prose.

### 1.1 Mandatory Pre-Drafting Intake

Verify each parameter against user-supplied source records (Design History File, verification and validation reports, risk management file, Safety Data Sheet, or 510(k)/PMA/De Novo summary). If any required input is missing, ask the user or insert an explicit `[PLACEHOLDER: <exact source data required>]` token.

| Parameter | Required Options / Details | Regulatory Impact |
| :--- | :--- | :--- |
| **Regulatory Category** | Commercial IVD, RUO, IUO, General Purpose Laboratory Reagent/Equipment (GPR/GPE), Class I Exempt ASR, Class II/III ASR, or OTC Drugs-of-Abuse Sample Collection System | Determines governing paragraph (`(a)` through `(f)`) |
| **Product Type** | Reagent / Assay Kit, Multiple-Purpose Instrument, Dedicated Instrument/System, Replacement Reagent, or Specimen Collection Kit | Governs `809.10(b)` exemptions and `(b)(5)` vs. `(b)(6)` inclusion |
| **Prescription vs. OTC** | Prescription (`Rx only`) vs. Over-the-Counter (lay user) | Governs mandatory limiting statement under `(a)(4)` and `(b)(5)(ii)` |
| **Container Size** | Standard container, small immediate container inside an outer carton, or label-interfering immediate container | Governs small-label exemptions under `(a)(10)`, `(d)(1)(ix)`, or `(e)(2)` |
| **Symbol Strategy** | Text-only, symbols with adjacent English text, or standalone SDO symbols (e.g., ISO 15223-1) | Governs mandatory symbols glossary under `(g)` |

### 1.2 Hard Guardrails

!!! danger "Zero-Hallucination & Statutory Fidelity Rules"
    1. **Never fabricate scientific or regulatory data.** Never invent concentrations, reagent volumes, storage temperatures, stability periods, reference ranges, sensitivity/specificity metrics, cutoffs, lot numbers, or literature citations. Always flag missing inputs with `[PLACEHOLDER: <source required>]`.
    2. **Preserve verbatim mandatory statements.** Every statutory phrase in Section 2 must appear **character-for-character** without paraphrasing, abbreviating, or softening.
    3. **Enforce mandatory `809.10(b)` section order.** 21 CFR 809.10(b) legally mandates that package insert / IFU information appear *"in one place... in the format and order specified below."* Never reorder sections `(b)(1)` through `(b)(15)`.
    4. **Block prohibited claims:**
       - **RUO (`(c)(2)(i)`):** Must not represent the product as an effective IVD or include clinical diagnostic claims.
       - **IUO (`(c)(2)(ii)`):** Must not state or imply that performance characteristics have been established.
       - **Class I Exempt ASR (`(e)(1)(x)`):** Must not include analytical or clinical performance claims or instructions for performing a specific clinical test (see `21 CFR 809.30`).
    5. **Enforce cross-document consistency.** Proprietary name, established name, reactive ingredient concentrations, storage conditions, expiration basis, and number-of-tests claims must match identically across immediate labels, outer cartons, and the IFU.

## 2. Verbatim Mandatory Statements

Copy the exact statutory wording below whenever the corresponding regulatory category applies:

| Applicability | CFR Citation | Exact Verbatim Statement Required |
| :--- | :--- | :--- |
| **All Commercial IVDs** (Labels & IFU) | `809.10(a)(4)`, `809.10(b)(5)(ii)` | `For In Vitro Diagnostic Use` |
| **Prescription IVDs** (Symbol Statement) | `809.10(a)(4)`, `809.10(b)(5)(ii)`, `809.10(g)(1)(iv)` | `Rx only` or `℞ only` |
| **Prescription IVDs** (Full Caution Statement) | `809.10(a)(4)`, `809.10(b)(5)(ii)` | `Caution: Federal law restricts this device to sale by or on the order of a ___` *(fill blank with "physician", "dentist", "veterinarian", or the descriptive designation of another State-licensed practitioner)* |
| **Research Use Only (RUO)** (Non-IDE lab research) | `809.10(c)(2)(i)` | `For Research Use Only. Not for use in diagnostic procedures.` *(prominently placed on all labeling)* |
| **Investigational Use Only (IUO)** (Non-IDE pre-commercial testing) | `809.10(c)(2)(ii)` | `For Investigational Use Only. The performance characteristics of this product have not been established.` *(prominently placed on all labeling)* |
| **General Purpose Laboratory Reagents (GPR)** | `809.10(d)(1)(iv)` | `For Laboratory Use.` |
| **Class I Exempt Analyte Specific Reagents (ASR)** | `809.10(e)(1)(x)` | `Analyte Specific Reagent. Analytical and performance characteristics are not established` |
| **Class II & III Analyte Specific Reagents (ASR)** | `809.10(e)(1)(xi)` | `Analyte Specific Reagent. Except as a component of the approved/cleared test (Name of approved/cleared test), analytical and performance characteristics of this ASR are not established.` |

## 3. Product Labels — Immediate & Outer Containers (`809.10(a)`)

Under FD&C Act Section 201(k) (incorporated in `809.10(a)`), required label information must appear on the immediate container **and** on the outside container or wrapper of the retail package (or be easily legible through it), unless a container exemption applies.

### 3.1 Required Label Elements

| Item | Citation | Requirement | Agent Drafting Rule |
| :--- | :--- | :--- | :--- |
| **1. Product Names** | `(a)(1)` | Proprietary name and established name (common or usual name), if any | Include both brand name and established/generic name if one exists |
| **2. Intended Use** | `(a)(2)` | Intended use or uses of the product | Concise statement aligned verbatim with IFU Section `(b)(2)` |
| **3. Reactive Ingredients** | `(a)(3)` | For a reagent: established name (if any) and quantity, proportion, or concentration of each reactive ingredient; for biologicals, source and measure of activity | Express in user-recognized units (metric, IU, mg/mL, U/µL) |
| **4. Warnings & Limiting Statements** | `(a)(4)` | Warnings/precautions per `16 CFR part 1500` and product-specific hazards; `"For In Vitro Diagnostic Use"`; and limiting statements (e.g., `"Rx only"`) | Cross-check hazard classifications against the SDS and risk file |
| **5. Storage Instructions** | `(a)(5)` | For a reagent: storage conditions adequate to protect stability (temperature, light, humidity, etc.) for unopened **and** reconstituted/mixed product stored in the original container | Ground in stability testing (e.g., `21 CFR 211.166`); avoid vague terms without numeric ranges |
| **6. Quality Assurance at Time of Use** | `(a)(6)` | For a reagent (as provided and reconstituted/mixed), one or more of: `(i)` expiration date based on stated storage; `(ii)` observable indication of alteration (turbidity, color change, precipitate); `(iii)` simple user verification method | Always include expiration date `(i)` when established; pair with `(ii)` or `(iii)` as applicable |
| **7. Net Quantity of Contents** | `(a)(7)` | For a reagent: weight, volume, numerical count, or combination accurately reflecting contents (metric encouraged) | Any multi-determination number-of-tests statement must mathematically match IFU volumes |
| **8. Manufacturer / Packer / Distributor** | `(a)(8)` | Name and place of business of manufacturer, packer, or distributor | Legal entity name and physical address per `21 CFR 801.1` |
| **9. Lot or Control Number** | `(a)(9)` | Identified as such, enabling complete manufacturing history traceability: `(i)` multi-unit products trace individual units; `(ii)` instruments trace all functional subassemblies; `(iii)` multi-unit systems used together should share a lot/control number or uniform ID | Explicitly label with `LOT` symbol or `Lot No.` / `Control No.` |

### 3.2 Small-Container & Test-Interference Exemptions (`809.10(a)(10)`)

!!! note "Minimum Information Retained on Small Immediate Containers"
    - **Small Immediate Container (`(a)(10)(i)`):** If an immediate container (e.g., microcentrifuge tube, ampoule) is too small to accommodate all required text and is packaged inside an outer container from which it is removed for use, items `(a)(2)`, `(a)(3)`, `(a)(4)`, `(a)(5)`, `(a)(6)(ii)`, `(a)(6)(iii)`, and `(a)(7)` may appear on the **outer container labeling only**. The immediate container must still bear **`(a)(1)` Product name**, **`(a)(6)(i)` Expiration date**, **`(a)(8)` Manufacturer/packer/distributor**, and **`(a)(9)` Lot/control number**.
    - **Test Interference (`(a)(10)(ii)`):** If placing label text on the immediate container interferes with the test (e.g., optical cuvette or microfluidic window), the information may appear on the outside container or wrapper instead.

## 4. Package Insert / Instructions for Use (`809.10(b)`)

Labeling accompanying each product (e.g., package insert / IFU) **must present the following 15 sections in one place in the exact order specified**, except where not applicable or superseded by a product-class standard.

### 4.1 Permitted Scope Reductions

- **Multiple-Purpose Instruments** (not committed to specific diagnostic procedures or systems): May include **only** sections `(b)(1)`, `(b)(2)`, `(b)(6)`, `(b)(14)`, and `(b)(15)`.
- **Replacement Reagents** (intended for use as a replacement in a diagnostic system): May be limited to information necessary to identify the reagent adequately and describe its proper use in the system.

### 4.2 Mandatory 15-Section IFU Sequence

| Order | Citation | Mandatory Section | Core Content Requirements |
| :---: | :--- | :--- | :--- |
| **1** | `(b)(1)` | **Proprietary & Established Name** | Brand/proprietary name and common or usual name, if any |
| **2** | `(b)(2)` | **Intended Use** | Intended use(s), procedure type (qualitative, semi-quantitative, quantitative), analyte, specimen matrix, clinical indication, and target user/population |
| **3** | `(b)(3)` | **Summary and Explanation of the Test** | Short methodology history with pertinent references; balanced statement of special merits and limitations; if referring to another procedure, cite original literature and explain any differences and their effect on results |
| **4** | `(b)(4)` | **Principles of the Procedure** | Concise chemical, physical, physiological, or biological principles, including chemical reactions and techniques involved |
| **5** | `(b)(5)` | **Reagents** | Complete reagent declaration, warnings, preparation, storage, purification, and deterioration signs *(see Section 4.3)* |
| **6** | `(b)(6)` | **Instruments** | Required when an instrument is part of the product or dedicated system *(see Section 4.4)* |
| **7** | `(b)(7)` | **Specimen Collection and Preparation** | Patient prep, additives/preservatives, specimen-level interferents, and storage/handling/shipping *(see Section 4.5)* |
| **8** | `(b)(8)` | **Procedure** | Step-by-step protocol from specimen receipt to result, materials, timing/temp, calibration, and QC *(see Section 4.6)* |
| **9** | `(b)(9)` | **Results** | Calculation procedure, formula component definitions, **step-by-step sample calculation** with appropriate significant figures; for non-quantitative tests, adequate description of expected results |
| **10** | `(b)(10)` | **Limitation of the Procedure** | Extrinsic factors and interfering substances; if further (more specific or more sensitive) testing is indicated in all cases for certain results, explicitly state that requirement |
| **11** | `(b)(11)` | **Expected Values** | Range(s) of expected values obtained from studies of various populations; state **how** ranges were established and **identify the population(s)** studied |
| **12** | `(b)(12)` | **Specific Performance Characteristics** | Accuracy, precision, specificity, sensitivity, etc., related to a generally accepted method using biological specimens from normal and abnormal populations, with a summary statement of supporting data |
| **13** | `(b)(13)` | **Bibliography** | Pertinent references keyed directly to in-text citations |
| **14** | `(b)(14)` | **Name and Place of Business** | Name and place of business of manufacturer, packer, or distributor |
| **15** | `(b)(15)` | **Date of Issuance of Last Revision** | Date of issuance of the last revision of the labeling, explicitly identified as such |

### 4.3 Sub-Requirements for Reagents (`(b)(5)`)

- **`(i)` Ingredients:** Established name (if any) and quantity, proportion, or concentration of each reactive ingredient (for biologicals: source and measure of activity) in user-recognized units; plus a statement indicating the presence of and characterizing any catalytic or nonreactive ingredients (buffers, preservatives, stabilizers).
- **`(ii)` Warnings & Limiting Statements:** `16 CFR part 1500` warnings and product-specific hazard precautions; `"For In Vitro Diagnostic Use"`; and applicable limiting statements (`"Rx only"` / `"℞ only"` or full Caution statement for prescription IVDs).
- **`(iii)` Preparation:** Adequate instructions for reconstitution, mixing, dilution, etc.
- **`(iv)` Storage:** Adequate storage instructions (temperature, light, humidity, etc.) for both unopened and reconstituted/mixed product, backed by reliable stability testing (e.g., `21 CFR 211.166`).
- **`(v)` Purification/Treatment:** Statement of any purification or treatment required prior to use.
- **`(vi)` Instability Indications:** Physical, biological, or chemical indications of instability or deterioration.

### 4.4 Sub-Requirements for Instruments (`(b)(6)`)

When applicable, include all nine subsections: `(i)` Use or function; `(ii)` Installation procedures and special requirements; `(iii)` Principles of operation; `(iv)` Performance characteristics and specifications; `(v)` Operating instructions; `(vi)` Calibration procedures including materials and/or equipment; `(vii)` Operational precautions and limitations; `(viii)` Hazards; `(ix)` Service and maintenance information.

### 4.5 Sub-Requirements for Specimen Collection & Preparation (`(b)(7)`)

Include all four subsections: `(i)` Special collection precautions including patient preparation bearing on test validity; `(ii)` Additives, preservatives, or anticoagulants necessary to maintain specimen integrity; `(iii)` Known interfering substances; `(iv)` Recommended storage, handling, and shipping instructions to maintain specimen stability.

### 4.6 Sub-Requirements for Procedure (`(b)(8)`)

Provide a step-by-step outline from specimen reception to obtaining results (including tips for improving precision and accuracy) covering all six subsections:

- **`(i)` Materials Provided:** All reagents, instruments, and equipment provided, with instructions for use.
- **`(ii)` Materials Required but Not Provided:** Complete list including sizes, numbers, types, and quality.
- **`(iii)` Assay Parameters:** Reagent amounts, step durations, temperatures, wavelengths, etc.
- **`(iv)` Final Reaction Stability:** Stability of the final reaction material to be measured and the exact time window within which measurement must occur.
- **`(v)` Calibration:** Reference material identification, preparation of reference samples, use of blanks, standard curve preparation, and calibration range (highest and lowest measurable values).
- **`(vi)` Quality Control:** Kinds of QC procedures and materials required, whether both positive and negative controls are needed, and what constitutes satisfactory limits of performance.

## 5. Special IVD Categories (`809.10(c)`–`(f)`)

### 5.1 Research Use Only (RUO) & Investigational Use Only (IUO) (`809.10(c)`)

Exempt from `(a)` and `(b)` (and Part 861 standards) only if:

- **IDE-Governed Investigation (`(c)(1)`):** Compliant with `21 CFR part 812`; OR
- **Non-IDE Investigation (`(c)(2)`):**
  - **RUO (`(c)(2)(i)`):** Product is in the laboratory research phase of development, not represented as an effective IVD, and all labeling prominently bears: `"For Research Use Only. Not for use in diagnostic procedures."`
  - **IUO (`(c)(2)(ii)`):** Product is shipped for product testing prior to full commercial marketing, and all labeling prominently bears: `"For Investigational Use Only. The performance characteristics of this product have not been established."`

### 5.2 General Purpose Laboratory Reagents & Equipment (`809.10(d)`)

- **Reagents (`(d)(1)`):** Must bear `(i)` proprietary and established name; `(ii)` ingredient quantity/proportion/concentration (and biological source/activity); `(iii)` purity/quality with quantitative impurities (or conformity statement to ACS, USP, NF, or NRC); `(iv)` `16 CFR part 1500` warnings/precautions plus `"For Laboratory Use."`; `(v)` stability-backed storage instructions; `(vi)` net quantity; `(vii)` manufacturer/packer/distributor name and address; `(viii)` lot/control number. Small immediate containers (`(d)(1)(ix)`) may move `(ii)`–`(vi)` to the outer container.
- **Equipment (`(d)(2)`):** Statement adequately describing the product, its composition, and physical characteristics if necessary for proper use.

### 5.3 Analyte Specific Reagents — ASRs (`809.10(e)`)

Applies to building-block reagents such as monoclonal antibodies, DNA probes, viral antigens, and ligands (`21 CFR 864.4020`, `809.30`):

- **Required Elements (`(e)(1)(i)`–`(xi)`):** Proprietary and established name; established name declaration; quantity/proportion/concentration (and biological source/activity); purity/quality with quantitative impurities and method of analysis/characterization (or ACS/USP/NF/NRC conformity; may also include chemical/molecular composition, nucleic acid sequence, binding affinity, cross-reactivities, and interactions with clinically significant substances); `16 CFR part 1500` warnings/precautions; **date of manufacture** plus storage instructions (including expiration date if applicable); net quantity; manufacturer/packer/distributor name and address; lot/control number; and the mandatory Class I (`(e)(1)(x)`) or Class II/III (`(e)(1)(xi)`) verbatim ASR statement.
- **Small Container Exemption (`(e)(2)`):** Items `(e)(1)(i)` through `(vi)` *(referenced as `(e)(1)` through `(e)(6)` in the CFR text)* may appear on the outer container labeling only when the immediate container is too small.

### 5.4 OTC Test Sample Collection Systems for Drugs of Abuse (`809.10(f)`)

Must be written in **language appropriate for lay users** and include:

1. **`(f)(1)` Collection & Mailing:** Adequate instructions for specimen collection, handling, preparation, and mailing to the laboratory.
2. **`(f)(2)` Anonymous Identification:** System preventing specimen mix-ups at the laboratory while maintaining user anonymity.
3. **`(f)(3)` Intended Use & Lay Performance:** Drugs identified, quantitative performance characteristics (e.g., sensitivity and specificity) in lay-understandable terms, and detection period.
4. **`(f)(4)` Confirmatory Testing Statement:** Explicit statement that confirmatory testing will be conducted on all samples that initially test positive.
5. **`(f)(5)` Warnings & Precautions:** `16 CFR part 1500` warnings and product-specific hazards.
6. **`(f)(6)` Result Delivery & Counseling:** Instructions for obtaining test results from a person who can explain their meaning (including false-positive and false-negative probabilities) and contacting a trained health professional for interpretation or follow-up counseling.
7. **`(f)(7)` Manufacturer/Distributor:** Name and place of business of manufacturer, packer, or distributor.

## 6. Graphical Symbols & Symbols Glossary (`809.10(g)`)

!!! warning "Misbranding Risk Under FD&C Act Section 502(c)"
    Using graphical symbols that do not satisfy `21 CFR 809.10(g)(1)` renders an IVD device **misbranded** under Section 502(c) of the FD&C Act.

1. **Symbol with adjacent explanatory text (`(g)(1)(i)`):** Permitted directly without a symbols glossary.
2. **Standalone symbol from an FDA-recognized SDO standard (`(g)(1)(ii)`):** Permitted without adjacent text only if contained in a standard recognized by FDA under Section 514(c) (e.g., ISO 15223-1), used per FDA's recognition specifications, and explained in a paper or electronic **symbols glossary** accompanied by a prominent English statement on/within the package identifying the glossary's location (or predominant local language if distributed solely in Puerto Rico or a US Territory).
3. **Standalone symbol from an unrecognized SDO standard (`(g)(1)(iii)`):** Permitted only if the manufacturer determines it is likely to be read and understood by the ordinary individual under customary conditions of purchase and use (`502(c)`), used per the SDO standard, and explained in the symbols glossary with the prominent location statement.
4. **Mandatory Symbols Glossary Columns (`(g)(3)(ii)`):** Every glossary table must provide: `(A)` the SDO-established symbol; `(B)` the title and designation number of the SDO standard; `(C)` the symbol title and reference number in the standard; and `(D)` the meaning or explanatory text per FDA recognition (or per the SDO standard if unrecognized).

## 7. AI Agent Output Template (`809.10(b)` Commercial IVD IFU)

```markdown
# [Proprietary Name] ([Established Name]) — Instructions for Use

**For In Vitro Diagnostic Use** | **Rx only** *(or applicable limiting statement)*

## 1. Proprietary and Established Name
- **Proprietary Name:** [Exact brand name]
- **Established Name:** [Common or usual name]

## 2. Intended Use
[Qualitative/Quantitative] in vitro diagnostic test for [analyte/measurand] in [specimen matrix] as an aid in [clinical indication] for [target population] in [user setting].

## 3. Summary and Explanation of the Test
[Methodology history, pertinent references [1], balanced merits & limitations, differences from referenced prior procedures.]

## 4. Principles of the Procedure
[Concise chemical, physical, physiological, or biological principles and reactions.]

## 5. Reagents
### 5.1 Reactive and Nonreactive Ingredients
| Component | Reactive Ingredient(s) & Concentration / Activity / Source | Nonreactive Ingredients (Buffers, Preservatives, Stabilizers) |
| :--- | :--- | :--- |

### 5.2 Warnings and Precautions
- **For In Vitro Diagnostic Use.**
- **Rx only** *(if prescription)*.
- [16 CFR 1500 & product-specific chemical/biological hazard warnings.]

### 5.3 Reagent Preparation (Reconstitution, Mixing, Dilution)
[Step-by-step instructions or "Ready to use."]

### 5.4 Storage and Stability
[Unopened and reconstituted/mixed temperature, light, and humidity conditions.]

### 5.5 Purification or Treatment Required
[Required pre-use treatments, or "None required."]

### 5.6 Indications of Instability or Deterioration
[Observable physical, biological, or chemical signs, e.g., turbidity, precipitate, color shift.]

## 6. Instruments *(Omit or mark N/A if not applicable)*
[Cover (i) Use/function through (ix) Service & maintenance.]

## 7. Specimen Collection and Preparation for Analysis
- **Patient Preparation & Collection Precautions:** [...]
- **Additives & Preservatives:** [...]
- **Known Interfering Substances (Specimen-Level):** [...]
- **Storage, Handling, and Shipping:** [...]

## 8. Procedure
### 8.1 Materials Provided
### 8.2 Materials Required but Not Provided
### 8.3 Assay Protocol (Amounts, Times, Temperatures, Wavelengths)
### 8.4 Stability of Final Reaction Material
### 8.5 Calibration
### 8.6 Quality Control

## 9. Results
### 9.1 Calculation of Unknowns & Formula Definitions
### 9.2 Step-by-Step Sample Calculation *(appropriate significant figures)*
### 9.3 Interpretation of Expected Results *(for qualitative/semi-quantitative assays)*

## 10. Limitation of the Procedure
[Extrinsic factors, interfering substances, and mandatory confirmatory/additional testing.]

## 11. Expected Values
[Reference ranges, study populations, and method used to establish ranges.]

## 12. Specific Performance Characteristics
[Accuracy, precision, specificity, sensitivity vs. generally accepted reference method in normal/abnormal populations; supporting data summary.]

## 13. Bibliography
1. [Reference keyed to in-text citation [1]]

## 14. Symbols Glossary *(Required if standalone SDO symbols are used per 809.10(g))*
| Symbol | Standard Designation & Title | Symbol Title & Ref. No. | Explanatory Text |
| :--- | :--- | :--- | :--- |

## 15. Name and Place of Business
[Legal Manufacturer / Packer / Distributor Name and Physical Address]

## 16. Date of Issuance of Last Revision
**Revision:** [Rev X.X] | **Date of Last Revision:** [YYYY-MM-DD]
```

## 8. Pre-Delivery Compliance Audit Checklist

Before returning a drafted label or IFU to the user, verify every item:

- [ ] **Classification verified:** Correct paragraph (`(a)`/`(b)`, `(c)` RUO/IUO, `(d)` GPR/GPE, `(e)` ASR, or `(f)` OTC drugs of abuse) applied.
- [ ] **Verbatim statements intact:** `"For In Vitro Diagnostic Use"`, `"Rx only"`/`"℞ only"` (or full Caution), RUO, IUO, GPR, or ASR text matches `21 CFR 809.10` character-for-character.
- [ ] **Strict IFU order preserved:** Sections `(b)(1)` through `(b)(15)` appear in one place in statutory order (unless multiple-purpose instrument or replacement reagent exemption applies).
- [ ] **Math and significant figures verified:** Net contents (`(a)(7)`) match number-of-tests and reagent volumes in `(b)(8)`; sample calculation (`(b)(9)`) is arithmetically correct with appropriate significant figures.
- [ ] **Zero fabricated data:** Every missing performance metric, concentration, stability range, or citation is explicitly marked with `[PLACEHOLDER: ...]`.
- [ ] **Symbols compliant (`(g)`):** Every standalone symbol has a complete 4-column glossary entry and prominent location statement.
- [ ] **Document control present:** Manufacturer name/address (`(b)(14)`) and explicitly identified revision/issuance date (`(b)(15)`) are included.
