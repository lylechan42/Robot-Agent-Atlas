# Recompute the paper communities

The regular build reads the saved layout in `network.json`. Recompute the graph when the paper text or citation structure changes, or to check the saved result. Start at the repository root in a separate environment. The reference run used Python 3.11, NumPy 1.26.4 and igraph 1.0.0. The script sets OpenBLAS to one thread.

```sh
python3 -m pip install numpy==1.26.4 igraph==1.0.0
python3 scripts/clustering/recompute.py --check
python3 scripts/clustering/recompute.py --out candidate.json
```

- The default check compares the latest snapshot's communities, stability, within-group strength, coordinates, neighbors, resource associations, display edges and statistics. Differences cause a nonzero exit. Numerical libraries and hardware can affect the layout.
- `--out` writes a new candidate file and preserves editorial tags, citation locators and other annotations. When group membership changes, numbered labels replace the previous community names. Inspect the new groups and supply both English and Chinese names. Grades and published pages stay unchanged.
- To use an earlier snapshot, specify `--network` and `--vectors`. Keep `analysis.nodes` in the same order as `records`. Both `o` and `resources` use zero-based record indices. Supply the associated node and editorial fields for each addition. The display graph supports the early project links and later batches with ISO dates.

## Inputs and interpretation

[The vector archive](../../data/vectors.npz) contains unique string IDs in `ids` and two aligned float32 matrices, `titles` and `descriptions`. Each row has 384 values. Every paper and resource needs an entry. The script looks vectors up by ID. An unchanged ID can still refer to revised text.

Only papers enter Leiden clustering. Text neighbors contribute 55% of the weight, direct citations 25% and shared references 20%. Bibliographic coupling requires at least two common references within the collection. The layout uses weighted links. Additional sources are positioned afterward. Ratings, tags and community names play no part in clustering.

The 31 December 2026 snapshot has 1,063 studies, 302 resources and 3,793 display edges. At resolution 1, 16 of 32 runs produced eight groups, 14 produced nine and two produced seven. Seed 22 yielded the highest modularity (0.41545237) and eight groups. The largest group includes 208 studies from the earlier reconstruction and transfer community. A separate group of 27 entries brings together leaderboard audits and runtime records. The split is sensitive to inputs and random seed. Stability measures how often a paper joins the group with the greatest overlap with its reference community across those runs.

## Encode changed text

Use a local copy of `all-MiniLM-L6-v2` and an environment with PyTorch and Transformers. The encoder reads titles from the graph and uses a temporary JSON object that maps each changed ID to an English abstract or description. It applies masked mean pooling and L2 normalization separately to the titles and descriptions. Unchanged IDs reuse their saved vectors.

Set `NETWORK` to the batch's network file, `MINILM_DIR` to the local model directory and `CHANGED_TEXTS` to the temporary JSON file. Choose unused output paths for the two candidates.

```sh
python3 scripts/clustering/encode_delta.py --network "$NETWORK" --model "$MINILM_DIR" --texts "$CHANGED_TEXTS" --out candidate.npz
python3 scripts/clustering/recompute.py --network "$NETWORK" --vectors candidate.npz --out candidate.json
```

Check the assignments, coordinates, names and node table. For a new batch, save the accepted vectors as `data/vectors.npz` and the accepted graph as the batch's `network.json`. Retain citation locators, bilingual fields and original sources. Run `--check` with the same inputs. Keep model files and temporary texts local.
