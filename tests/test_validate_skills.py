"""Unit tests for deterministic Skills validator helpers."""
from __future__ import annotations

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from validate_skills import duplicate_level_two_headings


class DuplicateHeadingTests(unittest.TestCase):
    def test_detects_repeated_headings(self) -> None:
        body = "## Quality gates\nFirst\n## Quality gates\nSecond\n"
        self.assertEqual(duplicate_level_two_headings(body), ["quality gates"])

    def test_normalizes_case_and_whitespace(self) -> None:
        body = "## Quality   Gates ##\nFirst\n## quality gates\nSecond\n"
        self.assertEqual(duplicate_level_two_headings(body), ["quality gates"])

    def test_ignores_unique_and_nested_headings(self) -> None:
        body = "## Workflow\n### Step details\n## Metrics\n"
        self.assertEqual(duplicate_level_two_headings(body), [])


if __name__ == "__main__":
    unittest.main()
