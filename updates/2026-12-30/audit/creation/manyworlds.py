"""Check ManyWorlds v1 tables and released metadata. No media or training required."""
import argparse
from collections import Counter, defaultdict
from hashlib import sha256
import json
from pathlib import Path
from statistics import median

from lxml import html
import pyarrow.parquet as pq


def check(ok, what):
    if not ok:
        raise ValueError(what)


def read_table(doc, anchor):
    node, = doc.xpath('//*[@id=$id]', id=anchor)
    labels, *rows = [
        [" ".join(c.text_content().split()) for c in row.xpath("./th | ./td")]
        for row in node.xpath(".//tr")
    ]
    data = {row[0]: [float(x.replace(",", "")) for x in row[1:]] for row in rows}
    check(len(data) == len(rows) and all(len(row) == len(labels) for row in rows), anchor)
    return labels[1:], data


def metadata(root, doc):
    fields = ["source_id", "source_domain", "embodiment", "sim_or_real", "camera"]
    sources = pq.read_table(root / "sources.parquet",
                            columns=fields + ["action_kind", "n_pairs", "signal_frames",
                                              "num_frames", "signals_sha256"]).to_pylist()
    by_id = {r["source_id"]: r for r in sources}
    check(len(by_id) == len(sources) == len({r["signals_sha256"] for r in sources}), "source identity")
    for r in sources:
        check(r["num_frames"] == r["signal_frames"], "signal length")
    units, video_sha, original, requests, edits = set(), set(), set(), set(), set()
    uses, kinds, worlds = Counter(), Counter(), Counter()
    tiers, coverage = defaultdict(Counter), defaultdict(Counter)
    duplicate_links = []
    aliases = Counter()
    repeated = frames = 0
    cols = fields + ["unit_id", "video", "alignment", "gate", "evidence",
                     "original_source_id", "near_duplicate_of", "request_id", "edit_text"]
    for batch in pq.ParquetFile(root / "pairs.parquet").iter_batches(batch_size=1024, columns=cols):
        for row in batch.to_pylist():
            key = row["source_id"]
            src = by_id[key]
            check(all(src[f] == row[f] for f in fields), "source metadata")
            uses[key] += 1
            worlds[src["sim_or_real"]] += 1
            kinds[src["action_kind"]] += 1
            units.add(row["unit_id"])
            requests.add((key, row["request_id"]))
            edits.add((key, row["edit_text"]))
            original.add(row["original_source_id"] or key)
            if row["original_source_id"]:
                aliases[row["original_source_id"], key] += 1
            if row["near_duplicate_of"]:
                duplicate_links.append(row["near_duplicate_of"])

            video = json.loads(row["video"])
            video_sha.add(video["sha256"])
            idx = row["alignment"]["source_frame_index"]
            check(video["fps"] == 24 and video["frames"] == len(idx), "frame count")
            check(idx[0] == 0 and idx[-1] == src["signal_frames"] - 1 and idx == sorted(idx),
                  "frame mapping")
            repeated += len(set(idx)) < len(idx)
            frames += len(idx)

            gate, ev = json.loads(row["gate"]), json.loads(row["evidence"])
            check((gate["version"], gate["status"]) == ("gate_rule_v11", "accepted"), "gate")
            complete = (ev["object_scored"] and ev["edit_scored"]
                        and ev["camera"] in ("sift", "struct") and ev["motion"] in ("v7", "v8"))
            strict = complete and ev["inside_motion_domain"] is True
            check((complete, strict) == (ev["all_checks"], ev["strict"]), "evidence flags")
            check(ev["tier"] == ("strict" if strict else "all_checks" if complete else "partial"),
                  "tier")
            for tier, keep in [("released", True), ("all checks", complete), ("strict", strict)]:
                if keep:
                    tiers[tier][key] += 1
                    coverage[src["source_domain"]][tier] += 1
                    coverage[src["sim_or_real"]][tier] += 1
                    coverage["all"][tier] += 1

    check(uses == {k: r["n_pairs"] for k, r in by_id.items()}, "reuse per source")
    n = sum(uses.values())
    check(len(units) == len(video_sha) == len(edits) == n == 80894, "pair identity")
    check(len(original) == 6414 and len(by_id) == 6413 and list(aliases.values()) == [8],
          "source consolidation")
    check(len(duplicate_links) == n - len(requests) == 4 and set(duplicate_links) <= units,
          "duplicate request links")
    print(f"Original source IDs {len(original)}, stored source IDs {len(by_id)}.")
    print(f"Eight pairs redirected. Repeated source/request IDs {len(duplicate_links)}.")
    print("All pair IDs, video digest fields and source/edit text keys are unique.")
    print(f"Variants per stored source: {min(uses.values())} to {max(uses.values())}, "
          f"median {median(uses.values())}, mean {n / len(uses):.2f}.")
    print(f"At least two variants: {sum(v >= 2 for v in uses.values())}/{len(uses)} sources.")
    print("Pairs by origin:", sorted(worlds.items()))
    print("Pairs by action_kind:", sorted(kinds.items()))
    print(f"{frames} frame references, {frames / 24 / 3600:.2f} hours at output fps.")
    print(f"{repeated} pairs have repeated indices. All maps are nondecreasing and in range.")
    for label, group in tiers.items():
        bodies = {by_id[k]["embodiment"] for k in group}
        domains = {by_id[k]["source_domain"] for k in group}
        print(f"{label}: {sum(group.values())} pairs, {len(group)} sources, "
              f"{len(bodies)} embodiment labels, {len(domains)} domains")
    _, table = read_table(doc, "A2.T5")
    labels = {"YAM (MolmoAct2)": "yam", "RoboMIND 2.0": "robomind2", "Simulated": "sim"}
    check(len(coverage) == len(table) == 17, "coverage groups")
    for name, (released, full, strict) in table.items():
        domain = labels.get(name, name.lower().replace("-", "_"))
        check(coverage[domain]["released"] == released, name)
        for k, value in [("all checks", full), ("strict", strict)]:
            check(round(100 * coverage[domain][k] / released, 1) == value, (name, k))
    print("Table S5: 14 domain rows and three totals matched.")


def exact(percent, size):
    possible = [i for i in range(size + 1) if round(100 * i / size, 1) == percent]
    check(len(possible) == 1, (percent, size))
    return possible[0]


def controls(doc):
    labels, data = read_table(doc, "S8.T5")
    print("Table 5 | RoboTwin success totals inferred from six settings of 600 trials")
    for name, row in data.items():
        total = sum(exact(rate, 600) for rate in row[:-1])
        check(round(total / 36, 1) == row[-1], name)
        print(f"  {name}: {total}/3600 = {total / 36:.1f}%")
    check(all(a > b for a, b in zip(data["Verified (ours)"][:-1], data["Unverified"][:-1])),
          "six settings")
    _, pool = read_table(doc, "S8.T6")
    check(pool["Total"] == [sum(row[i] for name, row in pool.items() if name != "Total")
                            for i in range(6)], "Table 6 totals")
    print("Table 6 | drawn, screened, shared:", *map(int, pool["Total"][1:4]))
    labels, rows = read_table(doc, "S8.T9")
    print("Table 9 | separate hardware comparison, 60 trials per condition")
    clean = rows.pop("Clean")
    for i, label in enumerate(labels):
        shifted = [exact(r[i], 60) for r in rows.values()]
        print(f"  {label}: clean {exact(clean[i], 60)}/60, shifts {shifted}, "
              f"combined {sum(shifted)}/180 = {sum(shifted) / 1.8:.1f}%")
    print("These totals cannot recover trial-level pairings or variation over training runs.")


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("inputs", type=Path)
    root = cli.parse_args().inputs
    paper = "2612.43752v1.html"
    for file in [paper, "pairs.parquet", "sources.parquet"]:
        print(sha256((root / file).read_bytes()).hexdigest(), file)
    article = html.parse(str(root / paper), html.HTMLParser(encoding="utf-8"))
    controls(article)
    metadata(root, article)
