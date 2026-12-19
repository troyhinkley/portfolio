---
title: "ISO 18113 (2022) Series — IVD Labelling Specification & AI Agent Guide"
description: "Complete clause-by-clause requirements across ISO 18113-1 through ISO 18113-5 (2022 editions; EN ISO 18113:2024) and executable AI agent instructions for authoring globally harmonized IVD labels and Instructions for Use (IFUs)."
tags:
  - Regulatory Writing
  - ISO 18113
  - IVDR
  - IVD
  - IFU
  - UDI
  - AI Agent Instructions
---

# ISO 18113 (2022) Series — IVD Labelling Specification & AI Agent Guide

!!! info "Dual-Purpose Document (Portfolio Reference & AI Agent Specification)"
    This document functions both as a structured regulatory reference to the five-part **ISO 18113:2022** series (*In vitro diagnostic medical devices — Information supplied by the manufacturer (labelling)*, adopted without modification as **EN ISO 18113:2024**) and as an executable instruction set for an AI authoring agent tasked with drafting, localizing, or auditing globally harmonized IVD outer labels, immediate container labels, instrument markings, and Instructions for Use (IFUs).

## 1. Standard Architecture & Part Routing Matrix

The ISO 18113:2022 series (Second Edition, published October 2022) is a **group standard** that takes precedence over ISO 20417 for IVD medical devices and aligns with IMDRF/GRRP WG/N52 and EU Regulation (EU) 2017/746 (IVDR). **ISO 18113-1:2022 is indispensable and always applies** alongside the specific product part(s) selected below:

| Intended User | Product Type | Governing ISO 18113 Parts | Key Normative Companion Standards |
| :--- | :--- | :--- | :--- |
| **Professional Use** *(clinical labs, healthcare professionals)* | IVD Reagents, Calibrators, Controls, Accessories | **Part 1 + Part 2** | ISO 8601-1, ISO 14971, ISO 15223-1 |
| **Professional Use** | IVD Instruments, Apparatus, Equipment | **Part 1 + Part 3** | ISO 14971, ISO 15223-1, IEC 61010-1, IEC 61010-2-101, IEC 61326-2-6, IEC 62366-1 |
| **Professional Use** | Integrated System (Instrument + Dedicated Reagents) | **Part 1 + Part 2 + Part 3** | All above *(may combine into a single operator's manual)* |
| **Self-Testing** *(lay persons / home use)* | IVD Reagents, Calibrators, Controls, Accessories | **Part 1 + Part 4** | ISO 14971, ISO 15223-1 *(plus device-specific standards e.g. ISO 15197, ISO 17593)* |
| **Self-Testing** | IVD Instruments, Apparatus, Equipment | **Part 1 + Part 5** | ISO 14971, ISO 15223-1, IEC 61010-1, IEC 61010-2-101, IEC 61326-2-6, IEC 62366-1 |
| **Self-Testing** | Integrated Home System (Meter + Test Strips) | **Part 1 + Part 4 + Part 5** | All above *(may combine into a single user manual)* |

### Key 2022 Edition Updates (vs. 2009 Edition)

- **Unique Device Identification (UDI):** Explicit requirements for UDI-DI, UDI-PI, Automatic Identification and Data Capture (AIDC), and Human Readable Interpretation (HRI) added across Parts 1–5, referencing `ISO/IEC 15415` for barcode quality.
- **EU IVDR & IMDRF Alignment:** Updated definitions (`kit`, `label`, `lay person`, `UDI-DI`, `HRI`, `AIDC`), alignment with IMDRF/GRRP WG/N52 and EU Regulation 2017/746, and expanded examples for near-patient testing and Authorised Representatives.
- **Software & Cybersecurity:** Explicit requirements for software identification and cybersecurity information in instrument IFUs (Parts 3 and 5, Clause 6 & Clause 7.2.2).
- **Exclusions (`Part 1, Clause 1`):** Does **not** address national language laws, devices for performance evaluation (e.g., investigational use only), shipping documents, Safety Data Sheets (SDS/MSDS), or marketing materials.

## 2. Agent Operating Protocol

When instructed to draft or audit IVD labelling under **ISO 18113:2022**, complete the intake check and enforce all guardrails below.

### 2.1 Mandatory Pre-Drafting Intake

1. **Part Routing:** Confirm Professional vs. Self-Testing and Reagent vs. Instrument vs. Integrated System.
2. **Target Jurisdictions:** Confirm whether EU Authorised Representative (`EC REP`), UKRP, US FDA, or specific UDI issuing agency rules (GS1 GTIN, HIBC-LIC) apply.
3. **Delivery Format:** Confirm printed IFU vs. electronic IFU (eIFU) *(searchable electronic instrument guides may omit a Table of Contents and Index per Parts 3/5 Clause 6)*.
4. **Source Inputs:** Verify availability of technical documentation, risk management file (`ISO 14971` residual risks), usability engineering file (`IEC 62366-1`), stability data (`ISO 23640`), and metrological traceability (`ISO 17511`).

### 2.2 Hard Guardrails

!!! danger "Terminology, Safety & Legal Integrity Rules"
    1. **Zero fabricated data.** Never invent analytical/clinical performance metrics, traceability chains, cutoffs, UDI strings, lot/serial numbers, or storage temperatures. Insert `[PLACEHOLDER: <verified source required>]`.
    2. **Enforce ISO 18113-1 standardized terminology:**
       - Use **`biological reference interval`** (or `reference interval`) — **do not** use `"normal range"`, `"normal values"`, or `"clinical range"` (`Part 1, 3.1.9 Note 4` explicitly discourages them as ambiguous).
       - Distinguish **`analyte`** (component, e.g., glucose) from **`measurand`** (quantity intended to be measured, e.g., amount-of-substance concentration of glucose in plasma) (`Part 1, 3.1.4`).
       - Distinguish **`calibration`** from **`calibration verification`** and **`adjustment`** (`Part 1, 3.1.11–3.1.12`).
    3. **Prohibit illegal safety/performance disclaimers (`Parts 3 & 5, Clause 5.1`).** Labelling **shall not** contain disclaimers related to safety and performance for the intended purpose that are incompatible with the manufacturer's obligation to design and manufacture a safe, performing device throughout its expected lifetime.
    4. **Eliminate ambiguous storage language (`Parts 2 & 4, Clause 5.6`).** Never write vague phrases such as *"room temperature"* or *"refrigerated"* without explicit numeric bounds (e.g., `2 °C to 8 °C` or `≤ −18 °C`) and/or ISO 15223-1 temperature limit symbols.
    5. **Enforce kit component consistency (`Parts 2 & 4, Clause 4.2`).** Every kit component must be identified by the exact same name, letter, number, symbol, color, or graphic across outer labels, immediate container labels, and the IFU.
    6. **Match reading level and formats to user class:**
       - **Parts 2 & 3 (Professional):** Precise clinical/metrological terminology; `ISO 8601-1` dates (`YYYY-MM-DD` or `YYYY-MM`).
       - **Parts 4 & 5 (Self-Testing):** Plain language easily understood by a lay person (`Part 4, 4.3.1`), supplemented by drawings/diagrams/video where appropriate; lay-friendly IVD notice (e.g., `"Only for use outside the body"`); lay-familiar date formats (`2027-May-01`, `May 01, 2027`); and explicit **follow-up action** instructions advising consultation with a healthcare provider before making medical decisions.

## 3. Part 1 (`ISO 18113-1:2022`) — Universal General Requirements

All labelling generated under Parts 2–5 must satisfy **Clause 4** of ISO 18113-1:2022:

| Clause | Requirement Topic | Agent Rules & Verification Criteria |
| :--- | :--- | :--- |
| **4.1** | **General** | Information must enable safe use and expected performance; align with `ISO 14971` risk management and `IEC 62366-1` usability engineering |
| **4.2** | **Language** | National/regional language laws govern; text must be clear, unambiguous, and appropriate to the intended user's education and training |
| **4.3** | **Symbols & Identification Colours** | Use internationally recognized symbols per **ISO 15223-1** wherever practical; explain introduced symbols and safety-related colors in the IFU glossary |
| **4.4** | **Values & Nomenclature** | Express measurands, quantities, and units consistently (SI units preferred, or units recognized by intended users) using harmonized scientific nomenclature |
| **4.5** | **Microbiological State** | Indicate sterility (with sterilization method and instructions if sterile packaging is damaged) or special microbiological cleanliness/handling |
| **4.6** | **Instructions for Use** | May be printed or electronic (eIFU) where permitted by jurisdiction; terminology must be consistent and comprehensible to the target user |
| **4.7** | **Changes to the IVD Medical Device** | Clearly identify significant changes to design, performance, or procedure in updated IFUs (revision history / change markers) and issue advisory notices when required |
| **4.8** | **Disclosure of Residual Risks** | Explicitly disclose residual risks identified in the `ISO 14971` risk management file as warnings, precautions, contraindications, or limitations |
| **4.9** | **Identification of Components** | Uniquely and consistently identify all system/kit components across labels and IFUs; apply AIDC/UDI rules where mandated |
| **4.10** | **Assistance** | Provide clear manufacturer contact information (telephone, website, email, or Authorised Representative) for technical assistance and incident reporting |
| **Annex A** | **Performance Characteristics (Informative)** | Follow Annex A guidance for analytical performance (trueness, precision, analytical sensitivity/LoD, analytical specificity/interferents, measuring interval) and clinical performance (diagnostic sensitivity, diagnostic specificity, predictive values) |

## 4. UDI & Label Requirements Across Parts 2–5

### 4.1 Universal UDI Rules (`Parts 2–5`, Clause 5.2.3 / 5.2.4)

- **Dual Representation:** Include both **AIDC** (e.g., 1D/2D DataMatrix barcode meeting `ISO/IEC 15415` quality) and **HRI** (legible interpretation of encoded UDI characters — distinct from other label text). When space severely constrains both, AIDC is generally preferred unless HRI is more appropriate to the user environment.
- **Structure:** Must contain **UDI-DI** (device model key, e.g., GS1 GTIN or HIBC-LIC) plus **UDI-PI**:
  - **Reagents (Parts 2 & 4):** UDI-PI shall include at least **batch/lot code** and **expiry date**.
  - **Instruments (Parts 3 & 5):** UDI-PI shall include at least **serial number** (or batch code if managed by batch).
  - *Kit Component Note:* Immediate labels of kit components do not require a UDI unless the component is an IVD device in its own right.

### 4.2 Reagent Outer & Immediate Container Labels (`Part 2` Pro & `Part 4` Self-Test)

| Element | Outer Container (`Clause 5`) | Immediate Container (`Clause 6`) | Key Differences: Part 2 (Pro) vs. Part 4 (Self-Test) |
| :--- | :--- | :--- | :--- |
| **Manufacturer** | `5.1` Name & single-point contact address (street, number, city, postal code, country; abbreviated OK if full address in IFU) + Authorised Rep if required | `6.2` Name, unequivocal trade name, or logo (address optional on small labels) | Same core rule; verify regional Authorised Rep rules |
| **Product Name & ID** | `5.2.1` Brand/trade name + catalogue/commodity number if needed for uniqueness | `6.3.1` Reagent or component name matching kit ID (`4.2`) | Identical |
| **Batch / Lot Code** | `5.2.2` Lot/batch code (must trace all component lots in manufacturer records) | `6.3.2` Batch/lot code | Identical |
| **UDI** | `5.2.3` UDI-DI + UDI-PI (lot + expiry) in AIDC + HRI | `6.3.3` Where applicable (not required on non-standalone kit components) | Identical |
| **Contents** | `5.3` Net quantity (mass, volume, reconstituted volume, count, or test count) | `6.4` Net quantity *(may omit/abbreviate on small label `6.1.2`)* | Identical |
| **Intended Use** | `5.4` Abbreviated intended use if not obvious from name (full statement in IFU) | *(Not required on immediate label)* | **Part 4:** Clearly state **"for self-testing"** in lay terms. **Part 2:** Note near-patient testing if applicable (EU). |
| **IVD Use Notice** | `5.5` Required | `6.5` Required *(may omit/abbreviate on small label `6.1.2`)* | **Part 2:** `"For in vitro diagnostic use"` or `IVD` symbol. **Part 4:** Lay terminology, e.g., `"Only for use outside the body"`. |
| **Storage & Handling** | `5.6` Numeric temperature, humidity, light, and fragility conditions (unopened) | `6.6` Storage & handling *(may omit/abbreviate on small label `6.1.2`)* | **Part 4:** Lay-accessible phrasing alongside numeric bounds (e.g., *"store in a cool, dry environment"*). |
| **Expiry Date** | `5.7` Earliest component expiry date (or earlier); `YYYY-MM` means last day of month | `6.7` Expiry date | **Part 2:** Strict `ISO 8601-1` (`YYYY-MM-DD` or `YYYY-MM`). **Part 4:** Lay-familiar format (`2027-May-01`, `May 01, 2027`). |
| **Warnings & Precautions** | `5.8` Hazard pictogram(s) + signal word, hazard & precautionary statements (if tight on space: pictogram on outer label, details in IFU) | `6.8` Applicable hazard warnings/pictograms | **Part 4:** Any pictogram/symbol on label must be explained in text in the IFU if label space is insufficient. |

!!! note "Small-Label Exemption (`Clause 6.1.2`)"
    When immediate container space is too small, **manufacturer address (`6.2`)**, **contents (`6.4`)**, **IVD use (`6.5`)**, and **storage/handling (`6.6`)** may be abbreviated or eliminated (subject to national regulations). If the immediate container is the outer container (`6.1.1`), full Clause 5 rules apply.

### 4.3 Instrument Labels & Marking (`Part 3` Pro & `Part 5` Self-Test, Clause 5)

- **5.1 General:** Comply with `IEC 61010-1`, `IEC 61010-2-101`, `IEC 61326-2-6`, and `ISO 15223-1`. **No prohibited safety/performance disclaimers.**
- **5.2.1 Instrument Name:** Brand/trade name (plus catalogue/model number if needed for uniqueness).
- **5.2.2 Serial Number:** Unique serial number mandatory for IEC 61010 instruments (batch code permitted only for apparatus/accessories where serial numbers are impractical, e.g., primary sample receptacles).
- **5.2.3 In Vitro Diagnostic Use:** `"For in vitro diagnostic use"` or `IVD` symbol when required by regulation.
- **5.2.4 UDI:** UDI-DI + UDI-PI (serial number, or batch code if batch-managed) in AIDC + HRI, accessible during normal operation/storage; may appear on a separate label or on one part of a multi-part assembled instrument.

## 5. Instructions for Use (IFU) Mandatory Clauses (`Clause 7`)

### 5.1 Reagent IFU Clauses: Part 2 (Professional) vs. Part 4 (Self-Testing)

| Part 2 (Pro) | Part 4 (Self-Test) | Section Title & Authoring Requirements |
| :---: | :---: | :--- |
| `7.1` | `7.1` | **Manufacturer:** Legal name/trade name, full single-point street address, technical assistance contact (phone/website), and Authorised Rep if applicable |
| `7.2` | `7.2` | **Identification of the IVD Reagent:** Product name, catalogue/model number, and component identifiers matching labels (`4.2`) |
| `7.3` | `7.3` | **Intended Use / Intended Purpose:** Full statement covering analyte/measurand, qualitative/quantitative nature, specimen matrix, clinical purpose, target population, and intended user (explicitly stating self-testing in Part 4) |
| `7.4` | `7.4` | **Principles of the (Examination) Method:** Concise explanation of assay chemistry/biology/physics (simplified for lay users in Part 4) |
| `7.5` | `7.5` | **Traceability of Calibrators & Trueness-Control Materials:** Metrological traceability to higher-order reference materials/procedures (`ISO 17511`), where applicable |
| `7.6` | `7.6` | **Components:** Supplied components, reactive/nonreactive ingredients, quantities/concentrations, and kit component identifiers |
| `7.7` | `7.7` | **Additional Required Equipment and/or Materials:** Materials required to perform the test but not provided (with specifications) |
| `7.8` | *(In `7.11`)* | **Reagent Preparation (Part 2):** Reconstitution, mixing, dilution, equilibration, and stability of prepared reagents |
| `7.9` | `7.8` | **Storage and Shelf Life After First Opening:** Unopened and in-use/on-board/after-opening storage conditions, stability limits, and deterioration signs |
| `7.10` | `7.9` | **Warnings, Precautions, Measures & Limitations of Use:** Residual risks (`ISO 14971`), biological/chemical hazards, hazardous waste disposal, and safety actions |
| `7.11` | `7.10` | **Primary Sample Collection, Handling, and Storage:** Specimen matrices, patient prep, additives/anticoagulants, stability, transport, and lay-friendly diagrams (Part 4) |
| `7.12` | `7.11` | **Examination Procedure / Procedure to Obtain a Result:** Step-by-step protocol with exact volumes, timings, temperatures, and visual step diagrams (Part 4) |
| `7.13` | `7.12` | **Control Procedure:** Internal/external QC requirements, frequency, expected control outcomes, and actions if QC fails (how a lay user confirms the test worked in Part 4) |
| `7.14` | `7.13` | **Calculation of Examination Results (Part 2) / Reading of Test Results (Part 4):** Formulas and worked calculation examples (Part 2), or clear visual guide for reading positive/negative/invalid results (Part 4) |
| `7.15` | `7.14` | **Interpretation of Results:** Clinical meaning of results, equivocal/retest zones, and (for Part 4) explicit **follow-up actions** advising lay users not to make medical decisions without consulting a healthcare provider |
| `7.16` | `7.15` | **Performance Characteristics:** Analytical performance (`7.16.1`), clinical performance (`7.16.2`), and measuring interval (`7.16.3` / `7.15.2`), aligned with Part 1 Annex A (lay-understandable summary in Part 4) |
| `7.17` | `7.16` | **Biological Reference Intervals:** Reference intervals with defined biological reference population(s) and methodology (avoid `"normal range"`) |
| `7.18` | `7.17` | **Limitations of the (Examination) Procedure:** Interfering substances, cross-reactivity, hook effect, clinical/physiological limitations, and need for confirmatory testing |
| `7.19` | `7.18` | **Literature References:** Pertinent scientific references keyed to in-text citations |
| `7.20` | `7.19` | **Document Control:** Document identifier, version/revision number, and date of issue/last revision (plus change summary per `Part 1, 4.7`) |

### 5.2 Instrument IFU Elements (`Clause 6`) & Content (`Clause 7`): Part 3 vs. Part 5

**Required Navigation & Structural Elements (`Clause 6`, a–t):** Where appropriate, instrument IFUs must include: table of contents *(optional in searchable eIFU)*, overview of operating elements, flow and block diagrams, integrated text and illustrations, graphic emphasis of warnings, usage and maintenance examples, procedural step diagrams, list of accessories, literature references *(Part 3)*, index *(optional in searchable eIFU)*, version control ID and first date of applicability, symbols glossary, abbreviations, intended use, components and setup, **software and cybersecurity**, operating instructions, cleaning and disinfection, preventive maintenance and troubleshooting, and support information.

| Part 3 (Pro) | Part 5 (Self-Test) | Section Title & Core Content |
| :---: | :---: | :--- |
| `7.1` | `7.1` | **Manufacturer:** Name/trademark, full single-point street address, technical support phone/website, Authorised Rep (if applicable) |
| `7.2` | `7.2` | **Identification of the IVD Instrument:** Instrument name/model/catalogue number (`7.2.1`) plus separate module and **software name & version** identification (`7.2.2`) |
| `7.3` | `7.3` | **Intended Use / Intended Purpose:** Full intended purpose, compatible reagents/assays, environment, and user class |
| `7.4` | `7.4` | **Storage and Handling:** Transport, storage, and environmental limits (temperature, humidity, altitude, etc.) |
| `7.5` | `7.5` | **Warnings, Precautions, Measures & Limitations of Use:** Electrical, mechanical, biological, laser/optical, EMC, and residual risk warnings (`IEC 61010`, `IEC 61326-2-6`, `ISO 14971`) |
| `7.6` | `7.6` | **Instrument Installation:** General, action upon delivery, site preparation *(Part 3 `7.6.3`)*, and bringing into operation/commissioning |
| `7.7` | `7.7` | **Theory of Operation (Part 3) / Principles of Measurement (Part 5):** How the instrument measures or processes samples |
| `7.8` | `7.8` | **Functions (Part 3) / Performance of the IVD Instrument (Part 5):** Instrument capabilities, throughput, specifications, and verified performance |
| `7.9` | `7.9` | **Limitations (Part 3) / Limitations of Use (Part 5):** Operating boundaries, environmental/interferent limits, and cybersecurity boundaries |
| `7.10` | `7.10` | **Preparation Prior to Operation:** Startup, warm-up, reagent loading, calibration/setup checks |
| `7.11` | `7.11` | **Operating Procedure:** Step-by-step routine operation |
| `7.12` | `7.12` | **Control Procedure:** System checks, electronic/liquid QC procedures, and pass/fail criteria |
| `7.13` | `7.13` | **Calculation of Examination Results (Part 3) / Reading of Examination Results (Part 5):** Output display, units, flags, and result interpretation |
| `7.14` | `7.14` | **Special Functions:** Memory recall, LIS/connectivity, data export, alerts, or custom settings |
| `7.15` | *(N/A)* | **Emergency Samples (Part 3):** STAT / urgent sample interruption and processing workflow |
| `7.16` | `7.15` | **Shut-Down Procedure:** Daily and extended/long-term shut-down and storage steps |
| `7.17` | `7.16` | **Disposal Information:** Safe decontamination and disposal of consumables, hazardous waste, batteries, and decommissioned instruments |
| `7.18` | `7.17` | **Maintenance:** Cleaning, disinfection, and user-level preventive maintenance schedule *(excludes field servicing/repair per Clause 1)* |
| `7.19` | `7.18` | **Troubleshooting:** Error codes, symptom-cause-action tables, and when to contact technical support |
| *(N/A)* | `7.19` | **Follow-Up Action (Part 5 — Self-Testing):** Clear guidance on what lay users must do after obtaining results, including consulting a healthcare provider |
| `7.20` | `7.20` | **Document Control:** Document ID, version, date of issue/first applicability, and revision history |

## 6. AI Agent Output Template (`ISO 18113-2:2022` Professional Reagent IFU)

```markdown
# [Product Name] — Instructions for Use

**Catalogue No.:** [REF] | **In Vitro Diagnostic Medical Device (IVD)** | **Version:** [vX.X] | **Date of Issue:** [YYYY-MM-DD]

## 1. Intended Purpose / Intended Use (`7.3`)
[Measurand, qualitative/quantitative, specimen matrix, clinical purpose, target population, professional/near-patient use.]

## 2. Principles of the Examination Method (`7.4`)
[Assay chemistry, biology, or physics.]

## 3. Components & Materials Provided (`7.6`, `4.2`)
| Component ID | Component Name | Quantity / Volume | Reactive Ingredients & Concentration / Activity | Nonreactive Ingredients & Warnings |
| :--- | :--- | :--- | :--- | :--- |

## 4. Additional Required Equipment and Materials (`7.7`)
- [Items required but not provided, with specifications.]

## 5. Warnings, Precautions, and Limitations of Use (`7.10`, `Part 1 4.8`)
- [Residual risks from ISO 14971, chemical/biological hazard statements, hazardous waste disposal.]

## 6. Reagent Preparation (`7.8`)
[Reconstitution, mixing, dilution steps, or "Ready to use."]

## 7. Storage and Shelf Life (`7.9`, `5.6`, `5.7`)
- **Unopened:** Store at `[X °C to Y °C]`, [light/humidity conditions]. Stable until expiry date (`YYYY-MM-DD`).
- **After First Opening / Reconstitution:** Store at `[X °C to Y °C]`; use within `[duration]`.
- **Indications of Deterioration:** [Observable signs.]

## 8. Primary Sample Collection, Handling, and Storage (`7.11`)
[Acceptable matrices, additives, storage temperatures/durations, transport.]

## 9. Examination Procedure (`7.12`)
1. [Step-by-step workflow with exact volumes, incubation times, temperatures.]

## 10. Traceability of Calibrators & Control Procedure (`7.5`, `7.13`)
- **Metrological Traceability:** [Reference material/procedure per ISO 17511.]
- **Quality Control:** [Control materials, frequency, acceptance criteria, corrective action.]

## 11. Calculation and Interpretation of Results (`7.14`, `7.15`)
[Formula, worked example, qualitative/quantitative interpretation criteria.]

## 12. Performance Characteristics (`7.16`, `Part 1 Annex A`)
### 12.1 Analytical Performance Characteristics (`7.16.1`)
### 12.2 Clinical Performance Characteristics (`7.16.2`)
### 12.3 Measuring Interval (`7.16.3`)

## 13. Biological Reference Intervals (`7.17`)
[Reference interval(s) and defined biological reference population(s).]

## 14. Limitations of the Examination Procedure (`7.18`)
[Interferents, cross-reactivity, procedural/physiological limits.]

## 15. Literature References (`7.19`)
1. [Numbered references keyed to text.]

## 16. Symbols Glossary (`Part 1 4.3`, `ISO 15223-1`)
| Symbol | Title (ISO 15223-1) | Reference No. | Meaning |
| :--- | :--- | :--- | :--- |

## 17. Manufacturer & Technical Assistance (`7.1`, `Part 1 4.10`)
- **Manufacturer:** [Legal Name, Street, Number, City, Postal Code, Country]
- **Authorised Representative (if applicable):** [Name & Address]
- **Technical Assistance:** [Phone / Email / Website]

## 18. Document Control & Revision History (`7.20`, `Part 1 4.7`)
| Version | Date of Issue (`YYYY-MM-DD`) | Summary of Changes |
| :--- | :--- | :--- |
```

## 7. Pre-Delivery Compliance Audit Checklist

Before returning a drafted label or IFU to the user, verify every item:

- [ ] **Correct Parts Applied:** `ISO 18113-1:2022` combined with the right product part(s) (`-2`, `-3`, `-4`, and/or `-5`).
- [ ] **No Prohibited Disclaimers:** Checked against `Parts 3 & 5, Clause 5.1` (no liability/performance disclaimers undermining manufacturer obligations).
- [ ] **Standardized Terminology Enforced:** `"biological reference interval"` used instead of `"normal range"`; `analyte` vs. `measurand` and `calibration` vs. `calibration verification` used accurately.
- [ ] **UDI & Traceability Complete:** Outer label specifies UDI-DI + UDI-PI (lot + expiry for reagents; serial number for instruments) in AIDC + HRI; kit component IDs match verbatim across outer label, immediate labels, and IFU.
- [ ] **Explicit Numeric Conditions & Dates:** Storage conditions use exact numeric ranges (no vague "room temperature"); dates follow `ISO 8601-1` for professional devices (`Parts 2/3`) or lay-familiar formats for self-testing (`Parts 4/5`).
- [ ] **User-Class Appropriateness:** Self-testing documents (`Parts 4/5`) use lay-accessible language, visual cues, `"Only for use outside the body"`, and explicit healthcare-provider follow-up instructions.
- [ ] **Symbols & Document Control Present:** All ISO 15223-1 symbols explained in a glossary; version ID, issue date, manufacturer single-point contact address, and change summary included.
- [ ] **Zero Fabricated Data:** Every unprovided metric, concentration, or regulatory identifier is marked with `[PLACEHOLDER: ...]`.
