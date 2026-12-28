"""Recreate the Gaussian center and check it against the original Euler screen."""
import sys
from pathlib import Path

import numpy as np


def main():
    checkout = Path(__file__).resolve().parents[2]
    generated = checkout / "data" / "generated" / "euler-three-escape"
    rng = np.random.default_rng(20261123)
    a = rng.normal(size=(6, 2))
    w = rng.normal(size=(6, 6)) / np.sqrt(6)
    with np.load(generated / "original-prefix" / "screen.npz") as screen:
        if not np.array_equal(a.view(np.uint64), screen["A0"].view(np.uint64)):
            raise ValueError("The first-layer center differs from the Euler screen")
        if not np.array_equal(w.view(np.uint64), screen["W0"].view(np.uint64)):
            raise ValueError("The middle-layer center differs from the Euler screen")
    state = np.concatenate((a.ravel(), w.ravel(), np.zeros(6)))
    sys.stdout.write("\n".join(repr(float(x)) for x in state))


if __name__ == "__main__":
    main()
