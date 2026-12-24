# Which resources justify a separate study?

[All 44 decisions in English and Chinese](review.tsv) · [Evidence for each decision](studies.md) · [Source index](sources.tsv) · [51 related studies](peers.tsv) · [English field note](../../independent.md) · [中文专题](../../independent-zh.md)

We followed the 44 candidates from the [previous review](../scope/resources.tsv). The [map selection](https://lylechan42.github.io/Robot-Agent-Atlas/?rn-scope=independent&rn-priority=all) contains 34 new study records. Two candidates belong to existing studies. Eight remain supporting resources. All 44 original nodes and their links to source material remain available.

## Decision rule

A study needs a distinct question, inspectable conditions and an outcome that can be compared with another method, measurement or evaluation rule. We looked for counterexamples in failed attempts, hidden starts, alternate scoring criteria, time budgets and step-by-step records. A credible independent analysis of a method already covered can qualify. A second presentation of the same experiment belongs with its first record.

These records comprise one arXiv paper, one author PDF, 19 evaluation reports, ten technical reports and three project reports. Titles for experiments without independent publication titles describe the scope we evaluated. L3 means code or individual records were checked for the specified claim. We assigned L3 to 31 new studies and L2 to three. The updated graph contains 739 studies and 266 resources. Its 2,174 citation links include [13 additions](citations.tsv). Editorial comparisons and study–resource links are separate.

| Priority | New | Total | Reading decision |
| --- | ---: | ---: | --- |
| S | 0 | 28 | The strongest new controls refine existing directions. Each still depends on a limited task family, evaluator, controller or hardware configuration. |
| A | 9 | 155 | These comparisons can change a concrete choice in development, execution or evaluation. |
| B | 23 | 395 | Keep specialized controls and implementation results for the relevant problem. |
| C | 2 | 161 | A small action-library test and a deployment matrix supply narrower background. |

The suggested reading budgets of 20 S, 60 A and 150 B remain exceeded. We retained comparisons that change the stage under test, the available feedback, the denominator or the acceptance rule. The default map opens on the 183 S and A studies. For a short route, start with BiGym 2.0, AirDive and Embodied Bench.

## Nine key comparisons

| Study | Decision it informs | What remains unresolved |
| --- | --- | --- |
| [BiGym 2.0](https://arxiv.org/html/2610.07594v3#S4.T2) | Independent development sessions distinguish the chance of producing a good controller from its reliability after freezing. | One demonstration video per coding session versus 60 demonstrations for learned policies. The tool comparison uses another build. Dishwasher closing has a fixed reset. |
| [AirDive](https://github.com/modaxiansheng/AirDive/blob/ebd3febfe902e318a051bef63944667a312badcb/docs/paper/AirDive-TR.pdf#page=37) | Matched continuations distinguish protection of an already good grasp from rescue of a missed one. Injected faults and natural alarms favor different responses. | The 40 cases came from 735 lifts in 751 starts. Only 29 triggered an actual retry. In three separately forced misses a retry recovered one placement within 220 steps and two within 300. |
| [Embodied Bench MuJoCo](https://github.com/SII-ZhangYiFei/embodied-bench-mujoco/blob/41966b6c623aa53077974a3365ea6abdc2757f97/docs/physics/scale/all.md) | The paired results show how a simulator change can reduce task credit while increasing completions that pass contact checks. | Initial poses can differ at paired IDs. Reset checks, control, approach speed and contact response changed together. The thresholds are simulation diagnostics. Only 121,016 of 122,000 attempts reached a policy action. |
| [DexTutor](https://github.com/dextutor/dextutor.github.io/blob/6a46e6e90994a35e71c45d47964b529c8b150a2f/index.html) | Assess the quality of the check, the robustness of the teacher and the learning curve of its student separately. | One run per curve. The five-demo comparison on 29 tasks is inconclusive. No hardware success denominator is available. |
| [Demo2Sim2Target](https://github.com/Wen-HanHsieh/agentic-real2sim2real-dex/blob/583237a6471b98412c5b2b6efff130737e4e2c70/data/site_data.json) | Matching the package across two simulators exposes a failure that a fresh local test misses. | Target feedback returned during development. These are small, unpaired simulator samples with different tests. No hardware trials. |
| [OmniDive · Streaming](https://dex-gem.ai/blog/omnidive-full-duplex-inference/#step-boundary-cancellation-full-noise-cold-replacement) | Two streams at the same rate produce radically different outcomes. A separate held-out test shows that faster responses can leave recovery unchanged. | Blocking scored 50/50 at 9.2 Hz with paused physics and 30 denoising steps. Three-step replacement also shortened committed packets to two ticks. We checked code and author tables without rerunning the policy. |
| [Qwen4 timing study](https://github.com/siddhartha-yz/RUA-research/blob/e089a95f044e28a613e9a4193092d6667098e3ec/results/qwen4-rolling/tempo/grace.md) | The same decisions under two delivery schedules separate missed deadlines from wrong decisions. The advantage nearly disappears with a longer deadline. | The timing swap is a post hoc 50 ms simulation replay. Only 132 of 144 cases produced both decisions. The extra eight seconds extend timed-out trajectories. Live arms generated fresh reasoning. |
| [Robot Success Audit](https://github.com/oniani1/robot-success-audit/blob/8ea4998a70c662ad84290b3831125e6153621c85/basketball/paired-test/learning/README.md) | Matched training runs show that both accumulated reward and the final score can prefer the policy that misses the physical event. | Centering and releasing after first credit changed 81.5% of training actions. Any passage counted 475 for the edit, including rim overlaps. Measuring full return continues beyond the usual stop. |
| [EmbodiInfer · Kernel tuning](https://github.com/BUAA-CI-LAB/EmbodiInfer/blob/3de90b810a0c1ae1b84ea9e8d3a726f8073c490f/docs/proposals/0008-kernel-tuning.md) | Eight traceable kernel changes connect agent proposals to whole-policy timing, exposing how operator-level estimates overstate savings. | Operators were selected by developers. Clocks were unlocked and checks used the same mixed precision. A separate GR00T test cut the GPU segment from 44.5 to 23.5 ms at batch eight, while four-H200 PPO medians were 14.7 vs 14.5 seconds per iteration. |

## Decisions to keep existing records

| Resource | Treatment | Reason |
| --- | --- | --- |
| [Skydive Car Assembly](https://github.com/GehaoZhang6/skydive-car-assembly/blob/886ab5dc8fac05adb9b5c92f32e9f5b6e9676d37/assembly/session.py#L145-L178) | Supporting evidence | The scoring code permits credit after a brief alignment. Without run histories it cannot show how often this affects a result. |
| [KnowinAgent-Uni Lite](https://arxiv.org/html/2612.01893v2#S4.SS1) | Linked to KARD | KARD v2 identifies the exact submitted agent and reports both averages. This implementation belongs with the existing paper. |
| [skydive-linux-ur5e](https://github.com/Zeric-W/skydive-linux-ur5e/blob/7f775df1132dfbd4e30391fd0334d956034537ef/results/2026-12-17/review/check.json) | Supporting evidence | One reconstructed trajectory supports a useful diagnostic example. It cannot establish an agent recovery rate. |
| [agentic-sim2real-repro](https://github.com/tzhazuma/agentic-sim2real-repro/blob/49e5205cf4bddfb670f02a532b8b9862385b5c4d/results/Skydive_RUABench_like/rt_results_v1.json) | Supporting evidence | Moving pixels isolate the clock effect but provide no robot actuation or contact evidence. |
| [RoboDojo 22×50](https://github.com/lylechan42/Robot-Agent-Atlas/blob/c56f27aca7846b0c05036a0ec9ed2c6b2843559c/updates/2026-12-22/audit/recheck-hf-local.txt) | Supporting evidence | The archived analysis is useful, but its original tables cannot currently be checked as an independent publication. |
| [IEEF](https://github.com/oj-afraid-student/Temporal-Feedback-for-Robot-Use-Agents/blob/b0c591db8a3181fcc62546384348bec56dcdd4b1/pairs.csv) | Supporting evidence | The threshold analysis is useful for instrumentation. The released pairs cannot establish whether grip events caused a recovery or damage. |
| [Robota-SD](https://github.com/robota-ai/robota-pd/blob/39c3a524e66bffc8c09b0a546b3125e23561b0a0/index.html) | Linked to Robota-PD | Link the historical name and old table to the existing Robota-PD review. The superseded project URL returns 404. |
| [Microcosmos · RoboLab-120](https://huggingface.co/datasets/MicroAGI-Labs/microcosmos-nano-robolab-120-results/resolve/bde4e299ecfdee20d07b02d390d11d64b3df3437/episode_results.jsonl) | Supporting evidence | The release is useful for checking evaluator semantics. It lacks a comparison explaining what changed policy behavior. |
| [flashflow-vla · Triton](https://github.com/ell-hosse/flashflow-vla/blob/4bb657698bf46f195f863068a227c76edde71060/README.md) | Supporting evidence | A verifiable baseline ablation strengthens a runtime comparison. Its scope ends at cached-feature prediction. |
| [PhyDive](https://github.com/manifoldai-research/phydive/blob/8551edd75aa12a87ed38c430ea9a94b87b83fe90/index.html) | Supporting evidence | Keep the deadline definition and branched training design as context until matched trials can be reviewed. |

## Release differences and limits

- KnowinAgent-Uni Lite matches the KARD v2 submission. Robota-SD was renamed Robota-PD. Both have existing reviews. The earlier Robota table and its extended training comparison use different budgets.
- The [revised SafeLIBERO files](https://github.com/Shaswat2001/safety-leaderboard/blob/a17e1d60cf74f31df124bdcd6e0eac4e5a7d1429/leaderboard/safelibero_long.json) show 55 raw and 70 filtered completions in 312 pairs. The older run gave 54 and 43. With equal execution horizons documented for 12 policies, 288 pairs give 54 and 69. Violation-free completions rise from 5 to 15, with 12 gains and two losses. Run records changed together with horizon documentation. The cause of the reversal is open.
- The [updated lab study](https://github.com/SII-ESILab/SkydivetoLab/blob/5f080f8b9109bd1a3aa13b14471ad20fcfaee5d7/data/paired.json) supersedes an earlier fixed-reply replay. It loses 16 of 33 label successes when clicks are decoded from coordinates. The older 15 of 35 and the new result cover different records.
- The pinned RoboDojo 22×50 exports returned HTTP 401. Its [earlier aggregate review](https://github.com/lylechan42/Robot-Agent-Atlas/blob/c56f27aca7846b0c05036a0ec9ed2c6b2843559c/updates/2026-12-22/audit/recheck-hf-local.txt) is preserved. We did not infer matched states from common IDs or substitute other datasets. The Ultrafast social post was inaccessible and X API access returned 402. We used the official project and GitHub releases. Project links returning 404 were checked against pinned files and renamed projects.
- The prior [705-study release](https://github.com/lylechan42/Robot-Agent-Atlas/tree/c56f27aca7846b0c05036a0ec9ed2c6b2843559c) remains the reference for earlier priorities. The 51 related judgments are incorporated into existing events in the same 25 December snapshot. No older study changed priority. Eleven resource records were revised, while 34 separate study records carry the new grades.
- At the selected resolution, 19 of 32 runs produced eight communities and 13 produced nine. We retained names after checking membership overlap. Ratings have no role in the clustering inputs.

## What we checked

Review window on 25 December 2026, 02:54–03:16 UTC+8. We checked official repositories and their release history, arXiv, author pages, public datasets, and the earlier Atlas evidence. We searched for title variants, matching publications and superseding reports. The scope is the 44 recorded candidates. Dates identify public reports or the dated version when an original publication date was unavailable. A single report can contain several experiments with different denominators. Only measured conditions are reported as results.

The four local audits below accept files named in their manifests. Save the public inputs in a local directory, preserving any relative paths. The scripts compare SHA-256 digests before use. Large upstream data and code archives stay outside this repository. The calculations use published records. We did not execute third-party control code, retrain a policy or run new robot trials.

| Script | Inputs | Output | Coverage |
| --- | --- | --- | --- |
| [control-recount.py](control-recount.py) | [13 files](control-inputs.tsv) | [Counts](control-results.txt) | Matched alarms, termination labels, timing, controller and task comparisons. SE3 uses PyArrow. |
| [recount.py](recount.py) | [9 files](inputs.tsv) | [Counts](results.txt) | Local and target simulator gates, controller interventions, BiGym sessions and DexTutor curves. |
| [paired-recount.py](paired-recount.py) | [21 files](paired-inputs.tsv) | [Counts](paired-results.txt) | Screen commands, held-out layouts, collisions, contact screening and delivery-time replay. |
| [engine-review.py](engine-review.py) | [14 files](engine-review.tsv) | [Counts](engine-review.txt) | Runtime interventions, restored training budgets, safety filters and approved kernel runs. |

Run a script with Python 3 and the local input directory as its only argument. For example, after obtaining the nine files in the second row, run `python3 recount.py /path/to/inputs`. An individual file match verifies its identity. The [decision notes](studies.md) explain what each comparison supports.
