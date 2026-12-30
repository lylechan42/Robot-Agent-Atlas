# Can the simulator supply the demonstrations, exercises and feedback?

The most useful controlled observation in [Sim-RUA](https://henrymaoye.github.io/sim-rua/) predates the final model. Starting from Fast-RUA 9B SFT and keeping episode-level rewards, the authors gained 3.8 percentage points on RoboLab with LIBERO alone and 14.4 with added exercises. The post does not establish equal sampling cost. The intervention also changes task difficulty and the opportunity for partial credit. It deserves a transfer experiment before large-scale collection.

[Field note](../teacher.md) · [中文解读](../teacher-zh.md) · [Reviews](review.tsv) · [Screening](screening.tsv) · [Reassessments](peers.tsv) · [Citations](citations.tsv)

## Search boundary

This is a targeted search for technical blogs, implementation reports and related experiments through 30 December 2026 at 14:22 Asia/Shanghai, 06:22 UTC. It includes earlier publications. Retrieval and verification continued after that cutoff. Searches covered English and Chinese terms for robot use, generated tasks, teacher programs, reinforcement learning and simulator feedback. All comparisons use the [previous collection](https://github.com/lylechan42/Robot-Agent-Atlas/tree/493c9f45a781cde4d565d69c48a718e98b67826c) as the starting point.

We followed links from author pages and technical articles into arXiv, public GitHub projects, tables, model cards and training artifacts. Two bounded X searches yielded four and 24 hits before overlap. The [author's announcement](https://x.com/ym62143561/status/2138053831976259930) led back to the article. Search hits and reposts carry no independent experimental weight. The [screening log](screening.tsv) preserves queries, overlapping leads and preliminary dispositions. The [intake table](intake.tsv) is definitive for the 16 new nodes. [Page digests](pages.tsv) cover the central article search. [Reviews](review.tsv) link other primary sources. No exhaustive new-paper or social coverage is claimed.

The Sim-RUA article is dated 28 December. The earliest commit we located for the [project directory](https://github.com/henrymaoye/henrymaoye.github.io/commit/1e80a17da3a66180fb1545ecccfbe263d1d53e82) is 30 December at 04:41 Shanghai time, after the prior search closed. We kept the article date and audited the [13:35 revision](https://github.com/henrymaoye/henrymaoye.github.io/tree/3749a4d97ec1980d1e67fc02ff76f606f540251c/sim-rua). Its HTML matched the public page. We found presentation assets but no linked training source, complete trial table or checkpoints there. Undated Fast-RUA and PEAR companion pages use the intake date.

## Which blogs are worth reading together?

| Question | Primary reading | Why it belongs here |
| --- | --- | --- |
| Can the teacher use privileged state? | [Sim-RUA](https://henrymaoye.github.io/sim-rua/#episodes) and [Datum](https://bennidict23.github.io/Datum-4B/#skills) | Contrast computing from an observed position with inserting simulator values. The action interfaces differ. |
| Does a successful demonstrator teach well? | [BAIR](https://bairblog.github.io/2026/12/06/agentic-data-curation/#the-gap-lies-in-the-data) and [RAI](https://rai-inst.com/resources/blog/scaling-simulation-data-generation/) | BAIR holds the learner fixed. RAI links AnyTask and ExpertGen. Check the [RGB experiment](https://arxiv.org/html/2603.15956v4#S6.T4) separately from point-cloud DAgger. |
| Can the agent cope with layout changes? | [He Zhu](https://zhuchichi56.github.io/blog/intro-to-rua-part-1/#case-shortcut) | The same spatial test goes from 464/500 to 439 with paraphrases, 341 with new goals and six with position swaps. The trained suites and the long-task audit have separate denominators. |
| Does recovery help? | [Independent Fast-RUA training log](https://xxtentiontt.github.io/fast-rua-sft-rl/) and [stable grasps](https://github.com/Znic11/robot-use-agent/blob/48b5200d160b0f43fa5735c267921e8a2cc6cd72/RESULTS.md#L57-L67) | Compare a change in the next tool call with an intervention that can spoil a secure grasp. Neither estimates the effect of the Sim-RUA critic. |
| What if the current model never succeeds? | [ZAP](https://zero-real.github.io/#training) and [SynthDemo-RL](https://arxiv.org/html/2609.21650v1#S4.T3) | Search from a replayed partial solution or bootstrap with a generated expert. SynthDemo-RL uses the target tasks directly. |
| Is a second environment worth the effort? | [PRIME](https://umass-embodied-agi.github.io/PRIME/#training), [PEAR](https://mit-han-lab.github.io/pear-blog/#tab-A4) and [Fast-RUA](https://roboterax.github.io/Fast-RUA/#robolab) | Compare within each recipe. Tools, test repetitions and checkpoints differ across articles. |
| Can the loop reach hardware? | [GRID](https://www.generalrobotics.company/post/introducing-auto-engineering-for-robotics) and [SimScale](https://arxiv.org/html/2611.41502v1#S3.SS4) | The vendor describes engineering interventions. SimScale tests what happens to the student trained on successful programs. |

The two individual training reports and the GRID case have their own evidence. BAIR, RAI, ZAP, Fast-RUA and PEAR are companion nodes. Their underlying studies receive the grades. RAI connects to both AnyTask and ExpertGen. The eleven standalone studies comprise five research papers and six reports, including EVA-RUA’s technical PDF. The original RoboLab study is distinct from existing track and submission records. The 41 new directed citations have source locations in the [citation table](citations.tsv). Other comparisons are editorial.

The CaPtain project page returned 404 in this search. We checked [Table 3](https://arxiv.org/html/2610.40799v3#S3.T3) directly. The BAIR page and [paper figure](https://arxiv.org/html/2612.06252v2#S2.F2) describe the same comparison. We did not count task descriptions as a new performance study. The TaiChu dataset already has a resource node. Its success replay remains entangled with checkpoint selection. A small-model project feeds exact positions as text. It is outside the comparison of student policies that must obtain their own positions. Tutorials, reposts and pilot runs without comparable tests remain in screening.

## What the evidence supports

| Decision | What was held fixed | Residual uncertainty and reading priority |
| --- | --- | --- |
| Expand practice | The Sim-RUA task comparison starts at the same 9B SFT and retains episode rewards. At the start of a separate 27B run, about 70% of generated groups had both wins and losses among eight tries. | [PRIME](https://arxiv.org/html/2612.33800v1#S4.SS3.p2.1) keeps 256 accepted episodes per update for 100 updates as the environment pool changes. [RUA-R1](https://arxiv.org/abs/2612.41437) measures what survives sampling. Keep both ahead for scaling. |
| Decide what the student observes | The orange example leaves (8.00 − 5.44) / 2 = 1.28 cm per side under ideal centering. Wrist measurement changes the reported 1.87 cm error to 0.67 cm. | [PyRUA-Coder](https://arxiv.org/abs/2612.17172) changes annotations on identical trajectories. [Agentic Data Curation](https://arxiv.org/abs/2612.06252) locates the first deviation by a student and revises the data. Neither judgment changes. |
| Interpret a training score | The offline value network has two 64-unit hidden layers. About 75,000 rollouts from mixed groups in three 27B runs supply its data, with one fifth held out. The critic is frozen and the advantage estimator uses λ = 0.8. | Hard rules also penalize particular mistakes. The positive and negative shares for each event type are training diagnostics. [StED](https://arxiv.org/abs/2612.12927) tests branches from restored states on a matched interaction budget. |
| Share winning traces | Fresh SFT rounds share a filtered pool. Seven 9B continuations failed to improve over their strong starting checkpoints. The critic and task distribution changed from round four. | Estimate the effect of restarting with identical winners and an equal compute budget. The documentation establishes a hand-designed data loop. It offers no test of an agent changing its own learning algorithm. |

Keep Sim-RUA at B/L2. It is a specialist recipe for training RUA policies. The reported work uses standard rollouts, state and rendering. Its additional demands are clear observation boundaries, coupled task and checker generation, per-turn event alignment and trace selection across versions. The authors allocate 20 eight-GPU machines to rollouts and four to updates. This is a workload breakdown, independent of whether any specific new simulation feature improves performance.

The 27B comparison rests on a 52.7% rerun of Fast-RUA with shared evaluation settings. The original report gives 50.8%. A separate discrepancy remains for the 9B SFT baseline. Sim-RUA cites 37.9%, while [Fast-RUA](https://roboterax.github.io/Fast-RUA/#robolab) gives 30.8%. Sim-RUA also reports two distinct schedules, 49.4% after a full SFT on 27,559 program episodes and 50.4% after the shorter first round. We do not assign any of these differences solely to the teacher.

All eleven admissions are B. Four reach L3 through code or individual record checks. Seven reach L2 through method and experiment checks. No training or hardware runs were reproduced. [Eighteen existing studies](../reassessments.tsv) keep their grades. The 19 S and 61 A selections are unchanged.

## Reproduce three checks

Use a separate input directory with the public documents named in [teacher-inputs.tsv](teacher-inputs.tsv) and [fast-inputs.tsv](fast-inputs.tsv), plus [2609.21650v1.html](https://arxiv.org/html/2609.21650v1). The last document's digest is in [intake.tsv](intake.tsv). The HTML scripts use Python with lxml. Run these from this audit directory, replacing INPUT with your directory.

```sh
python3 teacher.py INPUT
python3 fast.py INPUT
python3 synth.py INPUT/2609.21650v1.html
```

- [Figure recount](teacher.txt) reads Sim-RUA’s rounded SVG coordinates and one failed episode. We multiplied category rates by task counts and divided by their sum of 120. The remaining 92 tasks after dropping the three largest gains form a descriptive sensitivity check. Implied trial totals do not recover paired outcomes. The script also reads the He Zhu table and CaPtain ablation.
- [Paired attempts](fast.txt) join both models by task, initial state and attempt. The 128 practiced-task pairs come from 64 starts tested twice. The other 64 pairs come from 64 starts tested once. Next-turn queries use separate event counts. The [behavior detector](https://github.com/xxtentionTT/fast-rua-sft-rl/blob/e48e147abc7af567eab4ad7334ffc07ea37e6c68/tools/behave.py#L20-L27) treats full closure as a possible miss and searches the next code for a query. The CSVs cannot recover every action from that proxy.
- [Coverage recount](synth.txt) converts 57 task percentages into counts out of 50. Direct PPO turns ten of 27 all-failure tasks into at least one success and loses three previously nonzero tasks. After generated demonstrations, 53 tasks already have at least five successes before PPO. The control matches PPO training, excluding generation and supervised warm-up.
