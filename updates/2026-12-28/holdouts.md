# Which starts were still unseen?

A simulator can rerun two controllers from the same state. To measure generalization, we also need to know when each team first saw that state and what they changed afterward.

[mini-RUA](https://github.com/yunbeiz/mini-RUA/blob/4308d38eeaecfcf7f3bbceb7f07eb0f704936ca2/docs/release-results.md#L8-L76) · [DRUA](https://github.com/SMU-DIGA/drua/blob/ffdc0ee4b172de23328ac4b158a2c097a1f83b56/index.html#L171-L196) · [SolveSim2Real](https://github.com/Ido-Zuk-Git/solvesim2real/blob/7f4e4b279769fe1434a96dd55038cf4131c7bffa/contributions/robocasa/open-drawer/2026-12-26-nevobiton8-r1/cases/open_drawer-R01/ruling.md#L36-L60) · [Evidence and recounts](audit/README.md)

## One leaderboard, two different tests

[Native-RUA](https://huggingface.co/datasets/Good-Fellow/nativerua-9b-libero-eval-results/blob/4ed5001bbb59404ec51ec8ff6cdd121a32b9437e/README.md) and [PyRUA-Coder](https://github.com/Littleor/RUA-Leaderboards/blob/5cce9f3166d46007e86b2b380c34ada27a8a3d51/data/libero/agents.json#L160-L272) both ran the same 2,000 LIBERO sample IDs. Native passed 1,895 and PyRUA passed 1,796. We paired the published labels. Native alone passed 183 starts, PyRUA alone passed 84.

The common test set for unseen starts has **zero entries**. Native reserved indices 0–9. PyRUA reserved 40–49. Each model used the other’s test starts for training or validation. The submissions also differ in sensing, tools and budgets. Their individual held-out scores answer different questions.

## What a paired comparison can tell us

[mini-RUA](https://github.com/yunbeiz/mini-RUA/blob/4308d38eeaecfcf7f3bbceb7f07eb0f704936ca2/docs/release-results.md#L8-L76) kept the model and robot adapter fixed within each comparison. Each agent had to declare completion. The developers set aside 1,600 starts on the same 40 tasks while choosing the harness. We compared each release run with its terminal agent on those starts.

| Model | mini-RUA only | Terminal agent only | Net gain |
| --- | --- | --- | --- |
| GPT-6 Astra | 287 | 147 | +140 |
| GPT-6.2 Astra | 186 | 157 | +29 |
| Opus 5.5 | 310 | 212 | +98 |
| Opus 5.6 | 60 | 52 | +8 |

For Opus 5.6 the net change hides 112 different outcomes. Each side ran once per start, so repeated runs would help distinguish sampling noise from a consistent regression. Only GPT-6 Astra used an extra check before declaring completion. The comparison measures the complete configuration.

## When the agent chooses what to keep

[DRUA](https://github.com/SMU-DIGA/drua/blob/ffdc0ee4b172de23328ac4b158a2c097a1f83b56/index.html#L171-L196) accepted five successive edits on practice tasks. On a separate five-scene test per unseen single-step task, success slipped from 19% to 16% at the third edit. A fresh test of the initial and final versions on 20 scenes per task found a gain from 12.0% to 26.3%. Multi-step success reached just 3.1%. One development run changed both the controller and the method for improving it. The contribution of each remains open.

[The drawer study](https://github.com/Ido-Zuk-Git/solvesim2real/blob/7f4e4b279769fe1434a96dd55038cf4131c7bffa/contributions/robocasa/open-drawer/2026-12-26-nevobiton8-r1/cases/open_drawer-R01/ruling.md#L36-L60) applied the same idea to a simulator change. Adding a closing force reversed 2/24 outcomes on the planned comparisons. Pooling in the exploratory cases raised that to 11/48. A separate reviewer reported 0/24 on fresh pairs. We could recount the first two results. Only the reviewer's summary was available for the third. The simulator omitted a force, yet the effect depended on how the gripper pulled.

## What to save alongside a seed

Record which versions used the start for training, selecting a change or final testing. Keep the before and after labels together. Once a failed test informs the next edit, keep it for regression testing and draw fresh starts for the next claim about generalization.
