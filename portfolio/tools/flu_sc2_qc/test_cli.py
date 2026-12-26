"""Unit tests for the CDC Flu SC2 RT-qPCR Plate QC Validator (unittest + pytest compatible)."""
from __future__ import annotations

import io
import json
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path

from cli import evaluate_plate, load_csv, main

SAMPLE_CSV = Path(__file__).resolve().parent / "sample_plate.csv"


def _base_controls() -> list[dict[str, str]]:
    return [
        {"well": "A1", "sample_id": "NTC-1", "sample_type": "NTC", "InfA_Ct": "", "InfB_Ct": "", "SC2_Ct": "", "RP_Ct": ""},
        {"well": "B1", "sample_id": "HSC-1", "sample_type": "HSC", "InfA_Ct": "", "InfB_Ct": "", "SC2_Ct": "", "RP_Ct": "27.0"},
        {"well": "H12", "sample_id": "PC-1", "sample_type": "PC", "InfA_Ct": "25.0", "InfB_Ct": "26.0", "SC2_Ct": "24.5", "RP_Ct": "27.0"},
    ]


class TestFluSc2Qc(unittest.TestCase):
    def test_sample_plate_valid_mixed_and_boundaries(self) -> None:
        result = evaluate_plate(load_csv(SAMPLE_CSV))
        self.assertEqual(result["run_status"], "VALID_RUN")
        by_id = {s["sample_id"]: s["call"] for s in result["specimen_calls"]}
        self.assertEqual(by_id["SPEC-001"], "POSITIVE (InfA)")
        self.assertEqual(by_id["SPEC-002"], "POSITIVE (InfB)")
        self.assertEqual(by_id["SPEC-003"], "POSITIVE (InfA, SC2)")
        self.assertEqual(by_id["SPEC-004"], "NEGATIVE")
        self.assertEqual(by_id["SPEC-005"], "INVALID")
        self.assertEqual(by_id["SPEC-006"], "POSITIVE (SC2)")
        self.assertEqual(by_id["SPEC-007"], "NEGATIVE")

    def test_ntc_contamination_invalidates_plate(self) -> None:
        rows = _base_controls()
        rows[0]["SC2_Ct"] = "37.20"
        result = evaluate_plate(rows)
        self.assertEqual(result["run_status"], "INVALID_RUN")
        self.assertEqual(result["control_failures"][0]["code"], "CTRL_NTC_CONTAMINATION")
        self.assertEqual(result["specimen_calls"], [])

        with tempfile.TemporaryDirectory() as tmpdir:
            csv_path = Path(tmpdir) / "ntc_fail.csv"
            csv_path.write_text(
                "well,sample_id,sample_type,InfA_Ct,InfB_Ct,SC2_Ct,RP_Ct\n"
                "A1,NTC-1,NTC,,,37.20,\n"
                "B1,HSC-1,HSC,,,,27.0\n"
                "H12,PC-1,PC,25.0,26.0,24.5,27.0\n",
                encoding="utf-8",
            )
            buf = io.StringIO()
            with redirect_stdout(buf):
                rc = main([str(csv_path), "--format", "json"])
            self.assertEqual(rc, 2)

    def test_hsc_failure_invalidates_plate(self) -> None:
        rows = _base_controls()
        rows[1]["RP_Ct"] = "35.00"
        result = evaluate_plate(rows)
        self.assertEqual(result["run_status"], "INVALID_RUN")
        self.assertEqual(result["control_failures"][0]["code"], "CTRL_HSC_FAIL")

    def test_pc_target_dropout_invalidates_plate(self) -> None:
        rows = _base_controls()
        rows[2]["InfB_Ct"] = "Undetermined"
        result = evaluate_plate(rows)
        self.assertEqual(result["run_status"], "INVALID_RUN")
        self.assertEqual(result["control_failures"][0]["code"], "CTRL_PC_DROPOUT")
        self.assertIn("InfB", result["control_failures"][0]["detail"])

    def test_missing_control_invalidates_plate(self) -> None:
        rows = _base_controls()[:2]
        result = evaluate_plate(rows)
        self.assertEqual(result["run_status"], "INVALID_RUN")
        self.assertEqual(result["control_failures"][0]["code"], "CTRL_MISSING")

    def test_cli_json_output_and_exit_code(self) -> None:
        buf = io.StringIO()
        with redirect_stdout(buf):
            rc = main([str(SAMPLE_CSV), "--format", "json"])
        self.assertEqual(rc, 0)
        payload = json.loads(buf.getvalue())
        self.assertEqual(payload["run_status"], "VALID_RUN")
        self.assertEqual(len(payload["specimen_calls"]), 7)

    def test_malformed_csv_returns_exit_code_1(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            bad = Path(tmpdir) / "bad.csv"
            bad.write_text("well,sample_id\nA1,S1\n", encoding="utf-8")
            self.assertEqual(main([str(bad)]), 1)


if __name__ == "__main__":
    unittest.main()
