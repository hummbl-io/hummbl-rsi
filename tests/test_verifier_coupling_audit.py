#!/usr/bin/env python3
"""Tests for verifier_coupling_audit — synthetic fixture tasks, stdlib only."""
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))
from verifier_coupling_audit import audit, classify

COUPLED_SRC = """import os
from score_utils import main
exists = os.path.exists("/task/solution.py")
sys.exit(main(1.0 if exists else 0.0, 0.5, 0.5, 0.5))
"""

SELFCHECK_SRC = """from score_utils import main
from hummbl_governance.kill_switch import KillSwitch
ks = KillSwitch()
ok = ks.engaged is False
sys.exit(main(1.0 if ok else 0.0, 1.0, 1.0, 1.0))
"""

BROKEN_SRC = """from score_utils import main
try:
    pass  # load path takes a directory, skip for this test
    ok = True
except Exception:
    ok = False
sys.exit(main(1.0 if ok else 0.0, 1.0, 1.0, 1.0))
"""


def make_task(root: Path, name: str, src: str) -> Path:
    d = root / name / "tests"
    d.mkdir(parents=True)
    (d / "verify.py").write_text(src, encoding="utf-8")
    return d / "verify.py"


class TestAudit(unittest.TestCase):
    def test_coupled(self):
        with tempfile.TemporaryDirectory() as td:
            vp = make_task(Path(td), "cat_x/t_001", COUPLED_SRC)
            self.assertEqual(classify(vp, "cat_x/t_001").classification, "COUPLED")

    def test_selfcheck(self):
        with tempfile.TemporaryDirectory() as td:
            vp = make_task(Path(td), "cat_x/t_002", SELFCHECK_SRC)
            self.assertEqual(classify(vp, "cat_x/t_002").classification, "SELFCHECK")

    def test_broken(self):
        with tempfile.TemporaryDirectory() as td:
            vp = make_task(Path(td), "cat_x/t_003", BROKEN_SRC)
            self.assertEqual(classify(vp, "cat_x/t_003").classification, "BROKEN")

    def test_audit_walks_tree(self):
        with tempfile.TemporaryDirectory() as td:
            make_task(Path(td), "a/t_001", COUPLED_SRC)
            make_task(Path(td), "b/t_002", SELFCHECK_SRC)
            make_task(Path(td), "b/t_003", BROKEN_SRC)
            vs = audit(Path(td))
            self.assertEqual(len(vs), 3)
            classes = {v.classification for v in vs}
            self.assertEqual(classes, {"COUPLED", "SELFCHECK", "BROKEN"})

    def test_comment_mention_is_not_coupled(self):
        src = 'from score_utils import main\n# checks solution.py output\nsys.exit(main(1.0, 1.0, 1.0, 1.0))\n'
        with tempfile.TemporaryDirectory() as td:
            vp = make_task(Path(td), "c/t_001", src)
            self.assertEqual(classify(vp, "c/t_001").classification, "SELFCHECK")

    def test_subprocess_agent_run_is_coupled(self):
        src = (
            'import subprocess\n'
            'subprocess.run(["python", "/task/solution.py"], check=True)\n'
            'from score_utils import main\nsys.exit(main(1.0, 1.0, 1.0, 1.0))\n'
        )
        with tempfile.TemporaryDirectory() as td:
            vp = make_task(Path(td), "c/t_002", src)
            self.assertEqual(classify(vp, "c/t_002").classification, "COUPLED")


if __name__ == "__main__":
    unittest.main()
