"""Check manifest alignment and run the isolated, pinned summary on synthetic rows."""
import ast
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path
import sys
from typing import Any


def pinned(directory, filename, expected):
    data = (directory / filename).read_bytes()
    if sha256(data).hexdigest() != expected:
        raise ValueError(f"Use the audited revision of {filename}")
    return data


def check_manifest(raw):
    suite = json.loads(raw)
    cases = {c["case_id"]: c for c in suite["conditions"]}
    assert len(cases) == len(suite["conditions"]) == 360
    assert len({c["task"] for c in cases.values()}) == 54
    print("Conditions by split", dict(Counter(c["split"] for c in cases.values())))
    print("Random and recovery conditions", sum(c["random"] for c in cases.values()),
          sum(c["recovery"] for c in cases.values()))
    jobs = suite["jobs"]
    assert len(jobs) == len({j["id"] for j in jobs}) == 1800
    shared = set(suite["matched_case_ids"])
    assert len(shared) == 120
    print("Shared conditions", dict(Counter(cases[k]["split"] for k in sorted(shared))))
    for group in ("pd-gravity", "franka-2f85", "tianji-marvin"):
        entries = [j for j in jobs if j["group"] == group]
        expected = cases if group == "pd-gravity" else shared
        keys = {(k, cases[k]["seed"], layout) for k in expected for layout in cases[k]["layouts"]}
        assert len(entries) == len(keys) == 3 * len(expected)
        assert all(len(j["layouts"]) == 1 and j["seed"] == 0 for j in entries)
        assert keys == {(j["source_case_id"], j["seed"], j["layouts"][0]) for j in entries}
        ratios = Counter(j["case"]["control_steps"] / j["native_control_steps"] for j in entries)
        starts = Counter(j["case"]["initialization"]["kind"] for j in entries
                         if cases[j["source_case_id"]]["recovery"])
        print(group, len(entries), "control_steps / native_control_steps", dict(ratios),
              "recovery jobs", dict(starts))


def check_scale(raw):
    # Only the reviewed top-level function is needed. No package imports or simulator.
    func, = [n for n in ast.parse(raw).body
             if isinstance(n, ast.FunctionDef) and n.name == "_bucket_stats"]
    scope = {"__builtins__": {fn.__name__: fn for fn in (list, dict, str, float, len, sum)}, "Any": Any}
    exec(compile(ast.Module(body=[func], type_ignores=[]), "metrics.py", "exec"), scope)
    examples = [{"status": "complete", "success": bool(v), "instruction_following_score": v}
                for v in (0, 100)]
    result = scope["_bucket_stats"](examples)
    print("Synthetic scores 0 and 100, expected IF mean 50", result)
    assert (result["sr_pct"], result["if_score"]) == (50, 5000)
    more = examples + [{"status": "complete", "success": False}, {"status": "pending"}]
    mixed = scope["_bucket_stats"](more)
    print("Add one unscored completion and one pending job", mixed)
    assert (mixed["total"], mixed["completed"], mixed["if_count"]) == (4, 3, 2)


if __name__ == "__main__":
    root = Path(sys.argv[1])
    check_manifest(pinned(root, "selection.json", "47630909134116428d17387ff7f5d1994b6319f030444a1ab64f5c1798fc8ec6"))
    check_scale(pinned(root, "metrics.py", "bf438b50c12c75cf027cef47980cce34ab9e4af78b51ca8084c699e0936020e0"))
