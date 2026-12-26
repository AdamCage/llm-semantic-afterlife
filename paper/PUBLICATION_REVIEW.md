# Internal publication review, 26 December 2026

**Outcome.** The manuscripts and review materials are assembled for author
review. The underlying evidence remains the closed S0–S13 record. The
[scientific review](../docs/reviews/research-plan-2026-12-26.md) concerns
the [earlier snapshot](https://github.com/AdamCage/llm-semantic-afterlife/tree/a1366d012edf3dbeb47649e490198457489aed06/paper).
The [November reading](https://github.com/AdamCage/llm-semantic-afterlife/blob/a1366d012edf3dbeb47649e490198457489aed06/paper/PUBLICATION_REVIEW.md)
applies only to that earlier edition.

Two additional Codex readings checked the draft against the project record
after the S13 gate passed. One covered the opening, methodology and hosted
comparisons. The other covered both languages, the local comparison,
follow-up and conclusions. These were internal checks. No external peer
review, venue decision or author attestation has taken place.

## Scientific scope

| Topic | What the revision retains | Interpretation excluded |
| --- | --- | --- |
| Early repetition | The first possible confirmation is three flagged chunks. Event eligibility is assessed retrospectively. | A causal effect of losing the prompt or a test of the originally planned three-turnover rule |
| Prompt contrast | The new hosted run is primary. Tables 1 and 2 distinguish the replication from the unavailable archival vectors. | Recovery of a fact, a semantic half-life, or independent replication by changing the embedding model |
| Checkpoint comparison | Table 3 gives completions, eligible locks, exits and available pairs separately. Its sources are the S9–S11 status and last-band tables. | Inference from the withdrawn local bootstrap bounds, a common tuning effect, or a mechanism attributed to attention |
| Long follow-up | The selected S12 cohort is right-censored. Both the token count from the original start and the duration since confirmation are explicit. | An escape rate for unselected generations, a mean escape time, or permanence |
| State models | The unsuccessful validation applies to the restricted S3 sample. | A validated semantic state or a transition current on the extended trajectories |

The [correction record](../docs/decisions/ADR-0034-descriptive-publication-revision.md)
documents the resampling issue and the reason for withdrawing the earlier
interval plot. The unmodified S13 report and source tables still contain
the original interpretation. They document the history of the analysis.
The current manuscript and the instructions in the supplement govern
interpretation of this edition.

The readings prompted explicit treatment of shared sampling seeds,
tokenisation errors in retained records, different time units, checkpoint
defaults, selection on record length and the scope of the state-model test.
The final edit added context for the physics excerpts and the already
recorded minimum repetition fractions in the
[S12 evidence](../artifacts/stage-12/tau_escape/tau_escape.meta.json).
No generation, embedding, re-estimation or replacement experiment was run.

## Release verification

- `afterlife review --stage s13` passed. This checks the recorded synthesis
  `s13-paperb-synthesis-20261107T085555Z-c0f6b853`, including output hashes.
- All 32 manuscript checks passed in `tests/test_paper_manuscript.py`.
  They cover direct comparisons with archived strings, mirrored math,
  citations, provenance, scope, figure sources and archive integrity.
  Only manuscript tests were run. The scientific test suite was outside
  this editorial pass. Ruff and mypy passed on the edited Python files.
- The unmodified TMLR style generated English and anonymous PDFs of nine
  pages each and a Russian PDF of ten pages. All pages were rendered for
  visual inspection. Bibliography and references resolved. No overfull
  boxes or missing glyphs were reported. TeX reported underfull vertical
  boxes on some pages. No cropped content or overlapping labels were seen.
- The first page in each PDF contains a disclosure. Text extraction,
  author metadata and link inspection found no direct author or repository
  reference in the anonymous PDF. The anonymous review header comes from
  the style file.
- The ZIP contains 48 archived data files, reading instructions, a record
  index, selected excerpts and checksums. The repeated package build was
  byte-identical. CRC checks passed. The inputs include the data for both
  figures and all eight extended trajectories' recorded chunk flags.
  Public run identifiers and the public preprint make linkage possible.
- The [author checklist](SUBMISSION.md) keeps personal declarations and
  provenance questions separate from the files intended for reviewers.

## SHA-256 digests of the delivered files

These identify this build. A fresh TeX compilation may change PDF timestamps.

| File | SHA-256 |
| --- | --- |
| [English manuscript](main.tex) | `90110de517de252f5b9c7b4e56ea05de1ab179100b262526512b9326f13cc5e2` |
| [Russian manuscript](main.ru.tex) | `1b323af43e00811f4dfddd2ee062d43c887544625e1ab797bbafe886c61ee692` |
| [Bibliography](refs.bib) | `676d6bf746f765fd470a89682a09dec5ccafb420800ccb2c3a271035b8a5cf49` |
| [English PDF](releases/semantic-afterlife-en.pdf) | `4779016ec26011a998faa8ce9a00b0190915fd6b7518b517605596fee10196e6` |
| [Russian PDF](releases/semantic-afterlife-ru.pdf) | `f5767e14d6dfef1950e7d5c446554f548908315e28ffb6cd497f722ee328f295` |
| [Anonymous PDF](releases/semantic-afterlife-anonymous.pdf) | `d52cb2527b09ad501e78cce6b2ec27b6a2f3ac4d26dac1888baee8f03dd2626c` |
| [Evidence ZIP](releases/semantic-afterlife-evidence.zip) | `67d28e08f612c10e46fb85e58c31867f540f5b0e3519f2ab4a87b45d3a6768e1` |
