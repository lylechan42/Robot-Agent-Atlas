"""Run with the directory containing the files listed in paired-inputs.tsv.

Each export is read as data. This audit runs no third-party code or robot policy.
"""

from collections import Counter
import csv
import gzip
from hashlib import sha256
import json
from pathlib import Path
import re
from statistics import mean
import sys


def sources(root):
    with Path(__file__).with_name("paired-inputs.tsv").open(encoding="utf-8-sig") as f:
        files = {}
        for item in csv.DictReader(f, delimiter="\t"):
            path = root / item["file"]
            if sha256(path.read_bytes()).hexdigest() != item["sha256"]:
                raise ValueError(f"Input has changed: {path.name}")
            files[path.name] = path
        return files


def rows(path):
    with path.open(newline="", encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))


def load(path):
    data = path.read_bytes()
    if path.suffix == ".gz":
        data = gzip.decompress(data)
    if path.suffix == ".jsonl" or path.name == "22_new_manifest":
        return [json.loads(x) for x in data.splitlines()]
    return json.loads(data)


def screen_trials(files):
    pairs = load(files["21_report_pairs"])
    keys = {(p["model"], p["method"], p["task"], p["guided"], p["seed"]) for p in pairs}
    assert len(keys) == len(pairs) == 108
    for method in ("point", "label"):
        sub = [p for p in pairs if p["method"] == method]
        print(
            "SkydivetoLab",
            method,
            "original versus fixed replay",
            Counter((p["success"], p["counterfactual"]) for p in sub),
        )
    for guided in (False, True):
        cap = [p for p in pairs if p["guided"] == guided and p["task"] == "unscrew"]
        chosen = [p["layout"].get(p["turns"][0]["label"], [""])[0] for p in cap]
        print(
            "Guided cap removal, trials, first open, wins",
            guided,
            len(cap),
            chosen.count("open_grippers"),
            sum(r["success"] for r in cap),
        )
    # The panel uses normalized coordinates from 0 to 1000 on a 1024 by 640 screen.
    labeled = []
    for p in pairs:
        for t in p["turns"]:
            if t["label"]:
                x, y = round(t["x"] * 1023 / 1000), round(t["y"] * 639 / 1000)
                hit = next(
                    (
                        k
                        for k, (_, (left, top, right, bottom)) in p["layout"].items()
                        if left <= x <= right and top <= y <= bottom
                    ),
                    None,
                )
                assert hit == t["hit"]
                if not p["guided"]:
                    labeled.append(t)
    print(
        "Goal-only coordinate mismatches",
        sum(t["hit"] != t["label"] for t in labeled),
        len(labeled),
    )


def training_and_recovery(files):
    pool = load(files["22_pool"])
    test = load(files["22_new_manifest"])
    train_ids = {(r["task"], r["init_state"]) for r in pool}
    held_out = {(r["task"], r["init_state"]) for r in test}
    assert len(train_ids) == len(pool) == 1760 and len(held_out) == len(test) == 240
    assert train_ids.isdisjoint(held_out)
    print(
        "Simple-RUA training pool by probe flag",
        Counter(x["in_fixed_probe"] for x in pool),
        "held out",
        Counter(x["init_state"] for x in test),
    )

    pairs = rows(files["24_3"])
    assert len({(x["task"], x["initial"], x["group"]) for x in pairs}) == len(pairs) == 5500
    for group in sorted({x["group"] for x in pairs}):
        sub = [x for x in pairs if x["group"] == group]
        print(
            "RoboLumine and OpenVLA",
            group,
            len(sub),
            *[sum(int(x[p]) for x in sub) for p in ["robolumine", "openvla"]],
        )
    recoveries = [x for x in pairs if x["group"] == "recovery"]
    for p in ("robolumine", "openvla"):
        sub = [x for x in recoveries if x[p + "_drop"] == "True"]
        print("After confirmed drop", p, len(sub), sum(int(x[p]) for x in sub))
    shared = [x for x in recoveries if x["robolumine_drop"] == x["openvla_drop"] == "True"]
    print("Both dropped", len(shared), Counter((v["robolumine"], v["openvla"]) for v in shared))


def controls(files):
    # Read Table I as a literal, never as JavaScript.
    wins = re.findall(r"wins: \[([0-9, ]+)\]", files["25_app.js"].read_text())
    counts = [list(map(int, s.split(","))) for s in wins]
    print("AgentDexter by task and total, HexaShell, Pure AGP, no planner and full", counts)
    assert len(counts) == 4 and list(map(sum, zip(*counts[:3]))) == counts[3]

    sweep = rows(files["26_3"])
    print("RT-AgentBench rows and episodes", len(sweep), sum(int(x["episodes"]) for x in sweep))
    for delay in ("350", "500"):
        group = [
            x
            for x in sweep
            if x["mode"] == "hybrid" and x["shift_ms"].isdigit() and x["supervisor_ms"] == delay
        ]
        assert len(group) == 7 and all(
            x["episodes"] == "20" and x["success_rate"] == "1.0" for x in group
        )
        by_shift = {x["shift_ms"]: round(20 * float(x["deadline_rate"])) for x in group}
        print("On time by shift", delay, by_shift, sum(by_shift.values()))

    pairs = rows(files["27_3"])
    assert len(pairs) == len({(r["task"], r["pair"]) for r in pairs}) == 784
    for threshold in (0.15, 0.20):
        sub = [r for r in pairs if float(r["delta"]) >= threshold]
        print(
            "IEEF opening threshold",
            threshold,
            len(sub),
            "planned=applied",
            sum(r["planned"] == r["applied"] for r in sub),
        )
    for arm in ("official_baseline", "IEEF"):
        sub = [r for r in rows(files["27_4"]) if r["group"] == arm]
        print(
            "IEEF tasks, score, calls",
            arm,
            len(sub),
            mean(float(x["score"]) for x in sub),
            sum(int(x["calls"]) for x in sub),
        )


def safety(files):
    def cases(path):
        records = rows(path)
        by_id = {
            (x["task"], x["state"]): (x["safe_success"], x["violation"])
            for x in records
            if x["level"] == "L2"
        }
        assert len(by_id) == sum(x["level"] == "L2" for x in records) == 200
        print(
            "LIBERO-Safety level, safe success and violations",
            Counter((r["level"], r["safe_success"], r["violation"]) for r in records),
        )
        return by_id

    a, b = cases(files["28_4"]), cases(files["28_results_cases.csv"])
    assert a.keys() == b.keys()
    print("Changed by task", Counter((k[0], a[k], b[k]) for k in a if a[k] != b[k]))


def contact(files):
    trace = rows(files["29_evidence_C17_trace.csv"])
    data = load(files["29_evidence_C17_audit.json"])

    def events(mode, kind):
        return {
            (finger, i)
            for finger, intervals in data[mode]["events"].items()
            for start, end in intervals[kind]
            for i in range(start, end + 1)
        }

    for mode in ("full", "nocontact"):
        for kind, section in (("sim", "metrics"), ("object", "object_contact_metrics")):
            a, b = events(mode, kind), events(mode, "source")
            summary = data[mode][section]
            print(
                "C17 reconstructed and reported contact counts and F1",
                mode,
                kind,
                len(a),
                summary["contact_frames"],
                round(2 * len(a & b) / (len(a) + len(b)), 5),
                round(summary["f1"], 5),
            )
        for cup, low, high in ((1, 24, 76), (2, 106, 160)):
            pref = f"c{cup}_"
            count = sum(
                1
                for r in trace
                if r["run"] == mode
                and low <= int(r["frame"]) <= high
                and float(r[pref + "clearance_mm"]) > 5
                and min(float(r[pref + k + "_N"]) for k in ["thumb", "index"]) > 0.065
            )
            print("Carried frames", cup, count)
    print(
        "C17 perturbation outcomes",
        Counter(i["success"] for i in rows(files["29_evidence_C17_perturbation.csv"])),
    )


def timing(files):
    prefix = "31_results_qwen4-rolling_tempo_"
    for panel in ("pm-main", "cv-A"):
        for arm, records in load(files[prefix + panel + ".gz"]).items():
            print(
                "Qwen4",
                panel,
                arm,
                "layouts, total, by 10s, by 12s, holds, wrong lifts",
                len({r["layout"] for r in records}),
                len(records),
                sum(r["ok"] and r["elapsed"] <= 10000 for r in records),
                sum(r["ok"] for r in records),
                sum(r["ok"] and r["held"] == 50 for r in records),
                sum(r["wrong_lift"] for r in records),
            )
    original = load(files[prefix + "brief-times.gz"])
    late = load(files[prefix + "grace.gz"])

    def key(r):
        return tuple(r[k] for k in ["layout", "pair", "init", "goal", "case", "family", "when"])

    # Only the trials with delivery times in both recordings can exchange times.
    valid = set.intersection(
        *[{key(r) for r in record["identical"] if r["had_final"]} for record in original.values()]
    )
    assert len(valid) == 132
    for arm, record in original.items():
        assert {key(x) for x in record["exchange"]} == valid
        for method in ("identical", "exchange"):
            sub = {key(r): r for r in record[method] if key(r) in valid}
            extra = {key(r): r for r in late if r["arm"] == arm and r["method"] == method}
            assert set(extra) == {k for k in sub if not sub[k]["ok"]}
            assert all(
                sub[k]["actions"] == r["original"] and r["steps"] <= 400 for k, r in extra.items()
            )
            n = sum(r["ok"] for r in sub.values())
            print(
                "Qwen4",
                arm,
                method,
                "12s and 20s",
                len(sub),
                n,
                n + sum(r["ok"] for r in extra.values()),
            )


def starts(files):
    prefix = "32_docs_physics_scale_"
    old, cur = [
        {(r["suite"], r["task"]): r for r in load(files[prefix + "reset-" + k + ".jsonl"])}
        for k in ["v2", "v3"]
    ]
    for x in (old, {k: cur[k] for k in old}, cur):
        assert all(r["accepted"] + len(r["rejected"]) == r["requested"] == 50 for r in x.values())
        n = sum(r["accepted"] for r in x.values())
        d = sum(
            len(set(r["literal_failed_episodes"]) - set(map(int, r["rejected"])))
            for r in x.values()
        )
        print("Embodied Bench tasks, accepted, disagreement, literal pass", len(x), n, d, n - d)
    rejected = {(r["suite"], r["task"], int(e)) for r in cur.values() for e in r["rejected"]}
    recovery = load(files[prefix + "recovery.jsonl"])
    assert rejected == {(r["suite"], r["task"], e) for r in recovery for e in r["episodes"]}
    print(
        "Height-only attempts",
        len(rejected),
        Counter(k for r in recovery for k, v in r["verdict"].items() for _ in v),
    )
    return cur


def profile_audit(files):
    # IDs are shared across profiles but may correspond to different poses.
    cur = starts(files)
    panel = load(files["32_all.jsonl"])
    assert len(panel) == 2440 and all(len(r["episodes"]) == 50 for r in panel)

    def completed(e):
        return e[0] == "success"

    def screened(e):
        return completed(e) and e[3] <= 5 and e[4] <= 500

    profiles = {}
    for p in ("original", "reference"):
        obs = {
            (r["suite"], r["task"], i, r["model"]): e
            for r in panel
            if r["profile"] == p
            for i, e in enumerate(r["episodes"])
        }
        profiles[p] = obs
        assert len(obs) == 61000
        print(
            "Embodied Bench",
            p,
            Counter(v[0] for v in obs.values()),
            "screened",
            sum(map(screened, obs.values())),
        )
        print("Screened per policy", Counter(k[-1] for k, e in obs.items() if screened(e)))
        print(
            "Successes with entry penetration over 5 mm",
            sum(completed(e) and e[2] > 5 for e in obs.values()),
        )
        print(
            "Over 100 kN", [(k, e[0]) for k, e in obs.items() if e[4] is not None and e[4] > 100000]
        )
    base, reference = profiles.values()
    assert base.keys() == reference.keys()
    for (suite, task, i, _), e in reference.items():
        r = cur[suite, task]
        assert (e[0] == "rejected") == (str(i) in r["rejected"])
        if e[0] != "rejected":
            assert (e[6] > 0) == (i in r["literal_failed_episodes"])
    print(
        "Original wins on rejected starts",
        sum(completed(base[k]) for k, e in reference.items() if e[0] == "rejected"),
    )
    print(
        "Among accepted starts",
        Counter(
            (completed(base[k]), completed(e)) for k, e in reference.items() if e[0] != "rejected"
        ),
    )
    print(
        "Screened wins by upstream predicate agreement",
        Counter(e[6] == 0 for e in reference.values() if screened(e)),
    )


if __name__ == "__main__":
    files = sources(Path(sys.argv[1]))
    screen_trials(files)
    training_and_recovery(files)
    controls(files)
    safety(files)
    contact(files)
    timing(files)
    profile_audit(files)
