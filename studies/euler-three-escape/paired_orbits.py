"""Paired signed triangles. Direct network and its matched frozen readout."""
import argparse
import csv
import sys

import numpy as np


def run(width, seed, step, angle, horizon):
    rng = np.random.default_rng(seed)
    signs = np.tile([1.0, -1.0], 3)
    theta = np.repeat(2 * np.pi * np.arange(3) / 3, 2) + angle * signs
    x = np.stack([np.cos(theta), np.sin(theta)])
    gram = x.T @ x
    y = 10 * signs
    z = rng.standard_normal((width, 2)) @ x
    middle = rng.standard_normal((width, width)) / np.sqrt(width)
    w = np.zeros(width)
    crossings = {}
    for k in range(round(horizon / step) + 1):
        lower = np.tanh(z)
        upper = np.tanh(middle @ lower)
        r = y - w @ upper / width
        loss = np.mean(r**2) / 100
        if k == 0:
            kernel = upper.T @ upper / width
            eig, basis = np.linalg.eigh(kernel)
            weights = (basis.T @ y)**2 / (y @ y)
            multiplier = 1 - step * eig / 3
            if np.max(np.abs(multiplier)) >= 1:
                raise ArithmeticError("frozen training fails strict contraction")
            def frozen_loss(node):
                return weights @ (multiplier ** (2 * node))
            hi = 1
            while frozen_loss(hi) > 0.5:
                hi *= 2
            lo = 0
            while hi - lo > 1:
                mid = (hi + lo) // 2
                if frozen_loss(mid) <= 0.5:
                    hi = mid
                else:
                    lo = mid
            frozen_half = hi * step
            initial_variance = np.mean((upper @ signs / 6)**2)
        for level in (0.5, 0.01):
            if loss <= level and level not in crossings:
                crossings[level] = k * step
        if 0.01 in crossings:
            break
        backward = w[:, None] * (1 - upper**2)
        lower_backward = (middle.T @ backward) * (1 - lower**2)
        # Unhalved mean square loss on six inputs. Each increment uses old fields.
        w += (step / 3) * (upper @ r)
        middle += (step / (3 * width)) * ((backward * r) @ lower.T)
        z += (step / 3) * ((lower_backward * r) @ gram)
    return [width, seed, step, angle, initial_variance, crossings.get(0.5),
            crossings.get(0.01), frozen_half, k * step, loss]


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("width", type=int)
    parser.add_argument("seed", type=int)
    parser.add_argument("step", type=float)
    parser.add_argument("--horizon", default=140, type=float)
    args = parser.parse_args()
    out = csv.writer(sys.stdout)
    out.writerow("width seed step half_angle initial_variance trained_half trained_one_percent frozen_half final_time relative_mse".split())
    for angle in (0.16, 0.08, 0.04):
        out.writerow(run(args.width, args.seed, args.step, angle, args.horizon))
        sys.stdout.flush()
