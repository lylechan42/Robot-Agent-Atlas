"""Recount reported SmolVLA LIBERO outcomes and read timing summaries (arXiv 2609.14146v2).

Standard library only. Pass --local PATH to read a checkout containing results/.
Without this option, fetch immutable JSON from the authors' public repository.
Does not run models, rebuild ONNX, or verify physical state equality.
"""
from argparse import ArgumentParser
from collections import Counter
from hashlib import sha256
from pathlib import Path
from urllib.request import urlopen
import csv
import json

BASE = ("https://raw.githubusercontent.com/rafiqul713/smolvla-libero-onnx/"
        "11f9afad003d3888320df5cea811be5ca6041ae2/")
MANIFEST = Path(__file__).with_name("smolvla-inputs.tsv")


def load(root):
    data = {}
    with MANIFEST.open(encoding="utf-8") as f:
        for row in csv.DictReader(f, delimiter="\t"):
            key = row["path"]
            if root:
                raw = (root / key).read_bytes()
            else:
                with urlopen(BASE + key, timeout=45) as response:
                    raw = response.read()
            if sha256(raw).hexdigest() != row["sha256"]:
                raise ValueError("Hash mismatch for " + key)
            data[key.removeprefix("results/")] = json.loads(raw)
    return data


def main_counts(run, suite):
    counts = {}
    for task in run["per_task"]:
        trials = task["metrics"]["successes"]
        task_id = task["task_id"]
        if task_id in counts or task["task_group"] != suite or len(trials) != 10:
            raise ValueError("Unexpected main evaluation task or trial count")
        if not all(isinstance(value, bool) for value in trials):
            raise ValueError("Invalid success flag")
        counts[task_id] = sum(trials)
    if set(counts) != set(range(10)):
        raise ValueError("Incomplete suite")
    return counts


def paired_counts(run, suite, tasks):
    if run["suite"] != suite or run["seed"] != 42 or run["num_episodes_per_task"] != 30:
        raise ValueError("Unexpected paired protocol")
    flags = {}
    for task in run["per_task"]:
        tid = task["task_idx"]
        if task["task_description"] != tasks[tid]["instruction"]:
            raise ValueError("Task order or text mismatch")
        for trial in task["episodes"]:
            key = (tid, trial["ep"])
            if key in flags or not isinstance(trial["success"], bool):
                raise ValueError("Invalid episode")
            flags[key] = trial["success"]
    if set(flags) != {(task, i) for task in range(10) for i in range(30)}:
        raise ValueError("Incomplete paired suite")
    if sum(flags.values()) != run["total_success"]:
        raise ValueError("Incorrect author sum")
    return flags


def audit(data):
    print("Main protocol", data["baseline_summary.json"]["eval_protocol"])
    for width in (16, 24, 32):
        bench = data[f"lang_ablation/w{width}/latency.json"]
        print("ONNX-only timing summary", width, "warmups", bench["warmup"],
              "iterations", bench["iters"], "reported p99 ms", bench["p99_ms"])
    for suite in ("libero_spatial", "libero_object"):
        tasks = {r["task_id"]: r for r in data["lang_ablation/truncation_stats.json"]["suites"][suite]["tasks"]}
        truncated = {key for key, val in tasks.items() if val["n_tokens_fed"] > 16}
        print(suite, "tasks longer than 16", sorted(truncated))
        print("Main: setting, successes/100, successes on >16-token tasks, successes on remaining tasks")
        for kind in ("fp32_pytorch", "fp16_trt", "int8_trt", "lang_ablation/w24", "lang_ablation/w32"):
            counts = main_counts(data[f"{kind}/{suite}/eval_info.json"], suite)
            print(kind, sum(counts.values()), sum(counts[i] for i in truncated),
                  sum(counts[i] for i in counts.keys() - truncated))
        pair = data[f"verify/fp16_{suite}_30eps.json"]
        a, b = pair["original"], pair["optimized"]
        fields = ("seed", "max_steps", "resize_size", "replan_steps", "num_steps_wait")
        if any(a[k] != b[k] for k in fields):
            raise ValueError("Paired settings differ")
        print("Paired settings", {k:a[k] for k in fields})
        x, y = paired_counts(a, suite, tasks), paired_counts(b, suite, tasks)
        print("Paired: group, n, PyTorch, width-16 ONNX, gains, losses, both, neither")
        for group, ids in (("all", tasks.keys()), (">16", truncated), ("<=16", tasks.keys() - truncated)):
            c = Counter((x[k], y[k]) for k in x if k[0] in ids)
            if c:
                gains, losses, both, neither = (c[False, True], c[True, False], c[True, True], c[False, False])
                print(group, c.total(), losses + both, gains + both, gains, losses, both, neither)


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--local", type=Path)
    audit(load(parser.parse_args().local))
