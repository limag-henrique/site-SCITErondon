import tempfile
import unittest
from pathlib import Path

import pandas as pd

from analysis.regenerate_analysis import regenerate


ROOT = Path(__file__).parents[1]

PRESPECIFIED_OUTCOMES = [
    "septic",
    "sewer_network",
    "benefit_or_retirement",
    "social_transfer",
    "low_income",
    "unemployed",
    "cadunico",
    "difficult_access",
    "health_problem",
    "community_engagement",
    "manual_skill",
    "housing_risk",
    "domestic_violence",
    "waste_separation",
    "hypertension",
    "recycling",
    "artistic_skill",
    "water_network",
    "burning",
    "diabetes",
]


class AdjustedSensitivityTest(unittest.TestCase):
    def test_public_report_adjusts_all_prespecified_outcomes_as_one_family(self):
        source = ROOT / "analysis" / "public_analytic_data.csv"
        with tempfile.TemporaryDirectory() as temp_dir:
            report = regenerate(source, Path(temp_dir) / "results.json")

        results = report["studies"]["study_2"]["results"]
        self.assertEqual([row["outcome"] for row in results], PRESPECIFIED_OUTCOMES)
        self.assertEqual(len(results), 20)
        self.assertTrue(all("q" in row for row in results))

        authoritative = pd.read_csv(ROOT / "analysis" / "cluster_sensitivity.csv")
        for public_row, r_row in zip(results, authoritative.to_dict("records")):
            self.assertAlmostEqual(public_row["p"], r_row["t17_p"], delta=2e-6)
            self.assertAlmostEqual(public_row["q"], r_row["t17_q_bh"], delta=2e-6)

    def test_cluster_sensitivity_table_reports_both_twenty_test_bh_families(self):
        results = pd.read_csv(ROOT / "analysis" / "cluster_sensitivity.csv")

        self.assertEqual(results["outcome"].tolist(), PRESPECIFIED_OUTCOMES)
        self.assertEqual(len(results), 20)
        self.assertIn("t17_q_bh", results.columns)
        self.assertIn("satt_q_bh", results.columns)
        self.assertTrue(results["t17_q_bh"].between(0, 1).all())
        self.assertTrue(results["satt_q_bh"].between(0, 1).all())


if __name__ == "__main__":
    unittest.main()
