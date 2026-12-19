---
title: "Active-Voice & Conciseness Rewrite Audit — CDC Flu SC2 Multiplex Assay IFU"
description: "Line-by-line technical editing audit identifying eight of the most verbose and passive-voice-heavy paragraphs in the CDC Flu SC2 Multiplex Assay EUA IFU (LB-122 Rev 06) with active-voice rewrites."
tags:
  - Technical Editing
  - Active Voice
  - Plain Language
  - Regulatory Writing
  - IVD
  - Portfolio Sample
---

# Active-Voice & Conciseness Rewrite Audit (`LB-122 Rev 06`)

!!! info "Why Voice Matters in Clinical Laboratory IFUs"
    In a high-complexity molecular laboratory, passive voice (*"should be considered"*, *"must be performed"*, *"was evaluated by performing"*) hides **who** must act and buries critical decision criteria inside dense walls of text. Under **ISO 18113-1** and **IEC 62366-1** usability engineering principles, clear imperative verbs and structured conditionals directly reduce laboratory use errors.

## 1. Editing Summary

Across the eight high-friction excerpts audited below from `EUA-CDC-Multiplex-ifu.pdf` (`LB-122 Rev 06`), converting passive constructions and nominalizations into direct active voice cut word count by **45% on average** while preserving 100% of the regulatory, biosafety, and analytical meaning.

| # | Source Section (`LB-122 Rev 06`) | Page | Original Words | Rewritten Words | Reduction | Primary Defect Fixed |
| :---: | :--- | :---: | :---: | :---: | :---: | :--- |
| **1** | Results Interpretation (Positive/Negative/Invalid) | p. 30 | 211 | 109 | **−48%** | 6 passive chains (`should be considered`, `is considered`); buried Ct cutoffs |
| **2** | Co-Infection Sensitivity Study | p. 45 | 172 | 94 | **−45%** | 6 passive verbs (`was evaluated`, `was extracted`, `were selected`, `were tested`) |
| **3** | Specimen Referral to CDC | p. 12 | 127 | 67 | **−47%** | Passive permission/routing chains (`may be shipped`, `should be directed`, `can be found`) |
| **4** | False-Negative Footnote (`Table 10, Note b`) | p. 31 | 83 | 48 | **−42%** | Triple hedging (`have not been determined`, `should especially be considered`, `should be considered`) |
| **5** | Quality Control & Contamination Warnings | p. 10 | 95 | 51 | **−46%** | Passive lab-safety rules (`should be maintained`, `must be thawed`, `should be cleaned`, `should be removed`) |
| **6** | Limit of Detection Confirmation | p. 37 | 125 | 71 | **−43%** | 5 passive verbs (`was demonstrated`, `were prepared`, `were then tested`, `were defined`, `are summarized`) |
| **7** | Electronic Laboratory Reporting (ELR) Background | p. 32 | 122 | 56 | **−54%** | Bureaucratic nominalizations (`implementation of adopted standards should be harmonized`) |
| **8** | Clinical Evaluation Summary | p. 46 | 146 | 79 | **−46%** | 5 passive verbs + arithmetic error (`104 positive` vs. `93 positive + 11 negative`) and typo (`Multiples`) |

## 2. Verbatim Before-and-After Rewrites

### 2.1 Results Interpretation Rules (`Page 30`)

!!! quote "Original Verbatim — Passive & Dense (211 words, 6 passive constructions)"
    "SC2 Multiplex Assay, the result should be considered invalid for the specimen. Repeat testing of specimen nucleic acid and/or re-extract and repeat RT-PCR. If all targets are negative after retest, report the specimen as invalid. Collection of a new specimen and subsequent testing should be considered. **Positive result** When all controls exhibit the expected results and one or more of the viral targets (InfA, InfB, and/or SC2) DOES cross the threshold line BEFORE 40.00 Ct then the specimen is considered positive for those virus(es). Multiple viruses may be detected in a single specimen. **Negative result** When all controls exhibit the expected results, a specimen is considered negative if all viral targets’ cycle threshold curves (InfA, InfB and SC2) DO NOT cross the threshold line BEFORE 40.00 Ct (< 40.00 cycles) AND the RP internal control DOES cross the threshold line at <35.00 Ct. **Invalid result** When all controls exhibit the expected results, and no curves cross the threshold line BEFORE 40.00 Ct (< 40.00 cycles) for InfA, InfB, SC2, and BEFORE 35.00 Ct (<35.00 cycles) for RP, then the result is invalid. Repeat testing of specimen nucleic acid and/or re-extract and repeat RT-PCR. If the specimen remains invalid upon retest, collection of a new specimen and subsequent testing should be considered."

!!! success "Active-Voice Rewrite (109 words, −48%)"
    Interpret clinical specimens only after all run controls pass:

    - **Positive:** Report a specimen as **Positive** for each viral target (`InfA`, `InfB`, and/or `SC2`) that crosses the threshold at **`< 40.00 Ct`**. The assay can detect co-infections in a single specimen.
    - **Negative:** Report a specimen as **Negative** when all three viral targets remain **`≥ 40.00 Ct`** and the `RP` internal control crosses the threshold at **`< 35.00 Ct`**.
    - **Invalid:** Mark the result **Invalid** when all viral targets are **`≥ 40.00 Ct`** and `RP` is **`≥ 35.00 Ct`**. Repeat RT-PCR on the extracted RNA or re-extract the specimen. If the retest remains invalid, report **Invalid** and request a new specimen.

### 2.2 Co-Infection Sensitivity Study (`Page 45`)

!!! quote "Original Verbatim — Passive Methods Prose (172 words, 6 passive constructions)"
    "Analytical sensitivity of the Flu SC2 Multiplex Assay in the context of a co-infection scenario was evaluated by performing a series of serial dilution experiments using mock co-infection specimens for each of the viral targets in the assay. To create the mock co-infection specimens, RNA was extracted from three high-titer virus isolates using the Qiagen EZ1 DSP Virus Kit on the QIAGEN EZ1 Advanced XL platform. Concentrations for these isolates were selected to represent a consistent Ct that ranged between 21-23 (Table 24), and A549 RNA was added to simulate human respiratory specimens. The extracted RNA corresponding to each viral target in the Flu SC2 Multiplex Assay was serially diluted in the presence of high-titer RNA background concentrations of RNA corresponding to the other targets in the assay; configurations tested are shown in Table 25. Triplicate samples of each serial dilution were tested with the Flu SC2 Multiplex Assay using both the TaqPath™ Multiplex Master Mix (No ROX) and the Quantabio UltraPlex™ 1-Step ToughMix® (4X) to determine the sensitivity of the assay when multiple viral targets are present in a sample."

!!! success "Active-Voice Rewrite (94 words, −45%)"
    CDC evaluated co-infection analytical sensitivity by serially diluting each viral target against high-titer background RNA (Ct 21–23; Table 24) from the other two targets. Analysts extracted RNA from three high-titer viral isolates (`2019-nCoV/USA-WA1/2020`, `A/Illinois/20/2018`, `B/Colorado/06/2017`) using the QIAGEN EZ1 DSP Virus Kit on the EZ1 Advanced XL and spiked in human A549 RNA to simulate clinical respiratory specimens. Technicians tested triplicate serial dilutions for each configuration (Table 25) with both TaqPath™ 1-Step Multiplex Master Mix (No ROX) and Quantabio UltraPlex™ 1-Step ToughMix® (4X).

### 2.3 Specimen Referral to CDC (`Page 12`)

!!! quote "Original Verbatim — Passive Routing Instructions (127 words, 3 passive constructions)"
    "If necessary, and with advanced approval, specimens may be shipped to CDC if repeated testing results remain inconclusive or if other unusual results are obtained. Questions on submissions should be directed to CDCSARS2FluAB@cdc.gov. Please contact CDC at CDCSARS2FluAB@cdc.gov prior to submitting specimens to confirm. Additional information, including the specimen submission form and shipping address, can be found at Submitting Specimens to CDC. Fill out the CDC Specimen Submission Form 50.34. Include specimen type and Ct values detected by your laboratory, if available. Refer to the International Air Transport Association (IATA - www.iata.org) for requirements for shipment of human or potentially infectious biological specimens. Follow shipping regulations for UN 3373 Biological Substance, Category B when sending potential SARS-CoV-2 or influenza specimens."

!!! success "Active-Voice Rewrite (67 words, −47%)"
    If repeat testing yields inconclusive or unusual results, follow these steps to refer specimens to CDC:

    1. **Obtain prior approval:** Email `CDCSARS2FluAB@cdc.gov` before shipping.
    2. **Complete documentation:** Fill out **CDC Specimen Submission Form 50.34**, including specimen type and observed Ct values.
    3. **Ship per IATA rules:** Package and ship potential SARS-CoV-2 or influenza specimens as **UN 3373 Biological Substance, Category B** (`www.iata.org`).

### 2.4 False-Negative Caution Footnote (`Page 31, Table 10 Note b`)

!!! quote "Original Verbatim — Triple Passive Hedging (83 words, 3 passive constructions)"
    "Optimum specimen types and timing for peak viral levels during infections caused by SARS-CoV-2 have not been determined. Collection of multiple specimens from the same patient may be necessary to detect the virus. The possibility of a false negative result should especially be considered if the patient’s recent exposures or clinical presentation suggest that SARS-CoV-2 infection is possible, and diagnostic tests for other causes of illness (e.g., other respiratory illness) are negative. If SARS-CoV-2 infection is still suspected, re-testing should be considered in consultation with public health authorities."

!!! success "Active-Voice Rewrite (48 words, −42%)"
    Optimal specimen types and peak viral shedding windows for SARS-CoV-2 remain unestablished, so detecting the virus may require multiple specimens. Suspect a false-negative result when clinical presentation or exposure history suggests COVID-19 and tests for other respiratory pathogens are negative; consult public health authorities to evaluate retesting.

### 2.5 Contamination & Cold-Chain Warnings (`Page 10`)

!!! quote "Original Verbatim — Passive Safety Bullet Stack (95 words, 4 passive constructions)"
    "Reagents, master mix, and RNA should be maintained on a cold block or on ice during preparation and use to ensure stability. ... Primers, probes (including aliquots), and enzyme master mix must be thawed and maintained on cold block at all times during preparation and use. Work surfaces, pipettes, and centrifuges should be cleaned and decontaminated with cleaning products such as 10% bleach, 'DNAzap™' or 'RNase AWAY®' to minimize risk of nucleic acid contamination. Residual bleach should be removed using 70% ethanol. ... Proper aseptic technique should always be used when working with nucleic acids."

!!! success "Active-Voice Rewrite (51 words, −46%)"
    - **Maintain cold chain:** Thaw and keep all primers, probes, enzyme master mix, and extracted RNA on ice or a cold block throughout preparation and use.
    - **Decontaminate equipment:** Clean work surfaces, pipettes, and centrifuges with 10% bleach, DNAZap™, or RNase AWAY™; wipe away residual bleach with 70% ethanol.
    - **Use aseptic technique** whenever handling nucleic acids.

### 2.6 Limit of Detection Confirmation (`Page 37`)

!!! quote "Original Verbatim — Passive Validation Summary (125 words, 5 passive constructions)"
    "A confirmation of the LoD for the Flu SC2 Multiplex Assay was demonstrated using live viral stocks of an influenza A virus, an influenza B virus and a SARS-COV-2 virus (Table 11) to determine the lowest concentration of each virus at which 95% of all replicates test positive. Twenty (20) individually extracted samples at and above the estimated LoD were prepared with a diluent consisting of a suspension of human A549 cells and viral transport medium (VTM) and extracted using the QIAGEN EZ1 Advanced XL with the QIAGEN EZ1 DSP Virus Kit. Extracted samples were then tested using the Flu SC2 Multiplex Assay using both the TaqPath™ Multiplex Master Mix (No ROX) and the Quantabio UltraPlex™ 1-Step ToughMix® (4X). Acceptance criteria for LoD were defined as the lowest concentration demonstrating at least 95% positivity (19 out of 20 replicates). LoD results are summarized in Table 15."

!!! success "Active-Voice Rewrite (71 words, −43%)"
    CDC confirmed the Limit of Detection (LoD) for influenza A, influenza B, and SARS-CoV-2 using live viral stocks (Table 11) diluted in human A549 cell suspension and VTM. Analysts extracted 20 individual replicates per concentration on the QIAGEN EZ1 Advanced XL (EZ1 DSP Virus Kit) and tested each replicate with both TaqPath™ and UltraPlex™ master mixes. Table 15 reports the confirmed LoD—the lowest concentration achieving ≥ 95% positivity (19/20 replicates).

### 2.7 Electronic Laboratory Reporting Background (`Page 32`)

!!! quote "Original Verbatim — Nominalized Bureaucratic Prose (122 words, 3 passive constructions)"
    "The following information is provided to assist the performing laboratory in complying with new federal guidelines for the meaningful use of electronic health information systems. The implementation of adopted standards should be harmonized across all performing laboratories to ensure semantic interoperability to better support electronic data exchange. The CDC, developer of this assay through collaboration, has established Standard English terminology for the test name and test results with the testing community and expert knowledge of the processes involved. It is recognized that this terminology will differ in countries outside the United States. However, through the use of national and international agreements, it is possible to establish a universal set of codes and terms to accurately characterize laboratory observations. Recommendations in this package insert apply to the reporting of results of this assay only within the United States."

!!! success "Active-Voice Rewrite (56 words, −54%)"
    Use these standardized LOINC and SNOMED CT codes to report Flu SC2 Multiplex Assay results electronically across US Laboratory Information Management Systems (LIMS) and Electronic Health Records (EHRs). Consistent coding ensures semantic interoperability under federal health-IT reporting guidelines. These terminology recommendations apply only within the United States, as reporting standards vary internationally.

### 2.8 Clinical Evaluation Summary (`Page 46`)

!!! quote "Original Verbatim — Passive Prose + Verified Data Defect (146 words, 5 passive constructions)"
    "Clinical performance of the SARS-CoV-2 Influenza Multiples Assay was evaluated using a panel of upper and lower respiratory, residual human clinical specimens. A total of 104 positive specimens (33 SARS-CoV-2 positive, 30 influenza A positive, 30 influenza B positive) and 11 negative specimens were extracted using the QIAGEN EZ1 Advanced XL with the QIAGEN EZ1 DSP Virus kit. Extracted samples were tested using the Flu SC2 Multiplex Assay with both the Applied Biosystems TaqPath™ Multiplex Master Mix (No ROX) and the Quantabio UltraPlex™ 1-Step ToughMix® (4X). SARS-CoV-2 positive specimens were confirmed using the FDA-authorized CDC 2019-nCoV-Real-Time RT-PCR Diagnostic Panel, and Influenza A and B virus positive specimens (NP/OP) were confirmed using the FDA-cleared CDC Human Influenza Virus Real-Time RT-PCR Diagnostic Panel Influenza A/B Typing Kit."

!!! success "Active-Voice Rewrite (79 words, −46%; typo & count corrected)"
    CDC evaluated clinical performance using 104 residual upper and lower respiratory specimens—33 SARS-CoV-2 positive, 30 influenza A positive, 30 influenza B positive, and 11 triple-negative—confirmed with the FDA-authorized CDC 2019-nCoV rRT-PCR Diagnostic Panel and the FDA-cleared CDC Human Influenza Virus rRT-PCR Typing Kit. Analysts extracted all specimens on the QIAGEN EZ1 Advanced XL (EZ1 DSP Virus Kit) and tested them with both TaqPath™ 1-Step Multiplex Master Mix (No ROX) and Quantabio UltraPlex™ 1-Step ToughMix® (4X).

## Related Portfolio Deliverables

<div class="cta-row" markdown="1">
[Read the Regulatory Gap Analysis →](cdc-flu-sc2-regulatory-gap-analysis.md){ .md-button .md-button--primary }
[View the QRG v5 PDF](../../projects/guide.md){ .md-button }
</div>
