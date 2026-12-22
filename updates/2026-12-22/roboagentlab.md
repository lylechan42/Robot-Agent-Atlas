# Can an agent pass a regression check and lose a skill?

In a test of RoboAgentLab's revision gate, the old program solved only the first of two regression cases. Its replacement solved only the second. Both scored 1/2, so the gate accepted the change. To tell whether a skill survives an update, track which cases the agent gains and loses.

22 December 2026 · [Revision gate](https://github.com/RoboAgentLab/RoboAgentLab/blob/04b86412e49c328f32eebdb9eb12f864c5c4c7fe/packages/embodied/src/infra/gate.ts#L584-L665) · [Paper](https://arxiv.org/pdf/2611.39431v1#page=76) · [Reproduction guide](audit/roboagentlab/README.md) · [中文详解](roboagentlab-zh.md)

## What the gate accepted

The audit fed synthetic episode reports to the upstream implementation. The candidate improved from one success to two on a separate pair of primary tests. The regression cases below distinguish aggregate performance from the retention of individual skills.

| Previous successes | Candidate successes | Decision |
| --- | --- | --- |
| First case | First case | Accept |
| First case | Second case | Accept |
| Both cases | Second case | Reject |

Changing the episode directory or model, or reporting an environment error, suspended the decision. Changing only the seed field while keeping the directory fixed passed. The [test inputs](audit/roboagentlab/gate-check.mjs) and [results](audit/roboagentlab/gate-results.txt) document the exact checks. No policy ran in this test.

## What a simulator restores

A second check saved a MuJoCo state after a block touched the ground. Replaying the same force after a reset reproduced 100 steps across four force levels. Changing friction from 0.25 to 0.75 outside the saved state changed the final displacement under 8 N from 11.20 cm to 1.30 cm. A useful [replay record](audit/roboagentlab/snapshot-results.txt) also needs the physics configuration.

## What the interaction data can establish

The [split diagnostic](audit/roboagentlab/cross-results.txt) held out about a fifth of the rows by ID. In the R&D dataset, 450 of 479 held-out rows shared a source session with another row in the training partition. In the Policy dataset, 8 of 181 did. Both releases supply a training split. This diagnostic illustrates why an independent evaluation should group rows by session.

The Atlas moved RoboAgentLab from **B/L2 to A/L3** after checking the implementation and exported data. The paper version stayed the same. To measure learning across deployments, a follow-up experiment would need to connect a particular failure to an edit and evaluate the frozen revision on independent initial states.

[More research notes](../../README.md)
