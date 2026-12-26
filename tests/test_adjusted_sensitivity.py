import tempfile
import unittest
from pathlib import Path

import pandas as pd

from analysis.regenerate_analysis import classify_interface, regenerate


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
    def test_dates_outside_the_observed_windows_are_not_assigned(self):
        self.assertEqual([classify_interface(f"2026-01-{day}") for day in (14,15,17,18,19,22,23)],
                         [None,"evento","evento",None,"porta_a_porta","porta_a_porta",None])

    def test_public_report_adjusts_all_prespecified_outcomes_as_one_family(self):
        source = ROOT / "analysis" / "public_analytic_data.csv"
        with tempfile.TemporaryDirectory() as temp_dir:
            report = regenerate(source, Path(temp_dir) / "results.json")

        comparisons = report["studies"]["study_1"]["comparisons"]
        shown = [tuple(round(row[k] * 100, 1) for k in ("difference", "ci_low", "ci_high"))
                 for row in comparisons if row["q"] < .05]
        self.assertEqual(shown, [(17.5, 9.1, 25.6), (-14.4, -22.6, -5.9),
                                 (14.0, 5.9, 22.0), (11.2, 3.2, 18.9), (10.9, 2.5, 19.3)])
        self.assertEqual(len(comparisons), 20)
        first = pd.read_csv(source).query("wave == 'janeiro_2026'")
        self.assertEqual((len(first), first.territory.count()), (557, 414))
        self.assertEqual(first.groupby("interface").territory.count().tolist(), [176, 238])
        meta = report["provenance"]
        self.assertEqual([meta[k] for k in ("public_records", "january_event_records",
                         "january_door_to_door_records", "july_records")], [640, 222, 335, 83])
        waves = report["studies"]["study_3"]
        self.assertEqual(len(waves["comparisons"]), 23)
        self.assertEqual(round(waves["pearson"], 3), .952)
        self.assertEqual(round(waves["spearman"], 3), .939)
        self.assertEqual(round(waves["mean_absolute_difference"] * 100, 2), 6.19)
        news = report["studies"]["study_4"]
        self.assertEqual([(news[k]["count"], news[k]["n"]) for k in ("january", "july")],
                         [(223, 555), (24, 83)])
        results = report["studies"]["study_2"]["results"]
        self.assertEqual([row["outcome"] for row in results], PRESPECIFIED_OUTCOMES)
        self.assertEqual(len(results), 20)
        self.assertTrue(all("q" in row for row in results))

        self.assertEqual(sum(r["converged"] for r in results), 9)
        self.assertEqual(sum(r["q"] < .05 for r in results), 0)
        supplement = pd.read_csv(ROOT / "research" / "A.csv")
        self.assertEqual(supplement.separation.eq("quasi").sum(), 11)
        self.assertEqual(round(supplement.cc_difference_pp.iloc[0], 1), 13.0)
        self.assertEqual(round(results[0]["standardized_pp"], 1), 15.2)
        self.assertEqual(supplement.adj_converged.tolist(), [r["converged"] for r in results])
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
