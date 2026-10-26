"""Small distribution/statistics tests, without a response trajectory solve."""

import copy
import math
import unittest

import numpy as np
from scipy.special import logsumexp
from scipy.stats import multivariate_normal

from CIRCLE_STEIN_IMPORTANCE import assess, contribution_summary, sample_and_weight


class ImportanceChecks(unittest.TestCase):
    def proposal(self):
        return {"dimension": 4, "center": [1.5, -.5],
                "covariance": [[.7, .2], [.2, 1.3]],
                "defensive_variance": 3.}

    def check_density(self, proposal):
        points, logs, _ = sample_and_weight(proposal, 257, 20261018)
        dimension = proposal["dimension"]
        roots = proposal.get("root_components", [
            {"probability": .375, "center": (sign*np.array(proposal["center"])).tolist(),
             "covariance": proposal["covariance"]} for sign in (1, -1)])
        densities = [math.log(.2) + multivariate_normal.logpdf(points, cov=np.eye(dimension))]
        for root in roots:
            mean = np.zeros(dimension)
            mean[:2] = root["center"]
            covariance = np.eye(dimension)
            covariance[:2, :2] = root["covariance"]
            densities.append(math.log(root["probability"]) +
                             multivariate_normal.logpdf(points, mean=mean, cov=covariance))
        densities.append(math.log(.05) + multivariate_normal.logpdf(
            points, cov=proposal["defensive_variance"]*np.eye(dimension)))
        expected = multivariate_normal.logpdf(points, cov=np.eye(dimension)) - \
            logsumexp(densities, axis=0)
        np.testing.assert_allclose(logs, expected, rtol=0, atol=2e-14)
        self.assertLessEqual(float(np.max(np.exp(logs))), 5*(1+1e-12))
        # A batch is not silently self-normalized to average weight exactly one.
        self.assertGreater(abs(float(np.mean(np.exp(logs)))-1), 1e-8)

    def test_pair_density_against_independent_full_gaussian_formula(self):
        self.check_density(self.proposal())

    def test_two_family_density_against_independent_full_gaussian_formula(self):
        proposal = self.proposal()
        proposal["root_components"] = [
            {"probability": .1875, "center": [sign*radius, sign*.3],
             "covariance": [[1., .1], [.1, .8]]}
            for radius in (1., 2.) for sign in (1, -1)]
        self.check_density(proposal)

    def test_identical_components_have_unit_raw_weight(self):
        proposal = {"dimension": 4, "center": [0., 0.],
                    "covariance": np.eye(2).tolist(), "defensive_variance": 1.}
        _, logs, _ = sample_and_weight(proposal, 257, 20261019)
        np.testing.assert_allclose(logs, 0, rtol=0, atol=3e-15)

    def test_invalid_probability_sum_fails(self):
        proposal = self.proposal()
        proposal["root_components"] = [
            {"probability": .9, "center": [0., 0.], "covariance": np.eye(2).tolist()}]
        with self.assertRaises(ValueError):
            sample_and_weight(proposal, 8, 0)

    def test_log_summary_matches_direct_moments(self):
        values = np.arange(1., 33.)**2
        row = contribution_summary(np.log(values.astype(np.longdouble)))
        self.assertAlmostEqual(row["log10_norm"], math.log10(np.mean(values)), places=13)
        self.assertAlmostEqual(row["relative_standard_error_estimate"],
                               np.std(values, ddof=1)/math.sqrt(len(values))/np.mean(values), places=13)
        self.assertAlmostEqual(row["largest_contribution_fraction"], max(values)/sum(values), places=13)
        self.assertAlmostEqual(row["contribution_ess"], sum(values)**2/sum(values**2), places=12)

    def test_all_zero_log_integrand_is_not_a_false_success(self):
        with self.assertRaises(FloatingPointError):
            contribution_summary(np.full(32, -np.inf))

    def test_assessment_preserves_empirical_qualification_and_detects_disagreement(self):
        runs = [{"count": count, "observables": {"test": {
            "log10_norm": 3., "relative_standard_error_estimate": .01,
            "largest_contribution_fraction": .001}}}
            for count in (4096, 16384, 65536) for _ in range(2)]
        self.assertEqual(assess(runs)["status"], "EMPIRICALLY_STABLE_UNCERTIFIED")
        bad = copy.deepcopy(runs)
        bad[-1]["observables"]["test"]["log10_norm"] += 1.
        self.assertEqual(assess(bad)["status"], "NOT_STATISTICALLY_STABLE")

    def test_incomplete_batches_cannot_pass(self):
        self.assertEqual(assess([])["status"], "INCONCLUSIVE_INCOMPLETE_BATCHES")


if __name__ == "__main__":
    unittest.main()
