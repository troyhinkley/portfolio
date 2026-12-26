---
title: "RT-qPCR Plate QC Validator"
description: "Diataxis end-user documentation (quickstart, how-to guide, command-line reference, and control-failure troubleshooting) for a Python RT-qPCR plate QC validator implementing CDC Flu SC2 LB-122 Rev 06 rules."
tags:
  - Docs-as-Code
  - Python Tooling
  - Diataxis
  - RT-qPCR
  - Assay Troubleshooting
  - LIMS
---

# RT-qPCR Plate QC Validator

**End-user developer &amp; lab-support documentation** · Python `stdlib` command-line tool · Diataxis structure

`flu_sc2_qc` is a zero-dependency Python command-line tool that validates 96-well RT-qPCR plate CSV exports against the public run-control and specimen-interpretation rules in the **CDC Influenza SARS-CoV-2 Multiplex Assay IFU (`LB-122 Rev 06`)**. It gates every clinical call behind `NTC`, `HSC`, and `Combined FluSC2PC` control checks before emitting structured table, CSV, or JSON results for downstream LIMS import.

!!! note "Independent portfolio sample"
    This command-line tool and documentation sample implements public cutoff logic from `LB-122 Rev 06` for editorial and engineering demonstration only. It is not validated clinical software or an FDA-cleared diagnostic tool.

---

## 1. Quickstart (Tutorial)

Run the validator on the bundled synthetic 10-well plate (`portfolio/tools/flu_sc2_qc/sample_plate.csv`) using Python 3.10+:

```bash
cd portfolio/tools/flu_sc2_qc
python3 cli.py sample_plate.csv
```

Expected terminal output (`exit code 0`):

```text
Run status: VALID_RUN
Well | Sample ID | Call | Action
---|---|---|---
C1 | SPEC-001 | POSITIVE (InfA) | Report positive target(s)
D1 | SPEC-002 | POSITIVE (InfB) | Report positive target(s)
E1 | SPEC-003 | POSITIVE (InfA, SC2) | Report positive target(s)
F1 | SPEC-004 | NEGATIVE | Report negative
G1 | SPEC-005 | INVALID | Repeat RT-qPCR on extracted RNA or re-extract specimen
H1 | SPEC-006 | POSITIVE (SC2) | Report positive target(s)
A2 | SPEC-007 | NEGATIVE | Report negative
```

Run the unit test suite (`7` boundary, co-infection, and control-failure tests):

```bash
python3 -m unittest test_cli.py
```

---

## 2. How-To: Export JSON for LIMS or Benchling Import

To feed validated plate calls into a downstream LIMS, Benchling notebook hook, or automated QC script, pass `--format json` and check the process exit code before importing:

```bash
python3 cli.py plate_export.csv --format json > plate_qc.json
echo "Exit status: $?"
```

- **Exit `0` (`VALID_RUN`):** All required controls (`NTC`, `HSC`, `PC`) passed. Downstream pipelines can safely import `specimen_calls`.
- **Exit `2` (`INVALID_RUN`):** One or more run controls failed. The validator intentionally returns an empty `specimen_calls` array so failed runs cannot be imported accidentally.
- **Exit `1`:** Input file missing, required CSV column absent, or non-numeric Ct value detected.

---

## 3. Command-Line &amp; Schema Reference

### Command signature

```text
python3 cli.py <csv_path> [--format {table,json,csv}]
```

### Required input CSV columns

| Column | Accepted values | Notes |
| :--- | :--- | :--- |
| `well` | `A1`–`H12` | Plate coordinate reported in failure diagnostics |
| `sample_id` | String | Unique specimen or control identifier |
| `sample_type` | `NTC`, `HSC`, `PC`, `SPECIMEN` | Case-insensitive; at least one `NTC`, `HSC`, and `PC` row is required |
| `InfA_Ct`, `InfB_Ct`, `SC2_Ct` | Float `>= 0` or `Undetermined` / blank | Viral target cutoff: **`< 40.00 Ct`** |
| `RP_Ct` | Float `>= 0` or `Undetermined` / blank | Human RNase P internal control cutoff: **`< 35.00 Ct`** |

### JSON output schema

```json
{
  "run_status": "VALID_RUN | INVALID_RUN",
  "control_failures": [
    {
      "code": "CTRL_NTC_CONTAMINATION | CTRL_HSC_FAIL | CTRL_PC_DROPOUT | CTRL_MISSING",
      "control": "NTC | HSC | PC",
      "well": "A1",
      "detail": "Human-readable diagnostic explanation"
    }
  ],
  "specimen_calls": [
    {
      "well": "E1",
      "sample_id": "SPEC-003",
      "call": "POSITIVE (InfA, SC2)",
      "action": "Report positive target(s)",
      "ct": { "InfA": 29.4, "InfB": null, "SC2": 31.2, "RP": 26.05 }
    }
  ]
}
```

---

## 4. Troubleshooting Control &amp; Specimen Failures

Pair the validator's structured failure codes with the benchtop [Custom QRG](custom-qrg.md) to isolate root causes rapidly:

| Failure code or call | Trigger rule (`LB-122 Rev 06`) | Likely root cause | Recommended bench action |
| :--- | :--- | :--- | :--- |
| **`CTRL_NTC_CONTAMINATION`** | Any target (`InfA`, `InfB`, `SC2`, or `RP`) `< 40.00 Ct` in `NTC` | Reagent carryover, positive-control aerosol, or improper capping order | Invalidate entire plate; decontaminate pipettes and hood per site SOP; prepare fresh master mix and repeat run |
| **`CTRL_HSC_FAIL`** | `HSC` shows `RP >= 35.00 Ct` or any viral target `< 40.00 Ct` | Failed nucleic acid extraction, degraded HSC lot, or cross-contamination during extraction | Invalidate plate; inspect extraction kit reagents and repeat extraction and RT-qPCR |
| **`CTRL_PC_DROPOUT`** | One or more viral targets `>= 40.00 Ct` in `Combined FluSC2PC` | Degraded positive-control RNA, omitted primer/probe mix, or thermal cycler optical channel error | Invalidate plate; verify `SC2PC` storage and ABI 7500 Fast Dx dye settings; repeat with fresh control aliquot |
| **`CTRL_MISSING`** | Plate CSV omits `NTC`, `HSC`, or `PC` | Export filter excluded control wells or incorrect `sample_type` tag | Re-export complete 96-well plate table with control labels intact |
| **Specimen `INVALID`** | All viral targets `>= 40.00 Ct` and `RP >= 35.00 Ct` (controls valid) | Insufficient cellular material, PCR inhibition, or extraction loss | Repeat RT-qPCR on extracted RNA or re-extract specimen; if still invalid, request a new clinical specimen |

<div class="cta-row" markdown="1">
[View Source Code on GitHub ↗](https://github.com/troyhinkley/portfolio/tree/main/portfolio/tools/flu_sc2_qc){ .md-button .md-button--primary target="_blank" rel="noopener" }
[Custom QRG](custom-qrg.md){ .md-button }
[Docs-as-Code Architecture](docs-as-code-architecture.md){ .md-button }
</div>
