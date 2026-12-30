"""Recalculate contact-gradient comparisons from two versioned arXiv HTML files."""
from decimal import Decimal
from pathlib import Path
import sys

from lxml import etree, html


def table(doc, figure):
    grid, = doc.xpath('//*[@id=$figure]//table', figure=figure)
    # Retain the displayed means, removing footnotes, deltas and duplicate TeX.
    etree.strip_elements(grid, "sup", "cite", "annotation", with_tail=False)
    return [
        [" ".join(cell.text_content().partition("±")[0].split())
         for cell in row.xpath("./th|./td")]
        for row in grid.xpath(".//tr") if len(row.xpath("./th|./td")) > 1
    ]


def row_named(rows, label):
    match, = [r for r in rows if r[0] == label]
    return match


def shift(rows, baseline, alternative):
    a, b = row_named(rows, baseline), row_named(rows, alternative)
    delta = Decimal(b[1]) - Decimal(a[1])
    print(f"{baseline} -> {alternative} | {a[1]}% -> {b[1]}% | {delta:+.1f} pp")


def tracking(doc):
    rows = table(doc, "S4.T1")
    assert rows[0][1:3] == ["SR↑ (%)", "Strict SR↑ (%)"] and rows[0][-1] == "GPU-h↓"
    print("Toccata I | Hard-50 tracking | success, strict success, total GPU-hours")
    ppo = row_named(rows, "PPO")
    imagined = row_named(rows, "PPO on Toccata-WM’s world model")
    for r in (ppo, imagined, row_named(rows, "Toccata-WM"), row_named(rows, "Toccata-Sim")):
        print(f"{r[0]} | {r[1]}% | {r[2]}% | {r[-1]} h")
    shift(rows, imagined[0], "Toccata-WM")

    print("\nToccata II | DexMimic divided by Toccata-WM in GPU-hours")
    print("N | total training | first reaching DexMimic final training success | "
          "WM minus DexMimic on unseen motions (L2), unseen objects (L3)")
    rows = table(doc, "S4.T2")
    assert rows[1][4:] == ["L2", "L3", "Total", "To ref. SR"]
    # The subset size appears in the last row of each block.
    blocks, block = {}, []
    for size, *data in rows[2:]:
        block.append(data)
        if size:
            blocks[int(size.replace(",", ""))] = block
            block = []
    assert not block and list(blocks) == [20, 50, 200, 500, 1425]
    for size, block in blocks.items():
        ref, wm = (row_named(block, key) for key in ("DexMimic", "Toccata-WM"))
        costs = [f"{ref[i]}/{wm[i]} = {Decimal(ref[i])/Decimal(wm[i]):.2f}x" for i in (5, 6)]
        gaps = [f"{Decimal(wm[i])-Decimal(ref[i]):+.1f} pp" for i in (3, 4)]
        print(size, *costs, ", ".join(gaps), sep=" | ")
    print("At N=1425 the WM threshold cost covers two of five seeds. "
          "DexMimic has one seed at this scale.")

    rows = table(doc, "S4.T3")
    assert rows[0][:2] == ["Variant", "SR↑ (%)"]
    print("\nToccata III | success within each ablation block")
    print("WM | 200 motions, 12000 updates")
    shift(rows, "Toccata-WM (H=16)", "Stop gradients at switches")
    print("Sim | 20 motions, 6 GPU-hours")
    for change in ("No action targets", "No per-sample clipping", "Neither"):
        shift(rows, "Toccata-Sim (N=20)", change)


def planning(doc):
    rows = table(doc, "S3.T4")
    assert row_named(rows, "planning: carry / push")[-1] == "success"
    print("\nNablaEngine IV | 256 scenes per task, fixed settings on one B300")
    print("Carry (1.95 s) and push (3.47 s) | exact gradient minus sampling, pp")
    exact = row_named(rows, "Adam, exact gradient")
    for label in ("CMA-ES", "predictive sampling", "MPPI"):
        alternative = row_named(rows, label)
        gaps = [Decimal(exact[i].split()[0]) - Decimal(alternative[i].split()[0])
                for i in (1, 2)]
        print(f"vs {label} | {gaps[0]:+.1f} pp | {gaps[1]:+.1f} pp")
    print("Later step-size schedule on push | "
          f"{row_named(rows, 'same, decaying step')[-1]} | baselines not retuned")


if __name__ == "__main__":
    source = Path(sys.argv[1])
    for analyze, version in [(tracking, "2612.06199v4"), (planning, "2612.14423v1")]:
        analyze(html.parse(str(source / f"{version}.html"), html.HTMLParser(encoding="utf-8")))
