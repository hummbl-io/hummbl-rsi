"""Tests for task_attempt/v0.1 emitter + validator."""
import json
import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from task_record import AttemptRecord, validate  # noqa: E402


def base_fields(**over):
    f = dict(
        task={"id": "ks_001", "family": "kill_switch", "version": "941cd7f"},
        agent={"name": "devin", "runtime": "subagent_general",
               "model": "ci/deepseek-v4.1-flash"},
        scaffold={"prompt_sha": "a" * 8, "tools": [], "config_sha": "b" * 8},
        context={"tokens_used": 100, "window_pct": 0.01,
                 "prior_tasks_in_context": 0},
        environment={"host": "anvil", "provider_health": "ok"},
        readiness={"tools_connected": True, "schema_loaded": True,
                   "credential_valid": True, "model_pinned": True},
        trace={"tool_calls": 2, "decision_nodes": 3,
               "unique_structures": 1},
        attempt={"started": "2026-10-11T17:00:00Z",
                 "ended": "2026-10-11T17:00:05Z", "latency_ms": 5000,
                 "retry_of": None, "retry_n": 0},
        cost={"tokens_in": 400, "tokens_out": 120, "usd": 0.0001},
        outcome={"status": "success", "score": 1.0,
                 "failure_class": None},
        verifier={"coupling": "coupled", "version": "941cd7f",
                  "admissible": True},
    )
    f.update(over)
    return f


class TestAttemptRecord(unittest.TestCase):
    def test_round_trip(self):
        r = AttemptRecord(**base_fields())
        rec = json.loads(r.line())
        self.assertEqual(rec["schema"], "task_attempt/v0.1")
        self.assertEqual(validate(rec), [])

    def test_missing_required(self):
        f = base_fields()
        del f["outcome"]
        with self.assertRaises(ValueError):
            AttemptRecord(**f)

    def test_readiness_forces_error_status(self):
        f = base_fields(
            readiness={"tools_connected": False, "schema_loaded": True,
                       "credential_valid": True, "model_pinned": True},
            outcome={"status": "failure", "score": 0.0,
                     "failure_class": "x"},
        )
        with self.assertRaises(ValueError):
            AttemptRecord(**f)

    def test_difficulty_claim_requires_retest(self):
        f = base_fields(
            interpretation={"difficulty_class": "hard",
                            "attributed_to": "state_space"}
        )
        with self.assertRaises(ValueError):
            AttemptRecord(**f)

    def test_selfcheck_not_admissible(self):
        rec = base_fields()
        rec["verifier"] = {"coupling": "selfcheck", "version": None,
                           "admissible": True}
        rec["schema"] = "task_attempt/v0.1"
        errs = validate(rec)
        self.assertTrue(any("admissible" in e for e in errs))

    def test_append_jsonl(self):
        with tempfile.TemporaryDirectory() as d:
            p = os.path.join(d, "attempts.jsonl")
            AttemptRecord(**base_fields()).append(p)
            AttemptRecord(**base_fields()).append(p)
            lines = [json.loads(l) for l in open(p)]
            self.assertEqual(len(lines), 2)
            self.assertNotEqual(lines[0]["attempt_id"],
                                lines[1]["attempt_id"])


if __name__ == "__main__":
    unittest.main()
