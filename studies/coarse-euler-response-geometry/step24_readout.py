"""A posteriori propagation of cross-time feature errors on the two archived Gaussian designs."""
import hashlib
import json
import platform
import sys
from pathlib import Path

import numpy as np
import scipy

from step24_witness import History, STEP, STEPS, STUDY_DATA, X, Y, gaussian_points


def trajectory(power, seed, mode):
    n = 2**power
    source = gaussian_points(power, 2+3*(STEPS-1), seed)
    target = gaussian_points(power, 3*STEPS, seed+1)
    forward = History(target)
    backward = History(source[:, 2:])
    pre = source[:, :2] @ X
    w = np.zeros(n)
    gram_x = X.T @ X
    past_q = np.empty((n, 3*(STEPS-1)), order="F")
    past_b = np.empty_like(past_q)
    features, predictions = [], []
    anchor = None
    for k in range(STEPS+1):
        q = np.tanh(pre)
        if k != 1:
            raw, _ = forward.query(q, backward, mode, k, True)
        past = max(0, 3*(k-1))
        qb, bb = past_q[:, :past], past_b[:, :past]
        h = raw + STEP*(bb @ (qb.T @ q / n))
        v = np.tanh(h)
        prediction = v.T @ w / n
        residual = Y - prediction
        features.append(v)
        predictions.append(prediction)
        if k == STEPS:
            break
        if k:
            b = w[:, None]*(1-v*v)*residual
            raw_u, _ = backward.query(b, forward, mode, k, False)
            if k == 1:
                anchor = (raw.copy(), raw_u.copy())
            u = raw_u+STEP*(qb @ (bb.T @ b / n))
            pre += STEP*(((1-q*q)*u) @ gram_x)
            past_q[:, past:past+3] = q
            past_b[:, past:past+3] = b
        w += STEP*(v @ residual)
    return features, predictions, w, anchor


def evaluate(power, seed):
    n = 2**power
    six, six_predictions, six_readout, anchor_six = trajectory(power, seed, "six_queries")
    full, full_predictions, full_readout, anchor_full = trajectory(power, seed, "full")
    anchor_error = max(np.max(np.abs(x-y)) for x,y in zip(anchor_six, anchor_full))
    archived = json.loads((STUDY_DATA/"one-percent-a"/f"points{n}.json").read_text())
    full_error = np.max(np.abs(np.array(full_predictions)-[row["F"] for row in archived["nodes"]]))
    signed, unsigned = [], []
    trial_full = np.zeros(n)
    trial_six = np.zeros(n)
    signed_prefix = []
    for k in range(STEPS+1):
        row_defect = full[k]*trial_full[:, None]-six[k]*trial_six[:, None]
        signed.append(row_defect.mean(axis=0))
        envelope = np.zeros(3)
        for i in range(k):
            r = Y - six_predictions[i]
            diff = full[k]*(full[i] @ r)[:, None]-six[k]*(six[i] @ r)[:, None]
            envelope += STEP*np.mean(np.abs(diff), axis=0)
        unsigned.append(envelope)
        signed_prefix.append(np.linalg.norm(signed[-1]))
        trial_full += STEP*(full[k] @ (Y-six_predictions[k]))
        trial_six += STEP*(six[k] @ (Y-six_predictions[k]))

    adjoint = full[-1].copy()
    terms = []
    operators = []
    for k in range(STEPS-1,-1,-1):
        response = adjoint.T @ full[k] / n
        operators.append(response)
        terms.append(-STEP * (response @ signed[k]))
        adjoint -= STEP*(full[k] @ response.T)
    operators.reverse()
    terms.reverse()
    exact = full_predictions[-1]-six_predictions[-1]
    reconstruction = signed[-1]+np.sum(terms,axis=0)
    reconstruction_error = float(np.linalg.norm(exact-reconstruction))
    energy = np.sqrt(STEP*np.sum(np.square(signed[:-1])))
    beta = max(np.linalg.eigvalsh(v.T @ v / n)[-1] for v in full[:-1])
    beta_k = np.linalg.eigvalsh(full[-1].T @ full[-1] / n)[-1]
    direct = np.mean(np.abs(full[-1]*full_readout[:,None]-six[-1]*six_readout[:,None]),axis=0)
    abs_propagated = np.linalg.norm(unsigned[-1]) + STEP*sum(
        np.linalg.norm(np.abs(response) @ envelope)
        for response, envelope in zip(operators,unsigned[:-1]))
    if full_error > 1e-8 or anchor_error > 1e-10 or reconstruction_error > 1e-9:
        raise ArithmeticError("A reconstruction or anchor check failed")
    return dict(
        points=n, seed=seed, step=STEP, python=platform.python_version(),
        numpy=np.__version__, scipy=scipy.__version__,
        sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        imported_sha256={filename:hashlib.sha256(Path(__file__).with_name(filename).read_bytes()).hexdigest()
                         for filename in ("step24_witness.py", "tp_history.py")},
        full_error=float(full_error), anchor_error=float(anchor_error), reconstruction_error=reconstruction_error,
        full=full_predictions[-1].tolist(), six=six_predictions[-1].tolist(),
        exact_difference=exact.tolist(), exact_norm=float(np.linalg.norm(exact)),
        direct_unsigned=float(np.linalg.norm(direct)), direct_components=direct.tolist(),
        beta=float(beta), beta_endpoint=float(beta_k), root_defect_energy=float(energy),
        energy_bound=float(np.linalg.norm(signed[-1])+np.sqrt(beta_k/(2-STEP*beta))*energy),
        universal_energy_bound=float(np.linalg.norm(signed[-1])+np.sqrt(3/(2-3*STEP))*energy),
        propagated_bound=float(np.linalg.norm(signed[-1])+sum(np.linalg.norm(x) for x in terms)),
        unsigned_propagated_bound=float(abs_propagated),
        terminal_defect_norm=float(np.linalg.norm(signed[-1])),
        defects=np.array(signed).tolist(), unsigned_defects=np.array(unsigned).tolist(),
        propagated_terms=np.array(terms).tolist(), readout_responses=np.array(operators).tolist())


def main(out):
    out.mkdir(parents=True, exist_ok=False)
    for power,seed in ((15,18017), (16,19147)):
        result=evaluate(power,seed)
        (out/f"points{2**power}.json").write_text(json.dumps(result,indent=2,allow_nan=False)+"\n")
        print(power,*[result[key] for key in ("exact_norm", "direct_unsigned", "energy_bound", "propagated_bound",
                                               "unsigned_propagated_bound")],flush=True)


if __name__ == "__main__":
    main(Path(sys.argv[1]))
