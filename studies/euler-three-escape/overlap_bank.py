"""Condition on six initialized queries, then vary the unseen Gaussian block."""
import argparse
import csv

import numpy as np
from numpy.polynomial.hermite import hermgauss
from scipy.special import ndtri

from overlap_defect import velocity_error
from overlap_integration import ConditionalActions, ROOT, X, Y, smallest


def conditional_mean(z, own, other, count, opposite_count):
    """The retained opposing query spaces determine the mean action."""
    p, wp = own.basis[:, :count], own.images[:, :count]
    q, wtq = other.basis[:, :opposite_count], other.images[:, :opposite_count]
    coeff = p.T @ z
    return wp @ coeff + q @ (wtq.T @ (z - p @ coeff))


def restored(H, Z, w, basis, order):
    """Integrate over the omitted matrix at a conditional-mean trajectory node."""
    rows = len(w)
    rem = H - basis @ (basis.T @ H)
    cov = rem.T @ rem / rows
    z, weights = hermgauss(order)
    weights /= np.sqrt(np.pi)
    pred = np.empty(3)
    G = np.empty((3, 3))
    for i in range(3):
        shift_i = np.sqrt(2 * cov[i, i]) * z
        vi = np.tanh(Z[:, i, None] + shift_i)
        pred[i] = w @ (vi @ weights) / rows
        G[i, i] = np.mean((vi**2) @ weights)
        for j in range(i):
            shared = cov[i, j] / np.sqrt(cov[i, i]) if cov[i, i] > 0 else 0.
            fresh = np.sqrt(2 * max(0., cov[j, j] - shared**2)) * z
            total = 0.
            for a in range(order):
                vj = np.tanh(Z[:, j, None] + np.sqrt(2)*shared*z[a] + fresh)
                total += weights[a] * (vi[:, a] @ (vj @ weights)) / rows
            G[i, j] = G[j, i] = total
    return pred, G, np.sqrt(np.diag(cov)).max()


def run(rows, h, seed, strength, snapshots=(), cutoff=.0005, defect=False, refresh=0.):
    if rows < 16 or rows & (rows-1) or not 0 <= strength <= 1 or h <= 0:
        raise ValueError('invalid integration parameters')
    end = round(18/h)
    cap = 3*(end+2)
    forward = ConditionalActions(rows, cap, seed+1)
    reverse = ConditionalActions(rows, cap, seed+2, extra=2)
    A0 = ndtri(np.clip(reverse.sobol[:, :2], np.finfo(float).tiny, 1-np.finfo(float).eps))
    H0 = np.tanh(A0 @ X)
    V0 = np.tanh(forward.apply(H0, reverse, 0.))
    reverse.apply((V0 @ Y)[:, None]*(1 - V0**2), forward, 0.)
    if forward.size != 3 or reverse.size != 3:
        raise ValueError('initial feature or reverse bank singular')

    for t in snapshots:
        H, b = evolve(A0, h, seed, forward, reverse, 0., cutoff, bank_node=round(t/h))
        forward.apply(H, reverse, 1e-10)
        reverse.apply(b, forward, 1e-10)
    return evolve(A0, h, seed, forward, reverse, strength, cutoff, defect=defect, refresh=refresh)


def evolve(A0, h, seed, forward, reverse, strength, cutoff, bank_node=None, defect=False, refresh=0.):
    A = A0.copy()
    rows = len(A)
    end = round(18/h) if bank_node is None else bank_node
    sizes = {forward: forward.size, reverse: reverse.size}

    def act(z, own, other):
        fixed = conditional_mean(z, own, other, sizes[own], sizes[other])
        if strength == 0:
            return fixed
        return fixed + strength*(own.apply(z, other, cutoff)-fixed)

    eta = 2*h/3
    w = np.zeros(rows)
    history_h = np.empty((rows, 3*end), order='F')
    history_b = np.empty_like(history_h)
    records = []
    refresh_stride = round(refresh/h) if refresh > 0 else 0
    if refresh and (not np.isclose(refresh_stride*h, refresh) or strength != 0):
        raise ValueError('refresh must be a positive mesh multiple with a mean reference')
    diagnostic_nodes = {round(t/h) for t in (0., .6, 1.2, 1.8, 2.4, 3., 4., 8., 12., 18.)}
    for k in range(end+1):
        start = 3*k
        ph = history_h[:, :start]
        pb = history_b[:, :start]
        H = np.tanh(A @ X)
        Z = act(H, forward, reverse) + pb @ (ph.T @ H/rows)
        V = np.tanh(Z)
        p = w @ V/rows
        r = Y-p
        b = w[:, None]*(1-V*V)
        if k == bank_node:
            return H, b
        if refresh_stride:
            check = k == 0 or k == end or k % refresh_stride in {0, refresh_stride//2}
        else:
            check = k in diagnostic_nodes
        if defect and check:
            if strength != 0:
                raise ValueError('the defect test requires conditional-mean parameters')
            def back_mean(u):
                return act(u, reverse, forward) + ph @ (pb.T @ u/rows)
            errors = velocity_error(H, Z, w, forward.basis[:, :sizes[forward]],
                                    reverse.basis[:, :sizes[reverse]], back_mean, X, Y)
            oracle = np.full(3, np.nan)
            if k == end:
                # Independently evaluate the fresh matrix at these final parameters.
                # This last pair of queries alters the bank only after the path ends.
                new_z = forward.apply(H, reverse, 1e-10) + pb @ (ph.T @ H/rows)
                new_v = np.tanh(new_z)
                new_r = Y - w @ new_v/rows
                new_b = w[:, None]*(1-new_v**2)
                new_c = reverse.apply(new_b, forward, 1e-10) + ph @ (pb.T @ new_b/rows)
                bottom = ((1-H**2)*(new_c*new_r-back_mean(b)*r)) @ X.T
                mid = new_b*new_r-b*r
                readout = new_v @ new_r - V @ r
                oracle = (2/3)*np.sqrt([np.mean(np.sum(bottom**2, axis=1)),
                                         np.sum((mid.T @ mid/rows)*(H.T @ H/rows)),
                                         np.mean(readout**2)])
            records.append(dict(k=k, time=k*h, lower=errors[0], middle=errors[1],
                                readout=errors[2], fresh_lower=errors[3],
                                oracle_lower=oracle[0], oracle_middle=oracle[1],
                                oracle_readout=oracle[2]))
        if refresh_stride and k and k < end and k % refresh_stride == 0:
            # Keep A, w, and the learned operator. First obtain the true forward
            # action, then compute and add the correct reverse queries at this node.
            base = forward.apply(H, reverse, 1e-10)
            Z = base + pb @ (ph.T @ H/rows)
            V = np.tanh(Z)
            r = Y-w @ V/rows
            b = w[:, None]*(1-V*V)
            reverse.apply(b, forward, 1e-10)
            sizes.update({forward: forward.size, reverse: reverse.size})
        if k == round(2.4/h):
            Ha, Va, ba = H, V, b
            SV = Va.T @ Va/rows
            SM = (Ha.T @ Ha/rows)*(ba.T @ ba/rows)
            area = 0.
        if k >= int(np.ceil(4/h)):
            cv = Va.T @ V/rows
            cm = (Ha.T @ H/rows)*(ba.T @ b/rows)
            lv = cv + cv.T - SV
            gain = smallest(lv + cm + cm.T - SM)
            if k < end:
                area += h*gain
        if not defect and bank_node is None and k in {int(np.ceil(t/h)) for t in (4, 8, 12, 18)}:
            row = dict(rows=rows, h=h, seed=seed, strength=strength, k=k, time=k*h,
                       residual=np.linalg.norm(r), gram=smallest(V.T @ V/rows),
                       area=area, read=smallest(lv))
            for key in ('restore_res', 'restore_gram', 'restore_max_sd', 'quad_diff'):
                row[key] = ''
            if strength == 0:
                rp, rg, sd = restored(H, Z, w, forward.basis[:, :sizes[forward]], 18)
                cp, cg, _ = restored(H, Z, w, forward.basis[:, :sizes[forward]], 12)
                row.update(restore_res=np.linalg.norm(Y-rp), restore_gram=smallest(rg),
                           restore_max_sd=sd, quad_diff=max(np.max(abs(rp-cp)), np.max(abs(rg-cg))))
            records.append(row)
        if k == end:
            break
        back = act(b, reverse, forward) + ph @ (pb.T @ b/rows)
        A += eta*((back*(1-H*H)*r) @ X.T)
        w += eta*V @ r
        history_h[:, start:start+3] = H
        history_b[:, start:start+3] = eta*b*r
    return records


if __name__ == '__main__':
    parser = argparse.ArgumentParser(__doc__)
    parser.add_argument('folder')
    parser.add_argument('rows', type=int)
    parser.add_argument('h', type=float)
    parser.add_argument('seed', type=int)
    parser.add_argument('strength', type=float)
    parser.add_argument('--snapshots', type=float, nargs='*', default=[])
    parser.add_argument('--defect', action='store_true')
    parser.add_argument('--refresh', type=float, default=0.)
    args = parser.parse_args()
    records = run(args.rows, args.h, args.seed, args.strength, args.snapshots, defect=args.defect, refresh=args.refresh)
    dest = ROOT/args.folder
    dest.mkdir(parents=True, exist_ok=True)
    suffix = ''.join(f'-{t:g}' for t in args.snapshots)
    if args.refresh:
        suffix += f'-refresh{args.refresh:g}'
    if args.defect:
        suffix += '-defect'
    with (dest/f'{args.rows}-{args.h}-{args.seed}-{args.strength}{suffix}.csv').open('x') as out:
        writer = csv.DictWriter(out, fieldnames=list(records[0]))
        writer.writeheader()
        writer.writerows(records)
    print(records[-1], flush=True)
