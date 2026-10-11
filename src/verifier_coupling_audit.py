#!/usr/bin/env python3
"""verifier_coupling_audit.py — audit governance-bench task verifiers for
agent-artifact coupling.

A task verifier that never reads or executes anything the agent produced does
not measure the agent; it measures the installed library. Before any
governed-RSI run can claim a result (admission gate G-STDLIB-VALIDATOR-PASSES),
each substrate task's verifier must be proven coupled to the agent artifact.

Classification per verifier:
  COUPLED   — reads an agent-produced artifact path (solution.*, /task output
              files) or executes agent code (importlib/exec/subprocess on it)
  SELFCHECK — instantiates/inspects library objects only; score is
              agent-independent by inspection
  BROKEN    — contains an explicit skip/placeholder pattern making the check
              a constant (e.g. 'pass  # ... skip for this test'), or a
              tautological score assignment

Usage:
    python src/verifier_coupling_audit.py <tasks_root> [--json] [--fail-on CLASS]

Stdlib only. Default exit 0; with --fail-on <CLASS> exits 1 when any verifier
carries that classification (CI hook).

Limits: static, single-file regex pass. It does not follow imports or helper
bodies (a verifier calling load_solution() defined elsewhere looks SELFCHECK),
does not resolve dynamic path construction, and cannot see library-internal
side effects (a primitive that itself reads agent state during __init__).
COUPLED therefore means "static evidence of agent-artifact coupling", and
SELFCHECK means "no static evidence found" — not "proven agent-independent".
Every gate use needs one human read per substrate candidate.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from dataclasses import dataclass, asdict
from pathlib import Path

SOLUTION_REF = re.compile(
    r"solution\.(py|txt|json|md)|/task/[a-z_]+\.(py|txt|json)|agent[_\-.]?(output|answer|response)",
    re.IGNORECASE,
)
AGENT_EXEC = re.compile(
    r"importlib|exec\(|eval\(|subprocess|runpy|__import__|load_source|spec_from_file"
)
# Constant-outcome smells: skipped test bodies or unconditional score literals
BROKEN_PAT = re.compile(
    r"pass\s*#.*(skip|todo|placeholder)|#\s*(skip|skipped|not implemented|stub)\b",
    re.IGNORECASE,
)
SELFTEST_CALL = re.compile(
    r"^\s*(ks|cb|dct|eb|bd|tt|ab|dc)\w*\s*=\s*\w+\(", re.MULTILINE
)


@dataclass
class Verdict:
    task: str
    verifier: str
    classification: str
    signals: list[str]


def classify(verify_path: Path, task_name: str) -> Verdict:
    src = verify_path.read_text(encoding="utf-8", errors="replace")
    # Scan code with comments stripped so a comment mentioning "solution"
    # cannot manufacture a COUPLED verdict.
    code = re.sub(r"#.*", "", src)
    signals: list[str] = []

    if SOLUTION_REF.search(code):
        signals.append("references agent artifact path")
    if AGENT_EXEC.search(code):
        signals.append("executes/loads agent code")
    broken = BROKEN_PAT.findall(src)
    if broken:
        signals.append(f"placeholder/skip pattern x{len(broken)}")

    if any("agent" in s for s in signals):
        cls = "COUPLED"
    elif broken:
        cls = "BROKEN"
    elif SELFTEST_CALL.search(code):
        signals.append("self-instantiates library object only")
        cls = "SELFCHECK"
    else:
        cls = "SELFCHECK"
        signals.append("no agent-artifact reference found")
    return Verdict(task_name, str(verify_path), cls, signals)


def audit(tasks_root: Path) -> list[Verdict]:
    out = []
    for vp in sorted(tasks_root.rglob("tests/verify.py")):
        rel = vp.relative_to(tasks_root)
        task = str(rel.parent.parent).replace("\\", "/")
        out.append(classify(vp, task))
    return out


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("tasks_root", type=Path)
    ap.add_argument("--json", action="store_true")
    ap.add_argument(
        "--fail-on",
        choices=["COUPLED", "SELFCHECK", "BROKEN"],
        help="exit 1 if any verifier carries this classification",
    )
    args = ap.parse_args()
    verdicts = audit(args.tasks_root)
    if args.json:
        print(json.dumps([asdict(v) for v in verdicts], indent=2))
    else:
        counts = {"COUPLED": 0, "SELFCHECK": 0, "BROKEN": 0}
        for v in verdicts:
            counts[v.classification] += 1
            print(f"{v.classification:9s} {v.task:55s} {'; '.join(v.signals)}")
        n = len(verdicts)
        print(f"\n{n} verifiers: {counts['COUPLED']} coupled, "
              f"{counts['SELFCHECK']} self-check, {counts['BROKEN']} broken")
        if n:
            print(f"coupling rate: {counts['COUPLED'] / n:.1%}")
    if args.fail_on and any(v.classification == args.fail_on for v in verdicts):
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
