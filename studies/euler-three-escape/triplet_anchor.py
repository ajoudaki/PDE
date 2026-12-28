"""Replay four simultaneous Euler histories using a single time-2.4 snapshot.

Run OPENBLAS_NUM_THREADS=2 python studies/euler-three-escape/triplet_anchor.py <folder>
from the repository root with a fresh generated-data folder name. Each cross Gram
has current samples in its columns.
The tensor product inner product is the product of the two empirical inner products.
"""
import argparse
import csv
from pathlib import Path

import numpy as np
from scipy.linalg.blas import dgemm

ROOT = Path(__file__).resolve().parents[2] / "data/generated/euler-three-escape"
X = np.array([[1., 0., .6], [0., 1., .8]])
Y = np.array([3., 4., -5.])


def minimum(matrix):
    return np.linalg.eigvalsh((matrix + matrix.T) / 2)[0]


def inverse(gram, rho):
    if minimum(gram) < 1e-12 * np.linalg.norm(gram, 2):
        raise ArithmeticError("Unregularized snapshot Gram is ill-conditioned")
    return np.linalg.inv(gram + rho * np.eye(len(gram)))


def projection(cross, weight):
    return cross.T @ weight @ cross


def replay(n, seed, h, identity):
    rng = np.random.default_rng(seed)
    A = rng.normal(size=(n, 2))
    W = np.asfortranarray(rng.normal(size=(n, n)) / np.sqrt(n))
    w = np.zeros(n)
    eta = 2 * h / 3
    end = round(18 / h)
    for k in range(end + 1):
        H = np.tanh(A @ X)
        V = np.tanh(dgemm(1., W, H))
        r = Y - w @ V / n
        b = w[:, None] * (1 - V ** 2)
        if k == round(2.4 / h):
            H0, V0, b0 = H, V, b
            upper = np.column_stack((V0, b0))
            HH = H0.T @ H0 / n
            VV = V0.T @ V0 / n
            middle = HH * (b0.T @ b0 / n)
            full_upper = upper.T @ upper / n
            weights = {rho: [inverse(g, rho) for g in (VV, middle, HH, full_upper)]
                       for rho in (0.001, 0.)}
        if k * h >= 4:
            cross_h = H0.T @ H / n
            cross_v = V0.T @ V / n
            cross_middle = cross_h * (b0.T @ b / n)
            cross_upper_v = upper.T @ V / n
            cross_upper_b = upper.T @ b / n
            exact_v = V.T @ V / n
            exact_u = exact_v + (H.T @ H / n) * (b.T @ b / n)
            identity_v = cross_v + cross_v.T - VV
            identity_m = cross_middle + cross_middle.T - middle
            identity_u = identity_v + identity_m
            if min(minimum(exact_v - identity_v), minimum(exact_u - identity_u)) < -1e-10:
                raise ArithmeticError("Identity bound violates Gram ordering")
            identity.append(dict(n=n, seed=seed, h=h, k=k, t=k*h,
                                 min_u=minimum(identity_u), read=minimum(identity_v)))
            for rho, (v_inv, middle_inv, h_inv, upper_inv) in weights.items():
                old_v = projection(cross_v, v_inv)
                span_v = projection(cross_upper_v, upper_inv)
                for bank, read, mid in (
                    ("three_gradients", old_v, projection(cross_middle, middle_inv)),
                    ("separate_spans", span_v, projection(cross_h, h_inv)
                     * projection(cross_upper_b, upper_inv)),
                ):
                    bound = read + mid
                    if min(minimum(read), minimum(mid), minimum(exact_v - read),
                           minimum(exact_u - bound)) < -1e-10:
                        raise ArithmeticError("Projection violates Gram ordering")
                    yield dict(n=n, seed=seed, h=h, k=k, t=k*h, bank=bank,
                               rho=rho, min_u=minimum(bound), read=minimum(read))
        if k < end:
            back = dgemm(1., W, b, trans_a=True)
            A += eta * ((back * (1 - H ** 2) * r) @ X.T)
            W = dgemm(eta / n, b*r, H, trans_b=True, beta=1., c=W, overwrite_c=True)
            w += eta * (V @ r)


def write(path, rows):
    with path.open("x", newline="") as out:
        writer = csv.DictWriter(out, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", nargs="?", default="triplet-anchor")
    directory = ROOT / parser.parse_args().folder
    directory.mkdir(exist_ok=True)
    summary = []
    identity_nodes, identity_summary = [], []
    for n, seed, h in ((1024, 51, .03), (1024, 51, .12),
                       (2048, 117, .03), (4096, 51, .03)):
        identity = []
        rows = list(replay(n, seed, h, identity))
        write(directory / f"nodes-{n}-{seed}-{h}.csv", rows)
        for bank in ("three_gradients", "separate_spans"):
            for rho in (.001, 0.):
                path = [row for row in rows if row["bank"] == bank and row["rho"] == rho]
                area = h * sum(row["min_u"] for row in path[:-1])
                read = path[-1]["read"]
                score = read * np.exp(2 * area / 3) / np.sqrt(50 * (3 + 2 * 26**2))
                summary.append(dict(n=n, seed=seed, h=h, bank=bank, rho=rho,
                                    min_u=min(row["min_u"] for row in path),
                                    area=area, read18=read, score=score))
        identity_nodes.extend(identity)
        area = h * sum(row["min_u"] for row in identity[:-1])
        floor_area = h * sum(max(0., row["min_u"]) for row in identity[:-1])
        read = identity[-1]["read"]
        score = read * np.exp(2 * area / 3) / np.sqrt(50 * (3 + 2 * 26**2))
        identity_summary.append(dict(n=n, seed=seed, h=h,
                                     min_u=min(row["min_u"] for row in identity),
                                     area=area, floor_area=floor_area, read18=read, score=score))
        print(n, seed, h, flush=True)
    write(directory / "summary.csv", summary)
    write(directory / "identity-nodes.csv", identity_nodes)
    write(directory / "identity.csv", identity_summary)
