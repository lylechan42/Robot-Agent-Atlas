# Can the robot repeat what the video shows?

A video model showed success, yet the recorded commands failed in 865 trials. From those same starts, the policy succeeded 617 times when it could see the simulator and choose its actions again.

[Action replay, Tables 1 and 6](https://arxiv.org/html/2612.47436v1#S4.T1) · [Outcome grounding, Table 1](https://arxiv.org/html/2612.47408v1#S4.T1) · [Audit](audit/README.md) · [Recount](audit/check_sim.txt)

## Two tests from the same start

OpenVLA-OFT chose a sequence of commands using images predicted by WoVR. A reward model accepted 3,207 of 4,500 LIBERO trials. Acceptance required at least ten positive frames anywhere in the video.

**Fixed-action replay** restores the initial state and sends the recorded commands in order, preserving timing, magnitude and gripper control. The policy gets no further calls. In 865 of the 3,207 accepted trials, the simulator never registered success.

**Closed-loop execution** restores the same start, instruction and seed. The policy now sees simulator observations and can choose different commands. Its 617 successes measure what it could do from the beginning. The experiment cannot locate a moment of recovery in the failed sequence.

## What should enter a demonstration library?

In a subset of 360 Goal trials reserved for testing filters, a second check used votes from similar actions with known replay outcomes.

| Filter | Replay successes retained | Replay failures retained |
|---|---:|---:|
| Visual acceptance | 173 | 86 |
| Visual acceptance plus voting | 148 | 33 |

The extra check removed 53 failures at the cost of 25 successes. These counts use one designated replay per sequence. Repetition and hardware transfer remain open questions.

A [separate RoboCasa study](https://arxiv.org/html/2612.47408v1#S4.SS4) swapped predicted object paths between paired actions. Wan’s path matching score fell from 0.633 to 0.380, while the video distribution metric FVD barely moved, from 241 to 243. Keep each candidate video linked to its exact commands and starting state so that the pairing can be tested.
