# Contributing to Robot Agent Atlas

A useful submission identifies a claim and the evidence that could change it. A link to a versioned source and a precise location are often enough to start.

## Suggest a change

Search the [reading list](data/reading.md), the [review table](data/paper-reviews.tsv) and the existing issues first. Choose a [paper recommendation](https://github.com/lylechan42/Robot-Agent-Atlas/issues/new?template=paper.md), [correction](https://github.com/lylechan42/Robot-Agent-Atlas/issues/new?template=correction.md) or [reproduction report](https://github.com/lylechan42/Robot-Agent-Atlas/issues/new?template=reproduction.md).

Include the stable paper ID, the source version, the closest comparison and an experiment that would distinguish the two. Describe the task, data, budget and evaluation conditions. Label author claims, calculations and observations separately. A failed run or missing control is useful evidence. Report only observations you can support.

## Send a pull request

1. Make one focused change on a branch. Explain the research question or describe how to reproduce the interface problem.
2. For a data update, follow the [dated review procedure](AGENTS.md#update-a-dated-snapshot). Record changes in a new batch and keep published snapshots intact. Check older conclusions affected by new evidence, including retained grades. Add matching English and Chinese text for reader-facing findings.
3. For interface changes, edit the [templates and scripts](scripts/graph/DESIGN.md). Preserve stable paper links, the eight community colors, keyboard access and language switching. English is the default edition.
4. Run the [build and checks](README.md#build-and-verify). Regenerate outputs with `python3 scripts/build.py` after changing an input. For interface changes, run both browser suites and include a desktop and a phone screenshot.
5. Review the diff for personal information and [third-party material](docs/sources.md). Include the checks you ran and any unresolved limitations. Use public source links in place of private files or full papers.

The automated checks verify structure, reproducibility and navigation. A reviewer still evaluates the evidence and the reading priority. Pull requests run checks only. Once a change reaches `main`, [Publish Atlas](docs/publishing.md) deploys it to GitHub Pages after all checks pass.
