# ADR-0034. Report the local prompt contrasts descriptively

Accepted on 2026-12-26 for the editorial revision of [ADR-0031](ADR-0031-publication-assembly.md).

## Evidence

The [scientific review](../reviews/research-plan-2026-12-26.md) identified a
problem in the local uncertainty estimates. In the
[persistence bootstrap](../../src/semantic_afterlife/analysis/persistence.py),
repeated draws of a prompt receive different labels. Their descendant sets
are identical. A trajectory may enter the between-prompt average paired with
its own copy. In the one-chunk final band that distance is zero.

The [OLMo DPO rows](../../artifacts/stage-10/gt_last_band/gt_last_band.csv)
illustrate the problem. The original comparison has no between-prompt pair
and no estimate, yet the historical bootstrap returns interval endpoints.
The generation run is `s10-paperb-olmo-dpo-nf4-20260918T000412Z-64ad9f9f`.
The original rows identify the two embedding and persistence runs.
The [hosted replication](../../artifacts/occupancy-replication/domain_separation_per_band.csv)
uses a [different procedure](../../src/semantic_afterlife/analysis/separation.py)
that reweights existing pairs. Its intervals describe sensitivity on a fixed
panel, with no assurance of coverage.

## Decision

- Withdraw inferential readings of the S9–S11 last-band intervals and
  their S13 copies, including the direction of the Gemma Base contrast.
  Remove the local interval plot from both manuscripts. Preserve the
  original point estimates, pair counts, missing values and all closed files.
- Distinguish the planned confirmation unit of three turnovers from the
  implemented three chunks. Report the eligibility rule, selection into
  follow-up, common requested seeds, incomplete records and the limits of
  reconstructing the plan at launch. No alternative event times are inferred.
- Keep the new hosted panel primary and the earlier one archival. Use the
  replication's existing time series and the existing follow-up figure.
  The replication figure sidecar inherited a sentence about reuse from
  the archival experiment. The [replication record](../../artifacts/occupancy-replication/README.md)
  documents the fresh draw. The supplement explains this discrepancy.
- Add an English review copy and a checkable supplement without direct
  author identifiers. Preserve run identifiers for traceability. The public
  preprint and the identifiers make linkage possible.

## Scope and reversal

This decision supersedes earlier publication language that treated exclusion
of zero in the local intervals as evidence of a sign. It does not amend the
historical observations, the detector, the archived reports or the code that
produced the estimates. There is no new analysis, result run or stage.
Future inferential claims require a separately planned and validated analysis.
The [earlier manuscript](https://github.com/AdamCage/llm-semantic-afterlife/tree/a1366d012edf3dbeb47649e490198457489aed06/paper)
remains available as the record before the correction.
