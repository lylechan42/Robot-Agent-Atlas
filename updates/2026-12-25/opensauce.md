# When does sharing a robot skill help?

OpenSauce gives a coding agent a frozen skill from another platform. The result depends on which skill it receives. A reference that saves development time can still lower the success rate of the delivered program.

[OpenSauce, Tables 2 and 7](https://arxiv.org/html/2612.17072v2#S4.T7) · [Environment releases](https://robot-opensauce.com/downloads/environment/mcp/index.json) · [Review and calculations](audit/scope/README.md)

## What travels with the skill?

The source agent distills its development experience into a package. A fresh coding agent reads that package, inspects the target platform and tries out a program there. Its control group gets the same target interface, goal and development budget, starting from scratch. Both can use feedback from execution. The authors use “Environment MCP” for the platform interface, which can be a Python module.

This separates two decisions. A developer agent can revise a program until it works on a new robot. Once the program is frozen, a robot may execute it without calling the developer at every step. The comparison measures the value of giving the developer a head start. It does not isolate the value of building an adapter or training a new model.

## Matched transfers

In [Table 2](https://arxiv.org/html/2612.17072v2#S4.T2), the authors freeze the target program at its first full success. On nine simulation pairs, mean test success rises from 41.1% to 93.3%. Target adaptation time falls from 831 to 553 seconds. Source development costs fall outside this timer.

Both hardware comparisons use NERO and share a 30.0% baseline. Group means reach 89.4% with simulation sources and 94.4% with physical sources. Within each arm, one group contributes 40 trials and three groups contribute five each. Pooling trials gives 27/55, 52/55 and 53/55. The pooled rates answer a different question because general picking gets most of the weight.

## One reference for 23 tasks

In a separate experiment, every RLBench target gets the same general RoboDojo picking reference or starts from scratch. [Appendix F.2](https://arxiv.org/html/2612.17072v2#A6.SS2) specifies three development rounds per condition and task. A program must pass five development seeds together. Each frozen program runs five times on each of three test layouts. In both arms, 68 of 69 development rounds qualify.

| RLBench targets | From scratch | With reference |
| --- | --- | --- |
| 10 closely related | 78.4% | 85.6% |
| 4 partly related | 70.0% | 70.0% |
| 9 unrelated | 88.5% | 74.6% |
| All 23, equal task weights | 80.92% | 78.55% |

The last row is our calculation from [Table 7](https://arxiv.org/html/2612.17072v2#S4.T7). With the reference, eight tasks improve, six tie and nine regress. Six take less development time without losing success. Pooling completed trials gives 824/1,020 and 808/1,020. Most tasks contribute 45 attempts per method. PlaceHangerOnRack contributes 30.

One annotator grouped the tasks after seeing the outcomes. The group differences motivate testing whether a developer can pick a helpful reference in advance. They do not establish a working retrieval rule.

## What the release verifies

We checked eight V1.0 environment archives against the public index and matched 138 Python files to the package manifests. The authors report 58 matches across 64 capability checks. Only the LIBERO release records a complete skill rerun. [The public drawer card](https://robot-opensauce.com/skill.html?id=OS-000111&v=1.0.0) describes recovery, but its link to the exact paper run is unverified. The four sampled skill downloads required authentication.

**A · L3.** The study makes a reference-free baseline essential when evaluating reusable skills. L3 covers the adapter code, release records and table arithmetic. Robot trials were not reproduced. A stronger test would choose the reference before observing outcomes, include the cost of adapting the interface and reserve an unseen hardware target.

[All priority changes](audit/scope/changes.tsv) · [Full review](reassessments.tsv) · [Related resources](audit/scope/resources.tsv)
