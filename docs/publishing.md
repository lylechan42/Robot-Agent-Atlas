# Publishing an Atlas snapshot

The repository stores the two standalone readers and the data used to generate them. A separate, manually started workflow deploys the site. Neither workflow commits to the repository.

## Check a candidate

1. Follow the [data review process](../AGENTS.md) and the [build and browser checks](../README.md#build-and-verify). Review title, date, counts, source rights and both translations. The audit includes older findings that still need a comparison.
2. Refresh the README screenshots when the layout changes. Use the English map and phone overview from the browser suite. Run `node scripts/graph/cover.cjs` from the repository root when the counts or branding change. Check the result at 1280 × 640.
3. Inspect the exact diff, including generated pages. Keep private references, credentials, downloaded source archives and local configuration out of the repository. Confirm the [source and reuse notes](sources.md) describe the candidate.
4. Submit the reviewed change. The [checks](../.github/workflows/check.yml) run on pull requests and updates to main. Review both Python jobs and the English and Chinese browser job.

## Preview the site locally

Use a fresh directory. Staging refuses to reuse a nonempty folder.

```sh
python3 scripts/pages.py _site --revision "$(git rev-parse HEAD)"
python3 -m http.server 8000 --bind 127.0.0.1 --directory _site
```

The English reader is served at the root and at its original filename. Check a map selection, the library, a field note and its language switch. Hosted audit links open the matching file at the chosen commit. The two standalone files in the repository keep their relative evidence links.

## Deploy and verify

With GitHub Pages set to GitHub Actions, run [Publish Atlas](https://github.com/lylechan42/Robot-Agent-Atlas/actions/workflows/pages.yml) on the reviewed main branch. Verify the deployed commit and the [English](https://lylechan42.github.io/Robot-Agent-Atlas/) and [Chinese](https://lylechan42.github.io/Robot-Agent-Atlas/research-graph-zh.html) URLs. A failed build leaves the previous deployment in place. To restore a previous edition, revert the affected changes through normal review, check the result and deploy the corrected main branch.

## Package a reviewed commit

From a clean checkout, create a source archive and its checksum outside the repository.

```sh
git archive --format=zip -9 --prefix=Robot-Agent-Atlas/ --output=../Robot-Agent-Atlas-public.zip HEAD
(cd .. && shasum -a 256 Robot-Agent-Atlas-public.zip > Robot-Agent-Atlas-public.zip.sha256)
```

Extract the ZIP in a new directory and run the same checks there. Confirm both offline pages work together, then attach the archive and checksum to the candidate with its commit ID and known limitations. Review the scope of the project license before describing the release as open source.
