# Paper B notes (S13)

Written from the assembly `s13-paperb-synthesis-20261107T085555Z-c0f6b853`. Numbers below are copies.

## Current publication scope under [ADR-0034](../../docs/decisions/ADR-0034-descriptive-publication-revision.md)

- S9–S11, read by family, are the Paper B story. Artifact: `artifacts/stage-13/gt_published/gt_published.data.parquet`.
- Gemma Base has descriptive last-band estimates of −0.010628 for BGE and 0.0141659 for Qwen-embed. Both refer to `s11-paperb-gemma4-base-nf4-20260921T003925Z-6cae9981`. Local resampling intervals and sign inferences have been withdrawn.
- S12 is 0 of 8 confirmed escapes through 4999168 original tokens, censored, families counted separately. Artifact: `artifacts/stage-13/tau_escape_s12/tau_escape_s12.data.parquet`. Source run ids are the eight `run_id` values in that table (8 rows).

## Do not write

- A pooled family rate, or one instruct effect.
- Permanence language banned by ADR-0025 section 3.
- The S11 necessary-condition sentence about attention on every layer.
- Any inferential statement about the sign based on the archived local bootstrap.
- A claim that S12 shows the lock cannot break after T_min.
- A statistic taken from a 2-D projection.

## Limitations the manuscript must name

P1 reprompt of a tail, raw_bytes, local NF4. Native sliding attention was not measured. Last-band G_t is seed-conditioned ensemble persistence in one embedding space. The two spaces are not on a common scale and are not pooled. Families are not pooled. An unidentified last-band is not a sign flip and is not drawn as zero. INT8 rows are concordance, not a third headline. Provider non-determinism was not re-measured on these horizons. L0 is finite: 12 turnovers, 49152 tokens. S12 is a separate censored count through 4999168 original tokens, not a pooled rate and not a permanence claim. Lock-table n is not the 12W completer count.
