import tempfile
import unittest
from datetime import date
from pathlib import Path

from daily_updater import inventory, refresh, ROOT, START, END


class TestUpdater(unittest.TestCase):
    def test_inventory_metadata(self):
        problems = inventory(ROOT)
        self.assertGreaterEqual(len(problems), 5)
        self.assertEqual(len({p[0] for p in problems}), len(problems))

    def test_idempotent_and_preserves_readme(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "solutions/arrays").mkdir(parents=True)
            (root / "logs").mkdir()
            (root / "solutions/arrays/p0001_two_sum.py").write_text(
                '"""1. Two Sum — Easy."""\n', encoding="utf-8")
            (root / "README.md").write_text(f"Intro\n{START}\nold\n{END}\nOutro\n", encoding="utf-8")
            (root / "logs/verification.md").write_text("# Log\n", encoding="utf-8")
            day = date(2026, 1, 1)
            refresh(root, day, 3)
            first = (root / "logs/verification.md").read_text(encoding="utf-8")
            refresh(root, day, 3)
            self.assertEqual(first, (root / "logs/verification.md").read_text(encoding="utf-8"))
            refresh(root, day, 4)
            self.assertEqual((root / "logs/verification.md").read_text(encoding="utf-8").count("| 2026-01-01 |"), 1)
            readme = (root / "README.md").read_text(encoding="utf-8")
            self.assertIn("Intro\n", readme)
            self.assertIn("\nOutro\n", readme)
            self.assertIn("| Arrays | 1 | 0 | 0 | 1 |", readme)
