# What moved before Native-RUA’s first command?

On 250 matched RoboDojo cases, Native-RUA-9B passed 144 when the simulator paused during inference and 93 under real-time rules. The two conveyor tasks went from 33 successes to zero. In mahjong and tic-tac-toe, every outcome stayed the same.

[Real-time protocol](https://github.com/Littleor/RUA-Leaderboards/blob/1ea8baa3f7315fc296bb963b4e51b778ef9dbf02/submission/robodojo-realtime/SUBMIT.md#L9-L50) · [Paused results](https://huggingface.co/datasets/Good-Fellow/nativerua-9b-robodojo-eval-results/blob/816638bb4afd85d5fbbda2127d93aae8a3a9e491/results.jsonl) · [Real-time results](https://huggingface.co/datasets/Good-Fellow/nativerua-9b-robodojo-realtime-eval-results/blob/211a45c5b047ca7c77712aa313811125b00aeb26/results.jsonl) · [Recount](audit/README.md)

## Which layouts changed?

The paused submission covers 2,100 cases. We matched all 250 real-time sample IDs to that file and checked the success labels against both leaderboard tables. Each side reports one result per layout. In five pairs we inspected, one per task, body names, initial poses and velocities matched exactly. We did not check the other 245 initial states.

| Task (50 layouts each) | Paused passes | Real-time passes | Paused only | Real-time only |
| --- | --- | --- | --- | --- |
| Match and pick from conveyor | 25 | 0 | 25 | 0 |
| Pick from conveyor by image | 8 | 0 | 8 | 0 |
| Imitate sorting sequence | 29 | 11 | 20 | 2 |
| Declare a kong in mahjong | 50 | 50 | 0 | 0 |
| Play tic-tac-toe | 32 | 32 | 0 | 0 |
| Total | 144 | 93 | 53 | 2 |

Success fell from **57.6% to 37.2%**. The net loss of 51 hides two gains, both in sorting, on layouts 39 and 40.

## What happened at step zero?

The [clock implementation](https://github.com/Littleor/RUA-Leaderboards/blob/1ea8baa3f7315fc296bb963b4e51b778ef9dbf02/submission/robodojo-realtime/realtime.py#L59-L88) measures a wait while the simulator is paused. Before executing the reply, it advances the world at 25 Hz, rounding up and holding the previous command. These ticks appear in the state recording but consume none of the agent’s action budget.

On [conveyor matching 00](https://huggingface.co/datasets/Good-Fellow/nativerua-9b-robodojo-realtime-eval-results/blob/211a45c5b047ca7c77712aa313811125b00aeb26/traces/match_and_pick_from_conveyor-00.json), the first reply took a reported **15.197 seconds**. The simulator advanced 380 ticks, or 15.20 simulated seconds. The [recorded positions](https://huggingface.co/datasets/Good-Fellow/nativerua-9b-robodojo-realtime-eval-results/blob/211a45c5b047ca7c77712aa313811125b00aeb26/states/match_and_pick_from_conveyor-00.npz) show that all five objects moved 1.21–1.52 m along the x-axis before the first action. The agent’s step counter still read zero. On turn two its code requested pixel (642, 196) from a 640-pixel-wide image. The run ended at the 80-turn limit.

On [image picking 04](https://huggingface.co/datasets/Good-Fellow/nativerua-9b-robodojo-realtime-eval-results/blob/211a45c5b047ca7c77712aa313811125b00aeb26/traces/pick_from_conveyor_by_image-04.json), the first wait lasted 25.723 seconds. Over 644 ticks the [basket](https://huggingface.co/datasets/Good-Fellow/nativerua-9b-robodojo-realtime-eval-results/blob/211a45c5b047ca7c77712aa313811125b00aeb26/states/pick_from_conveyor_by_image-04.npz) moved from x = −0.203 m to 1.574 m. Eight action steps later the code reported losing the basket. Both conveyor cases passed when paused. Other tasks tolerated long waits. [Mahjong 00](https://huggingface.co/datasets/Good-Fellow/nativerua-9b-robodojo-realtime-eval-results/blob/211a45c5b047ca7c77712aa313811125b00aeb26/traces/make_kong-00.json) passed after a 12.375-second first wait.

## How much of the gap came from the clock?

The authors report the same frozen checkpoint. The [paused run](https://huggingface.co/datasets/Good-Fellow/nativerua-9b-robodojo-eval-results/blob/816638bb4afd85d5fbbda2127d93aae8a3a9e491/submission.json) shared BF16 inference across rollouts. The [real-time run](https://huggingface.co/datasets/Good-Fellow/nativerua-9b-robodojo-realtime-eval-results/blob/211a45c5b047ca7c77712aa313811125b00aeb26/submission.json) dedicated four GPUs per rollout to FP8 inference with MTP-3 speculative decoding. The agent code revision also changed, and the time limit per episode doubled from 30 to 60 minutes.

The recordings show how far the world advanced for the reported waits. They lack independent timestamps for camera capture and physical action onset. To isolate the clock, rerun both modes with the same serving setup, code, budgets and initial states. Record when the camera captured the frame the model used, when the command arrived and when it first changed the robot’s motion.
