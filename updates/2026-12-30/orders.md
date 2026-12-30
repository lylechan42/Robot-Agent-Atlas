# Which factory orders left usable parts?

DeployBench now lists 180 trials. None finished a complete order. Nine retained some accepted output. The newest system also shows what can go wrong before either arm receives a command.

[Replay viewer](https://robotdeploybench.org/#replay) · [Protocol](https://robotdeploybench.org/protocol.html#opus-56) · [Counts](audit/sandbox/orders.txt) · [Audit](audit/sandbox/README.md) · [Earlier 165-trial report](../2026-12-23/brief.md)

## What changed in the latest run?

The original 165 records match by model, task and seed on retained units, elapsed simulation ticks and reason for stopping. The new 15 cover Opus 5.6 on the same five orders and three starts, with a different machine. The benchmark authors restarted three interrupted loading trials and excluded the partial attempts.

| Outcome | Original 165 | Added 15 | All 180 |
|---|---:|---:|---:|
| No new progress | 142 | 7 | 149 |
| No meaningful motion or progress | 5 | 7 | 12 |
| Irreversible failure | 15 | 1 | 16 |
| Deadline | 3 | 0 | 3 |
| Complete | 0 | 0 | 0 |

Six trials retained 26 packed boxes in total. Three retained four sorted screws. These nine trials are already included in the stop categories above.

Gemini 4 Neon led at 9.26% mean order completion. Each order type has equal weight. The authors report 0.914% of expert throughput. The benchmark charges an incomplete order its full deadline, even after an early stop. The simulator pauses during inference. The viewer alone cannot establish the expert denominator or real hourly output.

## What failed before the action?

The authors report that 677 of 1,047 Opus 5.6 decisions exhausted the 512-token budget without a valid tool call. The controller kept its previous targets. This happened on every decision during box packing. In folding, all three runs lifted the blank and none produced an accepted box.

An evaluation service should record whether a command was usable, which physical step followed, which units remained acceptable at the end and how much time and help they cost. The vendor’s [Atlas pilot](https://bostondynamics.com/blog/actions-and-agents-for-long-horizon-work/) counted correct part placements with interventions. [LABIT](https://arxiv.org/html/2610.16398v1#S4.SS2) restored failed steps by hand. [HALTER](https://arxiv.org/html/2609.19413v1#S4.T2) reduced operator effort while increasing cycle time relative to AutoEval. Each answers a different operational question.

[Can a twin pick the hardware leader?](raiden.md) · [Candidate search](search.md)
