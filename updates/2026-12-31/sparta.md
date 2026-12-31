# Which simulation trials should SPARTA run again?

SPARTA spends most training rollouts on starts where its current policy sometimes succeeds and sometimes fails. Its public report also gives enough detail to check what the headline cost comparison covers.

[Magenta Labs report](https://sparta.blog/#rl-policy-1) · [Author thread](https://x.com/xiuyu_l/status/2138412880374665321) · [Data checks](audit/check_public.txt) · [Audit](audit/README.md)

## A task can move back into training

Starting from Qwen4-35B-A3B, the agent writes and executes Python in a persistent session. For each MuJoCo task, layout and seed, it runs eight independent attempts. A binary verifier returns success or failure. Eight equal outcomes give no relative advantage within the group.

Three straight 0/8 groups reduce the sampling priority of a start. One later success can bring it back. Two successive perfect groups can reduce its priority too, subject to a running success estimate. Periodic probes preserve the chance to notice that the policy changed. The published comparison covers the whole training recipe. It does not isolate the scheduling gain.

## A score, a success rate and a bill

On 42 RoboDojo tasks in Isaac Sim, the authors report a five-dimension score of 52.14 and a success rate of 47.18%. Allowing 16 tries gives 71.42% pass@16. These measure different outcomes.

| Public chart row | Five-dimension score | Billed trials | USD per trial |
|---|---:|---:|---:|
| SPARTA, low | 42.80 | 420 | 0.1245 |
| SPARTA, xhigh | 52.14 | 418 | 0.3466 |
| GPT-6 Astra | 50.76 | 416 | 5.3194 |

The chart ratio is 15.35. The rows use different harnesses. The costs cover different numbers of trials. The report separately describes local inference on one RTX 5090 and 37 successes over 50 physical attempts on five tasks. Those trials have no matched base-model arm. Code and weights were announced for later release.

## Matching starts is only half the check

We paired [SFT](https://huggingface.co/datasets/0o0yrl/fast-rua-27b-sft-libero-eval-results) and [RL](https://huggingface.co/datasets/0o0yrl/fast-rua-27b-rl-libero-eval-results) submissions for a separate Fast-RUA study. Both passed 1,500 starts. Only RL passed 279, only SFT passed 16, and neither passed 205. All 2,000 IDs appear in the [configured training pool](https://github.com/roboterax/Fast-RUA/blob/5c2f02c3d39a2fb89b7c31e9df61e7ded58ababc/src/fast_rua/envs/rua_harness/configs/libero_all_train.json). Actual training visits per ID are unknown.

A simulator can preserve three separate records for every start. Was it eligible for training? Was it sampled? Was it reserved for evaluation? Only the first is recoverable from that configuration.
