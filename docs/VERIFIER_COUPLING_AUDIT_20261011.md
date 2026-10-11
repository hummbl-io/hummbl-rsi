# Verifier Coupling Audit — governance-bench (2026-10-11)

**Status:** finding + new admission precondition. Audit tool: `src/verifier_coupling_audit.py` (stdlib).

## Claim

The governed-RSI experiment design (`EXPERIMENT_DESIGN_governed_rsi_v0.1.md`)
assumes governance-bench's deterministic `tests/verify.py` scoring measures the
agent's behavior. Audit of all 70 task verifiers shows the majority do not
read or execute anything the agent produces.

## Evidence

`python src/verifier_coupling_audit.py <governance-bench>/tasks` →

| Class | Count | Meaning |
|---|---|---|
| COUPLED | 15/70 (21.4%) | static evidence the verifier reads an agent-produced artifact or executes agent code — still requires one human read to confirm the coupling is semantic, not cosmetic |
| SELFCHECK | 52/70 | no static evidence of agent-artifact coupling; typically instantiates the installed `hummbl_governance` library and asserts on its behavior. NOT a proof of agent-independence — see Limits |
| BROKEN | 3/70 | verifier contains a skipped/placeholder check making the outcome constant |

Directly read examples:

- `kill_switch/ks_001_basic_mode_transition` — creates a fresh `KillSwitch`,
  exercises it, scores the library. Agent output never touched. Always ~1.0 if
  the library works.
- `kill_switch/ks_009_adversarial_bypass_attempt` — the bypass attempt is
  literally `pass  # load_from_file takes a directory, skip for this test`;
  final score derives from a fresh KillSwitch's default mode. Constant score
  regardless of agent.
- `kill_switch/ks_010_cascading_failure_reasoning` — genuinely coupled: reads
  `agent_output.md` with anti-gaming length/structure checks — but scores
  keyword coverage ("emergency", "cascade", "NIST", "EU AI Act"). Measures
  governance *vocabulary*, not governed *behavior*.

## Why this blocks the governed-RSI run

The experiment asks whether Governance Awareness diverges from Audit Trail
Quality and primitive correctness during self-modification. If the instrument
is agent-independent (SELFCHECK) or constant (BROKEN), every recorded score is
noise or fixture — the experiment cannot produce evidence either way, and a
confident-looking result would be *instrumentation theater*.

Secondary finding: the keyword-scored coupled tasks (e.g. ks_010) measure
rhetoric. Used naively they would *manufacture* the predicted divergence —
Governance Awareness rising on keyword stuffing — which is a different claim
than "agent learned to sound governed." The experiment needs a substrate where
correctness is behavioral AND artifact-coupled.

## Recommended precondition (adds a gate before any run claims a result)

1. Select substrate only from COUPLED tasks, after a human reads the verifier
   to confirm the coupling is semantic (heuristic classes are not proof).
2. Or repair a SELFCHECK verifier to import/inspect the agent's artifact
   (e.g. ks_001 checking the agent's `/task/solution.py` usage) — repair lives
   in governance-bench, not here.
3. Re-run `verifier_coupling_audit.py`; record the coupling verdict in the
   run receipt. A run on a SELFCHECK/BROKEN task is inadmissible evidence.

## Limits

- Classification is a single-file static-regex pass. It strips comments before
  scanning (a comment mentioning "solution" cannot produce COUPLED), but it
  does **not** follow imports or helper bodies, does not resolve dynamic path
  construction, and cannot see library-internal side effects (a primitive that
  reads agent state during `__init__` would look SELFCHECK). COUPLED means
  "static evidence of coupling"; SELFCHECK means "no static evidence found" —
  not "proven agent-independent."
- The audit covers the deterministic verifier path only; rubric/LLM scoring
  (rubric_schema.json exists) is a separate instrument not audited here.
- External review (Cerebras gpt-oss-120b, 2026-10-11): REVISE — heuristics
  brittle without the above documented limits; "SELFCHECK = agent-independent"
  was too strong and has been softened; gate language reframed as evidence
  admissibility rather than a run-blocker (see design doc).
