# Withdrawal of Hidden Solver Dependencies

The authors withdrew arXiv 2612.32182 on 30 December 2026 because they found experimental flaws in the evaluation. The Atlas moves the entry from A to C and retires its quantitative conclusions.

[Version 2 notice](https://arxiv.org/abs/2612.32182v2) · [Historical version 1](https://arxiv.org/abs/2612.32182v1) · [Review record](audit/README.md)

## What changes?

The notice does not specify which parts of the protocol failed. We cannot attribute the problem to a particular solver, agent or implementation. Earlier figures for paired successes, losses and one-step interventions should no longer guide engineering decisions. The December 22 and 28 files are dated records. The current review supersedes them.

## What remains useful?

Whether a program depends on its development solver remains a valid question. [SimuGuard](https://arxiv.org/html/2610.41857v2#S4) illustrates a different controlled test using fixed-action replays and unaffected trials. It does not reproduce the inverse-kinematics study. For an updated claim, look for a corrected evaluation and new matched trajectories.
