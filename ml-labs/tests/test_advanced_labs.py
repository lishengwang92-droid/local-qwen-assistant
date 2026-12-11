import unittest

from advanced_labs import LABS, clock, energy, prob, roll, search, sql


class AdvancedCases(unittest.TestCase):
    def test_case_registry(self):
        self.assertEqual(set(LABS), {"sql", "clock", "prob", "roll", "energy", "search"})

    def test_join_preserves_total_and_unmatched(self):
        out = sql()
        self.assertEqual(out["unsafe_total_kwh"], 32)
        self.assertEqual(out["meter_total_kwh"], 26)
        self.assertEqual(out["unmatched_hours"], [12])

    def test_visible_snapshot_precedes_decision(self):
        out = clock()
        self.assertEqual(list(out["visible"].values()), [6])
        self.assertEqual(out["excluded"], 2)

    def test_brier_baseline(self):
        out = prob()
        self.assertAlmostEqual(out["brier"], 0.295)
        self.assertAlmostEqual(out["constant_brier"], 0.25)
        self.assertAlmostEqual(out["bins"]["high"]["observed"], 0.5)

    def test_rolling_validation_labels_do_not_cross_cutoff(self):
        out = roll()
        self.assertEqual(len(out["folds"]), 3)
        for row in out["folds"]:
            self.assertLessEqual(row["last_train_end_exclusive"], row["test_start"])
        self.assertAlmostEqual(out["mae"], (6+4+1)/3)

    def test_incomplete_power_hour_is_not_a_total(self):
        self.assertEqual(energy(), {"observed_kwh": 4.0, "coverage": 0.75,
                                   "hour_total_kwh": None, "missing_quarters": [2]})

    def test_evidence_absence_is_not_a_relevant_hit(self):
        out = search()
        self.assertTrue(out["queries"][2]["unanswerable"])
        self.assertEqual(out["queries"][2]["ranked"], [])
        self.assertIsNone(out["queries"][2]["recall_at_2"])
        self.assertEqual(out["mrr_answerable"], 1.0)
