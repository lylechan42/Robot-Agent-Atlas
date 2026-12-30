# Which robot tasks actually finished sooner?

Robo-Pi cut average trial time by 17% with GPT-6.1 Sol. Among the 17 tasks that both systems solved, completion time fell just 1.7%. A faster evaluation run can save money while doing little for someone waiting for the robot to finish.

[Robo-Pi supplement](https://henryliu0405.github.io/robo-pi/blog/#supplement) · [ActAhead data](https://github.com/thr-0731/ActAhead/blob/8b5783a12b24916b216dd25cbe09f8dc816eec6c/experiments/actahead_formal.csv) · [Recount](audit/evening/README.md)

## What changed in Robo-Pi?

On the same 79 tasks at medium effort, Sol completed 26 with Codex and 26 with Robo-Pi. Seventeen were common, nine were unique to each and 44 failed in both. On common wins, input volume dropped 70.6%. The time saving was much smaller. Those 17 tasks tell us about the time to perform work both agents could do. They exclude every task where the choice of harness changed the result.

A separate [GPT-6.3 Astra comparison](https://arxiv.org/html/2612.38661v1#S4.SS3.p6.1) reveals where the work moved. On 35 RoboDojo tasks solved under all three settings, Robo-Pi used 158 fewer calls before the first action and 69 more afterward than native Codex. It issued shorter motion sequences and observed more frequently. Across the full 180 tasks mean request delay rose from 11.9 to 13.2 minutes. The paper counts 11 real-time tasks among those 180.

Robo-Pi also supports [controller replay](https://github.com/HenryLiu0405/robo-pi/blob/d719bcf0b2660d9ed0d82228364b7603cf4f8501/integrations/embodied/pi_embodied/replay.py#L37-L102). Feeding recorded observations into two controllers can identify the first action that changed. Measuring whether that change helps requires letting the environment respond to the new action.

## What happens when the next plan starts early?

[ActAhead](https://github.com/thr-0731/ActAhead/blob/8b5783a12b24916b216dd25cbe09f8dc816eec6c/docs/ACTAHEAD.md) overlaps planning with motion, permits some early movements and checks the held object and pose before release. We paired the baseline and full system by task, start and disturbance in the 540-row experiment. For a moved object, the intervention had to occur on both sides. The time column uses the geometric mean of duration ratios on joint wins.

| Condition | Pairs | Both solved | Gained | Lost | Duration change |
| --- | --- | --- | --- | --- | --- |
| No change | 52 | 46 | 0 | 2 | −25.7% |
| Target moved | 51 | 45 | 0 | 1 | −18.7% |
| Destination moved | 45 | 44 | 0 | 0 | −20.6% |
| New instruction | 38 | 17 | 6 | 3 | −17.2% |

Both systems solved 158 of 186 eligible pairs. All six new wins came from instruction changes. That condition stopped after 78 of 108 planned episodes, leaving 38 matched pairs. In the undisturbed group, the planning-only variant saved 7.8% on its own 47 joint wins. The full variant also changes motion speed and cornering. The two percentages use different subsets.

## Other ways the numbers can diverge

- [Galbot-RUA](https://github.com/linhxkkkk/galbot-rua-blog/blob/70a6f3153a6e26dc1be1cd8391f9d230b88deb1a/index.html#L451-L480) reports RoboDojo medians of 1,050.8 and 377 seconds for serial and streaming execution, with success of 95.65% and 90.8%. The report does not give a paired success ledger at the 600-second cutoff.
- [DuoRUA](https://arxiv.org/html/2612.46803v1#S5.T4) tests simulated requests while Fast-RUA controls the arm. Speaking the next intention rather than remaining silent raised agenda corrections from 76 to 84 out of 120, while on-time completions moved from 45 to 44.
- In an independent [RGB-D tracking study](https://github.com/latentstride/live-rua/blob/f66d568ed983f44575db07174fc08ac0aff962f5/docs/FINAL_RESULTS_REPORT.md#L15-L46), the full system detected all four first drifts at 0.08 m/s. It completed none of the four tasks.
- [RoboX](https://arxiv.org/html/2612.46910v1#S4.T4) solved 52 of 100 RoboTwin episodes within 150 turns. The comparison agent solved 23 at 150 turns and 52 at 300. Turn caps change the conclusion, and elapsed time is a separate measure.

## A correction to the offline comparison

[E5prit v2](https://arxiv.org/html/2612.43366v2#A1.T1) changes nine online task rates in [v1](https://arxiv.org/html/2612.43366v1#A1.T1). The frozen programs now win on three tasks, tie on 11 and lose on 20, compared with 7, 10 and 17 previously. Online key insertion rises from 70% to 100%, removing the apparent advantage of the frozen program at 98%. The frozen four-dimension rate remains 92.83%. Online rises from 94.38% to 96.98%. Average deployment time remains 800 seconds online and 120 with the prepared programs. The latter use extra development time and still call a model in 1.8% of trials.

## What to log

Record every scheduled start, whether a perturbation actually occurred, the first physical correction, the final verdict and the reason a trial ended. Report success before the same deadline on all assigned trials, then show the gained and lost cases and time on joint successes. Keep the full trial duration for capacity planning. Put offline development time in its own column.
