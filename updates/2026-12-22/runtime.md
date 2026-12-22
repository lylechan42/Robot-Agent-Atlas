# When does faster inference change the next action?

22 December 2026 · [Chinese edition](runtime-zh.md) · [Pinned inputs](audit/ultrafast-inputs.tsv) · [Recalculation](audit/ultrafast-results.txt)

The Lento comparison in Ultrafast-Embodied separates the time spent in the model from the time a robot waits between actions. Across two inference configurations, the mean planner time fell by about 636 ms. The gap between successive movements fell by about 816 ms.

| Measurement | Original | Optimized | Speedup |
| --- | ---: | ---: | ---: |
| Planner prefill and decoding per gap | 884.9 ms | 248.4 ms | 3.56× |
| End of one movement to start of the next | 1,594.5 ms | 778.1 ms | 2.05× |

The second measurement includes camera acquisition and excludes physical motion. The available paired traces for complete episodes cover three pairs on one task and one seed. They cannot establish an average episode speedup across the full set of 100 runs.

For a follow-up experiment, keep the observations, controller and physical clock fixed. Count how often a revised command arrives before the last useful moment, and report any cases that the faster configuration loses. The [audit script](audit/ultrafast-audit.py) records how the timing figures were derived.

[All notes](../README.md)
