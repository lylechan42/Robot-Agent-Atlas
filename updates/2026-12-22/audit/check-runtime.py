"""Verify reported runtime aggregates from public data only. No model execution."""
from argparse import ArgumentParser
from csv import DictReader
from hashlib import sha256
import json
from pathlib import Path
import re
from statistics import mean
from urllib.request import urlopen


def read_inputs(local):
    data = {}
    with Path(__file__).with_name("runtime-inputs.tsv").open(encoding="utf-8") as manifest:
        for row in DictReader(manifest, delimiter="\t"):
            url = row["url"]
            if local:
                _, _, host, org, repo, _, path = url.split("/", 6)
                payload = (local / f"{org}__{repo}" / path.replace("/", "__")).read_bytes()
            else:
                with urlopen(url, timeout=45) as source:
                    payload = source.read()
            if sha256(payload).hexdigest() != row["sha256"]:
                raise ValueError(f"Digest mismatch for {url}")
            data[row["key"]] = payload.decode("utf-8")
    return data


def smol(data):
    raw = json.loads(data["smol-latency"])
    tasks = re.findall(r"^\| (\d) \| (\d+) / 20 \|", data["smol-tasks"], re.MULTILINE)
    if [int(k) for k, _ in tasks] != list(range(10)) * 2 or raw["shape"] != [50, 7]:
        raise ValueError("Unexpected SmolVLA task or action dimensions")
    horizon = raw["generated_action_horizon"]
    print("SmolVLA fixed input, request to host action chunk. Separate LIBERO-Object rollouts, one action used per call.")
    for backend, task_rows in [("python", tasks[10:]), ("cpp_q8_0", tasks[:10])]:
        samples = raw[backend]["samples_ms"]
        per_task = [int(n) for _, n in task_rows]
        count = sum(per_task)
        if (len(samples) != raw["measurement_plan"]["n"]
                or count != raw["success"][backend]["successes"]
                or raw["success"][backend]["episodes"] != len(per_task) * 20):
            raise ValueError("Inconsistent SmolVLA summaries")
        print(f"{backend}: n={len(samples)}, mean {mean(samples):.3f} ms/request, "
              f"{mean(samples)/horizon:.3f} ms/generated step at horizon {horizon}, "
              f"success {count}/200, by task {per_task}")


def discrete_count(n, fraction):
    value = n * fraction
    if abs(value - round(value)) > 1e-5:
        raise ValueError("Cannot recover an integer number of predictions")
    return round(value)


def flow(data):
    times = {r["variant"]: float(r["ms"]) for r in DictReader(data["flow-latency"].splitlines())
             if r["batch"] == "1" and r["steps"] == "4"}
    triton = times["triton + cuda graph"]
    print(f"RosVLA cached inputs, batch 1, four steps. Triton + graph median {triton} ms")
    for baseline in ["pytorch", "pytorch + cuda graph"]:
        print(f"{baseline}: median {times[baseline]} ms, gain {times[baseline]/triton:.4f}x")
    records = json.loads(data["flow-eval"])
    n = sum(r["n"] for r in records)
    same = sum(discrete_count(r["n"], r["same_action"]) for r in records)
    print(f"Offline discrete predictions across {len(records)} scenarios: {same}/{n} agree")
    for backend in ["pytorch", "triton"]:
        count = sum(discrete_count(r["n"], r[backend]["accuracy"]) for r in records)
        macro = mean(r[backend]["accuracy"] for r in records)
        print(f"{backend}: {count}/{n} correct, micro {count/n:.2%}, macro {macro:.2%}")


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--local", type=Path, help="Optional pre-fetched inputs under ORG__REPO/path__file")
    inputs = read_inputs(parser.parse_args().local)
    smol(inputs)
    flow(inputs)
