# Real-time Agent Runtime & Evaluation

[Field note](../../runtime.md) · [Chinese edition](../../runtime-zh.md) · [Reviews and sources](../../runtime-intake.tsv) · [Recounts](results.txt)

## Intake

The search closed on 23 December 2026 at 16:11 UTC+8. Three [arXiv queries and seven GitHub searches](searches.tsv) returned 360 manuscript hits and 82 repository hits before deduplication. The [screen](screen.tsv) records 320 distinct arXiv IDs. It distinguishes discovery from full review. Of 102 existing matches, 98 matched the reviewed source version, two had earlier evidence retained and two used stable project IDs. Nine new reviews came from these feeds. The other ten came from the seed, reference following, public project and paper searches, including a preprint outside arXiv. Query caps and indexing delays limit recall.

We read the source methods, comparisons and limitations for each adopted study. The update adds 19 studies and ten resources. We also connected [RUA-Arena](https://arxiv.org/html/2612.37516v1#A4.T1) to its existing ID, keeping the original date, project sources and grade. Table D.1 confirms the practice panel and the frozen exam comparison. StreamingRUA already carried 2612.37232. R²SI and Visual Thought retain the earlier reviewed evidence in the [version ledger](../../midday-versions.tsv). Fast-RUA v3 and Observation timing v2 already had matching review sources. SkyRUA still used the recorded commit.

The map collection combines 41 studies and 13 supporting nodes across grades. Selection follows four questions. When did the agent observe a change? Which pending actions could still be revised? When did the environment reflect the command? Did the change improve completion or predict real performance? Group membership comes from the separate unsupervised clustering pass.

## Priority and coverage boundaries

Five additions earn A. Start with [AsyncRoboSim](https://siddancha.github.io/asyncrobosim/paper.pdf#page=15) for hardware ranking and [LAGEN](https://arxiv.org/html/2612.08038v1#S3.F4) for replaying measured delays. [LiveWorldBench](https://arxiv.org/html/2612.08593v1#S6.F8) adds controlled world speeds. ARP-Agent varies planning delay under one interface. Counterfactual recoverability tests the consequences of incomplete state restoration. These are complementary subproblems.

Fourteen B additions preserve narrower controls. FlashCUA, CUA-Speedrun and Skydive-Neo measure different intervals. MiniSkydive, DuplexCUA-Bench and SocialVLA separate language, stopping and physical behavior. NightWatch and ChronotopeGym test invalidation and updating. Realtime-Bench separates token and wall clocks. ReflexBench, FoosBench and Premover test action scheduling, asymmetric delay and partial instructions. PipeKV and EngineTailor test model calls against different downstream boundaries. The suggested budgets are exceeded by 9 S, 63 A and 79 B entries. The unresolved comparison is a fixed model and harness evaluated under paired real delays, matched simulation and physical outcomes.

We combined new triggers for 22 existing studies, including 14 previously reviewed earlier in this batch. All 22 retained their grades. The [joint review table](../../reassessments.tsv) keeps the earlier same-day promotion of StreamingRUA. The new evidence does not establish faster robot control for FlashCUA. Its proposed B/L3 is now adopted for desktop implementation evidence. ForceDuplex, RoboClock, VSAP and FlashRobo remain useful comparisons from the same day.

We kept [Clicking the Past](https://arxiv.org/abs/2612.33907v1) as a grounding lead because the recorded screens do not test the cost of a live correction. [Eidolon](https://arxiv.org/abs/2612.21689v1) is a desktop rollback lead. Its speculative effects can run in an isolated desktop before acceptance. Physical deployment would need a separate test of what remains reversible. [Think, SteerACT, and Verify](https://arxiv.org/abs/2612.24688v2) reports warmed model-call timings alongside its manipulation probes. We left its wider architecture comparison for a separate review. Other screen matches may warrant follow-up.

## Evidence checks

- FlashCUA reports a short turn, the Aim Trainer game clock and OSWorld task times separately. The [published prompt and frame checks](https://github.com/Pranjal2041/FlashCUA/blob/98aa3f468634443458114c77ca95f7e33ae1edc1/live/session.py#L521-L554) use a timeout escape and sometimes estimate elapsed time. We compared the reported percentages with the public Skydive leaderboard. FlashCUA has no paired robot trials here.
- LiveWorldBench exposes chart arrays. They imply 57 trials per configuration. A site footnote gives a different task count. We use the explicit numerator and denominator and separate the 12-task speed sweep. The linked GitHub pages for LiveWorldBench, Chronotope and Skydive-Neo were unavailable during review. No implementation credit was assigned from those links. The MiniSkydive and DuplexCUA checks apply to pinned code. Neither pins the exact experimental environment. We could not verify gated raw DuplexCUA recordings.
- LAGEN uses one worker per run in this calibration. The release labels the manuscript’s OpenVLA rows QwenOFT. Each case uses 25 fitting and 25 held-out runs with two episodes apiece. The public [protocol](https://huggingface.co/datasets/MLL-Lab/LAGEN-datasets/blob/50d8f0aef64749a849760fc580ce3efb3c5c5e76/experiments/sim2real-calibration/README.md) notes ten cases with reused historical comparisons. Temporal modeling improves 12 of 30 cases compared with independent sampling, ties nine and loses nine.
- For AsyncRoboSim we use 25 June 2026 as a record date from the Last-Modified header of the [earlier public artifact](https://corl26-async-robosim.dgrnd8pzg9mss.amplifyapp.com/paper.pdf). The precise first posting day is unknown. Calculations use the named author PDF. Only Can and Square have measured hardware comparisons. We compute ranks on the published rounded percentages with midranks for ties.
- EngineTailor Table 4 places the 190.3 ms endpoint next to the 333.9 ms baseline. The [Orin log](https://github.com/qhy991/EngineTailor/blob/a8bfdb7c42573eee6fd30c8d25c6e1ff12eab831/docs/cases/PI05-ORIN.md#L13-L35) distinguishes a later measurement from the matched 313.27 versus 333.88 ms comparison. We use the latter for relative gains. The repository tree API returned 403 during discovery. Direct pinned files were readable.
- The public scoreboard and chart arrays can change. Resource dates for live indexes without a dated release record the day inspected. The [intake](../../runtime-intake.tsv) identifies the evidence version by digest. These checks do not reproduce model runs or hardware trials.

## Recheck the arithmetic

Save the five public inputs in [sources.tsv](sources.tsv) under the filenames listed there. Use Python 3.10 or newer and Poppler’s pdftotext. From the repository root, set INPUTS to the source directory and run

```sh
python3 -B updates/2026-12-23/audit/runtime/recount.py "$INPUTS"
```

Compare with [results.txt](results.txt). The script checks input bytes, pairs LAGEN validation runs with the reported per-case errors, sums the chart counts and recalculates the two rank comparisons. For LAGEN, cross multiplication cancels each case’s common reference return. The two simple percentages at the end use the published pass count and paired board times. If a source changes, inspect its revision before comparing values.
