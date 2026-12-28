"""Gaussian quadrature for the two-sided conditional actions in a triplet program.

Rows in each of the two separate integration rules are Gaussian integration
points. No finite initial middle weight matrix is drawn or evolved.
"""
import argparse
import csv
from pathlib import Path

import numpy as np
from scipy.special import ndtri
from scipy.stats import qmc

X = np.array([[1., 0., .6], [0., 1., .8]])
Y = np.array([3., 4., -5.])
ROOT = Path(__file__).resolve().parents[2]/'data/generated/euler-three-escape'


class ConditionalActions:
    """Orthonormal query basis on one side, paired with its opposite images."""
    def __init__(self, rows, capacity, seed, extra=0):
        self.size = 0
        self.capacity = capacity
        self.basis = np.empty((rows, capacity), order='F')
        self.images = np.empty_like(self.basis)
        # Limit conversion memory by transforming only the coordinates we use.
        self.sobol = qmc.Sobol(capacity+extra, scramble=True, seed=seed).random_base2(
            rows.bit_length() - 1)
        self.extra = extra
        self.max_drop = 0.

    def apply(self, fields, other, threshold):
        rows = len(fields)
        count = self.size
        previous = self.basis[:, :count]
        coeff = previous.T @ fields
        rest = fields - previous @ coeff
        correction = previous.T @ rest
        coeff += correction
        rest -= previous @ correction
        result = self.images[:, :count] @ coeff
        reverse = other.basis[:, :other.size]
        reverse_action = other.images[:, :other.size]
        for i in range(fields.shape[1]):
            col = rest[:, i]
            for j in range(count, self.size):
                c = self.basis[:, j] @ col
                result[:, i] += self.images[:, j]*c
                col -= self.basis[:, j]*c
            magnitude = np.linalg.norm(col)
            rms = magnitude/np.sqrt(rows)
            response = reverse @ (reverse_action.T @ col)
            if rms > threshold:
                # Expected old-query coefficients of this independent innovation
                # vanish. Enforce this exact orthogonality in the quadrature.
                normal = ndtri(np.clip(self.sobol[:, self.size+self.extra],
                                       np.finfo(float).tiny, 1.-np.finfo(float).eps))
                normal -= reverse @ (reverse.T @ normal)
                response += rms*normal
                self.basis[:, self.size] = col/magnitude
                self.images[:, self.size] = response/magnitude
                self.size += 1
            else:
                self.max_drop = max(self.max_drop, rms)
            result[:, i] += response
        return result


def smallest(a):
    return np.linalg.eigvalsh((a+a.T)/2)[0]


def run(rows, h, seed, tol, horizon=18):
    if rows < 16 or rows & (rows-1):
        raise ValueError('Use a power of two for Gaussian integration')
    end = round(horizon/h)
    cap = 3*(end+1)
    # Fresh normals of forward queries live on upper rows. Those of reverse
    # queries live on lower rows, along with the independent input Gaussian.
    forward = ConditionalActions(rows, cap, seed+1)
    reverse = ConditionalActions(rows, cap, seed+2, extra=2)
    A = ndtri(reverse.sobol[:, :2].clip(np.finfo(float).tiny, 1-np.finfo(float).eps))
    old_H = np.empty((rows, cap), order='F')
    old_br = np.empty_like(old_H)
    w = np.zeros(rows)
    eta = 2*h/3
    snapshots = []
    controls = []
    def save_table(name, k, values):
        row = dict(table=name, k=k, t=k*h)
        row.update({f'm{i+1}{j+1}': values[i,j] for i in range(3) for j in range(3)})
        controls.append(row)
    area = 0.
    node2 = None
    for k in range(end+1):
        count = 3*k
        history_H, history_br = old_H[:, :count], old_br[:, :count]
        H = np.tanh(A@X)
        Z = forward.apply(H, reverse, tol) + history_br @ (history_H.T@H/rows)
        V = np.tanh(Z)
        r = Y-w@V/rows
        b = w[:, None]*(1-V*V)
        gram_gain = np.dot(V@Y, V@Y)/rows
        if k == 0:
            init_gain = gram_gain
            V_init = V.copy()
        if k == 2:
            node2 = (gram_gain-init_gain)/50
            save_table('initial_readout', 0, V_init.T@V_init/rows)
            save_table('initial_trained_difference', k, V_init.T@(V-V_init)/rows)
        if k == round(2.4/h):
            Ha, Va, ba = H, V, b
            SV = Va.T@Va/rows
            SM = (ba.T@ba/rows)*(Ha.T@Ha/rows)
            save_table('snapshot_readout', k, SV)
            save_table('snapshot_lower', k, Ha.T@Ha/rows)
            save_table('snapshot_backward', k, ba.T@ba/rows)
        if k*h >= 4:
            CV = Va.T@V/rows
            CH = Ha.T@H/rows
            Cb = ba.T@b/rows
            CM = Cb*CH
            LV = CV + CV.T - SV
            L = LV + CM + CM.T - SM
            gain = smallest(L)
            endpoint = smallest(LV)
            if k < end:
                area += h*gain
            G = V.T@V/rows
            U = G + (b.T@b/rows)*(H.T@H/rows)
            if smallest(G-LV)<-1e-10 or smallest(U-L)<-1e-10:
                raise ArithmeticError('Squared difference identity failed')
            snap = dict(k=k, t=k*h, gain=gain, read=endpoint, residual=np.linalg.norm(r))
            for name, arr in [('V',CV),('H',CH),('b',Cb)]:
                snap.update({f'{name}{i+1}{j+1}': arr[i,j] for i in range(3) for j in range(3)})
            snapshots.append(snap)
        if k == end:
            break
        backward = reverse.apply(b, forward, tol) + history_H @ (history_br.T@b/rows)
        A += eta*((backward*(1-H*H)*r)@X.T)
        w += eta*V@r
        old_br[:, count:count+3] = eta*b*r
        old_H[:, count:count+3] = H
    summary = dict(rows=rows,h=h,seed=seed,tolerance=tol,area=area,read=endpoint,
                   residual=np.linalg.norm(r),directions_forward=forward.size,
                   directions_reverse=reverse.size,drop_forward=forward.max_drop,
                   drop_reverse=reverse.max_drop,gain2=node2)
    return summary, snapshots, controls


def write(path, records):
    with path.open('x', newline='') as f:
        writer=csv.DictWriter(f, fieldnames=list(records[0]))
        writer.writeheader()
        writer.writerows(records)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('folder')
    p.add_argument('rows',type=int)
    p.add_argument('h',type=float)
    p.add_argument('seed',type=int)
    p.add_argument('tol',type=float)
    a=p.parse_args()
    folder=ROOT/a.folder
    folder.mkdir(parents=True,exist_ok=True)
    tag=f'{a.rows}-{a.h}-{a.seed}-{a.tol:g}'
    s, z, controls=run(a.rows,a.h,a.seed,a.tol)
    write(folder/f'summary-{tag}.csv',[s])
    write(folder/f'nodes-{tag}.csv',z)
    write(folder/f'tables-{tag}.csv',controls)
    print(s,flush=True)
