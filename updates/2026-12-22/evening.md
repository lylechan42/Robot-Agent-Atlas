# How much of a practice gain survives a new test?

22 December 2026 · [Chinese edition](evening-zh.md) · [Intake](evening-intake.tsv) · [Reassessments](reassessments.tsv)

## Compare the same agent before and after practice

The revised [RUA-Arena experiments](https://github.com/xwzhang221/rua-arena/blob/42e5565ae62327be43706b46c65e5e6e03dbf797/results/ablations_table5.json) add a zero-practice control. With the same base model, 36 held-out conditions and up to six practice attempts, the frozen programs produced different gains across task families.

| Framework | Before practice | After practice | Single-arm change | Dual-arm change |
| --- | ---: | ---: | ---: | ---: |
| EmbodiedEvo | 16/36 | 22/36 | −2 | +8 |
| RPent | 14/36 | 23/36 | +4 | +5 |

The [recalculation](audit/evening-github.txt) separates the effects of the framework and practice. The added comparison moved RUA-Arena from A to S.

## Look for a counterexample

RoboNemesis starts with a frozen program and searches for valid initial conditions where it fails. A reference program or independent solver must still complete the task with the same robot, dynamics and time allowance. The [table audit](audit/evening-tables.txt) found a verified failure for 366 of 490 programs that had previously earned full marks.

That fraction measures the reach of a targeted search under a fixed budget. Estimating failure frequency in routine operation would require a representative sample of episodes.

[All notes](../README.md)
