"""Deterministic structural/gate check; never a substitute for actual visual review."""
import json
import sys
from pathlib import Path

GATES = {f"G{i}" for i in range(1, 6)}
STATUSES = {"PASS", "FAIL", "UNVERIFIED", "NA"}
def check(d):
    errors = []
    def text(v):
        return isinstance(v, str) and bool(v.strip())
    def strings(key):
        v = d.get(key)
        if not isinstance(v, list) or any(not text(x) for x in v):
            errors.append(f"{key}: expected nonempty-string list")
            return set()
        if len(v) != len(set(v)):
            errors.append(f"{key}: duplicate identifiers")
        return set(v)
    if not isinstance(d, dict):
        return "invalid", ["contract must be an object"]
    if d.get("mode") not in ("create", "adapt", "critique", "revise", "prompt"):
        errors.append("invalid mode")
    if d.get("profile") not in ("axe", "neutral", "custom"):
        errors.append("invalid profile")
    locked, changes, conditional, unknown = (strings(k) for k in ("locked", "changes", "conditional", "unknown"))
    groups = (locked, changes, conditional, unknown)
    if any(a & b for i, a in enumerate(groups) for b in groups[i+1:]):
        errors.append("scope categories overlap")
    if d.get("mode") == "revise" and (not locked or not changes):
        errors.append("revision must enumerate locks and requested changes")
    checks = strings("requested_checks")
    all_status = ["UNVERIFIED"] if unknown else []
    def records(key, expected, allow_na=False):
        obj = d.get(key)
        if not isinstance(obj, dict) or set(obj) != expected:
            errors.append(f"{key}: missing or extra keys")
            return
        for k, v in obj.items():
            allowed = STATUSES if allow_na else STATUSES - {"NA"}
            if not isinstance(v, dict) or not isinstance(v.get("status"), str) or v.get("status") not in allowed or not text(v.get("evidence")):
                errors.append(f"{key}.{k}: status/evidence invalid")
            else:
                all_status.append(v["status"])
    records("observations", locked)
    records("gates", GATES, True)
    records("conditional_observations", conditional, True)
    if isinstance(d.get("gates"), dict):
        required = {"G1", "G5"} | ({"G2"} if d.get("mode") == "revise" else set())
        for gate in required:
            if isinstance(d["gates"].get(gate), dict) and d["gates"][gate].get("status") == "NA":
                errors.append(f"{gate}: required gate cannot be NA")
    records("results", checks)
    e = d.get("exceptions")
    if not isinstance(e, list) or any(not isinstance(x, dict) or any(not text(x.get(k)) for k in ("rule", "higher_priority", "decision", "verification")) for x in e):
        errors.append("exceptions: incomplete rule conflict explanation")
    expected = "blocked" if "FAIL" in all_status else "provisional" if "UNVERIFIED" in all_status else "ready"
    if d.get("proposed_release") != expected:
        errors.append(f"release claim must be {expected}")
    return ("invalid" if errors else expected), errors

def main():
    if len(sys.argv) != 2:
        print("Usage: check_contract.py contract.json", file=sys.stderr)
        return 2
    try:
        data = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
        outcome, errors = check(data)
    except (OSError, ValueError) as e:
        print(e, file=sys.stderr)
        return 2
    print(json.dumps({"status": outcome, "errors": errors}, ensure_ascii=False))
    return 2 if errors else 1 if outcome != "ready" else 0

if __name__ == "__main__":
    sys.exit(main())
