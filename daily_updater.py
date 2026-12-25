"""Refresh objective repository stats and record a successful automated test run."""
from __future__ import annotations

import ast
import hashlib
import re
import unittest
from collections import Counter
from datetime import datetime, timezone, timedelta, date
from pathlib import Path

ROOT = Path(__file__).resolve().parent
IST = timezone(timedelta(hours=5, minutes=30))
START = "<!-- PROGRESS:START -->"
END = "<!-- PROGRESS:END -->"
TOPICS = {
    "arrays": "Arrays", "sliding_window": "Sliding Window",
    "intervals": "Intervals", "dynamic_programming": "Dynamic Programming",
    "two_pointers": "Two Pointers", "graphs": "Graphs", "trees": "Trees",
    "binary_search": "Binary Search", "backtracking": "Backtracking",
    "linked_lists": "Linked Lists", "heaps": "Heaps", "stacks": "Stacks",
}
PATTERN = re.compile(r"^(\d+)\. (.+) — (Easy|Medium|Hard)\.?$")


def inventory(root: Path) -> list[tuple[int, str, str, str, Path]]:
    problems = []
    seen = set()
    for path in sorted((root / "solutions").glob("*/*.py")):
        if path.name == "__init__.py":
            continue
        header = (ast.get_docstring(ast.parse(path.read_text(encoding="utf-8"))) or "").splitlines()
        match = PATTERN.fullmatch(header[0]) if header else None
        if not match:
            raise ValueError(f"Invalid solution docstring: {path}")
        number, title, difficulty = match.groups()
        number = int(number)
        if number in seen:
            raise ValueError(f"Duplicate problem number: {number}")
        seen.add(number)
        if path.parent.name not in TOPICS:
            raise ValueError(f"Unknown topic: {path.parent.name}")
        problems.append((number, title, difficulty, path.parent.name, path))
    return sorted(problems)


def render_progress(problems: list[tuple[int, str, str, str, Path]]) -> str:
    counts = Counter((topic, difficulty) for _, _, difficulty, topic, _ in problems)
    rows = ["| Topic | Easy | Medium | Hard | Total |",
            "| :-- | --: | --: | --: | --: |"]
    for topic, title in TOPICS.items():
        easy, medium, hard = (counts[(topic, d)] for d in ("Easy", "Medium", "Hard"))
        rows.append(f"| {title} | {easy} | {medium} | {hard} | {easy+medium+hard} |")
    totals = [sum(n for (topic, level), n in counts.items() if level == d)
              for d in ("Easy", "Medium", "Hard")]
    rows.append(f"| **Total** | {totals[0]} | {totals[1]} | {totals[2]} | **{len(problems)}** |")
    return "\n".join(rows)


def refresh(root: Path, day: date, tests_run: int) -> None:
    """Only one verification entry per date, updating it if the snapshot changes."""
    problems = inventory(root)
    readme = root / "README.md"
    original = readme.read_text(encoding="utf-8")
    if original.count(START) != 1 or original.count(END) != 1:
        raise ValueError("README progress markers missing or duplicated")
    before, remainder = original.split(START)
    _, after = remainder.split(END)
    updated = before + START + "\n" + render_progress(problems) + "\n" + END + after
    if original != updated:
        readme.write_text(updated, encoding="utf-8", newline="\n")

    digest = hashlib.sha256()
    for _, _, _, _, path in problems:
        digest.update(path.relative_to(root).as_posix().encode())
        digest.update(b"\0")
        digest.update(path.read_bytes())
    logfile = root / "logs" / "verification.md"
    log = logfile.read_text(encoding="utf-8")
    # This is a bot verification record, never a claim of human study.
    record = f"| {day.isoformat()} | {len(problems)} | {tests_run} | PASS | `{digest.hexdigest()[:12]}` |"
    prefix = f"| {day.isoformat()} |"
    lines = [line for line in log.splitlines() if not line.startswith(prefix)]
    lines.append(record)
    new_log = "\n".join(lines) + "\n"
    if new_log != log:
        logfile.write_text(new_log, encoding="utf-8", newline="\n")


def main() -> int:
    suite = unittest.defaultTestLoader.discover(str(ROOT / "tests"), top_level_dir=str(ROOT))
    result = unittest.TextTestRunner(verbosity=2).run(suite)
    if not result.wasSuccessful() or result.testsRun == 0:
        return 1
    refresh(ROOT, datetime.now(IST).date(), result.testsRun)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
