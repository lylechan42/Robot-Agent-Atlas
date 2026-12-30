# How much search time should go to checking the finalists?

Simify uses parallel physics to choose a placement order and pose for each object. The biggest improvement in its cantilever test came from asking whether the arrangement would still work if the robot placed an object slightly off target.

[Simify](https://arxiv.org/html/2609.33982v1#S5.T1) · [SIMPACT](https://arxiv.org/html/2512.05955v2#S4.T3) · [VPTwin](https://arxiv.org/html/2609.33104v1#S4.T2) · [Recalculation](audit/sandbox/search.txt) · [Audit](audit/sandbox/README.md)

## More than one chance to get lucky

Simify builds object meshes from one RGB-D view and explores arrangements in parallel. The search already perturbs placement. At the end, the method tests each remaining candidate several more times and selects the highest average reward. With 1,024 environments, optimization took 73 seconds on average.

| Normalized simulation score | Without final check | With final check |
|---|---:|---:|
| Stacking | 62.6 | 82.2 |
| Cantilever | 45.6 | 85.9 |
| Dominoes | 83.8 | 94.3 |
| Mean | 64.0 | 87.5 |

The evaluation reused each method’s own meshes, with 2,048 perturbed evaluations per solution. A systematic shape error can survive all those trials. Mass and friction were given. Hardware progress was measured separately on ten attempts per task. The paper leaves open how much of a fixed time budget to move from exploration to validation.

## More proposals can hurt

SIMPACT uses a vision-language model to propose actions, inspect simulations and revise the sequence. Across seven physical tasks, the published task rates imply 10/70 successes without simulated rollouts, 32/70 with selection alone and 50/70 with revision. Increasing proposals from ten to twenty helped pushing by one success but cost four successes in bowl stacking and one in rope shaping, each over ten attempts. The aggregate scores do not reveal which starts changed.

VPTwin tested rejected plans on hardware as well. On its seven cup cases, three plans passed and worked. Four were rejected and failed in the audit. A perfect record among approved plans covered only three of seven cases. Subtask structure and demonstration guidance also changed.

## What to retain in a sandbox

Save the initial scene, proposed actions, time spent per branch and the conditions used for final acceptance. Audit some rejected plans. Compare alternatives on held-out geometry under the same overall time limit. [SILO](https://arxiv.org/html/2607.04616v1#S4.SS3) illustrates a different choice for cable routing. The simulator supplies the motion of the robot around known fixtures. The real sensor supplies the state of the cable.

[Contact gradients](gradients.md) · [Choosing a policy with Raiden](raiden.md) · [Accepted output](orders.md)
