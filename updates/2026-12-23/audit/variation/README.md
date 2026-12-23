# Visual transfer and robot design coverage

The [field note](../../variation.md) compares changes a policy should ignore with changes it must observe. The [intake ledger](../../variation-intake.tsv) lists eleven papers and eight attached resources, with locators, limitations, priorities and source digests. The [Chinese note](../../variation-zh.md) uses the same evidence.

## Scope

This targeted search closed at 14:48 on 23 December 2026 (UTC+8). We followed both papers’ data sources, baselines and references. We searched arXiv and public project pages for paired renders, replay, visual invariance, simulated and real co-training, procedural arms, morphology conditioning, control rate and held-out embodiments. GitHub and Hugging Face supplied implementation and release records. The search does not measure coverage of all robotics releases.

CORES appeared in the 22 December arXiv screens. It had no review or graph node. The saved screens yielded no earlier ID match for INVAR. All eleven papers predate this intake. Archive updates have their own timeline. The first INVAR project link returned HTTP 404. An [earlier presentation](https://iclrinvar.github.io/invar/) was accessible. The [CORES site](https://albertboai.com/embodiment-scaling/) listed the code as forthcoming. We found figure data for CORES and no verified public training implementation for either seed paper.

## Evidence and remaining uncertainty

- **INVAR.** Table 7 counts pretraining pairs. Table 1 compares individual checkpoints and different policy training inputs. The 83% row uses the full pretraining set. The dexterous-only encoder scores 67% on hardware. Failures in the grasp pretraining pool can supply image pairs. We found no split mapping the 3,615 ABC episodes to specific public files.
- **CORES.** Figure 6 contains the conditioning comparisons. The author website gives the hardware rates and the six drawer scaling points. The training set increases from 49 to 1,581 arms and unseen success from 10% to 61%. A fixed overall trajectory budget is unspecified. The figure file lists 8,000 draws before feasibility filtering. It cannot supply a rejection rate for the full generator. We could not recover hardware trial counts for the three platform rates.
- **OmniAct.** The paper reports 800,196 embodiments with demonstrations. The pinned library has 1,247,339 distinct paths. Its 2,800 shard prefixes match the replay and trajectory listings. A prefix match cannot identify the paper split or the evaluation episodes. We inspected the generation and action encoding code, leaving the archives compressed.
- **Data releases.** The ABC sim_224 manifest covers 24 tasks, 51,352 training episodes and 2,703 validation episodes. ABC-130K refers to real data. For SynREACH the intake digest covers the dataset card. The path audit separately counts 3,021 raw shards for 1,540 object and robot pairs. The EmbodiVerse card distinguishes structural graphs from its demonstration subset.
- **Counterchecks.** RoboRender Table III gives eight rates for ten trials per task. The sum converts each rate to counts before aggregation. In the [co-training paper](https://arxiv.org/html/2604.13645v1#S4.T2), we sum the three tasks within a single mixture setting. Allowing a separate setting for each task answers a different question. The reported comparisons use different data and protocols across studies.

## Selection and review

INVAR and CORES earn A/L2 for a hardware ranking discrepancy and a controlled test of conditioning, respectively. RoboRender adds a direct view-versus-trajectory comparison. OmniAct adds an executable arm generator and a distinct control interface. Each addresses a specific experimental decision. None yet establishes a general improvement across tasks under matched total data budgets.

The seven B papers retain different controls. EmbodiX tests incorrect specifications, SynREACH separates object and robot holdouts, BIFROST tests approximate real replay, the co-training study varies the mixture, ABC-Sim supplies replayable state, VLK separates lighting from camera variation and MolmoB0T fixes the trajectory budget. We kept [CAIP](https://arxiv.org/abs/2606.17256v1) as an encoder baseline and [Intelligence Across Embodiments](https://arxiv.org/abs/2609.27095v1) as conceptual context. CoSiT already had an A review. We added no duplicate for it.

The [reassessment table](../../reassessments.tsv) combines triggers by paper for the day. Ten earlier papers were reconsidered, six with additional triggers and four newly affected. All ten kept their grades. RAX, RDUA, Control design, DexRUA-Zero and GrimoDex address exploration, design or transfer across hardware. PyRUA-DataFarm, Agentic Data Curation, Demo2Eval, Datum and Emelia address production, validation or student performance. Same-day comparisons with RoboRAS, Raiden, AgenDexGrasp and X2Real keep their distinct questions about calibration, distillation, dexterity and transfer.

The collection exceeds the suggested reading budgets by 9 S, 58 A and 65 B papers. The controls above keep separate denominators, failure tests and evaluation protocols visible. A comparison holding total actions, control interface and hardware trial budget fixed could consolidate several entries.

## Recount the published numbers

Save the public inputs from [sources.tsv](sources.tsv) in a single directory using the filenames in the first column. Run the following from the repository root with Python 3.10 or newer and Poppler’s pdftotext. Set INPUTS to the directory containing the inputs.

```sh
python3 -B updates/2026-12-23/audit/variation/recount.py "$INPUTS"
```

Compare the output with [results.txt](results.txt). The script checks raw bytes for static files. For pinned dataset API responses it checks the revision and hashes sorted file paths joined by line feeds without a final newline. Traffic metadata can change after release. If a digest changes, inspect the upstream revision before comparing results. These checks cover table arithmetic, chart labels and file indexes. We did not rerun policy training, physical experiments or simulations.
