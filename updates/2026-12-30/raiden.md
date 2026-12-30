# Can Raiden pick the right policy for a specific job?

TRI’s digital twins reproduced the overall order of five systems on nine tasks. A team selecting one policy for a particular job would have picked the hardware leader on six of nine in-distribution tasks and seven of nine out of distribution.

[Raiden 2.0](https://raiden.tri.global/) · [Paper, Table 11](https://arxiv.org/html/2612.36361v1#S15.T11) · [Task recount](audit/sandbox/tri.txt) · [Release coverage](audit/sandbox/coverage.txt) · [Audit](audit/sandbox/README.md)

## A close call in simulation

We averaged the published progress scores for each combination of policy, task, starting distribution and environment. On Build Sprinkler with familiar starts, fewer than one percentage point separated the two leading policies in simulation.

| Mean progress | Simulation | Hardware |
|---|---:|---:|
| π₀.₅ | 38.10% | 27.62% |
| Flex-π | 37.14% | 77.14% |

The simulated winner trailed by 49.52 points on the physical station. These are observed means over 35 attempts per cell. We did not test statistical significance. Small simulated margins are a good reason to send both candidates to hardware.

## What can be matched independently?

The site provides score distributions for all 180 combinations. The public hardware indexes expose a different view. They contain 2,327 policy episodes plus 592 ASPIRE verdicts, or 2,919 of 3,150 planned policy runs.

We matched task, distribution and full starting-condition ID. The five-way intersection contains 546 starts, including 482 with an ASPIRE trajectory flag. In the familiar teabag task all five systems have 35 rows each, yet only ten identifiers are common to all five. The public subset cannot reconstruct every paired comparison. Missing files carry no failure penalty in this audit.

## What can the policy learn from the agent?

On Sort Utensils, adding successful simulated ASPIRE demonstrations to real examples increased the student’s real successes from 5/40 to 12/40 at equal tuning steps. This is a separate study with its own 40 starts.

One ambiguity matters for reuse. Counting full progress reproduces all 180 printed success percentages in Table 11. The site’s separate success field differs in 11 cells. For the separate student study both definitions agree on the physical results. In simulation the student trained with ASPIRE has 12/40 successes by the site flag and Figure 4, but only 8/40 at full progress. The reason is unresolved. Keep both fields when deciding which demonstrations enter training.

A sandbox should expose candidate margins, initial-condition identifiers and the final verdict alongside progress. [DeployBench](orders.md) shows how much the endpoint changes the meaning of an order. [Simify](search.md) tests how a candidate survives placement error.
