# Does a more accurate verifier help a robot finish?

[Anatomy of Embodied Agent Harnesses](https://arxiv.org/abs/2612.33998v1) moves from B to A. The original review focused on its six action levels. The reason to read it alongside Grid is the experimental design in [§7.2, p. 42](https://arxiv.org/pdf/2612.33998v1#page=42).

[Grid](https://arxiv.org/abs/2611.18359) distinguishes a command being accepted, an action ending, a physical effect occurring and the user's goal being met. Pick the outcome the verifier should judge. Then run two tests.

1. **Did it judge correctly?** Give each verifier the same labeled cases, observations and action history. Score its judgments, including false claims of completion.
2. **Did its judgments help?** Replace only the verifier in a common runtime. Keep the decision rules for continuing, retrying and stopping fixed. The first changed decision can send the robot to a different state. A replay alone cannot measure the consequences.

For an Atlas comparison, start both runs from matched states. Hold the model, action interface, timing and retry budget fixed. Have an independent evaluator measure completion and recovery after disruption. This is a proposed test. The survey does not report a new controlled trial of verifier swaps or compare all six action levels on one robot.

## What the published rows support

The [authors' Table 3 companion](https://github.com/xiarunyang/awesome-Rua-Harness/blob/2c7da233c823c838f24340b8ebd651eabe9789f4/evaluation.md#L78-L289) covers 24 benchmarks, the DINO-WM protocol and the vla-eval infrastructure. We counted the marks for each of the 26 entries. A primary metric qualifies as direct coverage. A diagnostic or proxy alone gives partial coverage. Each column uses the strongest evidence anywhere in that study, including substudies.

| Dimension | Direct | Partial | Absent |
| --- | ---: | ---: | ---: |
| Task completion (TC) | 23 | 2 | 1 |
| Sustained execution or recovery (ER) | 4 | 6 | 16 |
| Experience utilization (EU) | 7 | 4 | 15 |
| Execution efficiency (EE) | 5 | 13 | 8 |
| Safety and controllability (SC) | 4 | 0 | 22 |

The four ER entries count different events. [vla-eval](https://github.com/xiarunyang/awesome-Rua-Harness/blob/2c7da233c823c838f24340b8ebd651eabe9789f4/evaluation.md#L208-L218) counts consecutive completions before a failure. RoboRecover, MemTransfer and EmbodiedGovBench measure success after different kinds of disruption.

**Atlas cross-check.** Only MemTransfer has direct marks for both ER and EU. Its abstract warehouse grid counts recovery only in episodes where the agent tried to enter a newly blocked cell. No entry has direct marks for both ER and EE, or for both EU and SC. A shared row can combine separate experiments. These counts describe this selection and cannot establish a field-wide gap or a causal effect of memory on recovery.

## How to check the count

On 24 December 2026 at 22:23 UTC+8 we checked the public matrix against a fixed GitHub revision. The paper remains at v1. [Intake records](../intake.tsv) give separate digests for the manuscript and matrix. L3 applies to checking the individual coverage marks. The underlying robot trials and the authors' classifications across the cited papers have not been independently reproduced.

Run `python3 recount.py` in this directory to fetch the pinned file, or pass a local copy as `python3 recount.py evaluation.md`. The [script](recount.py) checks its digest and recalculates the column totals and intersections in [results.txt](results.txt).

The [reassessment ledger](../../reassessments.tsv) records why seven related works keep their grades, including the controlled comparisons in Embodied First Exam and RUABench. The [review history](../../rating-history.tsv) preserves the change for this survey.
