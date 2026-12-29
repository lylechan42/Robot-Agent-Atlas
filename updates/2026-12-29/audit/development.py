"""Arithmetic from published tables and policy files. Pass an input directory."""
from html import unescape
import json
from pathlib import Path
import re
from statistics import mean
import sys

folder = Path(sys.argv[1])


def read(name):
    return (folder / name).read_text(encoding="utf-8")


def table(paper, prefix):
    """Read numbered rows of the pinned arXiv LaTeXML export."""
    body = read(paper + ".html")
    pattern = r'<tr id="' + re.escape(prefix) + r'\.(\d+)"[^>]*>(.*?)</tr>'
    rows = {}
    for index, row in re.findall(pattern, body, re.S):
        cells = re.findall(r'<t[dh]\b[^>]*>(.*?)</t[dh]>', row, re.S)
        rows[int(index)] = [unescape(re.sub(r'<[^>]*>', '', cell)).strip() for cell in cells]
    return rows


mem = table("2612.41662v1", "S4.T2.2")
pairs = [[int(s.split("/")[0]) for s in mem[i][1:3]] for i in range(2, 7)]
print("Uni-MemRSI, five matched tasks, before/after", list(map(sum, zip(*pairs))),
      "net by task", [b - a for a, b in pairs])
scores = table("2612.41662v1", "A1.T1.4")
capabilities = []
for first, last in [(3, 27), (29, 36), (38, 45), (47, 52)]:
    counts = [tuple(map(int, m.groups())) for i in range(first, last + 1)
              if (m := re.search(r"\((\d+)/(\d+)\)", " ".join(scores[i])))]
    capabilities.append(tuple(map(sum, zip(*counts))))
wins, total = map(sum, zip(*capabilities))
assert (wins, total) == (1570, 1700)
print("Uni-MemRSI, capabilities", capabilities, "pooled success (%)", round(100 * wins / total, 2),
      "equal weights (%)", round(mean(100 * x / n for x, n in capabilities), 2))

imi = table("2612.41945v1", "S2.T1.4.1")
print("ImiAgent, inferred successes from native rates and 30 trials",
      [round(float(imi[11][i]) * 30 / 100) for i in (3, 6, 8, 11)])
bt = table("2607.12220v2", "S5.T1.2")
for i in range(3, 7):
    parts = re.findall(r"(\d+(?:\.\d+)?)/\d+", " ".join(bt[i]))
    assert len(parts) == 8
    print("Contract-grounded BTs, hardware", bt[i][-9], "templates", i < 5,
          "points out of 14", sum(map(float, parts[1::2])))

urai = table("2609.39018v2", "S4.T3.7")
for split, online, program, direct in (("initial", 14, 11, 7), ("held out", 5, 4, 3)):
    print("URAI", split, "Opus + Astra /50, online and program",
          [sum(map(int, urai[r][2:4])) for r in (online, program)],
          "four models /100, online and direct", [sum(map(int, urai[r][1:])) for r in (online, direct)])
pour = table("2609.39018v2", "A4.T7.7")
for i in range(2, 6):
    assert sum(int(x.split('/')[0]) for x in pour[i][1:3]) == int(pour[i][-1].split('/')[0])
    print("URAI Pour Balls", pour[i][0], pour[i][-1])
extra = table("2609.39018v2", "A4.T8.7")
sums = [sum(int(extra[i][j]) for i in range(4, 19)) for j in range(1, 7)]
assert sums == list(map(int, extra[19][1:]))
print("URAI extension /225, online and direct", sum(sums[1::2]), sum(sums[::2]))

report = read("RSI_V9_1_REPORT.md")
rows = [[c.strip() for c in line.strip("|").split("|")] for line in report.splitlines() if line.startswith("|")]
for i in range(1, 6):
    policy = json.loads(read(f"chain-{i}.json"))["policy"]
    published = next(r for r in rows if r[0] == str(i) and r[1].startswith("p"))
    values = [policy["slope"], 1000 * policy["switch"], policy["replay"], policy["reuse"]]
    assert all(abs(x - float(y)) <= eps for x, y, eps in
               zip(values, published[-4:], [0.0051, 0.0051, 0.00051, 0.00051]))
trials = [r for r in rows if r[0].startswith("U₁ 链 ")]
assert len(trials) == 5
print("Franka RSI v9.1, 20/20 parameters match. Chain means (%) overall, T6, T7",
      [mean(float(r[i]) for r in trials) for i in (1, 4, 5)])
gained, lost, both, neither = map(int, re.search(
    r'T7 有 (\d+) 次由失败转成功，另有 \*\*(\d+) 次原本成功、打开保护后失败\*\*，(\d+) 次共同成功、(\d+) 次共同失败', report).groups())
assert gained + lost + both + neither == 100
assert next(r for r in rows if r[0] == "严格通过次数")[2] == f"{lost + both} → {gained + both}"
print("T7 bypass and guard /100", lost + both, gained + both, "gains and losses", gained, lost)
