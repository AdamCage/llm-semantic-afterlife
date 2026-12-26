# Author checklist for TMLR

Prepared 26 December 2026. **Keep this page out of the review files.**
It describes the current candidate and the declarations that only the authors
can make. The [December preprint](https://github.com/AdamCage/llm-semantic-afterlife/releases/tag/publication-2026-12-26)
is public. No journal submission has been made as part of this release.

## Review files

- [Anonymous English manuscript](releases/semantic-afterlife-anonymous.pdf)
- [Supporting tables, figure data and checksums](releases/semantic-afterlife-evidence.zip)

Use these two files for review. The identified PDFs, repository, internal
reviews and TeX comments contain author information or links to the preprint.
The archive omits direct author identifiers. Run identifiers can still link
the evidence to the public preprint.

## Title

Semantic Afterlife. When Repetition Outlasts the Prompt in Blockwise Text Generation

## Abstract

A model can fill a long output budget by repeating itself. We study how long repetition persists when each new call receives only a finite tail of the preceding text. Calls resume after early stops. With a 4096-token window we distinguish reaching the 12-window target, confirming repetition and measuring dependence on the initial text. Among Qwen3-8B NF4 trajectories that reached the target, 67/69 met the repetition criterion at the earliest observable time, before nominal prompt eviction. Both Ministral checkpoints reached the target in 40/40 cases, with 0/40 confirmed exits for Base and 4/40 for Instruct. In a hosted replication the last-band gap in cosine distance between different-prompt and same-prompt pairs was positive in three embedding spaces, with only six same-prompt pairs available. In eight selected continuations we observed 0/8 confirmed exits through 4,999,168 tokens per trajectory. These finite observations establish neither recovered semantic memory nor metastable semantic states.

## Suggested keywords

Language model degeneration, repeated generation, finite context, prompt dependence, censoring

## One-sentence summary

Under repeated restarts, a language model can finish a long generation by
repeating text that was already present before prompt eviction, and failure
to finish can hide observable exits from repetition.

## Author review before submission

- Confirm the author list, affiliations and the origin of the ideas, methods,
  claims and results. The first-page note describes the recorded design
  discussion and help with review, drafting, translation and typesetting.
  Amend it if the actual role of the tools was broader. The
  [FAQ](https://jmlr.org/tmlr/faq.html) discusses human contributions and
  disclosure. The [editorial policies](https://jmlr.org/tmlr/editorial-policies.html)
  assign responsibility for the content to the authors. If the origin of a
  central contribution remains unclear, resolve it with the editors before
  certifying compliance.
- Check current OpenReview profiles, conflicts, funding, human-subjects
  reporting, editor suggestions, risk assessment and permissions for the
  supplementary excerpts. The [author guide](https://jmlr.org/tmlr/author-guide.html)
  describes the required information and the licence. No declarations about
  these matters have been supplied on the author's behalf.
- Check the status of the [earlier public preprint](https://github.com/AdamCage/llm-semantic-afterlife/releases/tag/publication-2026-11-09)
  and any concurrent submissions. The earlier edition contains the local
  intervals withdrawn in [ADR-0034](../docs/decisions/ADR-0034-descriptive-publication-revision.md).
  The earlier release remains available as a historical version.
