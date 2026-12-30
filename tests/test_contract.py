"""Regression tests for declared acceptance decisions, not visual truth."""
import copy
import importlib.util
import json
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("contract", ROOT / "scripts/check_contract.py")
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)

def rec(status="PASS", evidence="Synthetic evidence for validator test only"):
    return {"status": status, "evidence": evidence}

def baseline():
    return {"mode": "revise", "profile": "axe",
        "locked": ["aspect", "geometry"], "changes": ["lighting"],
        "conditional": [], "unknown": [],
        "observations": {"aspect": rec(), "geometry": rec()},
        "conditional_observations": {},
        "gates": {f"G{i}": rec() for i in range(1,6)},
        "exceptions": [], "requested_checks": ["render-comparison"],
        "results": {"render-comparison": rec()}, "proposed_release": "ready"}

class ContractTest(unittest.TestCase):
    def assert_status(self, data, status):
        result, errors = module.check(data)
        self.assertEqual(result, status, errors)
    def test_ready(self):
        self.assert_status(baseline(), "ready")
    def test_blocker_not_compensated(self):
        d = baseline()
        d["observations"]["geometry"] = rec("FAIL")
        d["proposed_release"] = "blocked"
        self.assert_status(d, "blocked")
    def test_false_ready_claim(self):
        d = baseline()
        d["gates"]["G3"] = rec("UNVERIFIED")
        self.assert_status(d, "invalid")
    def test_provisional(self):
        d = baseline()
        d["results"]["render-comparison"] = rec("UNVERIFIED")
        d["proposed_release"] = "provisional"
        self.assert_status(d, "provisional")
    def test_unknown_variable(self):
        d = baseline()
        d["unknown"] = ["original resolution"]
        d["proposed_release"] = "provisional"
        self.assert_status(d, "provisional")
    def test_overlap(self):
        d = baseline()
        d["changes"].append("geometry")
        self.assert_status(d, "invalid")
    def test_unknown_overlap(self):
        d = baseline()
        d["unknown"] = ["geometry"]
        self.assert_status(d, "invalid")
    def test_duplicate(self):
        d = baseline()
        d["locked"].append("aspect")
        self.assert_status(d, "invalid")
    def test_missing_lock_evidence(self):
        d = baseline()
        del d["observations"]["aspect"]
        self.assert_status(d, "invalid")
    def test_empty_evidence(self):
        d = baseline()
        d["gates"]["G5"] = rec(evidence=" ")
        self.assert_status(d, "invalid")
    def test_invalid_status_type(self):
        d = baseline()
        d["gates"]["G5"]["status"] = ["PASS"]
        self.assert_status(d, "invalid")
    def test_conflict_doc(self):
        d = baseline()
        d["exceptions"] = [{"rule": "small typography"}]
        self.assert_status(d, "invalid")
        d["exceptions"][0].update(higher_priority="readability", decision="larger body", verification="target distance")
        self.assert_status(d, "ready")
    def test_conditional_na(self):
        d = baseline()
        d["conditional"] = ["exposure"]
        d["conditional_observations"] = {"exposure": rec("NA", "Not exercised")}
        self.assert_status(d, "ready")
    def test_conditional_missing(self):
        d = baseline()
        d["conditional"] = ["exposure"]
        self.assert_status(d, "invalid")
    def test_required_gate_na(self):
        d = baseline()
        d["gates"]["G2"] = rec("NA")
        self.assert_status(d, "invalid")
    def test_missing_requested_check(self):
        d = baseline()
        d["results"] = {}
        self.assert_status(d, "invalid")
    def test_wrong_profile(self):
        d = baseline()
        d["profile"] = "unrecognized"
        self.assert_status(d, "invalid")
    def test_revise_without_changes(self):
        d = baseline()
        d["changes"] = []
        self.assert_status(d, "invalid")
    def test_cli_sample(self):
        process = subprocess.run([sys.executable, str(ROOT / "scripts/check_contract.py"), str(ROOT / "evaluations/sample-contract.json")], capture_output=True, text=True)
        self.assertEqual(process.returncode, 1)
        self.assertEqual(json.loads(process.stdout)["status"], "provisional")
    def test_cli_malformed(self):
        with tempfile.TemporaryDirectory() as td:
            p = Path(td) / "bad.json"
            p.write_text("{")
            process = subprocess.run([sys.executable, str(ROOT / "scripts/check_contract.py"), str(p)], capture_output=True, text=True)
            self.assertEqual(process.returncode, 2)
    def test_all_routed_references_exist(self):
        skill = (ROOT / "SKILL.md").read_text()
        for path in re.findall(r"\]\((references/[^)]+)\)", skill):
            self.assertTrue((ROOT / path).is_file(), path)
    def test_behavioral_case_schema(self):
        cases = json.loads((ROOT / "evaluations/cases.json").read_text())
        self.assertGreaterEqual(len(cases), 10)
        self.assertEqual(len(cases), len({c["id"] for c in cases}))
        for c in cases:
            self.assertTrue(c["prompt"] and c["must"] and c["must_not"])
            for file in c["modules"]:
                self.assertTrue((ROOT / "references" / file).is_file(), file)

if __name__ == "__main__":
    unittest.main()
