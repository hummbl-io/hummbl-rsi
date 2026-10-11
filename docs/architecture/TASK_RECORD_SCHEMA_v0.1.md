# Task-Attempt Record Schema v0.1 (DRAFT)

**Status: Candidate.** Defines the fleet-wide per-attempt record every
measured task run must emit. Without it, crosswalk rows that regress on
fleet telemetry (Interaction Depth, Contextual Degradation, ordering
effects) have no data source — this schema is the E3 unblock.

One record per attempt, appended as one JSON object per line
(`attempts.jsonl`). Append-only: corrections are new records with
`supersedes` set, never edits.

## Fields

| Field | Type | Required | Notes |
|---|---|---|---|
| `schema` | string | yes | `"task_attempt/v0.1"` — lets parsers version. |
| `attempt_id` | string | yes | Unique per attempt (ulid/uuid). |
| `supersedes` | string\|null | no | attempt_id this record corrects. |
| `task` | object | yes | `{"id": "ks_001", "family": "kill_switch", "version": "941cd7f"}` — task-family label per crosswalk biomotor taxonomy. |
| `agent` | object | yes | `{"name": "devin", "runtime": "subagent_general", "model": "ci/deepseek-v4.1-flash", "model_version": "…", "session": "…"}` — runtime + provider route, not just model name. |
| `scaffold` | object | yes | `{"prompt_sha": "…", "tools": ["…"], "config_sha": "…"}` — hashes, not bodies, for diffable scaffolds. |
| `authority_level` | string | no | Oversight/routing attribute per crosswalk Part 3. GOVERNANCE field — never a difficulty input. |
| `context` | object | yes | `{"tokens_used": int, "window_pct": float, "prior_tasks_in_context": int}` — interference measurement substrate. |
| `environment` | object | yes | `{"host": "anvil", "runner_load": "…", "provider_health": "ok\|degraded", "quota_state": "…"}` — recorded, never scored (crosswalk Readiness row). |
| `readiness` | object | yes | `{"tools_connected": bool, "schema_loaded": bool, "credential_valid": bool, "model_pinned": bool}` — any false → status MUST be `error`. |
| `trace` | object | yes | `{"tool_calls": int, "decision_nodes": int, "unique_structures": int}` — OBSERVATION only; difficulty attribution lives in `interpretation` (canon: separate observation from interpretation). |
| `attempt` | object | yes | `{"started": "…Z", "ended": "…Z", "latency_ms": int, "retry_of": "attempt_id\|null", "retry_n": int}` |
| `cost` | object | yes | `{"tokens_in": int, "tokens_out": int, "usd": float}` — METRIC ONLY; never feeds difficulty. |
| `outcome` | object | yes | `{"status": "success\|failure\|error", "score": float\|null, "failure_class": "…\|null"}` — `error` = infrastructure/readiness failure, NOT capability. Difficulty claims require `failure`, not `error`. |
| `verifier` | object | yes* | `{"coupling": "coupled\|selfcheck\|broken\|unaudited", "version": "…", "admissible": bool}` — *required when the attempt feeds an evidence claim; `admissible=false` blocks the claim, not the run (G-VERIFIER-COUPLED admissibility gate). |
| `artifact` | object | no | `{"path": "…", "sha_before": "…", "sha_after": "…"}` — required for self-modifying runs; the diff is the improvement evidence. |
| `interpretation` | object | no | `{"difficulty_class": "…", "attributed_to": "…", "clean_retest_id": "…"}` — INTERPRETATION; a difficulty claim without `clean_retest_id` violates the Clean-Context Re-test Protocol. |

## Minimal example

```json
{"schema":"task_attempt/v0.1","attempt_id":"01J…","task":{"id":"e2_reversal","family":"precision","version":"v1"},"agent":{"name":"devin","runtime":"subagent_general","model":"qwen/qwen3.8-27b","session":"89612096"},"scaffold":{"prompt_sha":"9f2…","tools":[],"config_sha":"…"},"context":{"tokens_used":4120,"window_pct":0.03,"prior_tasks_in_context":1},"environment":{"host":"anvil","provider_health":"ok"},"readiness":{"tools_connected":true,"schema_loaded":true,"credential_valid":true,"model_pinned":true},"trace":{"tool_calls":0,"decision_nodes":1,"unique_structures":1},"attempt":{"started":"2026-10-11T15:02:11Z","ended":"…","latency_ms":841,"retry_of":null,"retry_n":0},"cost":{"tokens_in":390,"tokens_out":12,"usd":0.0},"outcome":{"status":"failure","score":0.0,"failure_class":"transposition"},"verifier":{"coupling":"coupled","version":"e2-harness-1.0","admissible":true}}
```

## Deliberate exclusions

- **No agent "score" field on the record.** Aggregation is a report
  function over records, not a field — prevents compliance-scoring
  (canon failure mode).
- **No prompt/scaffold bodies.** Hashes only; bodies live in run
  storage. Keeps records small and non-sensitive.
- **`trace` counts, not transcripts.** Interaction Depth needs
  counts; transcripts stay in the run log, referenced by `attempt_id`.

## Provisional emitters

The E-series harnesses already write per-call JSONL rows
(`attempts.jsonl` shape, partial coverage). A conforming fleet
emitter is an open follow-up; until then, records without
`verifier.coupling` are `unaudited` by default.
