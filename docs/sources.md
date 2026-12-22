# Sources and reuse

The Atlas contains several kinds of material. Follow a claim from its [review](../data/paper-reviews.tsv) to the dated evidence table and the source version. A digest identifies an input used in a check.

| Material | Location | What to check |
| --- | --- | --- |
| Reader, build scripts and tests | [scripts](../scripts/) | Project licensing and any separately installed dependencies |
| Reviews, comparisons and field notes | [data](../data/) and [updates](../updates/) | Editorial text, cited source passages and the scope of each independent calculation |
| Graph and embeddings | [clustering notes](../scripts/clustering/README.md) | Input provenance, encoding model and terms for any intended redistribution |
| External projects and datasets | Source links and dated audit manifests | Terms at the pinned upstream revision, including separate terms for code, weights and data |

No project-wide license has been selected for this release candidate. The repository does not grant a license to third-party papers, code, models or datasets. Consult the respective sources before reuse.

The [RoboRAS audit](../updates/2026-12-23/audit/roboras/README.md), for example, records checks and file digests. Reproducing those checks requires a separate copy of the pinned upstream code. Review its [research license](https://github.com/Roboparty/RoboRAS/blob/af4e386d1d536855fa72247562b06811b9031a9d/LICENSE) before use.

For a source or attribution correction, [open an issue](https://github.com/lylechan42/Robot-Agent-Atlas/issues/new?template=correction.md) with the affected ID or file, source version and the relevant passage. Omit credentials, private correspondence and restricted attachments.
