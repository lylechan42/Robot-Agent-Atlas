# Which demonstrations help a policy learn?

A simulator can verify that a task finished and still supply a poor lesson. A student may miss the cue for choosing an arm, copy a pause indefinitely or never see enough variation to recover. These failures call for different changes to the data.

25 December 2026 · [CAST, Table IV](https://arxiv.org/html/2612.01738v1#S5.T4) · [中文](sdg-zh.md) · [Source audit](audit/sdg/README.md) · [Recalculated results](audit/sdg/results.txt)

## Can the student tell what to do?

[FOCUS](focus.md) asks whether another image changes what a model predicts the demonstrator will do. A missing cue can also be fixed during collection. In [Hidden Variables](https://arxiv.org/html/2611.22388v1#S4.T6), operators who knew where a hidden block was could reach for it immediately. A student trained on those camera-based demonstrations chose the correct arm in 53% of physical trials. When demonstrators looked first, arm choice reached 100%. Full pick-and-place reached 60%. Each condition had 30 tests.

Timing matters too. In [The Illusion of Success](https://arxiv.org/html/2612.10781v1#S4.T1), two ways of doubling demonstration duration gave very different π₀.₅ success rates on LIBERO-Goal. Slowing the motion gave 46.2%. Inserting long pauses gave 4.4%. A camera check alone would miss this defect.

## Can the robot repeat it, and what gets lost when we filter?

[CAST](https://arxiv.org/html/2612.01738v1#S5.SS1.SSS5) uses a sample of target-domain replays to estimate which successful simulator trajectories will still work. It also retains different ways of carrying out the task. Four physical FR3 tasks had 30 tests each. Counts below are reconstructed from the rounded rates.

| Training pool | Successes | Rate |
| --- | --- | --- |
| All demonstrations | 33/120 | 27.5% |
| Random half | 38/120 | 31.7% |
| Half selected for replay validity | 46/120 | 38.3% |
| Half selected for coverage | 52/120 | 43.3% |
| Half selected for both | 74/120 | 61.7% |

Half of each source pool was deliberately stressed. The downstream comparison used 64, 51, 27 and 23 physical replay labels across the four tasks. Ten examples were used for a separate test of the predictor.

Some valuable examples are hard to recognize by sight. In a [physical extraction study](https://arxiv.org/html/2612.32913v1#S5.F5), replacing two of 20 demonstrations with higher-resistance pulls raised success at an intermediate load from 11.1% to 82.2%. Pull duration also changed. A useful collection record would preserve resistance and time under load alongside the video.

## Repair, then test what changed

[Targeted Trajectory Repair](https://arxiv.org/html/2612.32777v1#Sx4.T3) locates a recoverable state before failure and generates a new continuation. On six physical tasks, its student completed an estimated 139 of 162 trials versus 101 with DemoGen. The comparison that isolates training on the suffix took place in simulation.

A fair test of a data change needs a random subset of the same size and a full-data reference. [CuraEval](https://arxiv.org/html/2610.38221v1#S4.SS5) revisited the same training seeds for Square. Keeping the shortest 75% appeared to gain ten points. Using the final checkpoint, 200 episodes and shared evaluation seeds together changed the difference to minus one point.

**For synthetic data generation**, keep the initial state, what the student could see, the teacher action and why an example was kept or repaired. Compare removal, correction and regeneration on the same held-out layouts. Report the hard cases separately and include the cost of generating rejected candidates. This is a proposed comparison across methods.
