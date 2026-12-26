#!/usr/bin/env python3
"""CDC Flu SC2 Multiplex Assay (LB-122 Rev 06) RT-qPCR Plate QC Validator CLI.

Implements public run-control gates and clinical specimen interpretation rules
from FDA EUA IFU LB-122 Rev 06 using Python's standard library only.

Exit codes:
  0 - All run controls passed; clinical specimen calls emitted.
  1 - Input file or CSV schema error.
  2 - One or more run controls failed (entire plate invalidated).
"""
from __future__ import annotations

import argparse
import csv
import json
import sys
from pathlib import Path
from typing import Any

REQUIRED_COLUMNS = ("well", "sample_id", "sample_type", "InfA_Ct", "InfB_Ct", "SC2_Ct", "RP_Ct")
VIRAL_TARGETS = ("InfA", "InfB", "SC2")
VIRAL_CUTOFF = 40.00
RP_CUTOFF = 35.00


def parse_ct(raw: str | None) -> float | None:
    """Return numeric Ct value or None when Undetermined/blank."""
    if raw is None:
        return None
    val = raw.strip()
    if not val or val.lower() in {"undetermined", "na", "n/a", "none", "-"}:
        return None
    try:
        ct = float(val)
    except ValueError as exc:
        raise ValueError(f"Invalid Ct value: {raw!r}") from exc
    if ct < 0:
        raise ValueError(f"Negative Ct value: {ct}")
    return ct


def is_detected(ct: float | None, cutoff: float) -> bool:
    return ct is not None and ct < cutoff


def evaluate_plate(rows: list[dict[str, str]]) -> dict[str, Any]:
    """Evaluate run controls first; call clinical specimens only if all controls pass."""
    controls: dict[str, list[dict[str, Any]]] = {"NTC": [], "HSC": [], "PC": []}
    specimens: list[dict[str, Any]] = []

    for row in rows:
        stype = row["sample_type"].strip().upper()
        rec = {
            "well": row["well"].strip(),
            "sample_id": row["sample_id"].strip(),
            "sample_type": stype,
            "InfA": parse_ct(row["InfA_Ct"]),
            "InfB": parse_ct(row["InfB_Ct"]),
            "SC2": parse_ct(row["SC2_Ct"]),
            "RP": parse_ct(row["RP_Ct"]),
        }
        if stype in controls:
            controls[stype].append(rec)
        elif stype == "SPECIMEN":
            specimens.append(rec)
        else:
            raise ValueError(f"Unknown sample_type {stype!r} in well {rec['well']}")

    control_failures: list[dict[str, str]] = []
    for req in ("NTC", "HSC", "PC"):
        if not controls[req]:
            control_failures.append(
                {
                    "code": "CTRL_MISSING",
                    "control": req,
                    "well": "-",
                    "detail": f"Required run control {req} is missing from plate.",
                }
            )

    for rec in controls["NTC"]:
        if any(is_detected(rec[t], VIRAL_CUTOFF) for t in VIRAL_TARGETS) or is_detected(rec["RP"], VIRAL_CUTOFF):
            control_failures.append(
                {
                    "code": "CTRL_NTC_CONTAMINATION",
                    "control": "NTC",
                    "well": rec["well"],
                    "detail": "Amplification detected in No Template Control (expected all targets >= 40.00 Ct / Undetermined).",
                }
            )

    for rec in controls["HSC"]:
        viral_pos = any(is_detected(rec[t], VIRAL_CUTOFF) for t in VIRAL_TARGETS)
        rp_ok = is_detected(rec["RP"], RP_CUTOFF)
        if viral_pos or not rp_ok:
            control_failures.append(
                {
                    "code": "CTRL_HSC_FAIL",
                    "control": "HSC",
                    "well": rec["well"],
                    "detail": "HSC must show RP < 35.00 Ct with all viral targets >= 40.00 Ct.",
                }
            )

    for rec in controls["PC"]:
        missing_targets = [t for t in VIRAL_TARGETS if not is_detected(rec[t], VIRAL_CUTOFF)]
        if missing_targets:
            control_failures.append(
                {
                    "code": "CTRL_PC_DROPOUT",
                    "control": "PC",
                    "well": rec["well"],
                    "detail": f"Combined FluSC2PC failed cutoff (< 40.00 Ct) for: {', '.join(missing_targets)}.",
                }
            )

    if control_failures:
        return {
            "run_status": "INVALID_RUN",
            "control_failures": control_failures,
            "specimen_calls": [],
        }

    calls: list[dict[str, Any]] = []
    for rec in specimens:
        detected = [t for t in VIRAL_TARGETS if is_detected(rec[t], VIRAL_CUTOFF)]
        if detected:
            call = f"POSITIVE ({', '.join(detected)})"
            action = "Report positive target(s)"
        elif is_detected(rec["RP"], RP_CUTOFF):
            call = "NEGATIVE"
            action = "Report negative"
        else:
            call = "INVALID"
            action = "Repeat RT-qPCR on extracted RNA or re-extract specimen"
        calls.append(
            {
                "well": rec["well"],
                "sample_id": rec["sample_id"],
                "call": call,
                "action": action,
                "ct": {k: rec[k] for k in ("InfA", "InfB", "SC2", "RP")},
            }
        )

    return {
        "run_status": "VALID_RUN",
        "control_failures": [],
        "specimen_calls": calls,
    }


def load_csv(path: Path) -> list[dict[str, str]]:
    if not path.is_file():
        raise FileNotFoundError(f"Input file not found: {path}")
    with path.open(newline="", encoding="utf-8") as fh:
        reader = csv.DictReader(fh)
        if reader.fieldnames is None:
            raise ValueError("CSV file is empty.")
        missing = [c for c in REQUIRED_COLUMNS if c not in reader.fieldnames]
        if missing:
            raise ValueError(f"Missing required CSV columns: {', '.join(missing)}")
        return list(reader)


def format_table(result: dict[str, Any]) -> str:
    lines = [f"Run status: {result['run_status']}"]
    if result["control_failures"]:
        lines.append("Control failures:")
        for f in result["control_failures"]:
            lines.append(f"  - [{f['code']}] {f['control']} (well {f['well']}): {f['detail']}")
        return "\n".join(lines)
    lines.append("Well | Sample ID | Call | Action")
    lines.append("---|---|---|---")
    for s in result["specimen_calls"]:
        lines.append(f"{s['well']} | {s['sample_id']} | {s['call']} | {s['action']}")
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Validate CDC Flu SC2 RT-qPCR plate CSV exports (LB-122 Rev 06).")
    parser.add_argument("csv_path", type=Path, help="Path to plate export CSV file.")
    parser.add_argument("--format", choices=("table", "json", "csv"), default="table", help="Output format.")
    args = parser.parse_args(argv)

    try:
        rows = load_csv(args.csv_path)
        result = evaluate_plate(rows)
    except (FileNotFoundError, ValueError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1

    if args.format == "json":
        print(json.dumps(result, indent=2))
    elif args.format == "csv":
        writer = csv.writer(sys.stdout)
        writer.writerow(["well", "sample_id", "call", "action"])
        for s in result["specimen_calls"]:
            writer.writerow([s["well"], s["sample_id"], s["call"], s["action"]])
    else:
        print(format_table(result))

    return 0 if result["run_status"] == "VALID_RUN" else 2


if __name__ == "__main__":
    raise SystemExit(main())
