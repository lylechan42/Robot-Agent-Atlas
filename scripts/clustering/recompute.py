"""Recompute Robot Agent Atlas clusters from network.json and the frozen embeddings."""
import argparse
import json
import math
import os
import random
import re
import statistics
from collections import Counter
from pathlib import Path

# Floating-point differences accumulate over hundreds of layout iterations.
if __name__ == "__main__":
    os.environ["OPENBLAS_NUM_THREADS"] = "1"

try:
    import igraph as ig
    import numpy as np
except ModuleNotFoundError as exc:
    raise SystemExit(f"{exc}. See scripts/clustering/README.md for the optional dependencies.") from exc

ROOT = Path(__file__).resolve().parents[2]


def normalize(rows):
    return rows / np.maximum(1e-12, np.linalg.norm(rows, axis=1, keepdims=True))


def load_similarity(path, records):
    ids = [r["id"] for r in records]
    with np.load(path) as vectors:
        keys = vectors["ids"].tolist()
        titles, descriptions = vectors["titles"], vectors["descriptions"]
    lookup = {key: i for i, key in enumerate(keys)}
    if len(set(ids)) != len(ids) or len(lookup) != len(keys):
        raise ValueError("Duplicate ID in records or vectors")
    missing = set(ids) - lookup.keys()
    if missing:
        raise ValueError(f"Missing vectors for {len(missing)} IDs: {sorted(missing)[:10]}")
    if titles.ndim != 2 or titles.shape != descriptions.shape or len(keys) != len(titles):
        raise ValueError("Expected one title and one description vector of the same width for each ID")
    order = [lookup[key] for key in ids]
    titles, descriptions = titles[order], descriptions[order]
    for matrix in (titles, descriptions):
        valid = np.isfinite(matrix).all(axis=1) & np.any(matrix != 0, axis=1)
        if not valid.all():
            raise ValueError(f"Invalid vector for {ids[valid.argmin()]}")
    # Combine with the original precision before converting the normalized result to float64.
    emb = normalize(.4 * titles + .6 * descriptions).astype(float)
    return emb @ emb.T


def neighbors(weights):
    keep = np.argsort(-weights, axis=1)[:, :12]
    out = np.zeros_like(weights)
    ix = np.arange(len(weights))[:, None], keep
    out[ix] = weights[ix]
    return np.maximum(out, out.T)


def paper_graph(records, papers, sim):
    n = len(papers)
    local = {k: i for i, k in enumerate(papers)}
    text = sim[np.ix_(papers, papers)]
    np.fill_diagonal(text, 0)
    text = neighbors(np.maximum(0, text) ** 4)
    cites = np.zeros((n, n))
    for i, k in enumerate(papers):
        for j in records[k]["o"]:
            if j not in local:
                raise ValueError(f"{records[k]['id']} cites an invalid paper index {j}")
            cites[i, local[j]] = 1
    direct = np.maximum(cites, cites.T)
    weighted = normalize(cites * np.log((n + 1) / (1 + cites.sum(0))))
    shared = weighted @ weighted.T
    shared[cites @ cites.T < 2] = 0
    np.fill_diagonal(shared, 0)
    shared = neighbors(shared)
    # Normalize each layer globally so its total contribution matches its weight.
    layers = (text, direct, shared)
    if any(m.sum() <= 0 for m in layers):
        raise ValueError("Need text links, direct citations and pairs sharing at least two citations")
    graph = sum(c * m / m.sum() for c, m in zip((.55, .25, .20), layers)) * n
    if not np.isfinite(graph).all() or np.min(graph.sum(1)) <= 0:
        raise ValueError("Nonfinite weights or isolated papers")
    return graph, text, shared


def leiden(weights, resolution, seeds):
    i, j = np.nonzero(np.triu(weights, 1))
    graph = ig.Graph(len(weights), list(zip(i.tolist(), j.tolist())))
    edge_weights = weights[i, j].tolist()
    trials = []
    for seed in range(seeds):
        ig.set_random_number_generator(random.Random(seed))
        part = graph.community_leiden(objective_function="modularity", weights=edge_weights,
                                      resolution=resolution, n_iterations=-1)
        trials.append((part.quality, seed, part.membership))
    return sorted(trials, reverse=True)


def ari(x, y):
    """Adjusted Rand index, invariant to community numbering."""
    def pairs(z):
        return sum(v * (v - 1) // 2 for v in Counter(z).values())

    xx, yy = pairs(x), pairs(y)
    expected = xx * yy / (len(x) * (len(x) - 1) / 2)
    denom = .5 * (xx + yy) - expected
    return (pairs(zip(x, y)) - expected) / denom if denom else 1.0


def partition(graph, text):
    trials = leiden(graph, 1, 32)
    quality, seed, members = trials[0]
    stats = {}
    for key, runs in [("default", trials), ("0.8", leiden(graph, .8, 12)),
                      ("1.2", leiden(graph, 1.2, 12)), ("text", leiden(text, 1, 12))]:
        scores = [ari(members, u) for _, s, u in runs if key != "default" or s != seed]
        counts = Counter(str(len(set(m))) for _, _, m in runs)
        stats[key] = [len(set(runs[0][2])), dict(counts), round(statistics.median(scores), 3),
                      round(ari(members, runs[0][2]), 3)]
    order = [label for label, _ in Counter(members).most_common()]
    labels = np.array([order.index(k) for k in members])
    stability = np.zeros(len(members))
    # In each run, match a reference community to the most frequent label among its members.
    for _, _, u in trials:
        u = np.array(u)
        for c in range(len(order)):
            ix = labels == c
            match = Counter(u[ix]).most_common(1)[0][0]
            stability[ix] += (u[ix] == match) / len(trials)
    return labels, stability, dict(quality=quality, seed=seed, stats=stats)


def sqdist(x):
    q = (x * x).sum(1)
    return np.maximum(q[:, None] + q - 2 * x @ x.T, 0)


def paper_layout(graph):
    """Spectral start, then force layout without any community or label constraints."""
    mass = graph.sum(1)
    _, basis = np.linalg.eigh(graph / np.sqrt(mass[:, None] * mass))
    x = basis[:, [-2, -3]] / np.sqrt(mass[:, None])
    x /= x.std(0)
    force = graph ** 1.28
    d = force.sum(1)
    rep = d ** .78
    for t in range(380):
        r2 = sqdist(x) + .00028
        pull = force / np.sqrt(r2 + .012)
        push = (rep[:, None] * rep) * (d.sum() / rep.sum() ** 2) * .9 / r2
        f = pull - push
        v = (f @ x - f.sum(1)[:, None] * x) / d[:, None] - .035 * x
        max_step = .088 * (1 - t / 380) + .002
        x += v * np.minimum(1., max_step / np.maximum(1e-8, np.linalg.norm(v, axis=1)))[:, None]
        x -= x.mean(0)
    _, direction = np.linalg.eigh(x.T @ x)
    x = x @ direction[:, ::-1]
    x /= np.maximum(1e-8, np.linalg.norm(x, axis=1))[:, None] ** .34
    return (x - x.min(0)) / np.ptp(x, axis=0)


def layout(records, papers, sim, graph):
    x = paper_layout(graph)
    pts = np.zeros((len(records), 2))
    pts[papers] = x
    rng = np.random.default_rng(82)
    attach = {}
    for i, z in enumerate(records):
        if z["type"] == "paper":
            continue
        direct = [j for j, label in z["resources"] if not label.startswith("Editorial comparison")
                  and records[j]["type"] == "paper" and z["type"] != "collection"]
        if direct:
            j = direct[0]
            pts[i] = pts[j] + rng.normal(0, .014, 2)
        else:
            s = sim[i, papers]
            peers = np.argsort(-s)[:5]
            j = int(papers[peers[0]])
            weights = np.exp(22 * (s[peers] - s[peers[0]]))
            pts[i] = .63 * pts[j] + .37 * np.average(x[peers], weights=weights, axis=0) + rng.normal(0, .017, 2)
        attach[i] = (j, bool(direct))

    # Apply the same collision relief to the full plane, including attached sources.
    pts *= np.array([1.44, 1.])
    sizes = np.array([.0132 + .00135 * min(6, z["d"] ** .5) if z["type"] == "paper"
                      else .017 for z in records])
    total = sizes[:, None] + sizes
    origin = pts.copy()
    for t in range(245):
        dist = np.sqrt(sqdist(pts) + 1e-12)
        i, j = np.where(dist < total)
        v = (pts[i] - pts[j]) * ((total[i, j] / dist[i, j] - 1)[:, None])
        displ = np.zeros_like(pts)
        np.add.at(displ, i, v)
        pts += displ * .215 + (origin - pts) * .015 * (1 - t / 245)
    pts = (pts - pts.min(0)) / np.ptp(pts, axis=0)
    if not np.isfinite(pts).all():
        raise ValueError("Layout returned nonfinite coordinates")
    return pts, attach


def display(records, papers, sim, graph, shared, labels, stability):
    pts, attach = layout(records, papers, sim, graph)
    edges = {}

    def edge(i, j, kind):
        key = tuple(sorted((i, j)))
        if key not in edges or edges[key][2] > kind:
            edges[key] = [i, j, kind]

    nodes = []
    local = {k: i for i, k in enumerate(papers)}
    for k, record in enumerate(records):
        node = dict(xy=pts[k].round(6).tolist(), group=-1, shared=[])
        similar = papers[np.argsort(-sim[k, papers])]
        if k in local:
            i = local[k]
            node.update(group=int(labels[i]), stability=int(round(stability[i] * 100)),
                        strength=round(float(graph[i, labels == labels[i]].sum()), 4))
            node["related"] = [int(j) for j in similar if j != k][:12]
            node["shared"] = [int(papers[j]) for j in np.argsort(-shared[i]) if shared[i, j] > 0]
            # Thin the displayed links only. Keep all explicit citations in records.
            for j in np.argsort(-graph[i])[:4]:
                other = int(papers[j])
                if other in record["o"]:
                    edge(k, other, 0)
                elif k in records[other]["o"]:
                    edge(other, k, 0)
                else:
                    edge(k, other, 1 if shared[i, j] > 0 else 2)
        else:
            node["anchor"], node["direct"] = attach[k]
            node["related"] = similar[:5].tolist()
            edge(k, node["anchor"], 3 if node["direct"] else 2)
        nodes.append(node)

    # Keep the earlier collection untouched and extend explicit links for new batches.
    for i, z in enumerate(records):
        if not any(re.fullmatch(r"dec(?:19|20|21)|\d{4}-\d{2}-\d{2}", t) for t in z["sets"]):
            continue
        for j, description in z["resources"]:
            if "collection" in (records[j]["type"], z["type"]) or description.startswith("Editorial comparison"):
                continue
            key = tuple(sorted((i, j)))
            if key not in edges or edges[key][2] == 2:
                edges[key] = [i, j, 3]
    return nodes, list(edges.values())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--network", type=Path, default=max((ROOT / "updates").glob("????-??-??/network.json")))
    parser.add_argument("--vectors", type=Path, default=ROOT / "data/vectors.npz")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--check", action="store_true", help="Compare against the saved network (default)")
    mode.add_argument("--out", type=Path, help="Write the candidate network to a new file")
    args = parser.parse_args()

    if args.out and args.out.exists():
        parser.error(f"Refusing to overwrite {args.out}")
    data = json.loads(args.network.read_text(encoding="utf-8"))
    records, analysis = data["records"], data["analysis"]
    if len(records) != len(analysis["nodes"]):
        parser.error("Supply one analysis node per record, in the same order")
    papers = np.array([i for i, z in enumerate(records) if z["type"] == "paper"])
    if len(papers) < 5:
        parser.error("Need at least five papers to select four display neighbors per paper")
    for record in records:
        for j, _ in record["resources"]:
            if not 0 <= j < len(records):
                parser.error(f"Invalid resource index {j} for {record['id']}")
    try:
        sim = load_similarity(args.vectors, records)
        graph, text, shared = paper_graph(records, papers, sim)
        labels, stability, stats = partition(graph, text)
        nodes, edges = display(records, papers, sim, graph, shared, labels, stability)
    except ValueError as exc:
        parser.error(str(exc))

    changes = Counter(key for old, new in zip(analysis["nodes"], nodes)
                      for key, value in new.items() if old.get(key) != value)
    count = stats["stats"]["default"][0]
    print(f"{len(papers)} papers, {len(records)} nodes, {len(edges)} edges, "
          f"{count} groups, seed {stats['seed']}, modularity {stats['quality']:.8f}")
    if not args.out:
        if len(analysis["names"]) != count:
            changes["names length"] += 1
        if edges != data["edges"]:
            changes["edges"] += 1
        old = data["stats"]
        for key in ("seed", "stats"):
            if old[key] != stats[key]:
                changes[key] += 1
        if not math.isclose(old["quality"], stats["quality"], rel_tol=0, abs_tol=1e-12):
            changes["quality"] += 1
        if changes:
            raise SystemExit(f"Differences from {args.network}: {dict(changes)}")
        print("All computed fields match.")
        return

    if changes["group"] or len(analysis["names"]) != count:
        analysis["names"] = [[f"社区 {i + 1}", f"Community {i + 1}"] for i in range(count)]
        print("Community assignments changed. Review the groups and replace the placeholder names in both languages.")
    for old, new in zip(analysis["nodes"], nodes):
        old.update(new)
    data.update(edges=edges, stats=stats)
    try:
        with args.out.open("x", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, allow_nan=False, indent=2)
            f.write("\n")
    except FileExistsError:
        parser.error(f"Refusing to overwrite {args.out}")


if __name__ == "__main__":
    main()
