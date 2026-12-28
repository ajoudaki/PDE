"""Bound the terminal residual allowing every readout in the entry energy ball."""
import argparse

import numpy as np
from scipy.linalg import solve_triangular

from inherited_blocks import canonical_gram
from overlap_integration import ROOT, Y, smallest, write


def suffix(gram, predictions, h, cut, terminal):
    a, k = round(cut/h), round(terminal/h)
    ids = np.repeat(np.arange(k-a),3)
    active = slice(3*a,3*k)
    last = slice(3*k,3*k+3)
    eta = 2*h/3
    K = gram[active,active]
    A = np.eye(len(K)) + eta*K*(ids[:,None]>ids[None,:])
    l = gram[active,last]
    adjoint = solve_triangular(A.T,l,unit_diagonal=True)
    start_gram = (gram[last,last]-eta*(l.T @ adjoint+adjoint.T @ l)
                  + eta**2*adjoint.T @ K @ adjoint)
    vals = np.linalg.eigvalsh((start_gram+start_gram.T)/2)
    if vals[0]<-1e-10:
        raise ArithmeticError('backward norm identity failed')
    incoming_norm = np.sqrt(max(0.,vals[-1]))
    radius = np.sqrt(cut*(Y @ Y)/3)
    center = Y-eta*adjoint.T @ np.tile(Y,k-a)
    incoming = center-(Y-predictions[k])
    # Recover the same early-readout effect from pre-cut features and residuals.
    past = slice(0,3*a)
    paired = gram[past,last]-eta*gram[past,active] @ adjoint
    recovered = eta*paired.T @ (Y-predictions[:a]).ravel()
    if np.linalg.norm(recovered-incoming)>2e-10:
        raise ArithmeticError('early readout pairings do not telescope')
    return dict(cut=cut,t=terminal,observed=np.linalg.norm(Y-predictions[k]),gram=smallest(gram[last,last]),
                center=np.linalg.norm(center),actual_early=np.linalg.norm(incoming),
                incoming_norm=incoming_norm,radius=radius,upper=np.linalg.norm(center)+radius*incoming_norm)


if __name__=='__main__':
    p = argparse.ArgumentParser(__doc__)
    p.add_argument('folder')
    p.add_argument('rows',type=int)
    p.add_argument('h',type=float)
    p.add_argument('seed',type=int)
    p.add_argument('cutoff',type=float)
    a=p.parse_args()
    gram,predictions=canonical_gram(a.rows,a.h,a.seed,a.cutoff,24.)
    records=[suffix(gram,predictions,a.h,c,t) for c in (1.8,2.4,3.) for t in (12.,18.,24.)]
    out=ROOT/a.folder
    out.mkdir(parents=True,exist_ok=True)
    write(out/f'{a.rows}-{a.h}-{a.seed}-{a.cutoff:g}.csv',records)
    print(records,flush=True)
