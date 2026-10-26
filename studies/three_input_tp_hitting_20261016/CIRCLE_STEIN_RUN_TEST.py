"""Tiny deterministic validation-gate and cubature tests; no trajectories.

The comparison fixtures are manufactured arrays for testing coverage logic.
They are not reference solutions or scientific population-trajectory data.
Run with OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 for a small fixed CPU budget.
"""

import copy
import unittest

import numpy as np

from CIRCLE_STEIN_CALIBRATE import CalibrationError, _self_test, calibrate
from CIRCLE_STEIN_RULES import design, tensor_rule
from CIRCLE_STEIN_RUN import compare


def reference_fixture():
    return {"predictions": np.ones((3, 3)), "geometry_steps": 2,
            "lower_gram": np.eye(37), "upper_gram": np.eye(31),
            "forward_source_gram": np.eye(9), "reverse_source_gram": np.eye(9),
            "forward_source_upper_cross": np.full((9, 31), .001),
            "reverse_source_lower_cross": np.full((9, 37), .002)}


def result_fixture(reference, through, requested=2):
    lower_size, upper_size, source_size = 1+12*(through+1), 1+10*(through+1), 3*(through+1)
    return {"predictions": reference["predictions"][:through+1].copy(),
            "steps_requested": requested, "completed_steps": through, "failure": None,
            "geometry": {
                "lower": {"gram": reference["lower_gram"][:lower_size, :lower_size].copy()},
                "upper": {"gram": reference["upper_gram"][:upper_size, :upper_size].copy()}},
            "source_grams": {
                "forward": reference["forward_source_gram"][:source_size, :source_size].copy(),
                "reverse": reference["reverse_source_gram"][:source_size, :source_size].copy()},
            "source_cross": {
                "forward": {"source_response": reference["forward_source_upper_cross"][:source_size, :upper_size].copy()},
                "reverse": {"source_response": reference["reverse_source_lower_cross"][:source_size, :lower_size].copy()}}}


class ComparisonChecks(unittest.TestCase):
    def setUp(self):
        self.reference = reference_fixture()

    def test_complete_requested_coverage_passes(self):
        checks = compare(self.reference, result_fixture(self.reference, 2))
        self.assertTrue(checks["all_checked_entries_pass"])
        self.assertTrue(checks["reference_coverage_complete"])
        self.assertTrue(checks["reference_validation_pass"])

    def test_unintentionally_truncated_prefix_does_not_validate(self):
        checks = compare(self.reference, result_fixture(self.reference, 1))
        self.assertTrue(checks["all_checked_entries_pass"])
        self.assertFalse(checks["reference_coverage_complete"])
        self.assertFalse(checks["requested_horizon_completed"])
        self.assertFalse(checks["reference_validation_pass"])

    def test_intentionally_requested_prefix_can_validate(self):
        checks = compare(self.reference, result_fixture(self.reference, 1, requested=1))
        self.assertTrue(checks["reference_validation_pass"])
        self.assertEqual(checks["prediction"]["required_through_step"], 1)
        self.assertEqual(checks["prediction"]["reference_through_step"], 2)

    def test_empty_result_is_safe_and_does_not_validate(self):
        checks = compare(self.reference, {"predictions": [], "geometry": {}, "source_grams": {},
                                          "steps_requested": 2, "completed_steps": -1})
        self.assertFalse(checks["all_checked_entries_pass"])
        self.assertFalse(checks["reference_validation_pass"])
        self.assertIsNone(checks["prediction"]["max_absolute_error"])
        self.assertIsNone(checks["lower_physical"]["max_normalized_error"])
        self.assertIsNone(checks["forward_source"]["max_normalized_error"])
        self.assertFalse(checks["forward_source_upper_cross"]["available"])

    def test_numerical_and_output_failures_block_validation(self):
        for key in ("failure", "output_failure"):
            with self.subTest(key=key):
                result = result_fixture(self.reference, 2)
                result[key] = {"message": "manufactured diagnostic failure"}
                checks = compare(self.reference, result)
                self.assertTrue(checks["all_checked_entries_pass"])
                self.assertFalse(checks["numerical_failure_absent"])
                self.assertFalse(checks["reference_validation_pass"])

    def test_missing_cross_is_explicitly_unavailable(self):
        missing_reference = copy.deepcopy(self.reference)
        del missing_reference["forward_source_upper_cross"]
        checks = compare(missing_reference, result_fixture(self.reference, 2))
        self.assertFalse(checks["forward_source_upper_cross"]["reference_available"])
        self.assertFalse(checks["reference_validation_pass"])
        missing_result = result_fixture(self.reference, 2)
        del missing_result["source_cross"]["reverse"]
        checks = compare(self.reference, missing_result)
        self.assertFalse(checks["reverse_source_lower_cross"]["computed_available"])
        self.assertFalse(checks["reference_validation_pass"])

    def test_cross_source_and_physical_horizons_are_independent(self):
        shorter = copy.deepcopy(self.reference)
        shorter["geometry_steps"] = 1
        shorter["lower_gram"] = self.reference["lower_gram"][:25, :25]
        shorter["upper_gram"] = self.reference["upper_gram"][:21, :21]
        shorter["forward_source_upper_cross"] = self.reference["forward_source_upper_cross"][:, :21]
        shorter["reverse_source_lower_cross"] = self.reference["reverse_source_lower_cross"][:, :25]
        checks = compare(shorter, result_fixture(self.reference, 2))
        self.assertTrue(checks["reference_validation_pass"])
        cross = checks["forward_source_upper_cross"]
        self.assertEqual(cross["required_source_through_step"], 2)
        self.assertEqual(cross["required_physical_through_step"], 1)
        # Missing columns in a supplied cross cannot redefine its required scope.
        shorter["forward_source_upper_cross"] = shorter["forward_source_upper_cross"][:, :20]
        checks = compare(shorter, result_fixture(self.reference, 2))
        self.assertTrue(checks["forward_source_upper_cross"]["pass"])
        self.assertFalse(checks["forward_source_upper_cross"]["coverage_pass"])
        self.assertFalse(checks["reference_validation_pass"])

    def test_invalid_values_and_cross_error_do_not_pass(self):
        invalid = result_fixture(self.reference, 2)
        invalid["predictions"][1, 0] = np.nan
        self.assertFalse(compare(self.reference, invalid)["reference_validation_pass"])
        invalid = result_fixture(self.reference, 2)
        invalid["source_cross"]["forward"]["source_response"][0, 0] += 1.
        checks = compare(self.reference, invalid)
        self.assertFalse(checks["forward_source_upper_cross"]["pass"])
        self.assertFalse(checks["reference_validation_pass"])


class CubatureChecks(unittest.TestCase):
    def test_normalized_hermite_positive_calibration(self):
        checks = _self_test()
        self.assertEqual([item["anchor_count"] for item in checks], [15, 84])
        self.assertLess(max(item["moment_error"] for item in checks), 1e-12)

    def test_bad_calibration_weights_are_rejected(self):
        nodes, weights = tensor_rule([3, 3])
        weights[0] = 0.
        with self.assertRaisesRegex(ValueError, "strictly positive"):
            calibrate(nodes, weights, (0, 1), 2)
        with self.assertRaisesRegex(CalibrationError, "nonpositive_weights"):
            calibrate(np.array([[1.], [2.], [3.]]), np.full(3, 1/3), (0,), 1)

    def test_root_tensor_rule_mean_covariance_and_positive_weights(self):
        for root_dimension in (2, 3):
            with self.subTest(root_dimension=root_dimension):
                dimension = root_dimension + 2
                nodes, weights, metadata = design(8, dimension, 20261020, root_dimension,
                                                  kind="root_tensor", root_order=3,
                                                  standardize_rest=True)
                self.assertTrue(np.all(weights > 0))
                self.assertAlmostEqual(float(weights.sum()), 1., places=14)
                np.testing.assert_allclose(weights @ nodes, np.zeros(dimension), atol=2e-14)
                np.testing.assert_allclose(nodes.T @ (weights[:, None] * nodes),
                                           np.eye(dimension), atol=2e-14)
                self.assertTrue(metadata["standardize_rest"])
                self.assertLess(metadata["standardization_error"], 1e-12)

    def test_invalid_root_rule_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "Too few remaining nodes"):
            design(3, 6, 20261020, 3, kind="root_tensor", root_order=3,
                   standardize_rest=True)
        with self.assertRaisesRegex(ValueError, "invalid rule dimensions"):
            design(8, 1, 20261020, 2, kind="root_tensor")


if __name__ == "__main__":
    unittest.main()
