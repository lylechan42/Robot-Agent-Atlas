"""Probe three public validation interfaces with artificial inputs, on CPU only.

Use the four audited files under one input directory with the layout in files.tsv.
No simulation, package installs, remote calls or rendered media are used.
"""
import csv
import importlib.util
import sys
from hashlib import sha256
from pathlib import Path

import numpy as np
from pydantic import ValidationError


def module(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    target = importlib.util.module_from_spec(spec)
    sys.modules[name] = target
    spec.loader.exec_module(target)
    return target


def check_steel(steel):
    for label, metrics, shelf, expected in [
        ("control", {}, "PASSED", "ok"),
        ("missing independent check", {}, None, "suspect"),
        ("lost contacts", {"steel": [{"capacity_check": "overflow"}]}, "PASSED", "unstable"),
        ("15 mm sustained overlap", {"scene_scale_m": 1, "penetration_sustained_m": 0.015}, "PASSED", "suspect"),
        ("25 mm sustained overlap", {"scene_scale_m": 1, "penetration_sustained_m": 0.025}, "PASSED", "unstable"),
    ]:
        status, reasons = steel.grade({}, {"loop_ran": True, "metrics": metrics}, {"result": shelf})
        assert status == expected, (label, reasons)
        print("Steel", label, status, sep=" | ")


def check_usd(contract):
    digest = sha256(b"synthetic input").hexdigest()
    for selected, evidence, valid in [("a", digest, True), ("b", digest, False), ("a", None, False)]:
        try:
            contract.PhysicsTuningDecision(
                iteration=1, decision="accept", rationale="test", sweep_id="a",
                scenario_sha256=digest, evidence_sha256=evidence,
                selected={"sweep_id": selected, "trial_index": 0,
                          "usd_path": "candidate.usd", "usd_sha256": digest})
            result = True
        except ValidationError as error:
            assert ("evidence_sha256" if not evidence else "sweep") in str(error)
            result = False
        assert valid == result
        print("OpenUSD schema", "same sweep" if selected == "a" else "other sweep",
              "evidence attached" if evidence else "no evidence digest", result, sep=" | ")


def check_pour(cup):
    # Three worlds, ten marker points per world. Isolate the endpoint function.
    c = cup.c
    for count, height in [(7, 0.02), (7, 0.50), (6, 0.02), (7, -0.01)]:
        pts = np.zeros((2, 3, 10, 3))
        pts[1, :, :, 2] = height
        pts[1, :, count:, 0] = 0.2
        signals = dict(liquid_points=pts, particle_volume=np.full((2, 3), 2e-5),
                       bowl_pos=np.zeros((2, 3, 3)), bowl_radius=np.full((2, 3), 0.1))
        values = np.zeros((2, 3))
        phase = c.Phase("act_pour", np.array([0., 1.]), values[..., None], values,
                        values.astype(bool), values.astype(bool), values[..., None], signals)
        tests = cup._pour_checks(c.Rollout(phases={"act_pour": phase}, meta={}))
        verdict = {x.name: x.ok for x in tests}
        assert verdict == {"pour_in_bowl": count >= 7, "pour_below_ground": height >= -0.005,
                           "pour_volume_kept": True}
        print("Alloy E15", f"{count}/10 in plan view", f"height {height} m",
              "endpoint checks pass" if all(verdict.values()) else "failed " + str([k for k,v in verdict.items() if not v]), sep=" | ")


if __name__ == "__main__":
    root = Path(sys.argv[1]).resolve()
    with Path(__file__).with_name("files.tsv").open(encoding="utf-8-sig") as f:
        files = list(csv.DictReader(f, delimiter="\t"))
    for item in files:
        if sha256((root / item["path"]).read_bytes()).hexdigest() != item["sha256"]:
            raise ValueError("Unexpected source revision for " + item["path"])
    check_steel(module("steel_collect", root / "collect.py"))
    check_usd(module("usd_tuning", root / "tuning_contract.py"))
    sys.path.insert(0, str(root))
    check_pour(module("cup_pour", root / "cup_pour.py"))
