"""Tiny deterministic core checks, separate from scientific trajectories."""

import itertools
import math
import unittest

import numpy as np
from numpy.polynomial.hermite_e import hermegauss

from CIRCLE_STEIN_CORE import NumericalGate, ProducerQR, solve, weighted_inner


def gaussian_product(orders):
    rules = [hermegauss(order) for order in orders]
    indices = np.asarray(list(itertools.product(*(range(order) for order in orders))))
    nodes = np.column_stack([rule[0][indices[:, j]] for j, rule in enumerate(rules)])
    weights = np.prod(np.column_stack([rule[1][indices[:, j]] / math.sqrt(2 * math.pi)
                                       for j, rule in enumerate(rules)]), axis=1)
    return nodes, weights


class CoreChecks(unittest.TestCase):
    def test_weighted_qr_exact_alias_and_zero(self):
        values = np.array([[1., 1.], [1., -1.], [-1., 1.], [-1., -1.]])
        weights = np.array([.1, .2, .3, .4])
        qr = ProducerQR(weights, 4, "test")
        factor, _ = qr.append(values)
        np.testing.assert_allclose(factor.T @ factor, weighted_inner(values, values, weights), atol=1e-14)
        np.testing.assert_allclose(qr.evaluate(factor), values, atol=1e-14)
        duplicate, info = qr.append(values[:, :1], aliases=[0])
        self.assertEqual(info["added_rank"], 0)
        np.testing.assert_array_equal(duplicate[:, 0], factor[:, 0])
        zero, info = qr.append(np.zeros((4, 1)))
        self.assertEqual(info["added_rank"], 0)
        np.testing.assert_array_equal(zero, 0.)

    def test_small_positive_innovation_is_not_removed(self):
        weights = np.full(4, .25)
        first = np.array([[1.], [1.], [1.], [1.]])
        qr = ProducerQR(weights, 3, "test")
        qr.append(first)
        new = first[:, 0] + 1e-8 * np.array([1., -1., 1., -1.])
        _, info = qr.append(new[:, None])
        self.assertEqual(info["added_rank"], 1)
        self.assertGreater(info["columns"][0]["innovation_norm"], 0.)
        unresolved = first[:, 0] + 1e-15 * np.array([1., 1., -1., -1.])
        with self.assertRaisesRegex(NumericalGate, "unresolved_positive_innovation"):
            qr.append(unresolved[:, None])

    def test_exact_first_euler_geometry_and_callbacks(self):
        lower_nodes, lower_weights = gaussian_product([4, 4, 2, 2, 2])
        upper_nodes, upper_weights = gaussian_product([4, 4, 4])
        angles, labels, h = [0., 2., 4.2], np.array([1., -1., 1.]), .1
        events = []
        result = solve(angles, labels, h, 1, lower_nodes, lower_weights,
                       upper_nodes, upper_weights,
                       callback=lambda event, _: events.append((event["kind"], event["step"])))
        self.assertIsNone(result["failure"])
        self.assertEqual(result["completed_steps"], 1)
        self.assertEqual(events, [("prediction", 0), ("step", 0),
                                  ("prediction", 1), ("step", 1)])
        C = np.cos(np.subtract.outer(angles, angles))
        S = (1 + 2 * C * C) / 3
        tau = 2 * h / 3
        expected_prediction = tau / 3 * (labels.sum() + 2 * (S * S) @ labels)
        np.testing.assert_allclose(result["predictions"][1], expected_prediction, atol=2e-15)
        np.testing.assert_array_equal(result["source_grams"]["reverse"][:3], 0.)
        np.testing.assert_allclose(result["source_grams"]["forward"][:3],
                                   result["source_grams"]["forward"][3:6], atol=2e-15)
        state = result["state"]
        lower, upper = state["lower"], state["upper"]
        np.testing.assert_array_equal(lower.field("H1", 0), lower.field("H1", 1))
        np.testing.assert_array_equal(upper.field("Z2", 0), upper.field("Z2", 1))
        np.testing.assert_array_equal(lower.field("D1", 0), 0.)
        np.testing.assert_array_equal(upper.field("D2", 0), 0.)
        # Gaussian Stein identity at time one, using exact low-degree quadrature.
        alpha = (2 * tau / 3) * (np.eye(3) * labels.sum() + 2 * S * labels[None, :])
        factor = result["source_factors"]["reverse"]["factor"][3:6]
        T1 = lower_nodes[:, 2:2+factor.shape[1]] @ factor.T
        expected_B1 = T1 + lower.field("H1", 1) @ alpha.T
        np.testing.assert_allclose(lower.field("B", 1), expected_B1, atol=2e-15)
        self.assertEqual(result["geometry"]["lower"]["gram"].shape, (25, 25))
        self.assertEqual(result["geometry"]["upper"]["gram"].shape, (21, 21))
        for orientation in ("forward", "reverse"):
            factor = result["source_factors"][orientation]["factor"]
            np.testing.assert_allclose(factor @ factor.T, result["source_grams"][orientation], atol=2e-15)
        for population, history, weights in (("lower", lower, lower_weights),
                                             ("upper", upper, upper_weights)):
            values = history.values[:, :history.count]
            np.testing.assert_allclose(result["geometry"][population]["gram"],
                                       weighted_inner(values, values, weights), atol=2e-15)

    def test_second_step_uses_both_stein_and_learned_terms(self):
        # Fixed bounded deterministic rules test algebra and time indices only.
        # These intentionally are not an accuracy claim for Gaussian integrals.
        row = np.arange(1, 97)[:, None]
        lower_nodes = np.sin(row * np.arange(1, 9)[None, :] * math.sqrt(2))
        upper_nodes = np.cos(row * np.arange(1, 7)[None, :] * math.sqrt(3))
        weights = np.full(len(row), 1 / len(row))
        result = solve([0., 2., 4.2], [1., -1., 1.], .1, 2,
                       lower_nodes, weights, upper_nodes, weights)
        self.assertIsNone(result["failure"])
        state = result["state"]
        lower, upper = state["lower"], state["upper"]
        tau = result["tau"]
        residual1 = state["residuals"][1]
        factor_H2 = state["forward_factors"][2]
        forward_rank = factor_H2.shape[0]
        reverse_rank1 = state["reverse_factors"][1].shape[0]
        QD1 = state["reverse"].Q[:, :reverse_rank1]
        stein_H = weighted_inner(lower_nodes[:, 2:2+reverse_rank1], lower.field("H1", 2), weights)
        learned_H = -tau * upper.field("D2", 1) @ (
            residual1[:, None] * weighted_inner(lower.field("H1", 1), lower.field("H1", 2), weights))
        expected_Z2 = upper_nodes[:, :forward_rank] @ factor_H2
        expected_Z2 += (QD1 @ stein_H) / np.sqrt(weights)[:, None] + learned_H
        np.testing.assert_allclose(upper.field("Z2", 2), expected_Z2, atol=2e-15)
        factor_D2 = state["reverse_factors"][2]
        stein_D = weighted_inner(upper_nodes[:, :forward_rank], upper.field("D2", 2), weights)
        learned_D = -tau * lower.field("H1", 1) @ (
            residual1[:, None] * weighted_inner(upper.field("D2", 1), upper.field("D2", 2), weights))
        expected_B2 = lower_nodes[:, 2:2+len(factor_D2)] @ factor_D2
        expected_B2 += state["forward"].evaluate(stein_D) + learned_D
        np.testing.assert_allclose(lower.field("B", 2), expected_B2, atol=2e-15)
        C = np.cos(np.subtract.outer([0., 2., 4.2], [0., 2., 4.2]))
        expected_Z1 = lower.field("Z1", 1) - tau * (lower.field("D1", 1) * residual1) @ C
        np.testing.assert_allclose(lower.field("Z1", 2), expected_Z1, atol=2e-15)

    def test_weights_are_not_normalized_and_bad_weights_rejected(self):
        lower_nodes, lower_weights = gaussian_product([3, 3])
        upper_nodes, upper_weights = gaussian_product([2, 2, 2])
        result = solve([0., 2., 4.2], [1., -1., 1.], .1, 0,
                       lower_nodes, 2 * lower_weights, upper_nodes, 3 * upper_weights)
        self.assertIsNone(result["failure"])
        self.assertAlmostEqual(result["geometry"]["lower"]["gram"][0, 0], 2.)
        self.assertAlmostEqual(result["geometry"]["upper"]["gram"][0, 0], 3.)
        lower_weights[0] = 0
        with self.assertRaisesRegex(ValueError, "strictly positive"):
            solve([0., 2., 4.2], [1., -1., 1.], .1, 0,
                  lower_nodes, lower_weights, upper_nodes, upper_weights)


if __name__ == "__main__":
    unittest.main()
