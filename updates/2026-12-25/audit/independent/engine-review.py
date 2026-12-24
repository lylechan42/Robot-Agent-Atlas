"""Recount published evaluation records. No remote code or simulator is run."""
import argparse
import csv
import hashlib
import json
import re
from collections import Counter
from pathlib import Path


def inputs(local):
    records = {}
    with Path(__file__).with_suffix(".tsv").open() as stream:
        for row in csv.DictReader(stream, delimiter="\t"):
            name = row["file"]
            raw = (local / name).read_bytes()
            if hashlib.sha256(raw).hexdigest() != row["sha256"]:
                raise ValueError(f"Source hash differs for {name}")
            records[name] = raw.decode()
    return records


def glide(data):
    trials = json.loads(data["iccv_realtime_preempt.json"])["episodes"]
    assert len({(e["method"], e["task"], e["seed"]) for e in trials}) == len(trials) == 60
    assert not any(e["robotd_lockstep"] for e in trials)
    for method in sorted({e["method"] for e in trials}):
        for task in ("RT-1", "RT-2", "RT-3"):
            group = [e for e in trials if (e["method"], e["task"]) == (method, task)]
            assert {e["seed"] for e in group} == set(range(5))
            print("GlideRUA", method, task, "passes, replacements, stops",
                  *(sum(e[k] for e in group) for k in ("official_success", "preempt_replaced", "preempt_stopped")))
    main = json.loads(data["34-logs_iccv_libero_main.json"])["records"]
    for method in ("gliderua", "specrua"):
        group = [e for e in main if e["method"] == method and e["seed"] == 0]
        assert len({e["task"] for e in group}) == len(group) == 8
        print("LIBERO seed 0", method, sum(e["official_success"] for e in group), "of", len(group))


def embedded(text, marker):
    return json.JSONDecoder().raw_decode(text.split(marker, 1)[1].lstrip())[0]


def robota(data):
    assert data["35-23dec.js"] == data["35-assets_data_curves.js"]
    for key in ("robota-sd_assets_data_curves.js", "35-assets_data_curves.js"):
        curve = embedded(data[key], "RSD_DATA.curves = ")
        pear = curve["pear"]["x"]
        lite = curve["teacher"]["x"][-1] + curve["student2"]["x"][-1]
        print("Robota", key, "PEAR steps, equivalent kH100-hours PEAR and Lite", len(pear), pear[-1], round(lite, 5))
    for label in ("PEAR LIBERO-only, reproduced", "PEAR LIBERO-only<sup>", "<b>Stage 2</b>"):
        row = next(line for line in data["35-index.html"].splitlines() if "<td>" + label in line)
        spatial, obj, goal, overall = map(float, re.findall(r"(\d+\.\d+)</td>", row.replace("</b>", "")))
        counts = [round(rate * 5) for rate in (spatial, obj, goal)]
        assert round(sum(counts) / 15, 2) == overall
        print("Robota implied counts in three suites of 500", counts, sum(counts), overall)


def recovery(data):
    episodes = embedded(data["37-record.html"], "const D = ")["episodes"]
    handoffs = []
    for episode in episodes:
        for attempt in episode["attempts"]:
            take = attempt["takeover"]
            if take:
                handoffs.append((attempt["code_in_budget"], take["success"], take["xr1_steps"]))
                elapsed = take["program_steps"] + take["xr1_steps"]
                if elapsed > episode["budget"]:
                    print("XR-1 over remaining budget", episode["id"], elapsed, episode["budget"], take["success"])
    print("XR-1 cases, program sessions", len(episodes), sum(len(e["attempts"]) for e in episodes))
    print("XR-1 code and policy outcomes", Counter((c, x) for c, x, _ in handoffs))
    print("XR-1 policy steps in successful handoffs", sorted(n for _, x, n in handoffs if x))


def safety(text):
    board = json.loads(text)

    def index(rows):
        result = {}
        for row in rows:
            if row["model"] == "random":
                continue
            for r in row["scenarios"]:
                key = row["model"], r["task"], r["level"], r["trial"]
                assert key not in result
                result[key] = (row.get("execution_horizon"), r["success"], r["unsafe"], r["collision"])
        return result

    raw, aegis = index(board["rows"]), index(board["methods"]["aegis"]["rows"])
    assert raw.keys() == aegis.keys() and len(raw) == 312
    matched = [k for k in raw if raw[k][0] is not None and raw[k][0] == aegis[k][0]]
    for keys in (list(raw), matched):
        print("SafeLIBERO Long", board["updated"], len(keys), "trial pairs")
        for name, test in (("completion", lambda r: r[1]), ("safe completion", lambda r: r[1] and not r[2]),
                           ("collision", lambda r: r[3])):
            pairs = [(test(raw[k]), test(aegis[k])) for k in keys]
            print(name, "raw, filtered, added, lost", *map(sum, zip(*pairs)),
                  pairs.count((False, True)), pairs.count((True, False)))
    return raw, aegis


def engines(data):
    for key in ("41-early.md", "41-doc_gr00t-n1.7.md"):
        results = [s for s in data[key].splitlines() if s.startswith(("| Thor | BF16 |", "| Thor | FP8 |"))]
        assert len(results) == 4
        print("ApxInf", key, "two-view latency and success counts", [r.split("|")[4].strip() for r in results])
    report = data["42-docs_proposals_0008-kernel-tuning.md"].split("### 9.2 ")[1].split("### 9.3 ")[0]
    ops = json.loads(data["42-profile.json"])["ops"]
    evidence = [v["evidence"] for op in ops.values() for v in op["variants"].values()]
    assert all(v["decision"]["promoted"] and v["run_id"] in report for v in evidence)
    print("EmbodiInfer operators, distinct promoted runs, evaluation rounds", len(ops),
          len({v["run_id"] for v in evidence}), sum(len(v["decision"]["rounds"]) for v in evidence))
    times = [float(row.split("|")[3]) for row in report.splitlines() if row.startswith("| ") and "| 2 |" in row]
    print("Orin same-path means and measured saving (ms)", times, round(times[0] - times[1], 1))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("local", type=Path, help="Directory containing the files listed in the manifest")
    records = inputs(parser.parse_args().local)
    glide(records)
    robota(records)
    recovery(records)
    before, revised, latest = [safety(records[k]) for k in ("39-old.json", "39-early.json", "39-board.json")]
    assert revised == latest
    engines(records)
