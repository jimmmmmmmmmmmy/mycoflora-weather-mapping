from __future__ import annotations

import sys
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from public_release_validate import validate_public_inputs  # noqa: E402


class PublicReleaseTests(unittest.TestCase):
    def test_public_input_contract_matches_documented_sensitivity_counts(self) -> None:
        report = validate_public_inputs(ROOT, check_checksums=True)
        self.assertEqual(
            report["selected_effect_counts"]["prom_2004_excluded_overlap"],
            {"retained": 18, "lost": 5, "new": 2},
        )
        self.assertEqual(len(report["site_year_q_crossings"]), 2)
