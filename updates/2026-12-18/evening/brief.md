# What should a simulator save from a successful run?

18 December 2026 · [Chinese edition](brief-zh.md) · [Paper screening](arxiv.tsv) · [Repository activity](github.tsv)

One successful episode can teach a second agent how to act, or it can supply a starting state for practicing a difficult step. Those uses require different records.

## Learning from the full sequence

[HexaShell v4](https://arxiv.org/html/2610.23479v4#S4.SS8) reports 10,698 successful traces across RoboDojo, RoboCasa365 and RoboTwin 2.0. Preserving the observations, program calls and results lets a learner see what information was available at each decision.

## Practicing an intermediate step

[Native-RUA](https://arxiv.org/html/2612.28879v1#S3.SS3) breaks demonstrations into subgoals and converts them into replayable code. A useful checkpoint needs the sampled environment parameters and enough state to reproduce the transition. A video alone leaves those conditions ambiguous.

## Checking what persists

Retest each version on the same initial states, then on held-out tasks. Record which local recoveries lead to completed tasks and which earlier successes disappear. Keep the time at which an asynchronous command actually changes the robot's motion.

[All notes](../../README.md)
