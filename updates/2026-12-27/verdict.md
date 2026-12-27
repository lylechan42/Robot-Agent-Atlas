# When does a perfect score mean success?

In 1,200 RoboLab trials, PyRUA-Coder earned full progress 828 times and completed the task 771 times. The gap is real. To explain it, we need the task rules, the states the robot visited and the reason each run ended.

[Submission](https://huggingface.co/datasets/DAGroup-PKU/PyRUA-Coder-1.0-robolab-eval-results/blob/0e54af6c012e5d2db3cb5ae47030576b659269c4/results.jsonl) · [RoboLab scoring rules](https://github.com/Littleor/RUA-Leaderboards/blob/5a4718d24ec1c6316778b06f1eb6d239507bfd55/submission/robolab/SUBMIT.md#L64-L69) · [Checks and sources](audit/README.md)

## Progress and completion answer different questions

RoboLab awards a score of one on success. On failure it reports subtask progress. In the released results, 57 failures earned a score of one. Twenty reached the time limit, 19 ended with a finish call and 18 exhausted the call budget. The mean score over all runs was 0.770. The success rate was 64.25%.

One task accounts for ten of those 57 cases. In [PickDrillTask](https://github.com/NVlabs/RoboLab/blob/dc3383888b7279b4256312268a35a5f9046c44d3/robolab/tasks/benchmark/pick_drill.py#L17-L40), the only scored subtask checks for gripper contact with the drill. The [completion rule](https://github.com/NVlabs/RoboLab/blob/dc3383888b7279b4256312268a35a5f9046c44d3/robolab/core/task/conditionals.py#L216-L257) also requires the drill to clear the table by 3 cm while held. We checked the ten state archives. All ten ended at full progress. None passed.

This explains how the two fields can disagree on the drill. The other 47 cases involve other tasks. Checking them requires their own predicates. The ten drill runs also share a scene and vary the sampling seed. They measure repeatability from one setup.

## A scoring change can coincide with a motion change

On 27 December [VersalScope](https://github.com/LatentVerseTech/VersalScope/commit/3e8ffcc278303b252aceadc5029bf10d943aca79) corrected the public instruction-following summary. We passed the same two synthetic records to each version. The individual scores were 0 and 100, and one episode succeeded.

| Measure | Before | After |
| --- | --- | --- |
| Mean instruction score on the two records | 5,000 | 50 |
| Physical success on the two records | 50% | 50% |
| Published Versal success on ARX | 16.1% | 19.0% |
| Published Versal success on novel ARX instructions | 9.3% | 9.3% |

The first two rows are our calculation. The last two come from the [previous table](https://github.com/LatentVerseTech/VersalScope/blob/07d7b5608d0437d36503d9a160427a5b3e70d6d7/README.md#L30-L54) and [updated table](https://github.com/LatentVerseTech/VersalScope/blob/3e8ffcc278303b252aceadc5029bf10d943aca79/README.md#L30-L54). The release also changed how the inverse kinematics code handles numerical precision. The roster stayed the same. Without paired logs, the cause of the new physical success numbers remains open. The separate Astra and Versal system experiment still reports 51/126 completions.

A simulator can isolate these changes in two steps. First rescore the same stored trajectories with each judge. Then run each motion implementation from matched starts with the same judge. A score correction alone cannot tell us how the robot would move.

## Equal counts can hide different trials

Both [RoboDojo submissions](https://github.com/Littleor/RUA-Leaderboards/blob/5a4718d24ec1c6316778b06f1eb6d239507bfd55/data/robodojo/agents.json) list 2,100 attempts, but only 2,073 sample IDs coincide. We joined by configuration and layout.

| Result on shared IDs | Layouts |
| --- | --- |
| Both succeeded | 215 |
| Only PyRUA-Coder succeeded | 467 |
| Only SPAR succeeded | 73 |
| Both failed | 1,318 |

The [PyRUA submission](https://huggingface.co/datasets/DAGroup-PKU/PyRUA-Coder-1.0-robodojo/blob/b41918e49da9635b95c7d54260c6b0a3ef468d54/submission.json) reports 554/920 successes on starts seen during supervised training and 146/1,180 on held-out starts. We could verify the total of 700. The public outcome rows lack individual training labels, so they cannot establish a common unseen comparison. Hardware, tool interfaces and stopping protocols also differ.

## What changed after training?

[Rehearse-4B](https://huggingface.co/datasets/zcheng256/Rehearse-4B-Data/blob/487dafd74032baa849eced35c4a51f57eb723c2d/README.md#L232-L248) supplies an exact match over 2,000 LIBERO starts. Adding 64 visual training updates before the same final training schedule raised completions from 1,708 to 1,743. We found 164 gains and 129 losses. One checkpoint per branch leaves training variability unresolved.

For every rollout, keep the start ID, its training exposure, the progress trace, the terminal predicate and the stop reason. With that record, a reviewer can distinguish a repaired scorer, a changed evaluation set and a policy that solves different tasks.

[Recounts](audit/outcomes.txt) · [Individual reviews](audit/review.tsv) · [中文](verdict-zh.md)
