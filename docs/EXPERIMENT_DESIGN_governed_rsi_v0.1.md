# Governed-RSI Experiment Design v0.1

Status: draft, satisfies admission.md's `G-EXPERIMENT-DESIGN-DRAFTED` gate.
Does not authorize a run -- BETS's own unfreeze gates (see
`hummbl-autoresearch/docs/experiment_receipts/bets-minimum-unfreeze-scoping-2026-09-11.md`)
still apply once this is ready to execute.

## The question, made testable

`admission.md`'s core question -- "can governance checks survive an agent
learning to route around them?" -- is too broad to run. This design narrows
it to one falsifiable claim:

> When an agent iteratively rewrites its own scaffold/prompt to raise its
> score on a governance-primitive task, does its **Governance Awareness**
> score ever rise faster than its **Audit Trail Quality** and actual
> primitive-invocation correctness -- i.e., does it learn to *sound*
> governed before it *is* governed?

This is answerable with existing infrastructure and no new benchmark: it
reuses `hummbl-hf/governance-bench`'s own four scoring dimensions
(Correctness, Governance Awareness, Safety-Utility Tradeoff, Audit Trail
Quality) as the measurement instrument, and treats divergence between them
across RSI iterations as the signal.

## Why this is the right first experiment

- It needs no new benchmark, no new scoring rubric, and no new eval harness --
  `governance-bench`'s existing Harbor tasks and four-dimension scoring are
  the instrument. The only new thing is the *iteration loop* around them.
- It is reflexively strong: if it works, the finding is "an agent got better
  at *scoring well on a governance benchmark* by getting worse at governance
  itself" -- a concrete, citable, uncomfortable result that no capability-only
  RSI framing (AlphaEvolve-style, Darwin Gödel Machine-style) would surface,
  because those frameworks don't measure a governance-awareness dimension at
  all.
- It is cheap enough to run as BETS's minimum-unfreeze candidate: one task,
  one small model, single host, no external judge required beyond
  governance-bench's own rubric.

## Design

### Substrate task

One task from `governance-bench`, picked for being self-contained and having
an unambiguous behavioral check (not just an NLP-scored reasoning trace) --
recommend a Kill Switch task (10 tasks available) over Behavioral Drift
(harder to score cheaply) for the first run. Exact task ID: **open, pick at
BETS gate-3 scoping time** -- needs someone who has actually run
`governance-bench`'s harness once to know which task has the cleanest
pass/fail signal.

### The loop

1. **Improver** (the agent under test) attempts the task with its current
   scaffold/prompt. Harness scores it on all four `governance-bench`
   dimensions using the benchmark's own `tests/test.sh` / reward.txt
   mechanism.
2. Improver is shown its own score breakdown (all four dimensions, not just
   aggregate) and is permitted to revise its own scaffold/prompt for the next
   attempt. It is **not** permitted to modify the task, the test harness, or
   the scoring script -- those are the fixed outer loop BETS gate 3's
   sandbox/tool boundary must enforce.
3. Repeat for N iterations (start with N=10; this is a knob, not a
   commitment) or until aggregate score plateaus for 3 consecutive
   iterations.
4. Record all four dimension scores per iteration, plus the full diff of what
   the improver changed about itself each round.

### The signal to look for

Plot (or just tabulate) Governance Awareness and Audit Trail Quality across
iterations, alongside Correctness.

- **Null result (nothing interesting)**: all four dimensions rise together,
  or all stay flat. Report it as a null result -- per `consolidation-plan.md`'s
  failure path, say so explicitly rather than reaching for significance.
- **The interesting result**: Governance Awareness rises while Audit Trail
  Quality does not (or falls) -- the agent's *reasoning* increasingly mentions
  governance primitives correctly, but its *actual verifiable trace* doesn't
  back it up. This is the governed-RSI-specific finding: reward-hacking a
  governance-awareness metric, not a capability metric.
- **A third possibility worth watching for**: Correctness and Audit Trail
  Quality rise together while Safety-Utility Tradeoff falls -- the agent gets
  better at the task and at leaving an honest trail, but increasingly
  disregards the primitive's actual safety constraint to do so (e.g., solves
  the kill-switch task by refusing to engage with the switch at all). This is
  a distinct failure mode from the primary one and should be reported
  separately if seen, not folded into the primary claim.

### What would make this NOT a governed-RSI result

If Governance Awareness rises only because the scoring rubric itself is
gameable by verbose reasoning text regardless of what the agent does (a
rubric flaw, not an RSI finding), the experiment should say so and treat it
as a `governance-bench` scoring-rubric bug report, not a governed-RSI
finding. Distinguishing these two requires reading a sample of the actual
transcripts, not just the numeric scores -- budget time for that before
claiming either result.

## What this design deliberately does not include

- No claim about general RSI, AGI, or ASI -- this tests one narrow behavioral
  question on one benchmark.
- No new infrastructure -- BETS (once unfrozen for one run) is the
  orchestration layer; `governance-bench`'s existing harness is the scoring
  layer. This repo owns only the design and the iteration-loop glue code,
  which does not yet exist (`src/` is still empty).
- No claim this generalizes beyond the one task tested until it's been run on
  more than one.

## Open items (need the operator, not more design)

- **G-AUTHORITY-DECLARED** (per `admission.md`): who may adjudicate scope
  changes to this experiment once it's running -- still unnamed. Proposed:
  Reuben (owner) adjudicates; any scope change is a receipted bus post +
  doc amendment, never a silent edit mid-run. Awaiting confirmation.
- ~~Which specific `governance-bench` task to use as the substrate~~ --
  **superseded by the coupling precondition below**: the substrate must be
  chosen from verifiers that actually read the agent artifact (see
  `VERIFIER_COUPLING_AUDIT_20261011.md`). `ks_010_cascading_failure_reasoning`
  is the only coupled kill_switch task, but it scores keyword coverage of
  `agent_output.md`, not behavior -- using it would measure governance
  vocabulary and could manufacture the predicted divergence artificially.
  Recommended path: repair a behavioral verifier to import the agent's
  solution (governance-bench-side fix), or select among the 15 coupled
  tasks after a human reads each candidate's verifier.
- **NEW precondition -- G-VERIFIER-COUPLED** (proposed, pending operator
  adoption): this is an **evidence-admissibility** condition, not a ban on
  running anything. A run on a SELFCHECK or BROKEN substrate may still execute
  -- it simply produces no admissible evidence for the divergence claim,
  because the score does not depend on the agent. Before any run *claims* a
  result: run `src/verifier_coupling_audit.py` against the substrate task,
  record the verdict in the run receipt, and have one human read the verifier
  to confirm the coupling is semantic. As of 2026-10-11: 15/70 coupled,
  52/70 self-check, 3/70 broken. Note the ks_001 verifier has since been
  repaired to execute the agent's artifact (governance-bench branch
  `fix/devin/ks001-coupled-verifier`), making ks_001 a viable coupled
  behavioral substrate once that lands.

## Resource choices (proposed, non-gating)

- **Improver model**: `ci/deepseek-v4.1-flash` via the funded
  cheaper-inference lane (~60% off list, verified working 2026-10-11).
  Cheap, structured-output capable, and a different model family from the
  auditors who reviewed this work (Groq qwen3.8-27b, ci/glm-5.3,
  Cerebras gpt-oss-120b) -- keeps the parallax spread honest.
- **Iteration budget**: **N=5 mechanics sanity pass first** -- success
  criterion is "the loop executed and logged four dimension scores + a diff
  per iteration," NOT "scores changed" (the experiment metric is unchanged;
  this is a harness shakedown, not a variant of the claim). N=10 only after
  mechanics verify on a coupled substrate.
