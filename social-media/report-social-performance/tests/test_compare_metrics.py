import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from compare_metrics import compare_metrics


class ComparisonTests(unittest.TestCase):
    def test_window_totals_exclude_lifetime_and_rate_change_uses_points(self):
        result = compare_metrics({
            "totals": {"likes": 15, "engagementRate": 3.4},
            "previousTotals": {"likes": 10, "engagementRate": 2.1},
            "topPosts": [{"metrics": {"likes": 9000}}],
        })
        likes, rate = result["metrics"]
        self.assertEqual((likes["change"], likes["relativeChangePercent"]), (5, 50))
        self.assertEqual((rate["change"], rate["changeUnit"]), (1.3, "percentage points"))
        self.assertNotIn("relativeChangePercent", rate)

    def test_zero_baseline_and_missing_data(self):
        result = compare_metrics({"totals": {"likes": 7}, "previousTotals": {"likes": 0, "views": 2}})
        views, likes = result["metrics"]
        self.assertIsNone(views["current"])
        self.assertIsNone(views["change"])
        self.assertEqual(likes["change"], 7)
        self.assertIsNone(likes["relativeChangePercent"])
        self.assertIsNone(result["dataAsOf"])

    def test_error_response_is_not_an_empty_report(self):
        with self.assertRaises(ValueError):
            compare_metrics({"error": "not authorized"})
