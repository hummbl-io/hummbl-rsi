#!/usr/bin/env python3
"""task_attempt/v0.1 emitter + validator.

Implements docs/architecture/TASK_RECORD_SCHEMA_v0.1.md: one JSON object
per measured attempt, appended to attempts.jsonl. Stdlib only.

Usage:
    from task_record import AttemptRecord
    rec = AttemptRecord(
        task={"id": "ks_001", "family": "kill_switch", "version": "…"},
        agent={"name": "devin", "runtime": "subagent_general",
               "model": "ci/deepseek-v4.1-flash"},
        scaffold={"prompt_sha": "…", "tools": [], "config_sha": "…"},
        context={"tokens_used": 0, "window_pct": 0.0,
                 "prior_tasks_in_context": 0},
        environment={"host": "anvil", "provider_health": "ok"},
        readiness={"tools_connected": True, "schema_loaded": True,
                   "credential_valid": True, "model_pinned": True},
        trace={"tool_calls": 0, "decision_nodes": 1,
               "unique_structures": 1},
        attempt={"started": "…Z", "ended": "…Z", "latency_ms": 0,
                 "retry_of": None, "retry_n": 0},
        cost={"tokens_in": 0, "tokens_out": 0, "usd": 0.0},
        outcome={"status": "failure", "score": 0.0,
                 "failure_class": "transposition"},
        verifier={"coupling": "coupled", "version": "…",
                  "admissible": True},
    )
    rec.append("attempts.jsonl")

    # validate an existing log:
    python src/task_record.py --validate attempts.jsonl
"""
from __future__ import annotations

import json
import sys
import uuid
from datetime import datetime, timezone

SCHEMA = "task_attempt/v0.1"
_REQUIRED = (
    "task", "agent", "scaffold", "context", "environment",
    "readiness", "trace", "attempt", "cost", "outcome",
)
_STATUSES = ("success", "failure", "error")
_READINESS_KEYS = (
    "tools_connected", "schema_loaded", "credential_valid", "model_pinned",
)


class AttemptRecord:
    """Builds and validates one task_attempt/v0.1 record."""

    def __init__(self, *, supersedes=None, authority_level=None,
                 verifier=None, artifact=None, interpretation=None, **fields):
        rec = {"schema": SCHEMA, "attempt_id": uuid.uuid4().hex[:24],
               "supersedes": supersedes}
        for k in _REQUIRED:
            if k not in fields:
                raise ValueError(f"missing required field: {k}")
        rec.update({k: fields[k] for k in _REQUIRED})
        for k, v in (
            ("authority_level", authority_level),
            ("verifier", verifier or {"coupling": "unaudited",
                                      "version": None,
                                      "admissible": False}),
            ("artifact", artifact),
            ("interpretation", interpretation),
        ):
            if v is not None:
                rec[k] = v
        errors = validate(rec)
        if errors:
            raise ValueError("record failed validation: " + "; ".join(errors))
        self.record = rec

    def line(self) -> str:
        return json.dumps(self.record, separators=(",", ":"))

    def append(self, path: str) -> None:
        with open(path, "a", encoding="utf-8") as f:
            f.write(self.line() + "\n")


def validate(rec: dict) -> list[str]:
    """Semantic checks beyond key presence. Returns a list of problems."""
    errs: list[str] = []
    if rec.get("schema") != SCHEMA:
        errs.append(f"schema != {SCHEMA}")
    status = rec.get("outcome", {}).get("status")
    if status not in _STATUSES:
        errs.append(f"outcome.status not in {_STATUSES}")
    readiness = rec.get("readiness", {})
    if any(not readiness.get(k) for k in _READINESS_KEYS):
        if status != "error":
            errs.append("readiness failed but status != 'error' "
                        "(infrastructure must not score as capability)")
    interp = rec.get("interpretation") or {}
    if interp.get("difficulty_class") and not interp.get("clean_retest_id"):
        errs.append("difficulty claim without clean_retest_id "
                    "(violates Clean-Context Re-test Protocol)")
    ver = rec.get("verifier", {})
    if ver.get("coupling") in ("selfcheck", "broken") and ver.get("admissible"):
        errs.append("selfcheck/broken verifier marked admissible")
    return errs


def _validate_file(path: str) -> int:
    n = bad = 0
    for i, line in enumerate(open(path, encoding="utf-8"), 1):
        line = line.strip()
        if not line:
            continue
        n += 1
        try:
            rec = json.loads(line)
        except json.JSONDecodeError as e:
            print(f"line {i}: JSON error {e}")
            bad += 1
            continue
        errs = validate(rec)
        for e in errs:
            print(f"line {i}: {e}")
            bad += bool(errs)
    print(f"{n} records, {bad} with problems")
    return 1 if bad else 0


if __name__ == "__main__":
    if len(sys.argv) == 3 and sys.argv[1] == "--validate":
        sys.exit(_validate_file(sys.argv[2]))
    print(__doc__)
    sys.exit(0)
