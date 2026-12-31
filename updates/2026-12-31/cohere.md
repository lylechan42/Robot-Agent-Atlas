# What survives a fresh start in COHERE?

After practice, the authors froze the shared library and gave fresh agents no access to earlier sessions. With the library, they succeeded in 41 of 50 physical trials. Without it, they succeeded in 23.

[COHERE v3, Table I](https://arxiv.org/html/2612.27471v3#S4.T1) · [Earlier comparison](https://arxiv.org/html/2612.27471v2#S4.SS2) · [Audit](audit/README.md) · [Recount](audit/check_revisions.txt)

## What changed in the evaluation?

Version 2 counted tasks solved with two frozen snapshots. Agents solved 2 of 10 with the seed library and 10 of 10 with the evolved library. Version 3 counts attempts. Each method tried each task five times. The 90-minute limit counted timeouts as failures. Removing the library also removed the original tools, so the new comparison cannot isolate the contribution of later edits.

| System | All trials | Three tasks absent from practice |
|---|---:|---:|
| ASPIRE | 12/50 | 0/15 |
| COHERE without library | 23/50 | 0/15 |
| COHERE without high-level planner | 28/50 | 0/15 |
| Full COHERE | 41/50 | 8/15 |

On the [three unfamiliar tasks](https://arxiv.org/html/2612.27471v3#S4.SS5), COHERE tied bows in 3/5 attempts and built bridges in 5/5. A video supplied the assembly order. A tool developed while stacking tiles helped align parts at different heights. Unlocking failed in all five attempts as the grippers struggled to hold the key ring under torque.

## Resets also produced skills

Five workstations completed 311 practice episodes over 200.6 robot-hours, resetting their own scenes. During setup one robot learned how to locate the tip of a held tool. A second robot later consulted that skill to position a brush for calligraphy.

A useful simulation test would keep execution records available to both groups and let only one learn from resets. Then freeze both libraries and repeat the same tasks with fresh agents.
