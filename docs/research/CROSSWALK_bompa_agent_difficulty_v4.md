# Crosswalk v4: Human Periodization vs. AI Agent Task-Difficulty Measurement

**Status: DRAFT / Candidate.** Verified against `coachops/bompa-layer-v0.md` and `coaching/methodology/coaching-system/canon-v0.1.md` + `client-as-agent-v0.1.md`. The Bompa layer is itself v0 and not `current` until Reuben reviews; everything here inherits that. Two adversarial reviews applied (Cerebras gpt-oss-120b, ci/deepseek-v4.1-flash); dissent preserved in `devin-crosswalk-redteam-out-20261011.md` and `devin-crosswalk-redteam2-out.md`.

## Relation types

| Type | Meaning |
|---|---|
| **DIRECT** | A numeric or binary protocol exists and is stated in the row, plus a falsification test. No "structural" variant — a row either has an executable protocol or it is not DIRECT. |
| **INDIRECT** | Requires statistical validation before it predicts anything. |
| **METRIC ONLY** | Measurable counter that is *not* difficulty: cost, count, or rate. Reported in its own column. |
| **ANALOGY-ONLY** | No numeric extraction exists. Organizational metaphor only; any testable hypothesis derived from it must be stated separately as its own row. |
| **GOVERNANCE** | Not a mapping and not a difficulty measure. Attributes of the *program that measures* — authority, oversight, guardrails. Kept in the document because canon requires them, quarantined so they cannot be mistaken for measurements. |

## Part 1: Task-demand measures

| Coaching Concept | Agent Measure | Type | Protocol | Falsification / Boundary |
|---|---|---|---|---|
| Volume | **Interaction Depth** | INDIRECT | Count non-trivial tool calls, logical decision nodes, or unique data structures touched per attempt. Exclude boilerplate and sanity checks. | Correlate depth with success rate across the fleet's task log. If depth rises and success stays flat, depth is noise, not difficulty. |
| Intensity | **Constraint Saturation** | INDIRECT | Ratio of hard constraints (latency limit, format strictness, error tolerance) to *measured* compliance buffer. Buffer protocol: escalate constraint strictness on a probe battery until compliance breaks; buffer = last passing strictness level. | Downgraded from DIRECT until the buffer-estimation probe battery exists. If a high-saturation task passes with zero retries, the label was inflated by stakes, not demand. |
| Frequency | **Exposure Recurrence** | METRIC ONLY | Count of identical/similar task instances within window T. | Makes no causal claim. Used only to flag memorization/benchmark-overfitting risk; pair with held-out evals. |
| Complexity | **State-Space Entropy** | DIRECT | Branching factor of the reasoning tree / count of simultaneously interdependent variables. Protocol: ablate one variable at a time; difficulty claim holds only if removing a variable measurably drops failure rate. | Rejects surface length. A 50-variable short prompt is complex; a linear long prompt is not. |
| Specificity | **Domain-Task Match** | DIRECT | Semantic distance between the task's operational schema (SQL, JSON, plain text, code diff) and the task families the agent was measured on. Protocol: score performance across a graded distance ladder of schemas. | If performance holds on distant schemas, the agent generalizes; the measure then reports training breadth, not task difficulty. |
| Hypertrophy | **None — analogy falsified for frozen weights** | ANALOGY-ONLY | In stateless/frozen-weight calls, repetition produces memorization or cache hits, not capacity. "Capacity gain" claims require an explicit mechanism: prompt revision, tool addition, fine-tune, or memory write. | Any row claiming capability growth must name its update mechanism. No mechanism = no hypertrophy claim. |
| Over-training | **Contextual Degradation** | INDIRECT | Weekly variance + mean success on a fixed sentinel task battery, plotted against intervening task volume. | LLMs do not get tired. What drifts is context quality, prompt pipelines, or benchmark contamination. A downward slope triggers an interference/contamination investigation, not a "deload." |
| Interference | **Task-Stream Conflict** | DIRECT | A/B: run task B immediately after task A vs. task B in a freshly initialized context (no prior state, clean tool registry). Delta = interference. Isolation arm must be a cold context — otherwise the baseline itself is polluted. | If Success(A→B) < Success(B_isolated), interference exists. Record the conflicting schemas/tools. **E2 evidence (2026-10-11), now cross-family replicated:** string-reversal task, completed distractor Q&A block in-context vs. isolated. **qwen3.8-27b** (Groq, n=25/arm): 0.36 vs 0.68 strict / 0.52 vs 0.72 despaced; McNemar χ²=4.08, p≈0.043 (b=10 c=2). **deepseek-v4.1-flash** (ci/, same seed → identical paired targets): 0.36 vs 0.92, Δ+0.56, McNemar exact binomial p≈0.000122 (b=14 c=0). Same direction, larger magnitude — DeepSeek starts higher (0.92 baseline) and is *proportionally more disrupted*. Failure morphology in both: corrupted reversals (transpositions/drops), **zero** distractor-answer bleed — interference is generic precision degradation, not task carryover. Two model families, one seed each — replicated but still bounded. Post-hoc qwen observation: space-insertion formatting carryover appears mostly under interference (4/16 SEQ fails vs 1/8 ISO) — a symptom class, not a mechanism. |
| Detraining | **Version-Regression Tracking** | DIRECT | For each mastered task family F, store baseline pass rate. On every model/prompt/pipeline version change, re-run F's sentinel set. Decline = regression event attributed to the version change. | Frozen-weight disuse is a non-phenomenon: a stateless model is identical on day 1 and day 1000. This row measures *version changes*, not time. The physiology analogy is retained only as the reason the row exists. |
| Banister fitness-fatigue | **Removed** | — | Physiological dual-exponential decay does not apply. Replaced by State-Dependent Performance: success rate as a function of context-window usage and remaining token budget — both directly observable. | Measure actual resource exhaustion (truncation, OOM), not latent "fatigue." |
| Tokens / latency | **Operational Cost** | METRIC ONLY | Cost column on the task record. | Decoupled from difficulty by fiat. Short hard problems are low-cost; verbose easy ones are high-cost. |
| Readiness | **Configuration Integrity** | DIRECT | Binary checklist before any measured attempt: tools connected, schema loaded, credential valid, model version pinned. Plus a context layer (runner load, quota, provider health) recorded as *environment*, never scored as a grade. | If readiness fails, attempt status is ERROR, not FAILURE — prevents blaming infrastructure on capability. Mirrors canon's SENSE posture: bounded present-state observation, not a universal score. |
| Failure attribution | **Clean-Context Re-test Protocol** | DIRECT (protocol) | On failure: re-run the same task under verified conditions — cold context, working tools, standardized prompt. Fail again = intrinsic difficulty candidate. Pass = original failure was misconfiguration or interference. | Difficulty is the residual failure after controlling for noise. No difficulty label without this re-test. |

## Part 2: Curriculum/organization structure (analogy tier)

These rows organize *when* and *in what order* tasks are presented. None claim a measurable difficulty unit.

| Canon Concept | Agent Counterpart | Type | Use |
|---|---|---|---|
| Six phases (AA → hypertrophy → MxS → conversion → maintenance → peaking) | Task curriculum order | ANALOGY-ONLY | AA ≈ schema/tool familiarization before high-intensity evals; conversion ≈ re-expressing a capability under a new constraint family; peaking ≈ pre-eval context conditioning. The phase names carry no measurable claim. |
| — derived hypothesis | Ordering effect | INDIRECT | *Separately stated:* does curriculum order change held-out pass rates? Testable; the phase names above are not. |
| Biomotor abilities (periodized separately, then integrated) | Task-family taxonomy | DIRECT | Families: reasoning, retrieval, precision, synthesis, execution-under-constraint. Protocol: every task record carries one family label; capability claims must cite per-family sentinel results, not aggregates. |
| `integration`: sequential vs simultaneous | Task-mix scheduling | GOVERNANCE | Canon's field is prescriptive (a plan choice). Its measured consequence is the Interference row. Keep them distinct. |
| `conversion_target` (power / power_endurance / muscular_endurance) | Constraint-profile field on the task record | METRIC ONLY | Schema field, not a measure: the same family under precision-under-volume / precision-under-latency / precision-under-sustained-load. |
| Hierarchy (session / micro / macro / annual) | Eval-window containers | ANALOGY-ONLY | attempt → batch → curriculum phase → program epoch. No cumulative-adaptation claim inside a window. |
| Annual-plan rule (sport + calendar first) | Target-first eval design | DIRECT (methodology) | Define the held-out capability target *before* choosing task families. Forbids letting available benchmarks define "difficulty." |

## Part 3: Governance of the measuring program (non-mappings)

Canon rows adopted as **program guardrails**. They govern how difficulty claims are made; they are not themselves measures.

| Canon row | Adopted as |
|---|---|
| Decision loop `govern → observe → prepare → train → adapt → record → review` | Required lifecycle for every measured attempt. A difficulty claim on an attempt that skipped a phase is invalid evidence. |
| Authority levels (Fixed → External authority) | `authority_level` recorded on the task record — an oversight/routing attribute. **Not** a difficulty dimension; orthogonal to demand. Harder/novel tasks get higher review level by policy, which is a governance correlation, not a measurement. |
| Status semantics (Current/Legacy/Candidate/External/Unresolved) | Claim-labeling discipline for this document. Every row above is Candidate until its falsification evidence exists. |
| "Separate observation from interpretation" | `attempt_trace` (observation) and difficulty attribution (interpretation) are stored in separate fields. |
| Failure modes: automation theater, responsibility dumping, compliance scoring, hidden model authority, goal drift | Named failure modes of *this program*: automation theater = a mapping that renames without improving measurement; compliance scoring = readiness/context treated as agent grades; hidden model authority = Quilt verdicts becoming decisions without human ownership; goal drift = optimizing completion metrics while losing capability. |

## Part 4: Experiments

### E1 — In-context priming decay (DIRECT, runnable now)
Frozen-weight, stateless calls. For task family T: construct prompts containing k solved exemplars (k = 0, 1, 4, 16, 64), then a held-out T_new instance. Measure accuracy vs. k and exemplar position. This tests **in-context priming**, full stop — it is not a hypertrophy proxy and does not pretend to be. Cost: bounded; runs on the Groq/ci free-tier lanes.

### E2 — Persistent-memory accumulation (DIRECT, requires stateful runtime)
For runtimes with cross-session memory: measure held-out T_new performance before and after N logged attempts on family T, vs. a control family. If memory accumulation on T does not move T_new accuracy, "learning from repetition" is falsified for that memory design; if it moves it, the mechanism is the memory system, not the repetition.

### E3 — Interaction-depth predictive validity (INDIRECT validation)
Fleet task log: regress success rate on interaction depth, controlling for family, model, and context size. If depth does not predict failure, the Volume row is demoted to METRIC ONLY.

### E4 — Ordering/curriculum effect (INDIRECT)
Randomize two cohorts of equivalent agents through different family orderings; compare held-out scores. Tests whether the ANALOGY-ONLY curriculum structure has a measurable correlate worth promoting.

## What this document does not claim

- No physiological analogue survives scrutiny for frozen-weight stateless calls; every such row was removed, retyped, or confined to ANALOGY-ONLY.
- Model agreement across Quilt families is evidence of review coverage, not of truth.
- Nothing here is `current` canon. Bompa-layer v0 is unreviewed; this document inherits that status.
