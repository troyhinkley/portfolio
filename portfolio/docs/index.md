---
title: Scientific technical writer
hide: [navigation, toc]
---
<div class="intro" markdown="1">
<div class="intro-main" markdown="1">
# Troy Hinkley, PhD<br><span class="serif-accent">Scientific technical writer</span>

- **10+ years in the lab**
- **27 peer-reviewed publications**
- **Docs-as-code (MkDocs, Typst, Markdown)**
</div>
<div class="intro-actions" markdown="1">
[Publications](/publications/){ .md-button }
[Résumé (PDF)](assets/pdf/troy-hinkley-resume.pdf){ .md-button download }
[About](about.md){ .md-button }
[GitHub](https://github.com/troyhinkley){ .md-button target="_blank" rel="noopener" }
[Google Scholar](https://scholar.google.com/citations?user=6QzlYFQAAAAJ){ .md-button target="_blank" rel="noopener" }
[Email Troy](mailto:troyhinkleyphd@gmail.com){ .md-button .md-button--primary }
</div>
</div>

## CDC Flu SC2 Quick Reference Guide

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

<div class="cta-row" markdown="1">
[Download Quick Reference Guide](assets/pdf/CDC-Flu-SC2-QRG-v5.pdf){ .md-button .md-button--primary download }
[View Design Notes](projects/guide.md){ .md-button }
</div>

## Selected Before-and-After Edits (`LB-122 Rev 06`) { #ifu-edits }

Two examples from an eight-excerpt active-voice audit of the 78-page CDC Influenza SARS-CoV-2 Multiplex Assay IFU (`LB-122 Rev 06`).

#### Results Interpretation Rules (`Page 30`)

<div class="rewrite-pair" markdown="1">
!!! quote "Original Verbatim: Passive & Dense (206 words)"
    "[...] the result should be considered invalid for the specimen. Repeat testing of specimen nucleic acid and/or re-extract and repeat RT-PCR. If all targets are negative after retest, report the specimen as invalid. Collection of a new specimen and subsequent testing should be considered. **Positive result** When all controls exhibit the expected results and one or more of the viral targets (InfA, InfB, and/or SC2) DOES cross the threshold line BEFORE 40.00 Ct then the specimen is considered positive for those virus(es). Multiple viruses may be detected in a single specimen. **Negative result** When all controls exhibit the expected results, a specimen is considered negative if all viral targets’ cycle threshold curves (InfA, InfB and SC2) DO NOT cross the threshold line BEFORE 40.00 Ct (< 40.00 cycles) AND the RP internal control DOES cross the threshold line at <35.00 Ct. **Invalid result** When all controls exhibit the expected results, and no curves cross the threshold line BEFORE 40.00 Ct (< 40.00 cycles) for InfA, InfB, SC2, and BEFORE 35.00 Ct (<35.00 cycles) for RP, then the result is invalid. Repeat testing of specimen nucleic acid and/or re-extract and repeat RT-PCR. If the specimen remains invalid upon retest, collection of a new specimen and subsequent testing should be considered."

!!! success "Active-Voice Rewrite (109 words, 47% reduction)"
    Interpret clinical specimens only after all run controls pass:

    - **Positive:** Report a specimen as **Positive** for each viral target (`InfA`, `InfB`, and/or `SC2`) that crosses the threshold at **`< 40.00 Ct`**. The assay can detect co-infections in a single specimen.
    - **Negative:** Report a specimen as **Negative** when all three viral targets remain **`≥ 40.00 Ct`** and the `RP` internal control crosses the threshold at **`< 35.00 Ct`**.
    - **Invalid:** Mark the result **Invalid** when all viral targets are **`≥ 40.00 Ct`** and `RP` is **`≥ 35.00 Ct`**. Repeat RT-PCR on the extracted RNA or re-extract the specimen. If the retest remains invalid, report **Invalid** and request a new specimen.
</div>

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

<div class="cta-row" markdown="1">
[View All 8 Rewrites →](projects/active-voice-audit.md){ .md-button .md-button--primary }
[CDC IFU Case Study](projects/case-study.md){ .md-button }
[Regulatory Gap Analysis](regulatory-ivd/cdc-flu-sc2-modernization/cdc-flu-sc2-regulatory-gap-analysis.md){ .md-button }
</div>

## About My Work

My background spans self-amplifying RNA vaccine manufacturing, quality control, bacteriophage diagnostics, nanopore sequencing, and scientific evaluation. I apply that bench experience to technical and regulatory documentation: *Who will read this? What decision do they need to make? Which claims are backed by source records?*

<div class="cta-row" markdown="1">
[Peer-Reviewed Publications →](/publications/){ .md-button .md-button--primary }
[About &amp; Contact](about.md){ .md-button }
</div>
