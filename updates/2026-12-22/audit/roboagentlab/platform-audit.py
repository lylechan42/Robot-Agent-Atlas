"""Inventory selected upstream source files and count declarations, without importing upstream code.

Run with Python 3.10+ from any directory. Use two public GitHub archives, in this order.
  base=https://codeload.github.com/RoboAgentLab/RoboAgentLab/tar.gz
  curl -fsSL "$base/908d969e8368dd909f24bf1373d45d0edd74e033" -o paper.tar.gz
  curl -fsSL "$base/04b86412e49c328f32eebdb9eb12f864c5c4c7fe" -o platform.tar.gz
  python3 platform-audit.py paper.tar.gz platform.tar.gz > inventory.tsv
  diff -u platform-audit.tsv inventory.tsv

Each file cell is SHA-256 of the archived file bytes, independent of archive compression.
A dash means that path or declaration source does not exist at the named revision.
The gate group includes all 13 local runtime TS imports and entry points at the later commit.
Counts are upstream registry declarations, including targets even if never run. A measured
target has a non-null reproduce[].measured field. No experiment results are inferred.
"""
import argparse
import csv
import hashlib
import json
import sys
import tarfile
from collections import Counter

PAPER = "908d969e8368dd909f24bf1373d45d0edd74e033"
PLATFORM = "04b86412e49c328f32eebdb9eb12f864c5c4c7fe"
TS = "packages/embodied/src/"
PY = "services/pi_embodied_services/"
REGISTRY = TS + "infra/modules/registry.json"
DECLARATIONS = TS + "infra/modules/papers/"
FILES = {
    "scope": [
        "README.md", "packages/embodied/README.md", "packages/embodied/docs/modules-and-papers.md",
        REGISTRY, DECLARATIONS + "sera.json", DECLARATIONS + "stagecraft.json",
    ],
    "gate": [TS + "infra/" + name + ".ts" for name in (
        "gate", "records", "eval-report", "modules/suites", "modules/index", "modules/run",
        "params", "real-path", "asset", "harness", "libraries", "tiers"
    )] + [TS + "modes/units/vocabulary.ts"],
    "rehearsal": [
        TS + "modes/code/index.ts", PY + "utils/code_exec.py", PY + "utils/sim_snapshot.py",
        *[PY + "robots/" + adapter + "/env_server.py"
          for adapter in ("libero", "metaworld", "robosuite", "maniskill")],
    ],
    "actor": [TS + name for name in (
        "robot.ts", "robots/maniskill/index.ts", "robots/maniskill/eval.sh",
        "capabilities/memory/index.ts", "capabilities/replay/index.ts",
    )],
    "data": [
        TS + "capabilities/flywheel.ts", TS + "modes/finetuned/sessions_to_sft.ts",
        *[PY + "flywheel/" + name + ".py" for name in ("episode", "specs", "export", "planner_export")],
    ],
    "development": [
        *[TS + "scripts/" + name + ".mjs" for name in ("gen-task", "reward-loop", "rl-report")],
        *[TS + "infra/" + name + ".ts" for name in ("gen-task", "reward-loop", "rl-report", "rl-train")],
        *[PY + "rl/" + name + ".py" for name in ("gen_task", "ppo", "train", "isolated", "sandbox")],
        TS + "scripts/reconstruct.mjs", PY + "scenes/reconstruct.py", PY + "scenes/env.py",
    ],
}
SELECTED = {path for group in FILES.values() for path in group}


def read_sources(archive, revision):
    prefix = f"RoboAgentLab-{revision}/"
    files = {}
    with tarfile.open(archive, "r|gz") as source:
        for entry in source:
            if not entry.isfile():
                continue
            if not entry.name.startswith(prefix):
                raise ValueError(f"Expected GitHub source archive for {revision}")
            name = entry.name[len(prefix):]
            if name in SELECTED or (name.startswith(DECLARATIONS) and name.endswith(".json")):
                if name in files:
                    raise ValueError(f"Duplicate upstream path {name}")
                files[name] = source.extractfile(entry).read()
    if "README.md" not in files:
        raise ValueError(f"Missing root README at {revision}")
    return files


def counts(files):
    metrics = {}
    if REGISTRY in files:
        modules = json.loads(files[REGISTRY])["modules"]
        metrics["modules.total"] = len(modules)
        for key, prefix in (("modules", ""), ("env", "env/"), ("evo", "evo/")):
            states = Counter(m["state"] for m in modules if m["id"].startswith(prefix))
            for state in ("exists", "partial", "planned"):
                metrics[f"{key}.{state}"] = states[state]
    papers = [json.loads(files[path]) for path in files if path.startswith(DECLARATIONS)]
    if papers:
        modes = Counter(p["mode"] for p in papers)
        metrics["declarations.total"] = len(papers)
        for mode in ("native", "bridge", "catalog"):
            metrics[f"declarations.{mode}"] = modes[mode]
        metrics["declarations.with_targets"] = sum(bool(p["reproduce"]) for p in papers)
        targets = [target for p in papers for target in p["reproduce"]]
        metrics["targets.total"] = len(targets)
        for level, n in sorted(Counter(t["level"] for t in targets).items()):
            metrics[f"targets.{level}"] = n
        metrics["targets.measured"] = sum(t["measured"] is not None for t in targets)
    return metrics


def digest(files, path):
    return hashlib.sha256(files[path]).hexdigest() if path in files else "-"


def main():
    parser = argparse.ArgumentParser(description="Static source inventory of two RoboAgentLab revisions")
    parser.add_argument("paper")
    parser.add_argument("platform")
    args = parser.parse_args()
    old = read_sources(args.paper, PAPER)
    new = read_sources(args.platform, PLATFORM)
    if missing := SELECTED - new.keys():
        raise ValueError(f"Missing files at platform revision: {sorted(missing)}")
    row = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n").writerow
    row(["scope", "metric_or_path", "paper", "platform", "comparison"])
    row(["version", "commit", PAPER, PLATFORM, "-"])
    a, b = counts(old), counts(new)
    for key in dict.fromkeys([*a, *b]):
        row(["registry", key, a.get(key, "-"), b.get(key, "-"), "-"])
    for group, paths in FILES.items():
        for path in paths:
            first, second = digest(old, path), digest(new, path)
            change = "added_path" if first == "-" else ("unchanged" if first == second else "changed")
            row([group, path, first, second, change])


if __name__ == "__main__":
    main()
