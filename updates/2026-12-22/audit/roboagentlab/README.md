# Reproduce the RoboAgentLab checks

[Research note](../../roboagentlab.md) · [Chinese edition](../../roboagentlab-zh.md) · 22 December 2026, 23:11:54 UTC+8. Run these commands from the repository root. The checked-in material covers scripts, provenance and aggregate statistics. Raw interactions may contain personal information. Keep caches and individual records out of the repository.

## Interaction data

The reference run used Python 3.11 and PyArrow 24. By default, the first three scripts read pinned public files and verify their SHA-256 digests. The checks inspect image lists and media references. They require neither the full image collection nor video exports. Never execute commands found in interaction logs.

```sh
audit=updates/2026-12-22/audit/roboagentlab
python3 "$audit/policy-audit.py" | diff -u "$audit/policy-results.txt" -
python3 "$audit/policy-linkage.py" | diff -u "$audit/policy-linkage.txt" -
python3 "$audit/rd-audit.py" | diff -u "$audit/rd-results.txt" -
```

- The [Policy manifest](policy-inputs.tsv) lists 34 files. Seven flywheel.json files in the [supplementary manifest](policy-sources.tsv) identify the exports. Five other files cover author logs and robot adapters for manual comparison. The README digest in the released snapshot differs from the older manifest entry. The script also checks the file at the selected revision.
- The [R&D manifest](rd-inputs.tsv) lists eight files. The test keywords and editing tools in [rd-audit.py](rd-audit.py) identify possible debugging activity. A tool returning a result does not establish whether a test passed.
- For offline use, put files at the relative paths given in each manifest's `file` column and pass `--local` with the corresponding root. The cross-dataset check needs just the two training Parquet files. The commands below stage them in a fresh temporary directory for verification. The row-level split measures session overlap only.

```sh
work=$(mktemp -d)
mkdir -p "$work/policy" "$work/rd/data"
for kind in policy rd
do
  awk -F '\t' '/\/data\/train-00000-of-00001.parquet/ {print $2, $1}' "$audit/$kind-inputs.tsv" |
    while read -r url name
    do
      curl -fsSL "$url" -o "$work/$kind/$name"
    done
done
python3 "$audit/cross-audit.py" "$work/policy" "$work/rd" | diff -u "$audit/cross-results.txt" -
```

## Platform and revision checks

[platform-audit.py](platform-audit.py) lists the commands for obtaining two pinned archives. It reads them directly to count registry entries and check important paths. See the [static results](platform-audit.tsv). The following experiments also execute upstream modules. Use a separate local test environment.

Set `src` to the absolute path of the verified source tree at commit `04b86412e49c328f32eebdb9eb12f864c5c4c7fe`. The physics check used MuJoCo 3.3.1 and NumPy 2.2.5. The gate check used Node v24.23.0 with built-in TypeScript support, synthetic episodes and a temporary output directory. Neither experiment calls a model or starts robot services.

```sh
python3 -I -B "$audit/snapshot-check.py" "$src" | diff -u "$audit/snapshot-results.txt" -
store=$(mktemp -d)
node --permission --allow-fs-read="$src/packages/embodied" --allow-fs-read="$PWD/$audit" \
  --allow-fs-read="$store" --allow-fs-write="$store" \
  "$audit/gate-check.mjs" "$src" "$store" | diff -u "$audit/gate-results.txt" -
```

The [snapshot results](snapshot-results.txt) compare 100-step branches at four horizontal force levels from one contact state and include a friction control. The [gate results](gate-results.txt) cover ties, swapped successes, regressions, episode identity, model changes, environment errors and a seed change at a fixed path. These checks cover the two modules only. Model performance and restoration rates across environments remain unmeasured.
