"""Recount public model-by-task results in the saved Contrapt leaderboard HTML."""
import json
from collections import Counter
from pathlib import Path
import sys

from lxml import html


def arrays(value):
    if isinstance(value, list):
        for child in value:
            yield from arrays(child)
    if isinstance(value, dict):
        if "answers" in value:
            yield value["answers"]
        else:
            for child in value.values():
                yield from arrays(child)


doc = html.parse(str(Path(sys.argv[1]) / "bench.html"))
rows = []
for tag in doc.xpath("//script"):
    text = tag.text_content()
    start = "self.__next_f.push("
    if text.startswith(start) and "taskSlug" in text:
        payload = json.loads(text[len(start):-1])[1]
        rows.extend(arrays(json.loads(payload.split(":", 1)[1])))
assert len(rows) == 18 and all(len(group) == 13 for group in rows)
seen = set()
models = {}
tasks = Counter()
for group in rows:
    for result in group:
        model, task = result["modelId"], result["taskSlug"]
        assert (model, task) not in seen
        seen.add((model, task))
        tasks[task] += int(result["passed"])
        entry = models.setdefault(model, {"wins": set(), "machine": 0})
        entry["machine"] += int(result["machine"] is not None)
        if result["passed"]:
            assert result["machine"] is not None
            entry["wins"].add(task)
assert len(tasks) == 18 and len(models) == 13
print("Total, machine record present, passed", len(seen), sum(m["machine"] for m in models.values()), sum(tasks.values()))
print("Tasks with at least one pass", sum(bool(x) for x in tasks.values()))
print("Model, machine record present, passed")
for name, row in sorted(models.items()):
    print(name, row["machine"], len(row["wins"]))
left = models["gpt-6.3-astra"]["wins"]
right = models["claude-opus-5.6"]["wins"]
print("Both passed", sorted(left & right))
print("Only Astra of the two", sorted(left - right))
print("Only Opus of the two", sorted(right - left))
print("Neither passed", sorted(tasks.keys() - left - right))

# Check published task specifications separately from the leaderboard.
root = Path(sys.argv[1])
factory = json.loads((root / "factory_assembly_line.json").read_text())
writer = json.loads((root / "mechanical_calligrapher.json").read_text())
requirements = {m["id"]: m for m in factory["goal_spec"]["rubric"]["milestones"]}
assert len(requirements) == 12
for color in ["red", "blue"]:
    for part in range(1, 4):
        key = f"{color}_{part}"
        stamp, sorter = requirements[key + "_stamped"], requirements[key + "_sorted"]
        assert stamp["required"] and sorter["required"]
        assert stamp["when"] == "ever" and sorter["when"] == "at_end"
        assert sorter["after"] == stamp["id"]
        assert f"touch.{key}.stamp_anvil" in stamp["where"]
assert writer["goal_spec"]["fails_without_motors"]
assert writer["constraints"]["max_motors"] == 1
for scene in [factory, writer]:
    print(scene["meta"]["name"], "seconds per input", scene["meta"]["duration_s"],
          "inputs", len(scene["inputs"]), "inputs with sensor noise",
          sum(any(item["sensor_noise"].values()) for item in scene["inputs"]))
