---
title: "CDC Flu SC2 Multiplex Assay — Streamlined Global Core IFU (FDA 21 CFR 809.10 + ISO 18113-2:2022)"
description: "Portfolio modernization case study restructuring the 78-page CDC Influenza SARS-CoV-2 (Flu SC2) Multiplex Assay EUA IFU (LB-122 Rev 06) into a streamlined, active-voice, dual-compliant Global Core IFU."
tags:
  - Regulatory Writing
  - IVD
  - IFU
  - RT-qPCR
  - FDA 21 CFR 809.10
  - ISO 18113
  - Portfolio Sample
---

# CDC Influenza SARS-CoV-2 (Flu SC2) Multiplex Assay — Instructions for Use

**Catalogue Nos. (`REF`):** `Flu SC2-EUA` (Complete Kit, 500 rxns) | `Flu SC2PP-EUA` / `Flu SC2PPB-EUA` (Primers/Probes, 500 rxns) | `Flu SC2PC-EUA` (Positive Controls)  
**IVD** — **For In Vitro Diagnostic Use** | **Rx only** | **Source Baseline:** `LB-122 Rev 06` (Effective 2024-08-06) | **Portfolio Version:** `1.0 (Global Core Modernization)`

!!! note "Portfolio Modernization Case Study — Not Official Regulatory Labeling"
    This document restructures the public-domain **CDC Influenza SARS-CoV-2 (Flu SC2) Multiplex Assay EUA IFU (`LB-122 Rev 06`, 78 pages)** into a streamlined, active-voice **Global Core IFU** conforming to the strict-superset [Combined FDA 21 CFR 809.10 + ISO 18113 (2022) Guide](../fda-iso-18113-combined-ivd-labeling-agent-guide.md). All scientific data, volumes, cycling parameters, and clinical/analytical figures are verified from `LB-122 Rev 06`. Commercial-only requirements absent from the EUA source are explicitly flagged with `[PLACEHOLDER]` tokens rather than fabricated. See the companion [Regulatory Gap Analysis](cdc-flu-sc2-regulatory-gap-analysis.md) and [Active-Voice Rewrite Audit](cdc-flu-sc2-active-voice-rewrites.md).

## 1. Proprietary and Established Name

- **Proprietary Name:** CDC Influenza SARS-CoV-2 (Flu SC2) Multiplex Assay
- **Established Name:** Multiplex Real-Time RT-PCR Assay for SARS-CoV-2, Influenza A Virus, and Influenza B Virus RNA
- **Catalogue Numbers (`REF`):** `Flu SC2-EUA` (Complete Kit, 500 reactions); `Flu SC2PP-EUA` (aqueous primers/probes, 500 reactions); `Flu SC2PPB-EUA` (dried primers/probes, 500 reactions); `Flu SC2PC-EUA` (positive controls)
- **Compatible Instrument & Software:** Applied Biosystems™ 7500 Fast Dx Real-Time PCR Instrument with SDS Software v1.4.1
- **UDI-DI:** `[PLACEHOLDER: Assign commercial GS1 GTIN or HIBC-LIC UDI-DI for each REF]`

## 2. Intended Use / Intended Purpose

The CDC Influenza SARS-CoV-2 (Flu SC2) Multiplex Assay is a **qualitative** real-time reverse transcription polymerase chain reaction (rRT-PCR) test intended for the simultaneous detection and differentiation of **SARS-CoV-2**, **influenza A virus**, and **influenza B virus** nucleic acid in upper and lower respiratory specimens (nasopharyngeal, oropharyngeal, and nasal swabs; sputum; lower respiratory tract aspirates; bronchoalveolar lavage; and nasopharyngeal or nasal washes/aspirates) collected from individuals suspected of respiratory viral infection consistent with COVID-19 by a healthcare provider. This assay does not detect influenza C virus.

- **Clinical Purpose:** Aid in the differential diagnosis of SARS-CoV-2, influenza A, and influenza B infection in conjunction with clinical history, patient observations, and epidemiological information. Positive results indicate active infection but do not rule out bacterial infection or co-infection with other viruses. Negative results do not preclude infection and must not serve as the sole basis for patient management decisions.
- **Intended User & Setting:** Professional laboratory use only. In the United States, testing is limited to laboratories certified under CLIA (42 U.S.C. § 263a) that meet requirements to perform **high-complexity** tests.

## 3. Summary and Explanation of the Test

SARS-CoV-2, influenza A, and influenza B cause respiratory illnesses with overlapping clinical presentations, making laboratory differentiation essential for patient management, antiviral selection, and public health surveillance. Multiplex rRT-PCR consolidates detection of all three viral pathogens plus an endogenous human specimen control (RNase P) into a single reaction well, reducing reagent consumption and turnaround time compared to singleplex assays while maintaining comparable analytical sensitivity against the FDA-cleared CDC Human Influenza Virus rRT-PCR Diagnostic Panel and the FDA-authorized CDC 2019-nCoV rRT-PCR Diagnostic Panel.

- **Key Merits:** Single-well detection of three respiratory pathogens and an internal human RNA control; validated across nine automated and manual nucleic acid extraction platforms and two commercial 1-step master mixes.
- **Key Limitations:** Qualitative output only; does not distinguish influenza A subtypes or influenza B lineages; requires high-complexity molecular laboratory infrastructure and trained personnel.

## 4. Principles of the Procedure

The Flu SC2 Multiplex Assay uses **5'-nuclease (TaqMan) real-time RT-PCR** in a single reaction well to amplify and differentiate four targets simultaneously:

| Target Code | Organism / Control | Genomic Target Region | Role in Assay |
| :--- | :--- | :--- | :--- |
| **SC2** | SARS-CoV-2 | Conserved 3' terminus / C-terminal nucleocapsid (`N`) gene | Viral target detection |
| **InfA** | Influenza A virus | Conserved matrix (`M1`) gene | Viral target detection |
| **InfB** | Influenza B virus | Conserved nonstructural 2 (`NS2`) gene | Viral target detection |
| **RP** | Human RNase P | Endogenous human RNase P gene | Specimen adequacy & extraction control |

Extracted RNA is reverse-transcribed into cDNA and amplified using Applied Biosystems TaqPath™ 1-Step Multiplex Master Mix (No ROX) or Quantabio UltraPlex™ 1-Step ToughMix® (4X) on an Applied Biosystems 7500 Fast Dx instrument. During extension, DNA polymerase 5'-nuclease activity cleaves target-bound probes, separating the fluorescent reporter dye from the quencher dye to generate target-specific fluorescence proportional to amplicon accumulation.

## 5. Reagents, Warnings, Preparation, and Storage

### 5.1 Components and Materials Provided

All kits provide **500 reactions** when using the standard 3 µL per-reaction primer and probe volumes. Match kit components strictly by catalog number and lot number—**never mix vials between `Flu SC2PP-EUA` and `Flu SC2PPB-EUA`**, as they originate from different manufacturers.

| Kit Component | Part No. | Kit Availability | Quantity / Vial | State | Reactive Target / Application |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **FluSC2 Combined Primer Mix** | `MR-665` | `Flu SC2-EUA`, `Flu SC2PP-EUA` | 80 nmol (1.5 mL) | Aqueous | Primers for InfA, InfB, SC2, RP |
| **FluSC2 Combined Probe Mix** | `MR-666` | `Flu SC2-EUA`, `Flu SC2PP-EUA` | 10 nmol (1.5 mL) | Aqueous | Dual-labeled probes for InfA, InfB, SC2, RP |
| **FluSC2 Combined Primer Mix (Dried)** | `MR-678` | `Flu SC2PPB-EUA` | 80 nmol | Dried | Primers for InfA, InfB, SC2, RP (rehydrate per insert) |
| **FluSC2 Combined Probe Mix (Dried)** | `MR-679` | `Flu SC2PPB-EUA` | 10 nmol | Dried | Dual-labeled probes for InfA, InfB, SC2, RP (rehydrate per insert) |
| **SIPC** (Seasonal Influenza Positive Control) | `MR-541` | `Flu SC2-EUA`, `Flu SC2PC-EUA` | 1.2 mL | Aqueous | Non-infectious inactivated InfA, InfB + human A549 RNA (InfA, InfB, RP positive) |
| **SC2PC** (SARS-CoV-2 Positive Control) | `MR-669` | `Flu SC2-EUA`, `Flu SC2PC-EUA` | 1 × 10⁴ copies/µL | Dried | Non-infectious synthetic SARS-CoV-2 RNA (SC2 positive) |

- **Nonreactive Ingredients (Buffers, Preservatives, Stabilizers):** `[PLACEHOLDER: Declare exact buffer composition, pH, preservatives, and stabilizers per 21 CFR 809.10(b)(5)(i) and ISO 18113-2 Clause 7.6; omitted in CDC EUA LB-122 Rev 06.]`
- **Microbiological State (`ISO 18113-1 4.5`):** Supplied non-sterile, nuclease-free. Handle using aseptic molecular technique.

### 5.2 Warnings, Precautions, Residual Risks, and Disposal

!!! danger "Mandatory Regulatory & Biosafety Notices"
    - **For In Vitro Diagnostic Use.** **Rx only.**
    - **Chemical Hazard (Guanidine + Bleach):** Extraction lysis buffers contain guanidinium thiocyanate or guanidine salts. **Never combine lysis buffer or extraction waste with sodium hypochlorite (bleach)**—mixing generates highly reactive, toxic gases.
    - **Biohazard:** Treat all clinical specimens and positive controls as potentially infectious under standard precautions and current CDC *Biosafety in Microbiological and Biomedical Laboratories (BMBL)* guidelines.

- **Contamination Control:** Maintain physically separated pre-PCR (reagent prep), nucleic acid extraction, and positive-control areas with dedicated pipettes, centrifuges, and aerosol-barrier tips. Wear clean lab coats and powder-free gloves; change gloves between specimens. Decontaminate surfaces with 10% bleach followed by 70% ethanol, plus DNAZap™ or RNase AWAY™.
- **Residual Risks (`ISO 14971` / `ISO 18113-1 4.8`):** False-negative results may occur due to improper specimen collection, RNA degradation, low viral load, PCR inhibitors, or emerging viral mutations in primer/probe binding sites. False-positive results may occur from cross-contamination during extraction or plate setup.
- **Hazardous Waste Disposal (`ISO 18113-2 7.10`):** Dispose of unused reagents, clinical specimens, and contaminated consumables as regulated biohazardous/chemical waste per local, state, and national regulations.

### 5.3 Reagent and Control Preparation

Keep all thawed reagents, master mix, and extracted RNA on ice or a 2 °C to 8 °C cold block during preparation.

1. **Primers and Probes (`MR-665`/`MR-666`, or rehydrated `MR-678`/`MR-679`):** Thaw completely, mix thoroughly, and centrifuge for **15 s at 2,000 × g**. Aliquot **150 µL** into 10 sterile nuclease-free tubes labeled with component name, kit lot number, and expiration date. Freeze at **≤ −20 °C**. Do not refreeze after thawing.
2. **SIPC (`MR-541`) — 1:10 Working Aliquots:** Prepare 20 single-use tubes by mixing **50 µL SIPC + 450 µL nuclease-free water** (pipette up and down 3×). Store at **≤ −20 °C**. Retain the remaining 0.2 mL undiluted SIPC at **≤ −20 °C** for assay verification.
3. **SC2PC (`MR-669`) — Rehydration & Aliquoting:** Equilibrate dried vial at ambient temperature for **15 min**, centrifuge **30 s at 2,000 × g**, add **200 µL** of 10 mM Tris (pH 7.4–8.2) or nuclease-free water, and rehydrate **≥ 15 min** at ambient temperature. Pulse-vortex, aliquot **20 µL** into 10 sterile 0.5 mL tubes, and store at **≤ −70 °C**.
4. **Combined FluSC2PC (Prepare Fresh With Each Extraction Batch):** Extract one 1:10 SIPC aliquot alongside clinical specimens. Combine **10 µL reconstituted SC2PC + 90 µL extracted 1:10 SIPC**, pulse-vortex, and spin **15 s at 2,000 × g**. Use **5 µL** per reaction.

### 5.4 Storage, Shelf Life After First Opening, and Deterioration Signs

| Component / State | Required Storage Condition | Shelf Life / Stability |
| :--- | :--- | :--- |
| **Unopened Primers, Probes, SIPC, SC2PC, HSC** | `≤ −20 °C` (protect probes from light) | Until labeled expiration date (`YYYY-MM-DD`) |
| **Thawed Primer & Probe Aliquots (In-Use)** | `2 °C to 8 °C`, stored in the dark; **do not refreeze** | Up to **3 weeks** after thawing |
| **Reconstituted SC2PC Aliquots** | `≤ −70 °C` | `[PLACEHOLDER: Define validated post-rehydration shelf life per ISO 18113-2 7.9]` |
| **Combined FluSC2PC** | Cold block (`2 °C to 8 °C`) | Prepare fresh per extraction batch; single-run use |

- **Indications of Instability or Deterioration:** Failed positive control (`Combined FluSC2PC` Ct ≥ 40.00 for viral targets or ≥ 35.00 for RP), visible precipitate or turbidity in aqueous reagents, or compromised/unsealed vials. Discard compromised reagents immediately.

## 6. Instruments

This assay is validated exclusively on the **Applied Biosystems™ 7500 Fast Dx Real-Time PCR Instrument** running **SDS Software v1.4.1** in `Standard 7500` run mode (25 µL reaction volume; ~90 min runtime).

- **Installation, Calibration, Operation, Hazards, & Maintenance:** Follow the Applied Biosystems™ 7500 Fast Dx User Manual for electrical safety (`IEC 61010`), optical filter calibration, preventive maintenance, and troubleshooting. Configure assay-specific optical detectors (`InfA`, `InfB`, `SC2`, `RP`; Quencher: `none`) and thermal cycling profiles per Section 8.3 (refer to CDC `LB-122 Rev 06` Appendices A and B for optimal vs. alternative filter calibration setups).
- **Software & Cybersecurity (`ISO 18113-3 7.2.2, 7.9`):** `[PLACEHOLDER: Reference instrument manufacturer cybersecurity documentation and LIS/network security controls for commercial deployment.]`

## 7. Specimen Collection and Preparation for Analysis

- **Acceptable Specimen Types:** Upper respiratory (nasopharyngeal, oropharyngeal, and nasal swabs; nasopharyngeal wash/aspirate; nasal aspirate) and lower respiratory (sputum, lower respiratory tract aspirates, bronchoalveolar lavage).
- **Collection Devices & Transport Media:** Collect swabs using **synthetic tips** (nylon or Dacron®) with aluminum or plastic shafts only. **Do not use calcium alginate swabs or wooden-shaft cotton swabs** (they inhibit PCR). Place swabs in Viral Transport Medium (VTM) or Universal Transport Medium (UTM).
- **Storage, Handling, and Shipping:** Follow current CDC clinical specimen guidelines and `CLSI MM13-A` for respiratory RNA stability. Ship potentially infectious specimens in accordance with **IATA UN 3373 Biological Substance, Category B** regulations. `[PLACEHOLDER: Insert exact validated specimen hold times at 2 °C–8 °C and ≤ −70 °C for commercial labeling per 21 CFR 809.10(b)(7)(iv).]`

## 8. Procedure, Calibration, and Quality Control

### 8.1 Materials Required but Not Provided

- **Enzyme Master Mix (choose one):** Applied Biosystems TaqPath™ 1-Step Multiplex Master Mix (No ROX) (`A28521`, `A28522`, `A28523`) **OR** Quantabio UltraPlex™ 1-Step ToughMix® (4X) (`95166-100`, `95166-500`, `95166-01K`).
- **Human Specimen Control (HSC):** CDC Cat. `# KT0189` (non-infectious beta-propiolactone–treated human cells in 0.01 M PBS, pH 7.2–7.4; 10 × 500 µL), **or** pre-verified pooled negative human respiratory specimens / cultured human cells (A549, HeLa, or 293) in PBS.
- **Qualified RNA Extraction Platforms (9 validated systems):** QIAGEN QIAamp® DSP Viral RNA Mini / QIAamp® Viral RNA Mini (manual or QIAcube®); QIAGEN EZ1® Advanced XL (EZ1 DSP Virus or EZ1 Virus Mini v2.0); QIAGEN QIAcube® HT (QIAamp 96 Virus HT); Roche MagNA Pure 96 (DNA & Viral NA Small Volume); Roche MagNA Pure Compact (NA Isolation Kit I); ThermoFisher KingFisher™ Flex (MagMAX™ Viral/Pathogen); bioMérieux NucliSENS® easyMAG®; Promega Maxwell® RSC 48 / CSC 48 (Maxwell® RSC Viral Total NA).
- **General Labware & Reagents:** MicroAmp™ Fast 8-tube strips (0.1 mL, `#4358293`) or Fast Optical 96-Well Plates (`#4346906`/`#4346907`/`#4366932`) with MicroAmp™ Optical 8-Cap Strips (`#4323032`, **do not use adhesive film**); nuclease-free water; 10 mM Tris (pH 7.4–8.2); 10% bleach; 70% ethanol; DNAZap™/RNase AWAY™; calibrated pipettes (1–1,000 µL) with aerosol-barrier tips; −20 °C and −70 °C freezers; 2–8 °C refrigerator; 96-well cold blocks.

### 8.2 Nucleic Acid Extraction

Extract clinical specimens, **HSC**, and **1:10 SIPC** together in every extraction batch using one of the nine validated platforms above following the manufacturer's protocol and CDC-validated input/elution volumes (e.g., QIAGEN EZ1 Advanced XL: 120 µL sample + 280 µL Buffer AVL with carrier RNA → 120 µL elution; QIAamp Viral RNA Mini: 100 µL or 140 µL input + 560 µL Buffer AVL → 100 µL or 140 µL elution; Maxwell RSC 48: 120 µL sample + 330 µL lysis buffer/proteinase K → 75 µL elution).

### 8.3 Master Mix Preparation, Plate Setup, and Thermal Cycling

Calculate total reactions `N` (samples + controls) with pipetting overage: **`N = n + 2`** for `n ≤ 48`, or **`N = n + 4`** for `n > 48`. Mix gently by pipetting up and down 5× (**do not vortex**) and spin **15 s at 2,000 × g**.

| Step | Reagent | Volume per Reaction | Total for `N` Reactions |
| :---: | :--- | :---: | :---: |
| 1 | Molecular-grade nuclease-free water | 7.75 µL | `N × 7.75 µL` |
| 2 | FluSC2 Combined Primer Mix | 3.00 µL | `N × 3.00 µL` |
| 3 | FluSC2 Combined Probe Mix | 3.00 µL | `N × 3.00 µL` |
| 4 | TaqPath™ 1-Step Multiplex **OR** UltraPlex™ 1-Step ToughMix® (4X) | 6.25 µL | `N × 6.25 µL` |
| — | **Master Mix Subtotal** | **20.00 µL** | **`N × 20.00 µL`** |
| 5 | Extracted RNA template (or NTC / HSC / Combined FluSC2PC) | 5.00 µL | — |
| — | **Final Reaction Volume** | **25.00 µL** | — |

1. **Dispense Master Mix:** Pipette **20 µL** master mix into all sample and control wells on a chilled 96-well plate or 8-tube strips.
2. **Add NTC First (Pre-PCR Area):** Pipette **5 µL** nuclease-free water into well `A12` and cap `A12` immediately.
3. **Add Clinical Samples & HSC (Extraction Area):** Pipette **5 µL** extracted specimen RNA into assigned wells (`A1` downward), changing tips after each well and capping each completed column. Pipette **5 µL** extracted **HSC** into `B12` (and `C12`–`D12` for additional extraction batches) and cap.
4. **Add Positive Control Last (Positive Control Area):** Pipette **5 µL** **Combined FluSC2PC** into `H12` (and `F12`–`G12` if multiple batches) and cap. Never label tube tops (label strip tabs only).
5. **Centrifuge & Load:** Spin strips **10–15 s** (or 96-well plates **30 s at 500 × g, 4 °C**), load into the ABI 7500 Fast Dx, save the run file, and start the thermal profile below (`Standard 7500` mode, 25 µL volume, fluorescence collection at Stage 3 Step 2):

| Stage | Step | Temperature | TaqPath™ Duration | UltraPlex™ Duration | Cycles |
| :---: | :--- | :---: | :---: | :---: | :---: |
| **1 (UNG / RT)** | Step 1 (UNG) | 25.0 °C | 2 min | 2 min | 1 |
| **1 (UNG / RT)** | Step 2 (RT) | 50.0 °C | 15 min | 15 min | 1 |
| **2 (Activation)** | Enzyme activation | 95.0 °C | **2 min** | **3 min** | 1 |
| **3 (PCR)** | Step 1 (Denature) | 95.0 °C | 15 s | 15 s | 45 |
| **3 (PCR)** | Step 2 (Anneal/Extend + Read) | 55.0 °C | 30 s | 30 s | 45 |

- **Stability of Final Reaction Material (`809.10(b)(8)(iv)`):** Keep assembled plates chilled (`2 °C to 8 °C`) and load immediately onto the cycler. `[PLACEHOLDER: Specify validated maximum pre-run hold time for assembled reactions.]`

### 8.4 Calibration and Metrological Traceability

This is a **qualitative** rRT-PCR assay; quantitative calibration curves are not applicable. Perform optical dye and filter calibrations on the Applied Biosystems 7500 Fast Dx per manufacturer schedules.

- **Metrological Traceability (`ISO 18113-2 7.5` / `ISO 17511`):** `[PLACEHOLDER: Document traceability of SC2PC/SIPC control material values to WHO International Standards or certified reference materials for commercial EU IVDR submission.]`

### 8.5 Quality Control

Evaluate all controls **before** interpreting patient specimens. Perform QC in compliance with `42 CFR 493.1200` and laboratory accreditation rules, and verify each new kit lot prior to clinical testing.

| Control | Role | InfA | InfB | SC2 | RP | Expected Ct Acceptance Criteria |
| :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| **Combined FluSC2PC** | Extraction + RT-PCR positive control | `+` | `+` | `+` | `+` | `< 40.00` (InfA, InfB, SC2) and `< 35.00` (RP) |
| **HSC** | Extraction integrity & cross-contamination | `−` | `−` | `−` | `+` | `< 35.00` (RP); no viral amplification |
| **NTC** | Reagent / environmental contamination | `−` | `−` | `−` | `−` | `≥ 40.00` (InfA, InfB, SC2) and `≥ 35.00` (RP) |

- **QC Failure Actions:** If **NTC** amplifies, invalidate the entire run and repeat with strict decontamination. If **Combined FluSC2PC** fails for InfA/InfB/RP while SC2 is positive, repeat extraction and RT-PCR for that batch. If **Combined FluSC2PC** is positive only for RP, repeat RT-PCR with fresh enzyme (and re-extract if failure persists).

## 9. Results

### 9.1 Analysis Settings

In SDS v1.4.1, open the **Amplification Plot** in **log view** (`Delta Rn vs. Cycle`), select **Manual Ct** (do not alter Manual Baseline defaults), and analyze **each detector individually** (`InfA_m`, `InfB_y`, `SC2_t`, `RP_m`). Drag the threshold line into the exponential phase above background, click **Analyze**, and view Ct values in the **Report** tab. *(Qualitative assay: no quantitative unknown-value calculation formula applies.)*

### 9.2 Clinical Specimen Interpretation Guide

Interpret clinical specimens only after all run controls pass. A target is **Positive (`+`)** when its curve crosses the threshold at **`< 40.00 Ct`** (viral targets) or **`< 35.00 Ct`** (RP).

| InfA | InfB | SC2 | RP | Interpretation | Report | Required Action |
| :---: | :---: | :---: | :---: | :--- | :--- | :--- |
| `+` | `−` | `−` | `+` or `−` | Influenza A RNA detected | Positive for Influenza A | Report to ordering provider |
| `−` | `+` | `−` | `+` or `−` | Influenza B RNA detected | Positive for Influenza B | Report to ordering provider |
| `−` | `−` | `+` | `+` or `−` | SARS-CoV-2 RNA detected | Positive for COVID-19 | Report to ordering provider & public health |
| `−` | `+` | `+` | `+` or `−` | Influenza B & SC2 RNA detected | Positive for Influenza B and COVID-19 | Report to ordering provider & public health |
| `+` | `+` | `−` | `+` or `−` | Influenza A & B RNA detected | Positive for Influenza A and Influenza B | Report to ordering provider |
| `+` | `−` | `+` | `+` or `−` | Influenza A & SC2 RNA detected | Positive for Influenza A and COVID-19 | Report to ordering provider & public health |
| `+` | `+` | `+` | `+` or `−` | InfA, InfB & SC2 RNA detected | Positive for Influenza A, B, and COVID-19 | Report to ordering provider & public health |
| `−` | `−` | `−` | `+ (< 35 Ct)` | Viral RNA not detected | Negative | Report; consider testing for other respiratory viruses |
| `−` | `−` | `−` | `− (≥ 35 Ct)` | Invalid result | Invalid | Repeat RT-PCR and/or re-extract; if still invalid, request a new specimen |

## 10. Limitations of the Procedure

- **Trained Personnel Only:** Analysts must demonstrate proficiency in rRT-PCR and result interpretation before reporting clinical results.
- **Viral Mutations:** Mutations within primer or probe binding regions of SARS-CoV-2, influenza A, or influenza B may reduce sensitivity or cause false-negative results.
- **Unassessed Interferents:** Endogenous/exogenous PCR inhibitors can cause false negatives; **a formal interference study evaluating common cold medications was not performed** in `LB-122 Rev 06` (`[PLACEHOLDER: Complete commercial exogenous/endogenous interferent panel per CLSI EP07]`).
- **Specimen Timing & Negative Results:** Optimal specimen types and peak viral shedding windows for SARS-CoV-2 are not fully established. Consider retesting or collecting additional specimens when clinical presentation or exposure history strongly suggests infection despite negative results.
- **No Unvalidated Modifications:** Using unauthorized extraction kits, master mixes, or PCR platforms invalidates validated assay performance.

## 11. Expected Values (Biological Reference Intervals)

In an uninfected biological reference population, expected results for all three viral targets (`InfA`, `InfB`, `SC2`) are **Not Detected (`≥ 40.00 Ct`)**, while the endogenous human internal control (`RP`) is **Detected (`< 35.00 Ct`)** in adequately collected human respiratory specimens. Prevalence of positive results varies by geographic region, seasonal respiratory virus circulation, and patient clinical presentation.

## 12. Specific Performance Characteristics

### 12.1 Analytical Performance Characteristics

- **Limit of Detection (LoD Confirmation — 20/20 or ≥ 19/20 replicates positive, QIAGEN EZ1 Advanced XL):**

| Viral Target | TaqPath™ 1-Step Multiplex LoD (ID₅₀/rxn) | UltraPlex™ 1-Step ToughMix® LoD (ID₅₀/rxn) |
| :--- | :---: | :---: |
| **Influenza A (`InfA`)** | `5.05 × 10⁻¹` | `5.05 × 10⁻¹` |
| **Influenza B (`InfB`)** | `7.98 × 10⁻¹` | `7.98 × 10⁻¹` |
| **SARS-CoV-2 (`SC2`)** | `1.01 × 10⁻²` | `5.06 × 10⁻²` |

- **FDA SARS-CoV-2 Reference Panel (NP Swab, QIAGEN EZ1 Advanced XL):** Confirmed LoD = **`5.7 × 10³ NDU/mL`**; MERS-CoV cross-reactivity = **Not Detected**.
- **Inclusivity:** Wet-tested across 13 influenza A strains, 2 influenza B lineages, and SARS-CoV-2 in triplicate; *in silico* GISAID analysis (831,910 global and 295,775 US SARS-CoV-2 sequences within 3 months of June 6, 2021) showed single-nucleotide mismatch frequencies ≤ 0.72% globally (≤ 0.83% US).
- **Analytical Specificity (Exclusivity):** Tested against 14 high-titer non-influenza respiratory viruses (adenovirus types 1 and 7a, parainfluenza 1–3, RSV, rhinovirus A, enterovirus, HSV, VZV, EBV, measles, mumps, CMV) plus MERS-CoV; no cross-reactivity observed below the 40.00 Ct cutoff (VZV yielded 40.45 Ct on InfA, classified negative).
- **Co-Infection Sensitivity:** Serial dilution of each target against high-titer background (Ct 21–23) of the other two viruses (`A/Illinois/20/2018`, `B/Colorado/06/2017`, `2019-nCoV/USA-WA1/2020`) confirmed concurrent detection across both master mixes.
- **Extraction Platform & Alternate Manufacturer Bridging:** Analytical LoD bridging confirmed comparable performance across all 9 qualified extraction platforms and between `Flu SC2PP-EUA` and `Flu SC2PPB-EUA`.
- **Precision / Repeatability & Reproducibility:** `[PLACEHOLDER: Add multi-day, multi-operator, multi-lot precision study per CLSI EP05/EP12 for commercial submission.]`

### 12.2 Clinical Performance Characteristics

- **Primary Clinical Evaluation (QIAGEN EZ1 Advanced XL, TaqPath™ & UltraPlex™):** Evaluated residual upper and lower respiratory specimens (33 SARS-CoV-2 positive, 30 influenza A positive, 30 influenza B positive, and 11 triple-negative specimens) against FDA-cleared/authorized CDC comparator panels, achieving **100% overall percent agreement** across all targets and specimen types (18/18 NP, 1/1 OP, 7/7 oral, 3/3 sputum, 1/1 NP/oral, 3/3 Th/NP for SARS-CoV-2).
- **Retrospective Extraction Platform Clinical Equivalency (28 specimens per platform: 7 InfA+, 7 InfB+, 7 SC2+, 7 negative):**

| Extraction Platform | Target | Positive % Agreement (95% CI) | Negative % Agreement (95% CI) |
| :--- | :--- | :---: | :---: |
| **QIAGEN QIAcube HT** | SARS-CoV-2, InfA, InfB | 100.0% (64.6–100.0%) | 100.0% (84.5–100.0%) |
| **ThermoFisher KingFisher Flex** | SARS-CoV-2, InfA, InfB | 100.0% (64.6–100.0%) | 100.0% (84.5–100.0%) |
| **Promega Maxwell® RSC 48** | SARS-CoV-2, InfB | 100.0% (64.6–100.0%) | 100.0% (84.5–100.0%) |
| **Promega Maxwell® RSC 48** | Influenza A | 100.0% (64.6–100.0%) | 95.2% (77.3–99.1%)* |

*\*One banked negative specimen initially tested positive for Influenza A on Maxwell® RSC 48 and tested negative upon repeat testing.*

### 12.3 Measuring Interval

Qualitative assay (`Detected` vs. `Not Detected` based on `< 40.00 Ct` viral cutoff and `< 35.00 Ct` RP cutoff). Quantitative measuring interval does not apply.

## 13. Bibliography

1. Centers for Disease Control and Prevention. *CDC Influenza SARS-CoV-2 (Flu SC2) Multiplex Assay Instructions for Use*, `LB-122 Rev 06`, Effective August 6, 2024.
2. Centers for Disease Control and Prevention. *Biosafety in Microbiological and Biomedical Laboratories (BMBL)*, current edition.
3. Clinical and Laboratory Standards Institute (CLSI). *Collection, Transport, Preparation, and Storage of Specimens for Molecular Methods*, `MM13-A`.
4. Centers for Disease Control and Prevention. *Interim Guidelines for Collecting and Handling of Clinical Specimens for COVID-19 Testing* (`cdc.gov/covid/hcp/clinical-care/clinical-specimen-guidelines.html`).

## 14. Symbols Glossary, Manufacturer, and Technical Assistance

### 14.1 Symbols Glossary (`21 CFR 809.10(g)(3)(ii)` & `ISO 15223-1:2021`)

| Symbol | SDO Standard Designation & Title | Symbol Title & Ref. No. | Explanatory Text |
| :--- | :--- | :--- | :--- |
| `IVD` | ISO 15223-1:2021 — Symbols for medical device labelling | In vitro diagnostic medical device (`5.5.1`) | Indicates a medical device intended to be used as an in vitro diagnostic medical device |
| `REF` | ISO 15223-1:2021 — Symbols for medical device labelling | Catalogue number (`5.1.6`) | Indicates the manufacturer's catalogue number so that the medical device can be identified |
| `LOT` | ISO 15223-1:2021 — Symbols for medical device labelling | Batch code (`5.1.5`) | Indicates the manufacturer's batch code so that the batch or lot can be identified |
| `Rx only` | 21 CFR 809.10(g)(1)(iv) — FDA Prescription Device Symbol | Prescription Use Only | Caution: Federal law restricts this device to sale by or on the order of a licensed healthcare practitioner |
| `Σ` | ISO 15223-1:2021 — Symbols for medical device labelling | Contains sufficient for `<n>` tests (`5.5.5`) | Indicates the total number of IVD tests that can be performed with the medical device |
| `🌡️` | ISO 15223-1:2021 — Symbols for medical device labelling | Temperature limit (`5.3.7`) / Upper limit of temperature (`5.3.6`) | Indicates the temperature limits to which the medical device can be safely exposed |
| `☀️` | ISO 15223-1:2021 — Symbols for medical device labelling | Keep away from sunlight (`5.3.2`) | Indicates a medical device that needs protection from light sources |
| `UDI` | ISO 15223-1:2021 — Symbols for medical device labelling | Unique device identifier (`5.7.10`) | Indicates a carrier that contains Unique Device Identifier information |

### 14.2 Manufacturer, Authorised Representative, and Support

- **Legal Manufacturer:** Centers for Disease Control and Prevention, Influenza Division, 1600 Clifton Rd NE, Atlanta, GA 30329-4027, USA
- **Ordering (International Reagent Resource):** `InternationalReagentResource.org` | `contact@internationalreagentresource.org`
- **Technical Support:** `CDCSARS2FluAB@cdc.gov` (Subject: `"Flu SC2 Multiplex"`) | Emergency Operations Center (EOC): `+1-770-488-7100`
- **Authorised Representative (`EC REP`):** `[PLACEHOLDER: Insert EU Authorised Representative legal name and address for CE-IVDR commercialization]`
- **EU Serious Incident Reporting (IVDR):** Any serious incident that has occurred in relation to the device shall be reported to the manufacturer and the competent authority of the Member State in which the user and/or patient is established.

## 15. Document Control and Date of Issuance of Last Revision

- **Document ID:** `LB-122` (Portfolio Global Core Modernization) | **Version:** `Rev 06-Global-1.0` | **Date of Last Revision:** `2026-12-16` *(Source CDC Effective Date: `2024-08-06`)*

| Revision | Effective Date | Summary of Changes |
| :---: | :---: | :--- |
| `00`–`05` | `2020-07-02` to `2024-07-16` | Initial CDC EUA release; FDA Reference Panel, extraction platforms, alternate primer/probe kit, *in silico* update, and VTM/UTM collection updates |
| `06` | `2024-08-06` | Updated Specimen Referral email address to match FDA EUA authorization |
| `06-Global-1.0` | `2026-12-16` | Portfolio modernization: streamlined 78-page EUA PDF into strict `21 CFR 809.10(b)` + `ISO 18113-2:2022` Global Core IFU format; converted passive prose to active voice; flagged commercial-only gaps with `[PLACEHOLDER]` tags |
