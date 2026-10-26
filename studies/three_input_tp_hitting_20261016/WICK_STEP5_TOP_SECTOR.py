"""Highest-initial-root Hermite sector: a cheap exact fifth-source lower bound.

No trajectory is computed. A completed exact-four prefix supplies all scalar
feedback. The only additional population integral is E[w_4], evaluated by a
1728-point degree-exact rule over the old upper sources. Homogeneous bivariate
polynomial arithmetic then constructs the degree-162 Hermite sector of H1_5.

The sector Gram is a PSD lower bound for both E[H1_5 H1_5^T] and the covariance
of the new G5 innovation conditioned on all old G sources. It is not f5, a
loss estimate, or a fitting certificate. Exactness is algebraic; floating
prefix coefficients and the optional Decimal cross-check are not intervals.
"""

import argparse
from decimal import Decimal, localcontext
import hashlib
import importlib.util
import json
import math
from pathlib import Path
import sys
import time

import numpy as np

sys.dont_write_bytecode = True
STUDY = Path(__file__).resolve().parent
LD = np.longdouble


def _module(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def mean_readout4(state, specialized=None):
    """Return E[w4], without G4 or any fifth-step quantities.

    Given six old independent upper coordinates, Z2_3 = mu3 + eta3.
    w4 = tau/sqrt(3) * (R3 - sum_a r3_a Z2_3,a^2).
    Its conditional mean has degree <=10 in initial upper coordinates and
    <=2 in step-two innovations. Orders (6,6,6,2,2,2) therefore suffice.
    """
    if specialized is None:
        specialized = _module(STUDY / "WICK_STEP4_SPECIALIZED.py", "top_sector_specialized")
    mean_R4 = LD(0)
    for nodes, weights in specialized.normal_batches([6]*3+[2]*3, max_nodes=1728):
        fields = specialized.upper_fields3(nodes, state)
        conditional = fields["R3"] - (fields["mean3"]**2
            + np.diag(state["innovation3"])[None, :]) @ state["r3"]
        mean_R4 += np.dot(weights, conditional)
    value = state["tau"] / np.sqrt(LD(3)) * mean_R4
    if not np.isfinite(value):
        raise FloatingPointError("nonfinite_mean_readout4")
    return value


def _conv(a, b, scalar):
    out = [scalar(0)] * (len(a)+len(b)-1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i+j] += x*y
    return out


def _matrix_polynomials(matrix, rows, scalar):
    return [[sum((matrix[a][b]*rows[b][k] for b in range(3)), scalar(0))
             for k in range(len(rows[0]))] for a in range(3)]


def _leading(xroot, C, residuals, tau, alpha, c2, c3, c4, scalar):
    """Coefficient k means x^(degree-k)y^k; no Gaussian source substitution.

    P2's leading degree-three term is M1[X*(alpha X^2/3)].
    Thereafter p_(s+1)=c_s M_s[p_s^3], M_s=-2tau C diag(r_s).
    Here c2=kappa, c3=D33_aa/3, c4=2E[w4]/(3sqrt(3)).
    """
    matrices = [[[-scalar(2)*tau*C[a][b]*r[b] for b in range(3)]
                 for a in range(3)] for r in residuals]
    X = [list(row) for row in xroot]
    X2 = [_conv(row, row, scalar) for row in X]
    e = _matrix_polynomials(alpha, X2, scalar)
    p = _matrix_polynomials(matrices[0],
        [[v/scalar(3) for v in _conv(X[a], e[a], scalar)] for a in range(3)], scalar)
    answer = {2: p}
    for step, coefficient in ((3, c2), (4, c3), (5, c4)):
        cubes = [_conv(_conv(row, row, scalar), row, scalar) for row in p]
        p = [[coefficient*v for v in row] for row in
             _matrix_polynomials(matrices[step-2], cubes, scalar)]
        answer[step] = p
    return answer


def _sector_gram(feature, scalar):
    degree = len(feature[0])-1
    factorials = [scalar(math.factorial(k))*scalar(math.factorial(degree-k))
                  for k in range(degree+1)]
    return [[sum((feature[a][k]*feature[b][k]*factorials[k]
                  for k in range(degree+1)), scalar(0)) for b in range(3)] for a in range(3)]


def compute(state, f4, mean_w4=None, decimal_precision=70, specialized=None):
    """Return decimal-string diagnostics and in-memory leading coefficients.

    Every old H1_s has initial-root degree at most54 for s<=4. The new top
    Hermite degree is162 and is independent of all reverse-source variables.
    Orthogonal Gaussian chaos decomposes the new source Gram into this PSD
    sector plus its orthogonal remainder. Subtracting any old-feature linear
    combination leaves this sector unchanged, proving the innovation bound.
    """
    started = time.monotonic()
    if decimal_precision < 40 or decimal_precision > 200:
        raise ValueError("Decimal precision must be between40 and200.")
    f4 = np.asarray(f4, dtype=LD)
    if f4.shape != (3,) or not np.isfinite(f4).all():
        raise ValueError("Three finite audited fourth-step predictions required.")
    mean_w4 = mean_readout4(state, specialized) if mean_w4 is None else LD(mean_w4)
    tau, sq3 = LD(state["tau"]), np.sqrt(LD(3))
    D33 = np.asarray(state["D33"], dtype=LD)
    if np.max(abs(D33-np.eye(3, dtype=LD)*D33[0, 0])) > LD("1e-16")*max(LD(1), abs(D33[0, 0])):
        raise ValueError("D33 is not the required scalar identity coefficient.")
    values = dict(xroot=np.asarray(state["xroot"], dtype=LD).tolist(),
        C=np.asarray(state["C"], dtype=LD).tolist(),
        residuals=[np.asarray(state[f"r{k}"], dtype=LD).tolist() for k in (1,2,3)]
                  + [(f4-np.asarray(state["y"], dtype=LD)).tolist()],
        tau=tau, alpha=np.asarray(state["alpha"], dtype=LD).tolist(),
        c2=2*tau*np.sum(np.asarray(state["y"], dtype=LD)-state["r1"])/9,
        c3=D33[0, 0]/3, c4=2*mean_w4/(3*sq3))
    leading = _leading(**values, scalar=LD)
    feature = {step: [[v/sq3 for v in _conv(row, row, LD)] for row in rows]
               for step, rows in leading.items()}
    grams = {step: _sector_gram(rows, LD) for step, rows in feature.items()}
    if not all(np.isfinite(np.asarray(gram, dtype=LD)).all() for gram in grams.values()):
        raise FloatingPointError("nonfinite_sector_Gram")
    def decimalize(item):
        return [decimalize(v) for v in item] if isinstance(item, list) else Decimal(str(item))
    with localcontext() as context:
        context.prec = decimal_precision
        decimal_values = {key: decimalize(value) for key, value in values.items()}
        decimal_leading = _leading(**decimal_values, scalar=Decimal)
        decimal_sqrt3 = Decimal(3).sqrt()
        decimal_feature = {step: [[v/decimal_sqrt3 for v in _conv(row,row,Decimal)] for row in rows]
                           for step, rows in decimal_leading.items()}
        decimal_grams = {step: _sector_gram(rows, Decimal) for step, rows in decimal_feature.items()}
    sectors = []
    for step in range(2, 6):
        gram, exact_decimal = np.asarray(grams[step], dtype=LD), decimal_grams[step]
        reference = np.array([[LD(str(value)) for value in row] for row in exact_decimal])
        scale = max(np.max(abs(reference)), np.finfo(LD).tiny)
        sectors.append(dict(step=step, preactivation_root_degree=3**(step-1),
            feature_Hermite_degree=2*3**(step-1), coefficient_count_per_feature=len(feature[step][0]),
            gram_decimal=[[str(v) for v in row] for row in exact_decimal],
            trace_decimal=str(sum(exact_decimal[a][a] for a in range(3))),
            longdouble_vs_decimal_relative_max_error=str(np.max(abs(gram-reference))/scale)))
    result = dict(kind="highest_initial_root_Hermite_sector", no_trajectory_run=True,
        fifth_prediction_computed=False, covariance_lower_bound_in_PSD_order=True,
        fifth_innovation_lower_bound_in_PSD_order=True,
        initial_roots_independent_standard_Gaussian=True,
        conditional_mean_readout4_nodes=1728,
        mean_w4_decimal=str(mean_w4), D44_diagonal_decimal=str(2*mean_w4/sq3),
        coefficients={key:str(values[key]) for key in ("c2","c3","c4")},
        sectors=sectors, decimal_precision=decimal_precision,
        decimal_check_scope="Recompute finite coefficient arithmetic from decimal strings of the same floating prefix scalars; not an interval proof or a refinement of prefix coefficients.",
        proof_scope="Highest root sector is orthogonal to every old lower feature. It survives any old-feature linear projection and bounds the new Gaussian-source innovation Gram.",
        elapsed_seconds=time.monotonic()-started)
    return result, dict(preactivation=leading, feature=feature)


def compare_literal_state(literal_state, coefficients):
    """Check supplied existing sparse fields; never invokes the sparse rollout."""
    if "_state" in literal_state:
        literal_state = literal_state["_state"]
    bits = literal_state.get("exponent_bits", 16)
    mask = (1 << bits)-1
    fields = dict(literal_state["lower_fields"])
    checks = []
    for step in (2,3,4):
        for prefix, family, degree in (("Z1", "preactivation",3**(step-1)),
                                       ("H1", "feature",2*3**(step-1))):
            name = f"{prefix}_{step}"
            if name not in fields:
                continue
            expected = np.asarray(coefficients[family][step], dtype=LD)
            extracted = np.zeros_like(expected)
            for a, polynomial in enumerate(fields[name]):
                for key, value in polynomial.items():
                    dx, dy = key & mask, (key >> bits) & mask
                    if dx+dy == degree:
                        if key >> (2*bits):
                            raise AssertionError("Top initial-root sector unexpectedly depends on sources.")
                        extracted[a,dy] += value
            denominator = max(np.max(abs(expected)), np.finfo(LD).tiny)
            checks.append(dict(field=name, relative_max_error=str(np.max(abs(extracted-expected))/denominator)))
    return checks


def self_test():
    """Small artificial coefficient identities; no model-prefix calculation."""
    sparse = _module(STUDY / "CIRCLE_WICK_SPARSE.py", "top_sector_sparse_algebra")
    alg = sparse.Algebra(LD, 10_000, 1_000_000, 1000, 10)
    x,y = alg.var(0),alg.var(1)
    roots = np.array([[1,0],[LD('.6'),LD('.8')],[-LD('.8'),LD('.6')]],dtype=LD)
    C = roots@roots.T
    residuals = [np.array([LD('.2')+k/LD(10),LD('-.4'),LD('.7')]) for k in range(4)]
    alpha = np.array([[1,2,0],[0,1,-1],[1,0,2]],dtype=LD)/10
    tau,c2,c3,c4 = map(LD,('.1','.04','-.03','.02'))
    leading = _leading(roots.tolist(),C.tolist(),[r.tolist() for r in residuals],tau,
                       alpha.tolist(),c2,c3,c4,LD)
    X = [alg.add(alg.scale(x,row[0]),alg.scale(y,row[1])) for row in roots]
    X2 = [alg.mul(p,p) for p in X]
    p = X
    fields=[]
    for step in (2,3,4):
        matrix=-2*tau*C*residuals[step-2][None,:]
        if step==2:
            e=[alg.add({0:LD('.12')},*(alg.scale(X2[b],alpha[a,b]/3) for b in range(3))) for a in range(3)]
        else:
            coefficient=c2 if step==3 else c3
            e=[alg.add({0:LD('.09')},alg.scale(X2[a],LD('.07')),
                       alg.scale(alg.mul(p[a],p[a]),coefficient)) for a in range(3)]
        product=[alg.mul(p[a],e[a]) for a in range(3)]
        p=[alg.add(p[a],*(alg.scale(product[b],matrix[a,b]) for b in range(3))) for a in range(3)]
        fields.append((f"Z1_{step}",p))
    coefficients=dict(preactivation=leading,feature={})
    # No feature fields were supplied, so only Z1 sectors are checked.
    checks=compare_literal_state(dict(lower_fields=fields,exponent_bits=sparse.BITS),coefficients)
    assert len(checks)==3 and max(LD(item['relative_max_error']) for item in checks)<LD('1e-15'),checks
    gram=_sector_gram([[LD(1),LD(2),LD(3)]]*3,LD)
    assert gram[0][0]==24  # 2!*1^2 +1!*1!*2^2 +2!*3^2.
    return dict(status="passed",literal_polynomial_leading_checks=checks,sector_Gram_identity=True,
                scope="artificial bivariate polynomial identities only; no trajectory")


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--prefix-dir',type=Path)
    parser.add_argument('--out',type=Path)
    parser.add_argument('--decimal-precision',type=int,default=70)
    parser.add_argument('--self-test',action='store_true')
    args=parser.parse_args()
    if args.self_test:
        print(json.dumps(self_test())); return
    if args.prefix_dir is None or args.out is None:
        parser.error('--prefix-dir and --out are required')
    prefix=args.prefix_dir.resolve()
    record=json.loads((prefix/'result.json').read_text())
    if record.get('status')!='complete_through_four':
        parser.error('Input must be a completed exact-four prefix artifact.')
    prediction=record['prediction_decimal'][4]
    with np.load(prefix/'state_arrays.npz',allow_pickle=False) as arrays:
        state={key:arrays[key].copy() for key in arrays.files if not key.startswith('lower4_')}
    state['tau']=2*LD(str(record['h']))/3
    specialized=_module(prefix/'WICK_STEP4_SPECIALIZED.py','top_sector_frozen_specialized')
    result,coefficients=compute(state,prediction,decimal_precision=args.decimal_precision,specialized=specialized)
    output=args.out.resolve()
    namespace=STUDY.parents[1]/'data'/'generated'/STUDY.name
    if not output.is_relative_to(namespace.resolve()):
        parser.error('Output must lie inside this study generated-data namespace.')
    output.mkdir(parents=True,exist_ok=False)
    source=Path(__file__).read_bytes()
    (output/Path(__file__).name).write_bytes(source)
    inputs=['result.json','state_arrays.npz','WICK_STEP4_SPECIALIZED.py','CIRCLE_THREE_STEP.py','CIRCLE_GRID_EXACT.py']
    result['provenance']=dict(prefix_directory=str(prefix),
        prefix_hashes={name:hashlib.sha256((prefix/name).read_bytes()).hexdigest() for name in inputs},
        source_sha256=hashlib.sha256(source).hexdigest(),command=[sys.executable,*sys.argv])
    np.savez(output/'leading_coefficients.npz',**{f'{family}_{step}':np.asarray(rows,dtype=LD)
        for family,by_step in coefficients.items() for step,rows in by_step.items()})
    (output/'result.json').write_text(json.dumps(result,indent=2,allow_nan=False)+'\n')
    print(json.dumps(result,allow_nan=False))


if __name__=='__main__':
    main()
