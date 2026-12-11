import unittest

from foundations_labs import LABS, attention, grad, horizontal_response, patch, rank, ranking_scores, relu, weighted_value


class FoundationsCases(unittest.TestCase):
    def test_registry_contains_five_cases(self):
        self.assertEqual(set(LABS), {"grad", "relu", "patch", "attention", "rank"})

    def test_analytic_gradient_matches_central_difference(self):
        g = grad()
        self.assertAlmostEqual(g["analytic"], g["finite_difference"], places=7)
        self.assertEqual(g["parameters"]["0.5"], [0, 3, 3, 3, 3])
        self.assertGreater(abs(g["parameters"]["1.1"][-1] - 3), 3)

    def test_relu_xor_and_linear_ablation(self):
        data = relu()
        self.assertEqual([line["output"] for line in data], [0, 1, 1, 0])
        self.assertTrue(all(line["without_relu"] == 0 for line in data))

    def test_padding_can_create_an_edge(self):
        data = patch()
        self.assertEqual(data["valid"], [[0, 4]] * 3)
        self.assertEqual(data["padded"], [[0, 0, 4, -4]] * 3)
        self.assertEqual(data["reflected"], [[-4, 0]] * 3)
        with self.assertRaises(ValueError):
            horizontal_response([[1, 2], [3]])

    def test_stability_and_mask(self):
        results = attention()
        self.assertEqual(results["unmasked"], results["shifted"])
        self.assertAlmostEqual(sum(results["unmasked"]["weights"]), 1.0)
        self.assertEqual(results["masked"], {"weights": [0, 1], "output": 2})
        with self.assertRaisesRegex(ValueError, "All"):
            weighted_value([2, 0], [8, 2], [False, False])

    def test_candidate_recall_does_not_hide_missing_truth(self):
        data = rank()
        self.assertEqual(data["narrow"]["candidate_recall"], 0.5)
        self.assertEqual(data["wide"]["recall"], 1.0)
        self.assertAlmostEqual(data["wide"]["precision"], 2/3)
        self.assertEqual(data["wide"]["reciprocal_rank"], 0.5)
        with self.assertRaises(ValueError):
            ranking_scores("AB", "AA", "B", 2)
