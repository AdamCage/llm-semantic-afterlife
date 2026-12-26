# Research plan — Semantic Afterlife

**Working title.** *Semantic Afterlife: Long-Run Dynamics of Large Language
Models Beyond the Context Horizon*

**Target venue.** TMLR (primary) / ICLR; ACL-family as fallback.
Russian mirror of this document: [`research-plan.ru.md`](research-plan.ru.md).

**Status.** Paper A stages S0–S7 remain closed as recorded (`S7`
APPROVED WITH CHANGES 2026-09-06). The TMLR correctness pass
(ADR-0019…0022) is a writing / occupancy-replication pass on that
record: protocol `B`, horizon semantics, twin bootstrap, Bernoulli
CIs, manuscript wording. It does not reopen S0–S7 generate. Paper A
F4 remains an ensemble last-band domain gap, not recovered prompt
memory (H2). Occupancy protocol is P1 `raw_completion` served by
Alibaba, `B=1024`. H1 unsupported; H5 absent.

**Paper B is closed** ([ADR-0023](decisions/ADR-0023-paper-b-local-four-family.md)):
stages **S8–S13**. S8 harness and **S9 Qwen 12W are closed**
(2026-09-16). **S10 OLMo 12W is closed** (2026-09-19). **S11 Ministral+Gemma 12W is closed** (2026-09-26). **S12 horizon
ladder is closed** (2026-11-07): 0/8 confirmed escape through
4,999,168 original tokens, a separate censored count, not a pooled
rate. **S13 synthesis is closed** (2026-11-07): S9–S11 stay
family-wise. The two Gemma Base point estimates have opposite signs. S12 remains
a separate censored count. There is no S14.
S9–S11 is the complete Paper B story. Local generate is $0 ledger; project ceiling
**$200** ([ADR-0013](decisions/ADR-0013-project-ceiling-200.md))
still binds any hosted Gemini subset. Last revised 2026-12-26.

The 2026-12-26 publication revision follows
[ADR-0031](decisions/ADR-0031-publication-assembly.md) and
[ADR-0034](decisions/ADR-0034-descriptive-publication-revision.md).
The local contrast intervals and sign claims are withdrawn. The
[paper](../paper/README.md) reports the archived point estimates and
their observed support. No research stage or new generation is opened.

---

## 1. The question

A language model with sliding window `W` generates text without end. Its state
is the last `W` tokens:

```
X_t ∈ V^W ,     Y_t ~ P_θ(· | X_t) ,     X_{t+1} = Tail_W(X_t ⊕ Y_t)
```

After roughly `W` generated tokens the initial prompt has physically left the
model's input. Everything that happens after that point is the object of this
paper. We call it the **semantic afterlife** of the seed.

Three outcomes are a priori possible, and they are mutually exclusive enough to
be worth distinguishing carefully:

| | Behaviour | What it would mean |
| --- | --- | --- |
| **A** | trajectories stay separated by seed | self-sustaining semantic memory: the model re-encodes the seed into its own output faster than the window discards it |
| **B** | all seeds converge | model-specific *natural semantic state* reached without external forcing |
| **C** | persistent wandering | a stationary distribution over semantic states, with no single attractor |

We expect the truth to be a mixture — most plausibly **metastability**: a finite
set of model-specific semantic states, long dwell times, and occasional
transitions. The paper's job is to measure which, with uncertainty, and to
characterise the dynamics quantitatively rather than to narrate a picture.

## 2. Central hypothesis (pre-registered)

> **H1.** After the initial context has been fully evicted, a freely generating
> LLM does not perform unbounded random drift through semantic space. It
> occupies and transitions between a *finite* set of model-specific **metastable**
> semantic states, whose escape times exceed the observation horizon.

*Phrasing note, from literature verification.* Zekri et al. (arXiv:2410.02724)
prove that an LLM with finite context is an ergodic unichain with a **unique**
stationary distribution. H1 must therefore not be read as "several stationary
states" — that would contradict established theory. Metastability is about
timescale separation *on the way* to the stationary distribution: a unichain can
contain long-lived almost-invariant sets whose escape times exceed any feasible
observation window, and that is exactly what an MSM macrostate decomposition
measures. Every claim in the paper is bounded by the observed turnover count.

Subsidiary, individually falsifiable:

- **H2 (semantic half-life).** Measurable information about the seed persists
  well past the context horizon: `T_½ > W`, plausibly `T_½ = c·W` with `c > 1`.
  Stated in the long-horizon-agent literature's terms: does **long-term memory
  emerge from long-context generation alone**, given that we supply no retrieval,
  no scratchpad and no summarisation? Any persistence must come from the model
  re-emitting information faster than the window evicts it.
- **H3 (confinement).** Mean squared displacement in representation space grows
  sublinearly and saturates: `MSD(τ) ∝ τ^α` with `α < 1`, plateauing — the
  signature of a bounded basin rather than free diffusion.
- **H4 (irreversibility).** Transition currents between macrostates are
  non-zero, `J_ij = π_i T_ij − π_j T_ji ≠ 0`: the long-run semantic dynamics
  are genuinely out of equilibrium, not a reversible walk.
- **H5 (temperature transition).** There is a temperature region separating a
  *confinement* regime (low `T`: few states, long dwell times, small `α`) from
  a *diffusion* regime (high `T`: many states, short dwell, `α → 1`).

  *Registered against a real tension.* Two verified adjacent papers disagree
  about temperature in neighbouring regimes: Wang et al. (ACL 2025) find
  paraphrasing limit cycles **robust to increasing temperature**, while Geng et
  al. (arXiv:2603.11228) find higher temperature **lengthens transients** in
  transformation chains. Zekri et al. derive temperature's effect on convergence
  rate theoretically. So H5 is a genuine open question in our regime, not an
  obvious expectation, and we may well be wrong.
- **H6 (window scaling).** `T_½`, mixing time, and macrostate count scale with
  `W` non-trivially — not proportionally.

**We do not claim** to be first to apply attractor language to LLMs, nor first to
track embeddings over generation, nor that temperature controls exploration. All
three are established. The nearest work was verified in full on 2026-08-30; see
[`literature/related-work.md`](literature/related-work.md) for the delta against
each paper.

Our contribution is the specific regime — *unbounded free-running generation
under an **imposed** finite sliding window, past the eviction of the initial
condition* — together with a reproducible benchmark and a dynamics-first
measurement suite. No verified paper occupies that regime: the nearest either
keep the whole history in context (multi-turn attractors), replace the state
entirely at each step under a transformation instruction (successive paraphrasing,
Markovian generation chains), or work analytically in token space without
measuring the semantic approach (LLMs as Markov chains).

## 3. What the protocol actually is (and the cost law it implies)

The measurement protocol is defined precisely in
[`methodology.md`](methodology.md). Two facts belong in the plan because they
drive every budget decision.

**Protocol P1 (re-prompt, stride `S`).** At each step we send the last `W`
tokens as the prompt and receive `B` new tokens; the window slides by `S = B`.
This realises `X_{t+1} = Tail_W(X_t ⊕ Y_t)` exactly, over any API, and is our
primary protocol. It is *not* identical to true sliding attention with KV-cache
eviction — positions restart each step. We state this in the paper's
limitations rather than hiding it. A local P1 vs sliding control, and a
stride-`S` sensitivity check, remain parked
([ADR-0017](decisions/ADR-0017-s6-third-space-occupancy-robustness.md));
they were not this Stage 6 opening.

**The cost law.** Because the whole window is re-sent every `S` tokens, input
tokens dominate:

```
input_tokens  ≈  T · W / S            output_tokens  ≈  T
```

For `W = 32k`, `S = 1024`, `T = 512k` that is **16.4M input** tokens for 512k
output — a 32× input amplification. This single relation, more than model
prices, decides what is affordable. Consequences we adopt:

- The pilot's primary window is `W = 8k`, not `32k`: same number of turnovers
  at one quarter the input cost.
- `S` is a first-class protocol parameter. A documented sensitivity
  check remains parked (ADR-0017), not an S6 result.
- Cheap models carry the wide matrix; expensive models are used where their
  architecture is the point (Glimmer's hybrid local/global attention).
- RouterAI `service_tier: flex` where available (≈2× cheaper), recorded per run.

## 4. Stages

Each stage has its own `PLAN.md` (written before execution) and `REPORT.md`
(after), under `docs/stages/stage-N/`. Budgets are indicative ceilings that
trigger a stop-and-ask, not targets.

### S0 — Foundations and feasibility audit `✓ closed 2026-08-30`

**Outcome:** 8 of 10 exit criteria passed, 1 partial, 1 failed-and-fixed. Actual
spend **$0.0128** of a $3 ceiling. Full report:
[`stages/stage-0/REPORT.md`](stages/stage-0/REPORT.md).

Seven findings changed the design: no base models exist on the provider;
`/completions` works everywhere despite not being advertised; three of four
models emit hidden reasoning tokens and one suppression flag lies; provider
pinning raises reproducibility from 20% to 100%; sustained throughput rather than
price is the binding endpoint constraint; the cost model underestimated input by
20.7% until block fill was measured; and four bugs in our own code would each
have produced confident wrong numbers.

**Question.** Can this experiment be run reproducibly at all, on this
infrastructure, at a cost that permits the full plan? What are the *measured*
facts about our providers, rather than the documented ones?

No scientific claims are made in S0. Its outputs are infrastructure and an
honest capability audit.

- Repository, agent harness, library, CLI, logging, provenance, cost ledger.
- **Provider capability audit** — for each candidate model: availability,
  endpoints, provider slugs, `quantization`, `context_length`,
  `max_completion_tokens`, `supported_parameters`, real prices in RUB→USD.
- **Continuation-mechanism audit** — which of `/completions` (raw), assistant
  prefill, or instruction-framed chat actually works per model. This determines
  whether a "pure" base-model regime is available to us at all.
- **Determinism audit** — repeat identical seeded requests, measure exact-match
  and near-match rates per model/provider. Establishes what reproducibility
  level our claims can honestly assert.
- **Embedding audit** — dimensions, batch limits, cost, whether returned
  vectors are L2-normalised.
- **End-to-end micro-trajectory** — `W = 2048`, `T ≈ 16k`, 2 seeds, 1 model:
  the full pipeline from generation through embedding, geometry, figures, and a
  stage report.
- **Cost model calibration** — predicted vs. actual tokens and USD, and a
  forecast for S1.

**Exit criteria.** (i) ≥3 candidate generators pass the continuation audit;
(ii) ≥2 embedding models usable; (iii) a micro-trajectory completes and
regenerates bit-identically in `replay` mode; (iv) measured determinism rate
reported per model; (v) S1 cost forecast within the $50 pilot budget;
(vi) `afterlife doctor|audit|generate|embed|analyze|report` all green.

**Budget.** ≤ $3.

### S1 — Pilot: does the phenomenon exist?

**Question.** Over 32 window turnovers, is there any structure at all —
seed-dependent separation, recurring regions, non-trivial MSD?

Matrix, fixed by S0's measured prices and split into two configs because a single
factorial cannot give two models different matrices:

| Arm | Config | Model | Matrix | Trajectories | Forecast |
| --- | --- | --- | --- | --- | --- |
| core | `stage1_pilot_core.yaml` | mistral-nemo-12b | `W=8192`, `T=262144`, 2 temperatures × 8 semantic seeds × 3 stochastic | 48 | $9.68 |
| replication | `stage1_pilot_replication.yaml` | qwen3-8b | same window and length, 1 temperature × 8 semantic seeds × 2 stochastic | 16 | $8.02 |

Both at `chunk = 1024`, giving 32 turnovers and 256 chunk observations per
trajectory. The replication arm gives up the temperature contrast — mapping
temperature is S4's job; the pilot only needs to know whether the effect appears
in a second architecture at all.

Passes: generation → embedding (both spaces) → geometry (displacement,
distance-from-seed, inter-trajectory distance, autocorrelation, recurrence) →
first-look MSD → degeneracy diagnostics (repetition-loop detection, entropy
collapse).

Passes: generation → embedding (both spaces) → geometry (displacement,
distance-from-seed, inter-trajectory distance, autocorrelation, recurrence) →
first-look MSD → degeneracy diagnostics.

**Exit criteria.** Seed-identity signal measurably above a shuffled baseline
past `t = W` on both models; MSD exponent estimable with bootstrap CI narrower
than 0.2; <20% of trajectories degenerate into repetition loops (if more, the
sampling configuration is revised before proceeding).

**Additionally required by S0's findings**, as protocol diagnostics rather than
incidentals: realised block-fill distribution per model, stop-event rate per
model, reasoning-guard failure rate, and the rate of trajectories lost to
provider throttling.

**Budget.** ≤ $22 declared across the two arms; $17.70 forecast.

### S2 — Is the convergence a property of the model, or of the protocol?

**Closed PARTIAL, 2026-09-01.** Plan:
[`docs/stages/stage-2/PLAN.md`](stages/stage-2/PLAN.md). Report:
[`docs/stages/stage-2/REPORT.md`](stages/stage-2/REPORT.md). Re-plan:
[ADR-0008](decisions/ADR-0008-stage2-replan-after-convergence.md),
[ADR-0009](decisions/ADR-0009-bounded-reasoning-and-the-stage2-model-axis.md),
[ADR-0010](decisions/ADR-0010-stage2-findings-replan-s3.md).

What actually ran (not the ADR-0008 sketch): S2.3 determinism on all five
generators; S2.1 model axis 5 × 2 × 2 × 2 = 40 trajectories at `W = 4096`,
12 turnovers; S2.2 mechanism axis, qwen3-8b only, `raw_completion` vs
`assistant_prefill`, 16 trajectories. The local base-model arm of ADR-0008
was not implemented.

Headline measurements:

- Convergence is **not universal**. Long-trajectory fixed-point rate is 0/8
  on gemma-4-31b (CI 0–0; the process dies into silence glyphs) and 8/8 on
  gpt-oss-120b almost-`T` (CI 1–1). Qwen3-8b is 8/8 under both mechanisms.
  gpt-oss-20b produced no long trajectory (empty EOS). Glimmer: 2/8 reached
  `T`, both fixed points, both `T = 0.3` physics.
- Prefill does **not** remove the reviewer register (matched 4/8 vs 6/8 at
  step 1; surreal prefill falls into the register later) and does **not**
  change the qwen fixed-point rate (7/8 vs 8/8, difference CI [−0.375, 0.0]).
- Exact-match determinism: glimmer 100%, qwen 60%, gemma 20%, both gpt-oss
  20%. Q6's >90% on gemma was false.
- S2.1 completion 11/40. F8 failed. Spend **$2.54 / $6**. Embeddings and
  geometry charged $0 (cache).
- MSD on long trajectories is subdiffusive in both embedding spaces.
  Degenerate rows (120b, qwen, glimmer-physics, gemma-physics) do not
  support a confinement claim. Gemma surreal is subdiffusive *and*
  non-degenerate while writing silence glyphs.
- On qwen3-8b (S2.2) the seed-separation gap stays positive through 12
  turnovers in both spaces (band-12 CI excludes 0). S2.1 separation is
  mixed-generator and is not a half-life.

The Stage 1 reading survives as a claim about qwen3-8b under P1, not about
language models.

**Budget.** ≤ $6 declared; $2.8 forecast; **$2.54** actual.

### S3 — Metastability, Markov state models, and representation robustness

**Closed PARTIAL on computations, 2026-09-01** (scientific review:
APPROVED WITH CHANGES; human merge still required). Plan:
[`docs/stages/stage-3/PLAN.md`](stages/stage-3/PLAN.md). Report:
[`docs/stages/stage-3/REPORT.md`](stages/stage-3/REPORT.md).

**Re-planned after Stage 2** ([ADR-0010](decisions/ADR-0010-stage2-findings-replan-s3.md)).
Do not default to prefill. Do not pool gemma-silence, qwen-reviewer,
glimmer-physics and 20b-fragments into one MSM.

**S3.0 (embeddings landed 2026-09-02; geometry is the follow-up).** Local `google/gemma-3-1b-pt` at
`W = 256`, `T = 12W` ([ADR-0011](decisions/ADR-0011-local-base-provider.md),
[ADR-0012](decisions/ADR-0012-stage3-no-openrouter.md)). 0/8 reviewer
register; 8/8 degenerate (seed-echo at T=0.3, token lock at T=1.0).
Fill 1.00. $0. Geometry waits for an embedding balance. This is an
existence check at reduced `W`, not a transfer to `W = 4096`, and not
an isolation of instruction-tuning.

**S3.1 Dynamics, restricted sample.** `validated_macrostates = 0` on every
eligible cell. The 50-state micro-MSM fails the pre-registered CK bar
(0.73–1.00 per cell); that is a sparse count-matrix test, not a claim
that the process is non-Markov. `n_macro` is unstable across `K` and
across spaces. 7–8/8 F4 trajectories are degenerate. Reported `‖J‖` is
microstate, not H4. Do not name MSM cells semantic states from this
sample. VAMP-2 out-of-sample CV was not run.

**Exit criteria (scored).** F6 FAIL (micro-CK). F1–F5, F7–F10 PASS.
H1 unsupported on this instruct-under-P1 sample. Hosted spend $0.00.

**Budget.** ≤ $10 declared; **$0.00** actual this opening.

### S4 — Control parameters: a reduced `temperature × W` grid `✓ closed 2026-09-05`

Computations finished 2026-09-05. Report:
[`docs/stages/stage-4/REPORT.md`](stages/stage-4/REPORT.md). Review:
[`docs/stages/stage-4/REVIEW.md`](stages/stage-4/REVIEW.md)
(**APPROVED**; merged `--no-ff` as `5c07751`).

On `or-qwen3-8b` under P1 raw, 12 turnovers: T≤1.0 is 4/4 degenerate
at both `W ∈ {4096, 8192}`. T=1.5 is the only defined clean-`α`
(subdiffusive in both spaces). H5 absent — there is no low-T clean-`α`.
S2.2 raw eight reused. Hosted spend **$3.44** against $3.33
authorised / $14 YAML. [ADR-0014](decisions/ADR-0014-reduced-s4-temp-window.md),
[ADR-0015](decisions/ADR-0015-s5-operating-point-after-s4.md).

### S5 — Lock occupancy versus seed `closed`

Closed 2026-09-06. Plan:
[`docs/stages/stage-5/PLAN.md`](stages/stage-5/PLAN.md).
Report: [`docs/stages/stage-5/REPORT.md`](stages/stage-5/REPORT.md).
Review: [`docs/stages/stage-5/REVIEW.md`](stages/stage-5/REVIEW.md).
[ADR-0015](decisions/ADR-0015-s5-operating-point-after-s4.md),
[ADR-0016](decisions/ADR-0016-s5-lock-occupancy-on-seed-bank-v1.md).

On `or-qwen3-8b` under P1 at `W=4096` T=0.3, ten `seed_bank_v1`
domain seeds are ensemble-distinguishable at the last band
(`bge-m3` gap 0.201 [0.065, 0.332]; `qwen3-embed-8b` 0.390
[0.151, 0.593]). Domain lock rate 19/20 trajectories, 10/10 seeds
with ≥1 lock; love 1/2 kept. Twin last-band Δ CIs include 0
(operational collapsed). Waterloo point Δ stayed ~0.05; reactor
never excluded 0. Distinguishable ≠ recovered semantic memory.
Hosted **$1.3385**. `n_macro` stayed off the headline.

### S6 — Robustness of the occupancy claim `closed`

Closed 2026-09-06. Plan:
[`docs/stages/stage-6/PLAN.md`](stages/stage-6/PLAN.md).
Report: [`docs/stages/stage-6/REPORT.md`](stages/stage-6/REPORT.md).
Review: [`docs/stages/stage-6/REVIEW.md`](stages/stage-6/REVIEW.md).
[ADR-0017](decisions/ADR-0017-s6-third-space-occupancy-robustness.md).

On the same 28 `or-qwen3-8b` P1 trajectories (`W=4096`, T=0.3),
F4 last-band gap in `gemini-embed-001` is 0.150 [0.029, 0.266]
(separated; NHST whisker on n=20, `n_within_pairs=9`; physics s1
last-band `D_within` NaN). F6 last-band Δ CIs include 0 (all
−0.012; reactor 0.008; waterloo −0.031). Waterloo gemini point Δ
flipped sign (band 0 0.033 → band 12 −0.031). Sign agreement with
`bge-m3` and `qwen3-embed-8b`, not architecture-independence
(gemini closed), not recovered semantic memory, not occupancy of
one lock. No new generate. Hosted **$0.00**. Thresholds 0.083 /
Jaccard 0.0122 unmoved.

### S7 — Manuscript `closed`

Closed 2026-09-06. Plan:
[`docs/stages/stage-7/PLAN.md`](stages/stage-7/PLAN.md).
Report: [`docs/stages/stage-7/REPORT.md`](stages/stage-7/REPORT.md).
Review: [`docs/stages/stage-7/REVIEW.md`](stages/stage-7/REVIEW.md).
[ADR-0018](decisions/ADR-0018-s7-manuscript-from-closed-stages.md).

A TMLR-shaped manuscript was assembled from closed S0–S6 artifacts
without a new generate `run_id`. Title: *Semantic Afterlife: Lock
Occupancy After the Prompt Leaves the Window*. Abstract F4 is
ensemble distinguishability / domain gap, not recovered prompt
memory (H2). Occupancy protocol names `raw_completion` and the
Alibaba pin; P1 is the re-prompt axis, not the continuation
mechanism. Gemini F4 remains 0.150 [0.029, 0.266] (NHST whisker).
F6 last-band Δ CIs include 0. H1 unsupported (`validated=0`); H5
absent. Hosted **$0**. Gate FAIL `runs.complete` is expected
(writing stage); do not mint `runs/s7`.

Paper A planned stages S0–S7 are complete. Venue submission, Zenodo,
and parked Paper A arms (ADR-0017) are not a stage. **Paper B
(S8+) is opened by ADR-0023**; it does not reopen or rewrite this
S0–S7 record.

**Budget.** $0 API.

### S8 — Paper B foundations (harness + 32-token smoke) `report drafted`

Opened 2026-09-09. Plan:
[`docs/stages/stage-8/PLAN.md`](stages/stage-8/PLAN.md).
[ADR-0023](decisions/ADR-0023-paper-b-local-four-family.md),
[ADR-0024](decisions/ADR-0024-local-nf4-lifecycle.md),
[ADR-0025](decisions/ADR-0025-persistence-metrics-and-horizon-ladder.md),
[ADR-0026](decisions/ADR-0026-seed-bank-v1-rationale-not-identification.md).

No scientific claims. Ten local NF4 checkpoints, 32 generated tokens
each, unload, doctor, tests. YAML:
[`configs/stages/stage8_paperb_foundations.yaml`](../configs/stages/stage8_paperb_foundations.yaml)
(`W=B=T=32`). Not the 12W matrix. Hosted **$0**. Weights are disk,
not ledger; no download until Wave 0 census + human yes.

**Budget.** $0 API.

### S9 — Qwen Base vs Instruct at 12W `closed 2026-09-16`

Opened 2026-09-11 after [S8 REPORT](stages/stage-8/REPORT.md) (protocol
fit) and human yes. Plan: [`docs/stages/stage-9/PLAN.md`](stages/stage-9/PLAN.md).
Report: [`docs/stages/stage-9/REPORT.md`](stages/stage-9/REPORT.md).
Review: [`docs/stages/stage-9/REVIEW.md`](stages/stage-9/REVIEW.md).
Phrase blockers applied 2026-09-16. Human authorised `--no-ff`.
Of 100 planned runs, 86 reached the target. All 14 empty-completion
failures remain in the denominator. The NF4 failure counts are 9/40
for Base and 2/40 for Instruct. Among completed trajectories both
variants showed early repetition without confirmed escape through 12W.
The late gaps are descriptive. Fingerprint agreement was not computed.

### S10 — OLMo post-training ladder at 12W `closed 2026-09-19`

Opened after S9 `--no-ff`. Plan:
[`docs/stages/stage-10/PLAN.md`](stages/stage-10/PLAN.md).
Report: [`docs/stages/stage-10/REPORT.md`](stages/stage-10/REPORT.md).
Review: [`docs/stages/stage-10/REVIEW.md`](stages/stage-10/REVIEW.md).
Human authorised `--no-ff`. NF4 failure counts for Base, SFT, DPO and
RLVR were 13/40, 21/40, 37/40 and 36/40 respectively. No eligible
trajectory had a confirmed exit. DPO has no between-prompt pairs in
the final band. RLVR has only three. All available local estimates
are descriptive under ADR-0034.

### S11 — Ministral replication + Gemma generalization at 12W `closed 2026-09-26`

Opened after S10 `--no-ff`. Computations finished 2026-09-23.
Plan: [`docs/stages/stage-11/PLAN.md`](stages/stage-11/PLAN.md).
Report: [`docs/stages/stage-11/REPORT.md`](stages/stage-11/REPORT.md).
Ministral Base and Instruct both reached 40/40 completions.
Their observed last-band gaps are positive in both spaces. Gemma
Base has opposite point signs and Gemma IT has 0/40 completions.
The original interval-based inference is withdrawn under ADR-0034.
The confirmed exits remain observed events. Keep families separate.

### S12 — Horizon ladder `closed 2026-11-07`

Closed on `main` at `162b7782`. Eight continuations, Ministral 3 8B
Base NF4 and Qwen3 8B Instruct NF4, seeds `physics` and `love`,
descendants `s1` and `s2`. 0/8 confirmed escape through 4,999,168
original tokens (1220.5 turnovers from L0 token 0; lock at 0.75;
1219.75 turnovers after the lock). Separate from S9–S11. Not a
pooled rate. Not a permanence claim. L1 and L2-persistence-to-lock
were not run. Report:
[`docs/stages/stage-12/REPORT.md`](stages/stage-12/REPORT.md).

### S13 — Cross-family synthesis `closed 2026-11-07`

Closed after `afterlife review --stage s13` exited 0. Assembly run
`s13-paperb-synthesis-20261107T085555Z-c0f6b853` copies the published
S9–S11 last-band tables and the S12 censoring table. No new
generation. Families remain separate. The two Gemma Base estimates
are descriptive under ADR-0034. S12 records 0/8 confirmed exits through
4,999,168 original tokens in the selected cohort, with right-censoring.
The paper now integrates the two designs. There is no S14. Report:
[`docs/stages/stage-13/REPORT.md`](stages/stage-13/REPORT.md).
Decision: [ADR-0030](decisions/ADR-0030-s13-paper-b-section.md).

## 5. Models — as measured in S0, not as hoped

**Revised 2026-08-30 after S0's provider audit.** The original table listed
Llama 3 8B *Base* as the primary arm. RouterAI carries **no base models at all**
— 468 catalogue entries, zero — and that slug returns `400 Model not found`. The
base arm is dropped ([ADR-0006](decisions/ADR-0006-no-base-models-available.md)).

| Model | Endpoint pinned | Quant. | USD/M in · out | Role |
| --- | --- | --- | --- | --- |
| Mistral Nemo 12B | Io Net | fp16 | 0.061 · 0.223 | **wide arm.** Only candidate with no reasoning at all. Chosen over the cheaper Parasail endpoint, which throttles after ~4 steps |
| Qwen3 8B | Alibaba | unknown | 0.163 · 0.633 | **replication arm.** Second architecture; needs `reasoning_effort: none` (9.96× block overshoot without it) |
| Muse Glimmer 30B | Parasail | bf16 | 0.417 · 1.530 | hybrid local/global attention, 2048-token local window — its own research axis (S4) |
| DeepSeek V4 Flash | DeepInfra | fp8 | 0.138 · 0.275 | frontier MoE control (S5/S6). Intrinsically non-deterministic even when pinned |
| ~~Llama 3 8B Base~~ | — | — | — | **unavailable.** Retained in config so audits keep reporting its absence |

`W` is always **imposed by us**, never taken as the model's native context.
That is what turns "compare five models" into "hold `θ` fixed and vary memory".

Every generator runs through **`raw_completion`** (`POST /completions`), which S0
found works on all four despite no endpoint advertising it, and which adds 1–8
template tokens against 27–107 for chat. `forcing = unforced` throughout: no
system prompt, no instruction text. The `chat_instructed` variant is retained as
a later contrast, never pooled with unforced data. It was not run in S6.

Two protocol facts follow from S0 and apply to every model:

- **Reasoning is suppressed per model and verified per step.** Three of four
  models emit hidden reasoning tokens, and one suppression flag
  (`include_reasoning: false`) is accepted while doing nothing. A step with
  non-zero reasoning tokens fails the trajectory
  ([ADR-0005](decisions/ADR-0005-reasoning-tokens-disqualify.md)).
- **The stride `S` is not constant.** Models emit a stop token before filling the
  block: measured fill 0.88 mean, 0.04–1.00 range. `S` is model-determined within
  `[0, B]`, its distribution is reported, and the cost model is calibrated on it.

We do not claim to have measured base language models. That limitation belongs in
the method section, not the appendix.

**Paper B local four-family (ADR-0023; does not replace the S0 table).**
Official BF16 Hub weights → one bitsandbytes NF4 recipe. Hosted
`or-qwen3-8b` is not the Instruct half of the new contrast.

| Family | Checkpoints | Role |
| --- | --- | --- |
| Qwen3-8B | `Qwen/Qwen3-8B-Base`, `Qwen/Qwen3-8B` (+ INT8 twins) | causal anchor / post-training (S9) |
| OLMo 3 7B | `Olmo-3-1025-7B`, Instruct-SFT, Instruct-DPO, Instruct (RLVR) | mechanistic ladder (S10); Hub ids confirmed in Wave 0 |
| Ministral 3 8B | Base-2512, Instruct-2512-BF16 | matched replication (S11) |
| Gemma 4 12B | `gemma-4-12B`, `gemma-4-12B-it` | architectural generalization (S11); OOM → stop |

## 6. Representation spaces

| | Qwen3-Embedding-8B | BGE-M3 | Gemini Embedding 001 |
| --- | --- | --- | --- |
| Architecture | causal decoder (`Qwen3ForCausalLM`) | bidirectional encoder (XLM-RoBERTa) | closed |
| Dimension | 4096 | 1024 | — |
| Role | Paper A primary; Paper B via `local-qwen3-embed-8b` | Paper A primary; Paper B via `local-bge-m3` | S6 sanity check; optional hosted Paper B subset |

The two primary spaces are architecturally *different in kind*, which is what
makes cross-space agreement evidence about the generator rather than about
embedding models. Chunk boundaries are defined in **generator** tokens; each
embedding model tokenises the same raw text its own way, and that is fine.

Paper B serves the two primaries locally
([`configs/embeddings/embeddings_local.yaml`](../configs/embeddings/embeddings_local.yaml)).
Gemini remains optional hosted (estimate + human yes), not an S9–S11
exit criterion.

## 7. Standing methodological commitments

These come from the traps identified during project scoping and are enforced by
`.cursor/rules/`:

1. **Never one embedding space.** Attractors claimed in one representation are
   not claimed at all. Report cross-space ARI/NMI.
2. **UMAP/t-SNE are illustrations.** All statistics in the full space, always.
3. **System prompt is an experimental condition.** A permanent
   "You are a helpful assistant" is a permanent external force; `unforced` and
   `fixed-system-prompt` are separate arms, never merged.
4. **The window mechanism is stated explicitly.** Re-prompt is not sliding
   attention. Position IDs, RoPE, and KV-cache handling are protocol facts, not
   details.
5. **Non-overlapping chunks.** Overlap manufactures autocorrelation and
   therefore fake metastability.
6. **Microstates are not semantic states.** Only validated MSM macrostates get
   interpreted, and their labels are assigned post hoc.
7. **Degeneracy is measured, not discarded.** Repetition loops and entropy
   collapse are findings about the dynamics; they are reported, not filtered
   out of the sample.

## 8. Budget and risk summary

The approved project ceiling is **$200** ([ADR-0013](decisions/ADR-0013-project-ceiling-200.md);
was $50 in ADR-0004). Ledger after Stage 7: **$16.34**. Stage 7
hosted **$0.00**. Stage 6 hosted **$0.00** (gemini embed; YAML
refuse $2). Stage 5 hosted **$1.3385** against the authorised $1.06
fill=1 print / $8 YAML refuse
([ADR-0016](decisions/ADR-0016-s5-lock-occupancy-on-seed-bank-v1.md)).
S7 closed 2026-09-06. Review APPROVED WITH CHANGES; manuscript
assembled from S0–S6 artifacts; F4 is a domain gap, not H2.
Human authorised `--no-ff` close. Paper A planned stages are
complete. Paper B S8–S13 is closed; publication assembly is ADR-0031. Local generate is $0
ledger. Any hosted Gemini subset still needs estimate + human yes.
Full risk register:
[`risks.md`](risks.md).

The three risks that would most change the project:

- **Instruct models refuse to free-run** (EOS storms, meta-commentary). Mitigation:
  base models as the primary arm; S0's continuation audit decides this early.
- **Degenerate repetition dominates at low temperature.** Mitigation: treat as a
  measured phase, not a bug; report the repetition-loop rate as an order
  parameter.
- **Input-token amplification makes large `W` unaffordable.** Mitigation: the
  cost law above, small primary `W`, stride sensitivity instead of brute force.

## 9. How to work on this

Read `AGENTS.md`. Stage discipline is the point: plan, execute, produce
artifacts, report, re-plan. A stage that falsifies its own hypothesis and says
so is a stage well spent.
