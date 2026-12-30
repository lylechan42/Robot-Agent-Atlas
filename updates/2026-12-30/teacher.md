# What can a simulator teach a robot-use agent?

Sim-RUA makes a good case for generating practice tasks along with the code that checks them. With the same 9B starting model and a reward at the end of each episode, adding generated tasks shifted the gain on an unseen benchmark from 3.8 to 14.4 percentage points. This comparison tells us more about what to build first than the larger 27B result does.

[Sim-RUA](https://henrymaoye.github.io/sim-rua/) · [Fast-RUA](https://roboterax.github.io/Fast-RUA/#robolab) · [RoboLab](https://arxiv.org/html/2604.09860v4#A1.p3.1) · [Sources and recount](audit/README.md)

## What the student can see

In ordinary visual distillation the teacher can see exact object poses and the student has to act from sensors. Here the student also learns to ask for a better observation, call tools in Python and decide what to try after a miss. A training example includes the code, its output and the next decision.

A [rule-based teacher](https://henrymaoye.github.io/sim-rua/#episodes) uses hidden state to resolve the target, choose a grasp and check the outcome. Positions in the program it demonstrates start from pixels or measurements, sometimes with an offset. In the orange example the open fingers leave about 1.3 cm on each side. The first estimate misses by 1.9 cm. A wrist view brings the error below 0.7 cm. The teacher takes that second look before 96% of first grasps on composed tasks, even when the first estimate is good. This matters because the student cannot see the first estimate's true error.

The policy could still learn a choice of target or grasp that depends on hidden information. A useful test would hold the visible scene fixed and vary only the privileged state. Check whether the teacher changes its decision before asking for another measurement. [Datum](https://arxiv.org/html/2612.35146v1#S3.SS2.p2.1) fills simulator values into explanations and commands under another interface. The two reports leave the best way to write this supervision open.

## Which practice transfers?

The authors drew from over 1,200 RoboUniverse-10K scenes. A generator picked objects, wrote an instruction from a template and produced a final-state check. The practice set excluded RoboLab tasks, scenes and core object sets. LIBERO and RoboLab still share some HOPE grocery objects.

| Starting from Fast-RUA 9B SFT | Gain on LIBERO | Gain on RoboLab-120 |
| --- | --- | --- |
| Practice on LIBERO | +17.3 points | +3.8 points |
| Add composed tasks | +13.3 points | +14.4 points |

Both arms use episode rewards. The [transfer comparison](https://henrymaoye.github.io/sim-rua/#tasks) trades four points of familiar-task improvement for 10.6 additional points on RoboLab. The interval for the first arm on RoboLab spans −2.1 to +9.6. The post gives no matched sampling bill or interval for the difference. Task difficulty, partial credit and object diversity may all matter.

Another distinction concerns the test itself. The 120 benchmark tasks were hand-authored. In a [separate RoboLab experiment](https://arxiv.org/html/2604.09860v4#A4.T9), a model compared descriptions and extracted success conditions for 812 generated tasks. Static agreement cannot establish that a robot can solve them. Run a known solution and a plausible failure against each generated check before using the reward.

## A failed episode can still teach a useful move

In [one failed episode](https://henrymaoye.github.io/sim-rua/#grades) the agent puts away three of four objects. All 20 turns receive negative feedback from the group comparison. The revised method reinforces turns 1, 3, 6 and 10, including all three placements. The four missed grasps remain negative.

A frozen critic trained on about 75,000 rollouts estimates eventual reward from progress, grip state, failed grasps, elapsed turns and steps, and the other seven attempts' mean reward. Explicit rules penalize empty grasps, repeated misses and code errors. Only the composed tasks use this method. LIBERO retains episode rewards.

Across 8,512 groups, the share of progress turns discouraged fell from 28% to 20%. The share of missed grasps rewarded fell from 33% to 18%. These are training signals. The critic never reran the same state with another action. In one penalty-only run the agent increasingly looked around instead of grasping, and success fell from 56.5% to 36.7%.

[CaPtain, Table 3](https://arxiv.org/html/2610.40799v3#S3.T3) provides a closer test of task impact. With early stopping intact, removing critic credit reduced physical successes from 174 to 157 on 240 held-out starts. Requiring a correct declaration of completion gave 159 and 142. Each arm had one training run.

## What survives a restart?

[Each new round](https://henrymaoye.github.io/sim-rua/#wins) starts from the base model. A scene, layout and instruction supply at most one success without code errors or repeated turns. Fewer misses break ties. These successes make up at least half the next supervised mix, shared across 4B, 9B and 27B. The durable change is the training set. Engineers still specify how to teach, select and retrain.

All five 27B runs extended to 60 updates did worse than at 40. With the RL settings and task list fixed, round-three 9B beat round two by 5.6 points after 20 updates. Round four also changed the critic and task mix. To measure the value of restarting, give a fresh and a continued model the same successes, compute and evaluation starts.

## How broad is the gain?

The [27B comparison](https://henrymaoye.github.io/sim-rua/#results) shares the base model, tools, prompts and decoding. Use the authors’ 52.7% Fast-RUA rerun here. Its own report gives 50.8%. Each evaluation covered 120 tasks with two starts per task. Sim-RUA had four evaluations and Fast-RUA two.

| Task set | Fast-RUA | Sim-RUA |
| --- | --- | --- |
| All 120, reported | 52.7% | 69.7% |
| Remaining 92 after excluding the three largest gains | ≈61.7% | ≈74.7% |
| Tools alone, nine tasks | ≈2.8% | ≈33.3% |

We weighted the ten chart rows by task count. Bowls and related tableware, tools and mugs account for about 41% of the overall improvement. Removing them is a post hoc sensitivity check on rounded chart coordinates. There are no public paired trial records for this comparison.

The 4B model reached 68.8% with the same tools and shared training wins. That comparison cannot establish that model size is irrelevant elsewhere. On episodes both 27B systems solved, median turns fell from 12 to four. Physics paused while the model wrote code, so elapsed robot time remains unknown. The authors report about 16,000 GPU-hours, mostly on B300s, including runs that supplied wins. They report no hardware trials.

## Which records should a simulator keep?

Store the visible history alongside a separate private event log. Record the generated instruction, checker version, object layout, attempt group and reason each demonstration was retained. Three independent reports show why a success-only archive would miss important failures.

| Report | What to check |
| --- | --- |
| [BAIR](https://bairblog.github.io/2026/12/06/agentic-data-curation/#the-gap-lies-in-the-data) and [SimScale](https://arxiv.org/html/2611.41502v1#S3.SS4) | Across 16 programs BAIR reports teachers at 97% or higher and students at 10–69%. SimScale reports a similar gap on hardware. Test a student trained on the output. |
| [He Zhu’s 4B study](https://zhuchichi56.github.io/blog/intro-to-rua-part-1/#case-shortcut) | In 500 spatial trials per condition the model solved 464 controls and 439 paraphrases but only six swaps. Reserve separate tests for language and layout. |
| [Independent 9B retraining](https://github.com/xxtentionTT/fast-rua-sft-rl/blob/e48e147abc7af567eab4ad7334ffc07ea37e6c68/README_EN.md#L135-L155) | Looking again became more frequent after a suspected miss. Across 128 paired attempts on practiced tasks, 26 gained success and 28 lost it. Track both transitions. |

For other routes into the same problem, [ZAP](https://zero-real.github.io/#training) searches from partial solutions, [SynthDemo-RL](https://arxiv.org/html/2609.21650v1#S4.T3) targets tasks with no initial wins, and [RAI](https://rai-inst.com/resources/blog/scaling-simulation-data-generation/) tests how changing the teacher affects the deployed student. [PEAR](https://mit-han-lab.github.io/pear-blog/#tab-A4) compares practice mixtures with a direct action interface.

## Why B at reading depth L2?

Sim-RUA is worth reading for the complete training design. [PRIME](https://arxiv.org/html/2612.33800v1#S4.SS3.p2.1) more tightly controls the amount of training when varying environments. [PyRUA-Coder](https://arxiv.org/abs/2612.17172) holds demonstrations and code fixed when changing annotations. For the next decision, prioritize the task generator and independent checks. A matched comparison of teacher visibility, turn credit or restart strategy could change that priority. We audited the post and figures without running the training system.
