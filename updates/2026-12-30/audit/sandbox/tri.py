"""Recount Raiden task means and student evidence from a local copy of the public site."""
import hashlib
import json
import re
import sys
from itertools import combinations
from pathlib import Path
from statistics import correlation, fmean, median

ROOT = Path(sys.argv[1])
HOST = "https://raiden.tri.global/"


def read(name, url):
    raw = (ROOT / name).read_bytes()
    print(name, hashlib.sha256(raw).hexdigest(), url)
    return raw.decode("utf-8")


def check(condition, label):
    if not condition:
        raise ValueError(f"Missing or inconsistent data: {label}")


def data(name):
    return json.loads(read(f"tri-{name}.json", HOST + f"data/{name}.json"))


project, twins, banks, results, ood, analyses = map(
    data, ("project", "simulation", "eval_ics", "results", "ood", "analyses"))
read("raiden.js", HOST + "app.js?v=202612230500")
article = read("2612.36361v1.html", "https://arxiv.org/html/2612.36361v1")
policies = results["policies"]
tasks = results["tasks"]
print(project["name"], results["config"]["id"], ood["sim"]["label"])
check(policies == ood["policies"] == ["π0.5", "Foundry", "Flex-π", "Cosmos3", "ASPIRE"], "Table 11 policy order")
check(len(set(tasks)) == len(twins["twins"]) == 9, "tasks")
worlds = ("real", "sim")
rows = {(x["task"], x["policy"]): x for x in results["rows"]}
check(len(rows) == len(results["rows"]) == 45, "ID rows")


def paper_table():
    # Table 11 prints whole percentages, success first. Preserve the order of
    # policy pairs but join the task labels explicitly, since the site reorders them.
    labels = ("Mugs", "Coffee", "Tea bag", "Toast", "Spill", "Utensils", "Beans", "Sprinkler", "Bike")
    table = {}
    for split, start in (("id", 4), ("ood", 15)):
        for i, label in enumerate(labels, start):
            row = article.split(f'<tr id="S15.T11.3.{i}"', 1)[1].split("</tr>", 1)[0]
            text = " ".join(re.sub(r"<[^>]*>", "", row).split())
            check(f"> {label} " in text, label)
            task, = [t for t in tasks if label.lower() in t.lower()]
            cells = re.findall(r"(\d+)/(\d+)", text)
            check(len(cells) == 10, task)
            for j, (s, m) in enumerate(cells):
                table[split, task, policies[j // 2], worlds[j % 2]] = int(s), int(m)
    return table


def verify(cell, n, label):
    sample = cell["progress"]
    check(cell["n"] == len(sample) == n and 0 <= cell["s"] <= n, label)
    check(all(0 <= x <= 1 for x in sample), label)
    return fmean(sample)


def scan(split, table):
    print("\n" + split.upper(), "35 starts per task, policy and world")
    pooled = {w: {p: [] for p in policies} for w in worlds}
    rs, violations, disagreements = [], [], []
    right = wrong = tied = top = complete = 0
    for task in tasks:
        ids = banks["tasks"][task.replace(" ", "")][split]
        check(len(ids) == len(set(ids)) == 35, (task, split))
        values = {"real": {}, "sim": {}}
        for policy in policies:
            for w, source in zip(worlds, (ood, ood["sim"])):
                key = (split, task, policy, w)
                cell = source["tasks"][task][policy][split]
                progress = verify(cell, 35, key)
                if split == "id":
                    row = rows[task, policy]
                    check(cell["progress"] == results["distributions"][task][policy][w], key)
                    check(cell["s"] == results["success"]["tasks"][task][policy][w]["s"], key)
                    check(abs(progress - row[w]) <= 0.0001 and row[w + "_n"] == 35, key)
                values[w][policy] = progress
                pooled[w][policy].append(progress)
                full = cell["progress"].count(1)
                paper_s, paper_m = table[key]
                check(abs(progress * 100 - paper_m) <= 0.51, key)
                complete += round(100 * full / 35) == paper_s
                if full != cell["s"] or round(100 * full / 35) != paper_s:
                    disagreements.append((task, policy, w, cell["s"], full, paper_s))
        real, sim = values["real"], values["sim"]
        rs.append(correlation(list(real.values()), list(sim.values())))
        for i, j in combinations(policies, 2):
            sign = (real[i] - real[j]) * (sim[i] - sim[j])
            if sign > 0:
                right += 1
            elif sign < 0:
                wrong += 1
            else:
                tied += 1
                print("Tied pair", task, i, j)
        # The directed comparisons in §5 count a simulated tie in one direction.
        violations.append(fmean(
            max(abs(real[i] - real[j]) if (sim[i] < sim[j]) != (real[i] < real[j]) else 0
                for j in policies) for i in policies))
        a, b = max(real, key=real.get), max(sim, key=sim.get)
        check(all(list(d.values()).count(max(d.values())) == 1 for d in (real, sim)), "unique best")
        top += a == b
        detail = f"{task}: r={rs[-1]:.5f} real best={a} sim best={b}"
        if a != b:
            detail += f" real[{a},{b}]={real[a]:.5f},{real[b]:.5f} sim[{a},{b}]={sim[a]:.5f},{sim[b]:.5f}"
        print(detail)
    for w in worlds:
        means = {k: fmean(v) for k, v in pooled[w].items()}
        print(w, "pooled progress", " > ".join(f"{k} {means[k]:.6f}" for k in sorted(means, key=means.get, reverse=True)))
    print(f"Mean r={fmean(rs):.6f} MMRV={fmean(violations):.6f}",
          f"same/opposite/tied pairs={right}/{wrong}/{tied} top matches={top}/9")
    print(f"Table 11 full-progress counts matching printed percentages {complete}/90")
    print("Discrepancies: task, policy, world, site s, full-progress count (each /35), paper %")
    for item in disagreements:
        print(*item)


def distillation():
    part, = [x for x in analyses["parts"] if x["id"] == "sim-distillation"]
    res = part["result"]
    print("\n" + res["task"], "successes, full-progress count, mean progress, successful median seconds")
    durations = {}
    check({s["key"] for s in res["figure"]["sessions"]} == {"earlier", "later"}, "sessions")
    for session in res["figure"]["sessions"]:
        n = {"earlier": 35, "later": 40}[session["key"]]
        for policy in session["slots"]:
            for w in worlds:
                v = policy[w]
                m = verify(v, n, policy["name"])
                check(len(v["times_s"]) == v["s"], "duration sample")
                durations[session["key"], policy["key"], w] = median(v["times_s"])
                print(session["key"], policy["key"], w, f"{v['s']}/{n}", v["progress"].count(1),
                      f"{m:.6f}", f"{median(v['times_s']):.1f}")
    ratio = durations["earlier", "aspire", "real"] / durations["later", "pi05_aspire_sim", "real"]
    print(f"Teacher/student ratio of successful real medians across sessions: {ratio:.3f}")
    print("Selected previews only", len(part["rollouts"]))
    for item in part["rollouts"]:
        v = item["cot"]["sim"]
        if v["tag"] == "success" and v["progress"] != 1:
            print("Twin student preview", item["ic"], v["tag"], v["progress"])


table = paper_table()
for split in ("id", "ood"):
    scan(split, table)
distillation()
