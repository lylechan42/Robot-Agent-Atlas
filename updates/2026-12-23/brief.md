# What counts as a completed order in DeployBench?

Nine of 165 public DeployBench trials ended with some accepted parts. None completed an entire order. Counting the parts that still meet the specification at the end separates systems that would otherwise tie. The simulator pauses during inference, so estimating factory throughput also requires a test with a running clock.

23 December 2026 · [Scoring protocol](https://robotdeploybench.org/protocol.html#scoring) · [Trial results](https://robotdeploybench.org/#replay) · [Reproduction guide](audit/README.md) · [中文详解](brief-zh.md)

## Three ways to read one run

A robot can place a part in the correct bin and knock it out on a later move. For this task, the [order monitor](https://github.com/robotdeploybench/deploybench/blob/ec655214f80273fed32f7e6d9e24009c2787bba3/deploybench/evaluation/orders.py#L96-L137) can revoke that credit. Tasks that count a crossing use a different rule to avoid counting an item twice.

The [released trials](audit/deploybench-cells.tsv) cover 11 systems, five tasks and three paired seeds (0, 1 and 3). Each system ran once per task and seed. The three systems with any accepted parts illustrate the difference between partial progress and delivery.

| System | Mean completion | Complete orders | Estimated share of expert throughput |
| --- | ---: | ---: | ---: |
| Gemini 4 Neon | 9.26% | 0/15 | 0.9143% |
| GPT-6.3 Astra | 7.41% | 0/15 | 0.7348% |
| Opus 5.5 | 0.74% | 0/15 | 0.0684% |

**Completion** averages the final fraction of accepted parts over seeds and then tasks. Neon delivered 14 of 36 packing units and 2 of 27 screws. Its other three tasks scored zero. Using only seed 0 reverses the order of Neon and Astra.

**Order success** requires every part to pass final acceptance. **Normalized throughput** compares the rate of accepted units against the expert reference. An incomplete run incurs the full time allowance even if it stopped early. The [recalculation](audit/deploybench-results.txt) uses the expert times that set the deadlines as a proxy. The official batch reference times were unavailable. The proxy agrees with the published figures at their displayed precision.

## What to test next

The [stop conditions](audit/deploybench-monitor.txt) distinguish a stalled job, a short period of inactivity, machine waiting and an unrecoverable failure. Compare two inference clocks with the same tool interface, starting states and frozen policy. Record when each part first passed inspection, when it lost credit and how often an operator intervened. Repeat on held-out hardware before using these rankings for system selection.

DeployBench received **A/L3**. The 23 December update also covers [RoboRAS](roboras.md). Together the two reviews added 18 papers or reports and four resources. All 23 reassessed papers kept their grades.

[More research notes](../../README.md)
