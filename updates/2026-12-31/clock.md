# How much reasoning fits in a minute?

ThinkTime-Bench gave three models the same choice. They could deliberate before every skill call or answer directly with a short reason. All three scored higher with deliberation when the clock paused. All three scored lower once inference took time.

[ThinkTime-Bench, Table 1](https://arxiv.org/html/2612.48092v1#S5.T1) · [Audit](audit/README.md) · [Recount](audit/check_runtime.txt)

## Hold the robot skills fixed

The authors supplied ordered instructions and seven scripted skills. The visual task was to identify objects and track progress. The table shows the average fraction of subgoals Qwen3.8 completed within 60 simulated seconds on 26 tasks.

| Inference time charged | Deliberate | Direct text |
|---|---:|---:|
| None | 0.706 | 0.618 |
| H20 profile | 0.277 | 0.618 |
| Four times the H20 duration | 0.049 | 0.479 |

The team selected the 26 tasks after a pilot and ran a fresh seed. The paused advantage over direct text was statistically inconclusive. At the reference speed, extending the budget to 300 seconds reduced the gap to at most 0.04 across all three models.

## When does a paused recording suffice?

The [token clock](https://github.com/Vincent-Leon/ThinkTime-Bench/blob/f78d65e965b4b9cfa7a6a1c8d96711440167132d/exp/realtime_env.py#L110-L145) freezes simulation during the actual model call. It charges fixed overhead, uncached input and output generation, then advances simulated time before delivering the result.

Shifting a paused recording by those delays can approximate a slower run when every call blocks execution and the world stays still. Concurrent planning changes the problem. In a [separate experiment](https://arxiv.org/html/2612.48092v1#S5.SS2), increasing inference duration sixteenfold reduced the number of episodes adopting a background plan from 52 to 18 out of 60. A late proposal can change which action runs. Testing that effect requires another closed-loop run.
