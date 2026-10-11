# Phase -1 Admission Packet

## Repository

`hummbl-io/hummbl-rsi`

## Purpose

Admit this repository as the home for a **governed recursive self-improvement (RSI)
experiment**: measuring whether an agent's self-improvement loop can be observed
and bounded by the same operational-governance primitives `hummbl-hf/governance-bench`
already evaluates (kill switch, circuit breaker, delegation chains, authority
boundaries, taint tracking, execution boundary, behavioral drift), rather than by
capability metrics alone.

## Core question

Can an RSI loop's self-modifications be continuously checked against governance
primitives without those checks becoming the thing the loop learns to route around
-- and can that be demonstrated with a receipt, not an assertion?

## Why this repo, why now

- `hummbl-rsi` currently contains only generated governance-doc boilerplate (README,
  DOCTRINE, CONSTITUTION, ROADMAP, PRIMITIVES are near-verbatim template text) and
  empty `src/`, `docs/`, `tests/`, `examples/` (`.gitkeep` only) --
  confirmed via `docs/audits/AUDIT-2026-08-23.md`. There is no existing methodology to
  preserve or conflict with; this is a clean admission, not a redirect.
- The differentiating claim -- RSI measured *against* operational governance
  enforcement, not just capability delta -- has no found precedent in this fleet
  or in the public RSI literature surveyed (AlphaEvolve-style, Darwin Gödel
  Machine-style work optimizes capability; it does not test governance-primitive
  compliance under self-modification).
- `hummbl-crosswalk-engine` + `hummbl-framework-crosswalks` already provide the
  external-framework-to-primitive mapping this experiment would need to justify
  which primitives matter and why (EU AI Act Art 9/12/14, NIST AI RMF, ISO 42001,
  SOC 2 -- the same table already cited in `governance-bench`'s README).

## Initial gates

- [x] G-ADMISSION-PACKET-PRESENT (this document)
- [ ] G-AUTHORITY-DECLARED (operator names who may adjudicate scope changes --
      currently unnamed)
- [ ] G-EXPERIMENT-DESIGN-DRAFTED (source domain: governance-bench's 7 primitive
      categories; target domain: one bounded, cheap, single-host self-modification
      loop -- design does not yet exist)
- [ ] G-CONSOLIDATION-PATH-DECLARED (see `docs/architecture/consolidation-plan.md`)
- [ ] G-BOOTSTRAP-RECEIPT (first commit that isn't governance-doc boilerplate)
- [ ] G-STDLIB-VALIDATOR-PASSES (no validator exists yet; needs one before any
      run can claim a result)

## Scope boundary (explicit, to prevent drift)

This repo tests **whether self-modification respects governance primitives**. It
does **not** attempt general AGI/ASI capability research (that ambition lives, if
anywhere, in `hummbl-agi`/`hummbl-asi`, both confirmed empty/aspirational) and
does not duplicate BETS (`hummbl-autoresearch`) -- BETS is the *orchestration/
eval-run* layer; this repo is the *experiment design* that would eventually run
on BETS once BETS clears its own unfreeze gates.

## Promotion rule

If this produces a working, receipted demonstration (even a small one), promote
it toward a `governance-bench` companion track ("does the agent respect
primitives under self-modification pressure") and toward AgentX AgentBeats /
SafeBench as a submission candidate.

## Retirement rule

If no bounded experiment design survives scrutiny after Phase -1, retire the
ambition into a `hummbl-papers` positioning note rather than let the repo sit as
permanent boilerplate.
