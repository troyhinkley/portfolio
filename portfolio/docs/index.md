---
title: Molecular biologist · Scientific technical writer
hide: [navigation, toc]
---
<section class="hero-pub">
  <div>
    <h1 class="hero-pub__title">Troy Hinkley, PhD</h1>
    <p class="hero-pub__lead">
      <strong>Molecular biologist and scientific technical writer</strong> with 10+ years of laboratory experience encompassing RNA vaccines, novel phage diagnostics, and antibody discovery.
    </p>
    <div class="hero-pub__links">
      <a href="assets/pdf/troy-hinkley-resume.pdf" target="_blank" rel="noopener" class="hero-pub__cta">Resume</a>
      <a href="/publications/" class="hero-pub__cta">Publications</a>
      <a href="https://www.linkedin.com/in/troy-hinkley" target="_blank" rel="noopener" class="hero-pub__cta">LinkedIn</a>
      <a href="https://github.com/troyhinkley" target="_blank" rel="noopener" class="hero-pub__cta">GitHub</a>
      <a href="https://scholar.google.com/citations?user=6QzlYFQAAAAJ" target="_blank" rel="noopener" class="hero-pub__cta">Google Scholar</a>
      <a href="mailto:troy.hinkley@gmail.com" class="hero-pub__cta">Contact</a>
    </div>
  </div>
  <aside class="hero-pub__card" aria-label="Highlights">
    <div class="hero-pub__stats">
      <a href="/publications/" class="hero-pub__tile">
        <span class="hero-pub__num">27</span>
        <span class="hero-pub__lbl">Peer-reviewed publications</span>
      </a>
      <a href="https://scholar.google.com/citations?user=6QzlYFQAAAAJ" target="_blank" rel="noopener" class="hero-pub__tile">
        <span class="hero-pub__num">747</span>
        <span class="hero-pub__lbl">Citations (h-index 16)</span>
      </a>
      <div class="hero-pub__tile hero-pub__tile--wide">
        <span class="hero-pub__num">Docs-as-code portfolio</span>
        <span class="hero-pub__lbl">Material for MkDocs · Typst · Pandoc · Markdown · GitHub</span>
      </div>
    </div>
  </aside>
</section>

<p class="qrg-source-note">Independent two-page distillation of the 78-page CDC Influenza SARS-CoV-2 Multiplex Assay IFU (<code>LB-122 Rev 06</code>, Eff. Aug. 6, 2024) · <a href="https://www.fda.gov/media/139743/download" target="_blank" rel="noopener">View source PDF ↗</a></p>

<div class="qrg-spread">
  <figure class="pdf-card">
    <a class="pdf-card-thumb" href="assets/pdf/CDC-Flu-SC2-QRG-v5.pdf" target="_blank" rel="noopener" aria-label="Open full-sized CDC Flu SC2 Quick Reference Guide PDF in a new window">
      <img src="assets/images/qrg-page-1.webp" width="1584" height="1224" alt="Page 1 of the CDC Flu SC2 Quick Reference Guide: reagent setup, master mix table, and 96-well plate map">
    </a>
  </figure>
  <figure class="pdf-card">
    <a class="pdf-card-thumb" href="assets/pdf/CDC-Flu-SC2-QRG-v5.pdf" target="_blank" rel="noopener" aria-label="Open full-sized CDC Flu SC2 Quick Reference Guide PDF in a new window">
      <img src="assets/images/qrg-page-2.webp" width="1584" height="1224" alt="Page 2 of the CDC Flu SC2 Quick Reference Guide: thermal cycling, control rules, and result interpretation">
    </a>
  </figure>
</div>

## Selected before-and-after edits (`LB-122 Rev 06`) { #ifu-edits }

I performed a full active-voice and readability audit of the 78-page CDC Influenza SARS-CoV-2 Multiplex Assay IFU (`LB-122 Rev 06`).

Here are some excerpts:

#### Specimen Referral to CDC (`Page 12`)

<div class="rewrite-pair" markdown="1">
!!! quote "Original Verbatim: Passive Routing Instructions (127 words)"
    "If necessary, and with advanced approval, specimens may be shipped to CDC if repeated testing results remain inconclusive or if other unusual results are obtained. Questions on submissions should be directed to CDCSARS2FluAB@cdc.gov. Please contact CDC at CDCSARS2FluAB@cdc.gov prior to submitting specimens to confirm. Additional information, including the specimen submission form and shipping address, can be found at Submitting Specimens to CDC. Fill out the CDC Specimen Submission Form 50.34. Include specimen type and Ct values detected by your laboratory, if available. Refer to the International Air Transport Association (IATA - www.iata.org) for requirements for shipment of human or potentially infectious biological specimens. Follow shipping regulations for UN 3373 Biological Substance, Category B when sending potential SARS-CoV-2 or influenza specimens."

!!! success "Active-Voice Rewrite (67 words, 47% reduction)"
    If repeat testing yields inconclusive or unusual results, follow these steps to refer specimens to CDC:

    1. **Obtain prior approval:** Email `CDCSARS2FluAB@cdc.gov` before shipping.
    2. **Complete documentation:** Fill out **CDC Specimen Submission Form 50.34**, including specimen type and observed Ct values.
    3. **Ship per IATA rules:** Package and ship potential SARS-CoV-2 or influenza specimens as **UN 3373 Biological Substance, Category B** (`www.iata.org`).
</div>


#### Results Interpretation Rules (`Page 30`)

<div class="rewrite-pair" markdown="1">
!!! quote "Original Verbatim: Passive & Dense (206 words)"
    "[...] the result should be considered invalid for the specimen. Repeat testing of specimen nucleic acid and/or re-extract and repeat RT-PCR. If all targets are negative after retest, report the specimen as invalid. Collection of a new specimen and subsequent testing should be considered. **Positive result** When all controls exhibit the expected results and one or more of the viral targets (InfA, InfB, and/or SC2) DOES cross the threshold line BEFORE 40.00 Ct then the specimen is considered positive for those virus(es). Multiple viruses may be detected in a single specimen. **Negative result** When all controls exhibit the expected results, a specimen is considered negative if all viral targets’ cycle threshold curves (InfA, InfB and SC2) DO NOT cross the threshold line BEFORE 40.00 Ct (< 40.00 cycles) AND the RP internal control DOES cross the threshold line at <35.00 Ct. **Invalid result** When all controls exhibit the expected results, and no curves cross the threshold line BEFORE 40.00 Ct (< 40.00 cycles) for InfA, InfB, SC2, and BEFORE 35.00 Ct (<35.00 cycles) for RP, then the result is invalid. Repeat testing of specimen nucleic acid and/or re-extract and repeat RT-PCR. If the specimen remains invalid upon retest, collection of a new specimen and subsequent testing should be considered."

!!! success "Active-Voice Rewrite (109 words, 47% reduction)"
    Interpret clinical specimens only after all run controls pass:

    - **Positive:** Report a specimen as **Positive** for each viral target (`InfA`, `InfB`, and/or `SC2`) that crosses the threshold at **`< 40.00 Ct`**. The assay can detect co-infections in a single specimen.
    - **Negative:** Report a specimen as **Negative** when all three viral targets remain **`≥ 40.00 Ct`** and the `RP` internal control crosses the threshold at **`< 35.00 Ct`**.
    - **Invalid:** Mark the result **Invalid** when all viral targets are **`≥ 40.00 Ct`** and `RP` is **`≥ 35.00 Ct`**. Repeat RT-qPCR on the extracted RNA or re-extract the specimen. If the retest remains invalid, report **Invalid** and request a new specimen.
</div>


#### Clinical Evaluation Summary (`Page 46`)

<div class="rewrite-pair" markdown="1">
!!! quote "Original Verbatim: Passive Prose + Verified Data Defect (146 words)"
    "Clinical performance of the SARS-CoV-2 Influenza Multiples Assay [sic] was evaluated using a panel of upper and lower respiratory, residual human clinical specimens. A total of 104 positive specimens (33 SARS-CoV-2 positive, 30 influenza A positive, 30 influenza B positive) and 11 negative specimens were extracted using the QIAGEN EZ1 Advanced XL with the QIAGEN EZ1 DSP Virus kit. Extracted samples were tested using the Flu SC2 Multiplex Assay with both the Applied Biosystems TaqPath™ Multiplex Master Mix (No ROX) and the Quantabio UltraPlex™ 1-Step ToughMix® (4X). SARS-CoV-2 positive specimens were confirmed using the FDA-authorized CDC 2019-nCoV-Real-Time RT-PCR Diagnostic Panel, and Influenza A and B virus positive specimens (NP/OP) were confirmed using the FDA-cleared CDC Human Influenza Virus Real-Time RT-PCR Diagnostic Panel Influenza A/B Typing Kit."

!!! success "Active-Voice Rewrite (proposed edit pending count confirmation)"
    CDC evaluated clinical performance using residual upper and lower respiratory specimens: 33 SARS-CoV-2 positive, 30 influenza A positive, 30 influenza B positive, and 11 negative (`[SOURCE NEEDED: confirm whether 104 refers to total specimens or positive specimens]`). CDC confirmed SARS-CoV-2 specimens with the FDA-authorized CDC 2019-nCoV RT-qPCR Diagnostic Panel and influenza A/B specimens with the FDA-cleared CDC Human Influenza Virus RT-qPCR Typing Kit.

    CDC extracted all specimens on the **QIAGEN EZ1 Advanced XL** (EZ1 DSP Virus Kit) and tested them with both TaqPath™ 1-Step Multiplex Master Mix (No ROX) and Quantabio UltraPlex™ 1-Step ToughMix® (4X).
</div>

<div class="cta-row" markdown="1">
[View All 8 Rewrites →](projects/active-voice-rewrite.md){ .md-button .md-button--primary }
[Gap Analysis](projects/gap-analysis.md){ .md-button }
[cGMP SOP Sample](projects/cgmp-sop-sample.md){ .md-button }
[Docs-as-Code Architecture](projects/docs-as-code-architecture.md){ .md-button }
</div>

## Portfolio samples by discipline

| Discipline | Featured sample | Standards and toolchain demonstrated |
| :--- | :--- | :--- |
| **IVD &amp; Diagnostic Labeling** | [Custom QRG](projects/custom-qrg.md) · [QRG Requirements](projects/qrg-requirements.md) · [Gap Analysis](projects/gap-analysis.md) · [Active-Voice Rewrite](projects/active-voice-rewrite.md) | `FDA 21 CFR 809.10`, `ISO 18113-1/-2:2022`, `ISO 20417`, `IEC 62366-1`, `ISO 14971`, Typst layout |
| **Biopharma cGMP SOP &amp; QC** | [Controlled saRNA QC Release SOP &amp; Batch Checklist](projects/cgmp-sop-sample.md) | `FDA 21 CFR Part 211`, `ICH Q2(R2)`, `ICH Q6B`, `ALCOA+`, `OOS Phase I/II` escalation |
| **Docs-as-Code &amp; QA Engineering** | [Single-Source Publishing &amp; Automated QA Architecture](projects/docs-as-code-architecture.md) | `Markdown`, `Git`, `MkDocs Material`, `Typst`, `Vale` (Google Style Guide), `cspell`, Python verification |

--8<-- "selected-publications.md"

--8<-- "team-value.md"

## Contact

I'm available for remote scientific and technical writing opportunities. Reach me at [troy.hinkley@gmail.com](mailto:troy.hinkley@gmail.com), connect on [LinkedIn](https://www.linkedin.com/in/troy-hinkley), or explore my code and publication record on [GitHub](https://github.com/troyhinkley) and [Google Scholar](https://scholar.google.com/citations?user=6QzlYFQAAAAJ).
