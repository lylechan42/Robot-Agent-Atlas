# How much live time did rehearsal save on RoboDojo?

RUA-RSI spent 6.3 minutes per episode on the benchmark robot, compared with 8.4 for Online. On the same 420 simulated layouts it solved 36 more cases. That saves 2.1 minutes of live execution on average. The paper gives a limit for preparation but no mean preparation time for this panel.

[RUA-RSI, Table 5](https://arxiv.org/html/2612.43061v1#S4.T5) · [Appendix G, Table A6](https://arxiv.org/html/2612.43061v1#A7.T6) · [ORA, Figure 7](https://arxiv.org/html/2612.45193v1#S3.F7) · [Recount](audit/evening/README.md)

## Which layouts count?

Both agents used Claude Opus 5.5 on RoboDojo’s dual-arm robot in Isaac Sim. Online acted directly. RUA-RSI first built a MuJoCo scene from camera views and rehearsed there. A fresh session received the plan, checks and repairs and could measure the scene again.

| Author comparison | Online successes | RUA-RSI successes | Mean live minutes, Online → RUA-RSI |
| --- | ---: | ---: | ---: |
| First 285 episodes per method | 70 | 88 | 8.5 → 6.5 |
| First ten layouts both completed per task, 42 tasks | 111 | 147 | 8.4 → 6.3 |
| All 495 layouts both completed | 129 | 173 | Unreported |

These sets overlap. On the balanced panel the authors report 63 wins for rehearsal and 27 for Online. By subtraction, **84 passed with both and 246 with neither**. Rehearsal helped on 21 tasks and hurt on six. Sorting nesting dolls went from two successes in ten to eight.

## What did the clocks charge?

Both methods had the task’s step limit and 40 live minutes. RUA-RSI had up to 60 extra minutes for rehearsal. The [7.8-minute mean](https://arxiv.org/html/2612.43061v1#A2.T2) comes from LIBERO variants, where rehearsal and live execution had limits of 40 and 30 minutes, respectively.

[ORA’s separate study](https://fastrua.ai/blog/2026-11-code-mode/#counting) illustrates why the step limit matters. On 198 RoboDojo cases with DeepSeek-V4.1-Flash, ORA beat Uni-Robot-Agent 79 to 55 under their own budgets but trailed 21 to 32 by the simulator deadline. [Checks inside a program](https://arxiv.org/html/2612.45193v1#S6.SS2) consumed steps even while inference paused the simulator. RUA-RSI’s comparison retains the native step limit. The gain under equal total time remains open.
