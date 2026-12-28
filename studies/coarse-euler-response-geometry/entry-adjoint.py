"""Test one frozen backward witness against independent trained-feature histories."""
import json
import sys
from pathlib import Path

import numpy as np

from step24_readout import trajectory
from step24_witness import STEP, Y


def fit(history, start):
    n = len(history[-1])
    residual_test = history[-1].copy()
    coefficients = []
    for v in reversed(history[start:-1]):
        moment = v.T @ residual_test / n
        residual_test -= STEP * (v @ moment)
        coefficients.append(moment)
    return np.rint(10000 * np.array(coefficients[::-1])).astype(int)


def test(history, output, coefficients, start):
    n = len(history[-1])
    terminal_test = history[-1].copy()
    gram = np.zeros((3, 3))
    unsigned_sq = 0.
    blocks = []
    defect_times_residual = np.zeros(3)
    for k in reversed(range(start, 24)):
        v, c = history[k], coefficients[k-start]
        defect = v.T @ terminal_test / n - c
        gram += defect.T @ defect
        blocks.append(dict(k=k, defect=defect.tolist(), norm=np.linalg.norm(defect, ord=2)))
        # Jensen's inequality applied separately to every signed expectation.
        second_moment = v.T**2 @ (terminal_test**2) / n - 2*c*(defect+c) + c*c
        unsigned_sq += np.maximum(second_moment, 0.).sum()
        defect_times_residual += defect.T @ (Y-output[k])
        terminal_test -= STEP * (v @ c)
    rms_test = np.sqrt(np.linalg.eigvalsh(terminal_test.T @ terminal_test / n)[-1])
    defect_norm = np.sqrt(np.linalg.eigvalsh(gram)[-1])
    starting_readout = np.zeros(n)
    for v, prediction in zip(history[:start], output[:start]):
        starting_readout += STEP * (v @ (Y-prediction))
    forcing = STEP*coefficients.sum(axis=0).T @ Y
    reconstructed = forcing + terminal_test.T @ starting_readout/n + STEP*defect_times_residual
    error = np.linalg.norm(reconstructed-output[-1])
    if error > 1e-8:
        raise ArithmeticError("Endpoint identity failed")
    center_error = np.linalg.norm(forcing-Y)
    bound = center_error + (.82*rms_test+6.15*defect_norm if start else 6.71*defect_norm)
    return dict(points=n, known_error=center_error, feature_norm=rms_test,
                signed_defect=defect_norm, blocks=blocks[::-1], unsigned_defect=np.sqrt(unsigned_sq),
                endpoint_bound=bound, budget=(1/np.sqrt(2)-center_error)/6.71 if not start else None,
                error=error, actual_residual=np.linalg.norm(Y-output[-1]))


if __name__ == "__main__":
    path = Path(sys.argv[1])
    result, start = {}, int(sys.argv[2])
    if start not in (0, 4):
        raise ValueError("Choose one of the two specified cuts")
    for power, seed in [(15, 18017), (16, 19147)]:
        history, predictions, _, _ = trajectory(power, seed, "full")
        if power == 15:
            integers = fit(history, start)
            result["ten_thousandths"] = integers.tolist()
        result[str(2**power)] = test(history, predictions, integers / 10000, start)
        del history, predictions
    with path.open("x") as stream:
        json.dump(result, stream, indent=2, allow_nan=False)
