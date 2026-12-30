"""Check published aggregate graphics. Pass the directory named in teacher-inputs.tsv."""
import csv
import hashlib
from pathlib import Path
import sys
from lxml import html

folder = Path(sys.argv[1])
documents = {}
with Path(__file__).with_name("teacher-inputs.tsv").open(encoding="utf-8-sig") as manifest:
    for row in csv.DictReader(manifest, delimiter="\t"):
        path = folder / row["file"]
        if hashlib.sha256(path.read_bytes()).hexdigest() != row["sha256"]:
            raise ValueError(path.name)
        documents[path.stem] = html.fromstring(path.read_text(encoding="utf-8"))


def chart(label):
    match, = documents["sim"].xpath('//svg[contains(@aria-label,$s)]', s=label)
    return match


def normalized(node):
    return " ".join(node.text_content().split())


# Recover the scale and displayed task counts from the last graphic.
g = chart("kind of object")
labels = g.xpath(".//text")
x0, x1 = (float(next(v for v in labels if normalized(v) == s).get("x")) for s in ["0", "100%"])
ends = [c for c in g.xpath(".//circle") if float(c.get("cy")) < 300]
assert len(ends) == 20
cells = []
for dot1, dot2 in zip(ends[::2], ends[1::2]):
    assert dot1.get("cy") == dot2.get("cy")
    assert "neutral" in dot1.get("fill") and "blue" in dot2.get("fill")
    row = [normalized(t) for t in labels if abs(float(t.get("y"))-float(dot1.get("cy"))) < 6]
    name, size = row
    # Coordinates are rounded. Use implied trial counts only as a consistency check.
    rates = [(float(c.get("cx"))-x0)/(x1-x0) for c in (dot1,dot2)]
    n = int(size)
    implied = [round(rate*n*trials) for rate,trials in zip(rates,(4,8))]
    assert all(abs(rate-count/(n*trials)) < .0007
               for rate,count,trials in zip(rates,implied,(4,8)))
    cells.append((name,n,*rates,*implied))
assert sum(row[1] for row in cells)==120
print("Category | tasks | Fast-RUA, Sim-RUA (%) from SVG | change (points)")
for name,n,x,y,_,_ in cells:
    print(name, n, f"{100*x:.1f} {100*y:.1f} {100*(y-x):+.1f}", sep=" | ")


def summarize(label, group):
    size = sum(v[1] for v in group)
    a,b = [100*sum(v[1]*v[column] for v in group)/size for column in (2,3)]
    print(label, size, "tasks", f"{a:.2f} {b:.2f} change {b-a:+.2f} points")


summarize("All",cells)
print("Implied totals from rounded coordinates, NOT released episode records",
      sum(c[4] for c in cells), "/ 480 and", sum(c[5] for c in cells), "/ 960")
largest = sorted(cells, key=lambda row:row[3]-row[2], reverse=True)
print("Three largest displayed improvements", [t[0] for t in largest[:3]])
summarize("Remaining categories, post hoc",largest[3:])
print("Fraction of the net gain in the three largest categories",
      round(sum(n*(b-a) for _,n,a,b,*_ in largest[:3])/sum(n*(b-a) for _,n,a,b,*_ in cells),3))

# The turn chart is one illustrated failure, independent of the category plot.
fig, = [f for f in documents["sim"].xpath("//figure") if "8,512" in normalized(f)]
def color(box):
    return "positive" if "green" in box.get("fill") else "negative"


marks, before, after = [[b for b in fig.xpath(".//rect") if float(b.get("y"))==y] for y in (54,223,249)]
assert len(before)==len(after)==20
for name, boxes in (("Episode",before), ("Per-turn",after)):
    print(name, "positive turns", [j for j,b in enumerate(boxes,1) if color(b)=="positive"])
for event, wanted in [("Progress","positive"),("Miss","negative")]:
    turns = [j for j,b in enumerate(before,1) if any(m.get("x")==b.get("x")
             and color(m)==wanted for m in marks)]
    print(event, turns, "positive after", [j for j in turns if color(after[j-1])=="positive"])

# Recover one table from the independent 4B blog. Each suite has 500 attempts.
audit = documents["intro"]
for line in audit.xpath("//tr"):
    fields = [normalized(c) for c in line.xpath("./td")]
    if fields and fields[0].startswith(("none (", "task (", "swap (","lan (","object (")):
        hits = [round(5 * float(t.rstrip("%"))) for t in fields[1:5]]
        assert abs(sum(hits)/20-float(fields[6].rstrip("%"))) < .01
        print("Spatial, Object, Goal, LIBERO-10 implied counts",fields[0], hits)
# Check the isolated credit ablation, rather than the separate headline checkpoint.
doc = documents["captain"]
for node in doc.xpath("//annotation"):
    node.drop_tree()
for key in ["S3.T3.13.2","S3.T3.13.3"]:
    row, = doc.xpath('//*[@id=$id]', id=key)
    print("CaPtain, physical and strict successes per 240",normalized(row))
