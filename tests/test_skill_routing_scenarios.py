"""Unit tests for the declarative cross-Skill routing matrix."""
from __future__ import annotations

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from validate_skill_routing_scenarios import load_scenarios, validate_scenarios


class SkillRoutingScenarioTests(unittest.TestCase):
    def test_matrix_is_consistent_with_catalogue(self) -> None:
        errors, scenario_count, skill_count = validate_scenarios()
        self.assertEqual(errors, [])
        self.assertGreaterEqual(scenario_count, 20)
        self.assertGreaterEqual(skill_count, 40)

    def test_scenario_ids_are_unique_and_primary_is_singular(self) -> None:
        rows, errors = load_scenarios()
        self.assertEqual(errors, [])
        ids = [row["id"] for row in rows]
        self.assertEqual(len(ids), len(set(ids)))
        self.assertTrue(all(len(row["primary"]) == 1 for row in rows))

    def test_selected_and_excluded_routes_do_not_conflict(self) -> None:
        rows, errors = load_scenarios()
        self.assertEqual(errors, [])
        for row in rows:
            selected = set(row["primary"]) | set(row["supporting"])
            self.assertFalse(selected & set(row["excluded"]), row["id"])

    def test_global_operating_protocol_overlay_is_documented(self) -> None:
        matrix = (ROOT / "docs/39-cross-skill-routing-scenario-matrix.md").read_text(encoding="utf-8")
        self.assertIn("agent-operating-protocol", matrix)

    def test_authority_boundary_is_explicit(self) -> None:
        rows, errors = load_scenarios()
        self.assertEqual(errors, [])
        self.assertTrue(all(str(row["guardrail"]).strip() for row in rows))


if __name__ == "__main__":
    unittest.main()
