"""Small arithmetic, point-certificate and fail-closed interface fixtures."""

import copy
from decimal import localcontext
import math
import unittest

import numpy as np

from CIRCLE_STEIN_CORE import solve
from CIRCLE_STEIN_POINT_CERT import point_certificate, rho_choice
from CIRCLE_STEIN_REPLAY import freeze
from CIRCLE_STEIN_SCREEN import screen
from CIRCLE_STEIN_TAIL_CERT import Interval, self_test


class TailChecks(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        rng = np.random.default_rng(20261028)
        cls.candidate = solve([0., 2., 4.2], [1., -1., 1.], .1, 2,
                        rng.normal(size=(160, 8)), np.full(160, 1/160),
                        rng.normal(size=(173, 6)), np.full(173, 1/173),
                        conditional_newest=True, keep_state=False)
        assert cls.candidate["completed_steps"] == 2

    def test_exact_coefficient_capture(self):
        self.assertTrue(freeze(self.candidate)["coefficient_bitwise_preserved"])

    def test_interval_primitives_and_signed_cancellation_regression(self):
        self.assertEqual(self_test(), 14)

    def test_point_kernel_lower_bound_for_known_monomial(self):
        with localcontext() as context:
            context.prec = 80
            for D in (1, 2, 4, 10):
                norm = math.prod(range(1, 2*D, 2))
                for radius in (1, 4, 12):
                    rho = Interval(rho_choice(D, 3, radius*radius))
                    log_kernel = -D*rho.log() - (Interval(3)/2)*(1-rho*rho).log() + rho/(1+rho)*(radius*radius)
                    log_lower = 2*D*Interval(radius).log() - log_kernel
                    self.assertLessEqual(log_lower.lo, Interval(norm).log().hi)

    def test_invalid_domains_fail(self):
        for kwargs in ({"precision": 20}, {"tolerance": 1}, {"tolerance": float("nan")},
                       {"radii": []}, {"radii": [float("inf")]}, {"radii": [-1]}):
            with self.subTest(kwargs=kwargs), self.assertRaises(ValueError):
                point_certificate(self.candidate, **kwargs)

    def test_manufactured_false_initial_norm_is_rejected(self):
        bad = copy.deepcopy(self.candidate)
        label = ("H1", 1, 0)
        j = bad["geometry"]["lower"]["labels"].index(label)
        bad["geometry"]["lower"]["gram"][j, j] = 0.
        result = point_certificate(bad, radii=(4,))
        self.assertEqual(result["status"], "REJECTED")
        self.assertEqual(result["first_contradiction_step"], 1)
        self.assertTrue(any(row["field"] == "H1" and row["step"] == 1 and row["sample"] == 0
                            and row["contradiction"] for row in result["rows"]))

    def test_no_screen_result_asserts_accuracy(self):
        result = screen(self.candidate)
        self.assertFalse(result["scientific_evidence_validated"])
        self.assertIn(result["status"], ("NOT_CERTIFIED", "REJECTED_FROZEN_GEOMETRY"))

    def test_screen_preserves_failure_without_acceptance(self):
        bad = dict(self.candidate, records=[])
        result = screen(bad)
        self.assertFalse(result["scientific_evidence_validated"])
        self.assertTrue(all(check["status"] == "INCONCLUSIVE" for check in result["checks"]))

    def test_prefix_screen_coverage_is_explicit(self):
        result = screen(self.candidate, point_horizon=1)
        self.assertEqual(result["checks"][1]["through_step"], 1)
        self.assertFalse(result["scientific_evidence_validated"])


if __name__ == "__main__":
    unittest.main()
