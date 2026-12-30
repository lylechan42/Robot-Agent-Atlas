"""Audit the public Crobotia viewer payloads and UMI report, without rendering or simulation."""
import base64
import json
from math import dist, sqrt
from pathlib import Path
from statistics import mean, median
import sys

root = Path(sys.argv[1])


def payload(name, token):
    text = (root / name).read_text()
    return json.JSONDecoder().raw_decode(text.split(token, 1)[1].lstrip())[0]


total = 0
for name in ("c01", "c02"):
    take = payload(name + ".js", 'window.HasAtlas["' + name + '"]=')
    frames = take["n"]
    grips = len(base64.b64decode(take["grip"], validate=True)) // (2 * 2)
    poses = len(base64.b64decode(take["p3"], validate=True)) // (2 * 3 * len(take["side"]))
    assert grips == frames and poses * take["step3"] == frames
    assert 0 <= take["first"] <= take["frames"] - frames
    total += take["frames"]
    print(name, "take", take["frames"], "first", take["first"], "clip", frames,
          "seconds", frames / take["fps"], "grip pairs", grips, "3D poses", poses)
print("Source frames in two take descriptions", total)

cases = payload("vio.html", "window.REPORT_DATA =")["cases"]
comparison = payload("compare.js", "window.VIO_COMPARISON_DATA =")["byCase"]
errors = []
reported = []
for case in cases:
    path = case["trajectory"]
    pairs = zip(path["ours"], path["reference"], strict=True)
    distances = [dist(a, b) * 1000 for a, b in pairs if a is not None and b is not None]
    assert len(distances) == len(case["errorSeries"]["positionMm"])
    estimate = sqrt(mean(x * x for x in distances))
    value = case["metrics"]["rmseMm"]
    matching = [r["se3Mm"] for r in comparison[case["id"]]["rows"] if r.get("self")]
    assert matching == [value]
    # The web viewer rounds coordinates to five decimal places (metres).
    assert abs(value - estimate) < 0.08
    print(case["id"], len(distances), "samples", f"{estimate:.3f}", "reported", value)
    errors.append(estimate)
    reported.append(value)
print("Median trajectory RMSE (mm), recomputed", round(median(errors), 3),
      "from published per-case numbers", median(reported))
print("Across-case range of reported RMSE (mm)", min(reported), max(reported))
