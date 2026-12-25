"""Read the public tables and replay logs listed in hf-inputs.tsv. No simulation."""
from collections import Counter
import csv
import hashlib
import io
import json
from pathlib import Path
import sys


def load(root):
    files = {}
    with Path(__file__).with_name("hf-inputs.tsv").open() as stream:
        for row in csv.DictReader(stream, delimiter="\t"):
            content = (root / row["name"]).read_bytes()
            if hashlib.sha256(content).hexdigest() != row["sha256"]:
                raise ValueError(row["name"])
            files[row["name"]] = content.decode("utf-8-sig")
    return files


def table(text):
    return list(csv.DictReader(io.StringIO(text)))


def reconstruction(files):
    tasks = table(files["lib40-comparison_tasks.csv"])
    by_task = {r["task"]: r for r in tasks}
    assert len(by_task) == len(tasks) == 40
    logs = [json.loads(files[f"old-tasks_{task}_action_check.json"]) for task in by_task]
    for log in logs:
        row = by_task[log["scene"]]
        assert log["official"]["steps"] == log["reconstructed"]["steps"]
        for side, key in [("official", "official_open_loop"), ("reconstructed", "calibrated_open_loop")]:
            assert int(row[key]) == log[side]["ever"] == bool(log[side]["goal_steps"])
    print("Resets", sum(int(r["restored_starts"]) for r in tasks))
    for field in ["ever", "terminal"]:
        print(field, Counter((r["official"][field], r["reconstructed"][field]) for r in logs))
    print("Lost by last action", [(r["scene"], side, r[side]["goal_steps"][-1], r[side]["steps"])
          for r in logs for side in ("official", "reconstructed") if r[side]["ever"] and not r[side]["terminal"]])
    stops = table(files["lib40-comparison_stops-by-task.csv"])
    assert len(stops) == 40 and {r["task"] for r in stops} == by_task.keys()
    print("Stopped", Counter(r["status"] for r in stops))
    print("Requests", [sum(int(r[k]) for r in stops) for k in ("initial_requests", "after_first", "after_second")])
    repeated = sum(len(set(r["first_indices"].split()) & set(r["second_indices"].split())) for r in stops)
    print("Repeated frames", repeated, "of", sum(len(r["second_indices"].split()) for r in stops))
    requests = table(files["lib40-comparison_last-requests.csv"])
    matched = [r["task"] for r in requests if any(word in r["requested_view"]
               for word in ("侧视", "俯视", "侧上方", "正上方", "腕部", "侧面"))]
    print("View keywords", len(matched), "of", len(requests), "across", len(set(matched)), "tasks")


def spar(files):
    rows = [json.loads(line) for line in files["spart-results.jsonl"].splitlines()]
    ids = {f"{suite}-{t:02d}-{i:02d}" for suite in ("goal", "spatial", "object", "long")
           for t in range(10) for i in range(50)}
    assert len(rows) == 2000 and {r["sample"] for r in rows} == ids
    print("SPAR", Counter(r["end_reason"] for r in rows))
    past = [r for r in rows if r["turns"] > 60]
    print("Past turn 60", len(past), [(r["sample"], r["turns"]) for r in past if r["success"]])
    print("Recorded successes through turn 60", sum(r["success"] and r["turns"] <= 60 for r in rows))


def memory(files):
    rows = table(files["q-robot_five_settings.csv"])
    starts = {(r["task"], r["scene"]) for r in rows}
    assert len(rows) == 240 and len(starts) == 24
    print("Qwen outcomes", Counter(r["status"] for r in rows))
    for model, setting in sorted({(r["model"], r["setting"]) for r in rows}):
        subset = [r for r in rows if (r["model"], r["setting"]) == (model, setting)]
        assert {(r["task"], r["scene"]) for r in subset} == starts
        print(model, setting, "success, repeats, failed turns", sum(r["success"] == "True" for r in subset),
              sum(int(r["repeated_actions"]) for r in subset), sum(int(r["failed_turns"]) for r in subset))
    aggregate = json.loads(files["q-results.json"])
    for group in aggregate.values():
        if isinstance(group, list) and group and "episodes_with_grasp" in group[0]:
            print("Author aggregate grasp counts", [r["episodes_with_grasp"] for r in group])
    other = table(files["q-robot_full_240.csv"])
    print("Separate 118 second runs", Counter(r["model"] for r in other if r["success"] == "1"))


if __name__ == "__main__":
    data = load(Path(sys.argv[1]))
    reconstruction(data)
    spar(data)
    memory(data)
