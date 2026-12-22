# Does a better simulator make the next learner better?

22 December 2026 · [Chinese edition](brief-zh.md) · [Batch changes](mapping.tsv) · [Reassessments](reassessments.tsv)

An agent can improve a scene generator. A policy can also learn more transferable skills from a broader set of simulated tasks. Connecting the two results requires a comparison in which the agent's own changes improve the next round of training.

## The evidence for more varied environments

[PRIME](https://arxiv.org/html/2612.33800v1#S4.SS3.p2.1) held the number of reinforcement learning updates at 100 while increasing the number of training environments. The authors reported these results for a 27B model.

| Training environments | LIBERO | RoboCasa |
| ---: | ---: | ---: |
| 32 | 30.7% | 16.7% |
| 128 | 41.5% | 30.2% |
| 512 | 56.5% | 33.3% |

People reviewed the tasks and scoring rules. The training procedure discarded groups in which all attempts succeeded or all failed, so a fixed number of updates could involve different numbers of trials.

## The missing comparison

Freeze the initial learner, evaluation tasks and interaction budget. Compare training on the original generator with training on the revised one. Track which previously solved tasks regress. [RoboAgentLab](roboagentlab.md) illustrates why tracking individual cases matters.

The same day's reviews cover [practice and independent testing](evening.md) and [inference latency](runtime.md). The combined batch added 70 papers and 37 resources, revised 11 papers and 10 resources, and reassessed 102 earlier papers.

[All notes](../README.md)
