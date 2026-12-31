# When learning to recover makes the first mistake more likely

Second Nature trains a fast controller on successful episodes collected with a reasoning model available to intervene. On two changed goals, the updated controller finished more tasks. It also put the object in the wrong place more often along the way.

[Second Nature, Table 19](https://arxiv.org/html/2612.47702v1#A8.T19) · [Audit](audit/README.md) · [Recount](audit/check_runtime.txt)

## Two ways to learn from an intervention

In two of the ten CF-Goals tasks, the instruction asks for a bowl or cream cheese **in front of** the stove. Putting it on the stove repeats a familiar action. The authors counted that placement even when the robot subsequently corrected it.

The team ran 300 deployment episodes with intervention enabled. They used successful episodes to update the fast controller, keeping either all turns or only those after the first escalation to the reasoning model. They then tested the controller on its own.

| Training data for the update | Final success | Ever placed on stove |
|---|---:|---:|
| No update | 2/120 | 49/120 |
| All turns | 19/120 | 77/120 |
| After first intervention | 24/120 | 91/120 |

Counts follow from the reported percentages for two goals, 20 episodes each and three runs per controller. An episode can count in both columns.

## What the monitor missed

The monitor checks for backtracking, oscillation and gripper reopening. A fluent movement toward the wrong target can pass all three checks. In 86% of wrong-placement episodes the monitor fired only after the object reached the stove. Training on the remaining actions can teach the controller how to move it back.

The authors [replayed the commands](https://arxiv.org/html/2612.47702v1#A8) in fresh environments with the original seeds and opening motions. An earlier replay missed many wrong placements. A useful regression test would retain both the first wrong placement and the final outcome.
