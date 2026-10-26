# Scoped tensor-train prototype audit

Date: 2026-10-18. The weighted tensor-train arithmetic, local compression-error
propagation, formal-source differentiation, and source-covariance extension
passed the static and small deterministic checks below. The driver transcribes
the supplied full-history recurrence. This does not certify a trajectory,
fitting, runtime feasibility, floating-point error, or accumulated feedback
error. No trajectory or trajectory output was read or run.

The authorized inputs were this study's `CIRCLE_WICK_TT.py`, the subsequently
available `CIRCLE_WICK_TT_DRIVER.py`, and the already assigned explicit
recurrence and sparse backend. Both TT files were read completely. Required
skills and process instructions were reused. Only this report was edited by
the reviewer; no author source was changed.

| Audited source | SHA256 |
|---|---|
| `CIRCLE_WICK_TT.py`, baseline arithmetic only | `4a0f2509ff5442ed6212e81ef45120ad669fe3482ba627493ed406dc174f9c22` |
| `CIRCLE_WICK_TT_DRIVER.py`, final static review and targeted check | `0ab83788ebe8c37c74ceb9b3a49fc69e577acb9e029c795d88cd5d88c09be9da` |

The engine was unfrozen after its baseline checks so that the author could
develop additional multiplication machinery. No later helper or source
revision inherits this audit. Driver guard and serialization fixes landed
during review; the final driver was read completely and its final targeted
check verified an unchanged hash before and after execution.

## Weighted arithmetic and error scope

Let the product quadrature grid have positive normalized weights
\(w_i=\prod_j w^{(j)}_{i_j}\). The stored tensor is
\(\widehat f_i=\sqrt{w_i}f_i\), where \(f_i\) is the polynomial's value at the
grid point. Each TT core contains its own factor \(\sqrt{w^{(j)}_{i_j}}\).
Ordinary tensor inner products therefore give the weighted grid pairing
\(\langle f,g\rangle_w=\sum_iw_if_ig_i\).

Addition uses TT block sums. Multiplication forms the Kronecker product of
the two core slices and divides by one square-root weight at that axis,
leaving exactly one weight factor. The `einsum` ordering and reshape use
the same pairing of left and right ranks, so there is no index permutation
error. Expectation contracts each core against its square-root weights.
Appending inactive axes appends the weighted constant-one core and preserves
the existing discrete norm, since each new axis has unit total weight.

For compression, the left QR sweep makes each left interface orthonormal.
During the right SVD sweep the already processed right interface is also
orthonormal. Consequently, in exact arithmetic, each discarded singular-value
tail is the norm of that cut's error in the full weighted tensor. The triangle
inequality bounds the complete round by the sum of those tails. The code
allocates the round's tolerance equally across cuts and raises `RankGate`
if the required rank exceeds the cap. The allocation is conservative; it is
not a claim that every globally tolerable rank-capped approximation can pass.
In particular, the code never substitutes the rank cap for the rank demanded
by its stated per-cut tolerance.

Write \(\widetilde f,\widetilde g\) for the stored approximations and suppose
\(\|f-\widetilde f\|_w\le e_f\),
\(\|g-\widetilde g\|_w\le e_g\). With
\(w_{\min}=\min_iw_i>0\), expansion of the product and
\(\|v\|_\infty\le\|v\|_w/\sqrt{w_{\min}}\) give

\[
\|fg-\widetilde f\widetilde g\|_w
\le e_f\|\widetilde g\|_\infty
   +e_g\|\widetilde f\|_\infty
   +e_fe_g/\sqrt{w_{\min}}.
\]

The implemented supremum estimate is the product of maximal Frobenius norms
of unweighted core slices. A scalar product of those slices is bounded by
that product, so this is a valid, potentially loose, grid supremum bound.
The last product-error term is evaluated in log form. The expectation error
is at most \(e_f\), and the pairing error is at most
\(e_f\|\widetilde g\|_w+e_g\|\widetilde f\|_w+e_fe_g\).
The implementation uses these formulas and retains prior error when rounding.
All assertions here are in exact arithmetic on the fixed discrete grid.

Floating SVD/QR errors, quadrature roots and weights, underflow, and arithmetic
roundoff are excluded. More importantly, later scalar coefficients and source
covariances are computed from approximate contractions and then treated as
fixed data. Their feedback errors are not propagated by `error_bound`.
The driver labels this limitation explicitly. A sum of reported local tails
is not a global trajectory enclosure. Bounds may become infinite, in which
case they remain honest but uninformative.

## Formal sources, history, and quadrature degree

`DAG.derivative` differentiates the original named variables by polynomial
rules before any Gaussian factorization. Scalar coefficients are constants.
`Evaluator` subsequently substitutes each named source's linear form in
independent Gaussian coordinates. These are the required operations in the
required order. A concrete test used
\(G_0=\xi_0\), \(G_2=0.4\xi_0+\sqrt{0.84}\xi_1\), and
\(P=G_0G_2^2\). It obtained
\(\mathbb E[\partial_{G_0}P]=1\) and
\(\mathbb E[\partial_{G_2}P]=0.8\). Differentiating the substituted expression
in \(\xi_0\) would instead give expectation 1.32, so this check distinguishes
the two operations.

For an existing factor \(L\), an old-new covariance block \(C\), and a new
block \(N\), `SourceBank.append` solves \(A=L^{-1}C\) and forms

\[
\begin{pmatrix}L&0\\A^\top&R\end{pmatrix},
\qquad RR^\top=N-A^\top A.
\]

The orientation gives exactly the requested joint covariance. Old source
linear forms remain byte-for-byte unchanged; fixed grids already include
future inactive axes. Thus old cached TT evaluations remain valid after
extension. Lower reverse sources occupy coordinates after the two independent
initial roots, preserving their independence. A failed innovation-rank gate
raises rather than dropping a covariance direction or adding a ridge.

The step-zero/one forward query is cached exactly. Forward response and
learned-matrix sums use historical reverse times \(1\le s<k\). Reverse
response derivatives use forward calls \(0,2,\ldots,k\), and reverse
learned-matrix sums again use \(1\le s<k\). Stored-field updates use the old
residual and old backward responses; same-step new responses are constructed
afterward. No history term or same-step dependency mismatch was found.
The final requested prediction is computed without its final lower backward
pass, which is explicitly reported by `terminal_backward_complete=False`.

The Gaussian order must cover the squared norm of every evaluated field,
not only its output expectation. A per-axis degree \(d\) requires an order
\(n\) with \(2d\le2n-1\), hence integer \(n\ge d+1\). For the lower initial
roots the maximal retained degree at horizon \(K\) is at most
\(2\cdot3^{K-1}\); for a reverse innovation introduced at time \(s<K\), it is
at most \(2\cdot3^{K-s-1}\). The schedule uses these degrees plus one.
An independent degree propagation treated each new Gaussian source as
depending on *all* preceding innovation axes, not just its newly added axes.
It verified the schedules for every supported horizon \(K=1,\ldots,5\):

| Horizon | Largest lower field degree | Largest upper field degree |
|---:|---:|---:|
| 1 | 2 | 3 |
| 2 | 6 | 6 |
| 3 | 18 | 11 |
| 4 | 54 | 22 |
| 5 | 162 | 43 |

All generated one-axis rules had positive finite binary64 weights in these
checks. The driver also applies its configurable axis-weight floor. This does
not bound the conditioning of the full product measure or TT arithmetic.
Runtime degree checks provide an additional explicit failure if metadata
exceeds the chosen quadrature order.

## Issue found and repaired during review

The initial driver stored possibly infinite error bounds in progress and
result dictionaries and then called `json.dumps(..., allow_nan=False)`.
An infinite bound could therefore prevent both progress and final structured
output even when the state values were finite. The final driver converts
nonfinite diagnostics to explicit strings, while checking actual contractions
and loss for finiteness. The repair passed strict-JSON serialization checks.
Invalid rank cutoffs, nonfinite tolerances, and noninteger resource guards
also receive explicit validation in the final driver.

No unresolved algebraic defect was found in the audited baseline paths.
This result does not certify the entire public API against arbitrary caller
mutation or malformed data. Resource checks are cooperative around dense
LAPACK operations and do not interrupt one long call. The cache-size budget
is a retained-cache bound, not a bound on all simultaneously live temporaries.
No end-to-end driver run was used to establish these conclusions.

## Exact deterministic checks

Working directory: `/home/amir/Codes/PDE`. The first check used a 120-entry
dense diagnostic grid and independent direct polynomial values. An initial
test tolerance of `.003` for a rank-one approximation correctly failed the
per-cut rank gate; the final test used `.005`, consistent with the two-cut
tolerance allocation. This was a test-parameter correction, not a source fix.

```bash
python -B - <<'PY'
import sys
from pathlib import Path
import numpy as np
sys.path.insert(0,str(Path('studies/three_input_tp_hitting_20261016').resolve()))
from CIRCLE_WICK_TT import Grid,TensorTrain as T,RankGate,DegreeGate
rng=np.random.default_rng(413); grid=Grid([6,5,4]); mesh=np.meshgrid(*grid.nodes,indexing='ij')
weight=grid.weights[0][:,None,None]*grid.weights[1][None,:,None]*grid.weights[2][None,None,:]
polys=[]
for _ in range(2):
    coeff=rng.normal(size=3); offset=float(rng.normal())
    linear=T.linear_form(grid,coeff,offset)
    dense=sum(c*x for c,x in zip(coeff,mesh))+offset
    polynomial=linear.mul(linear).add(linear.scale(.4)).add(T.constant(grid,1))
    target=dense**2+.4*dense+1
    assert np.max(abs(polynomial.to_dense()-target))<1e-11
    polys.append((polynomial,target))
a,av=polys[0]; b,bv=polys[1]
assert abs(a.expect()-np.sum(weight*av))<1e-12
assert abs(a.inner(b)-np.sum(weight*av*bv))<1e-11
assert np.max(abs(a.mul(b).to_dense()-av*bv))<1e-9
x=[T.coordinate(grid,j) for j in range(3)]; one=T.constant(grid,1)
p=one.add(x[0].mul(x[1]).scale(.002)); q=one.scale(2).add(x[1].mul(x[2]).scale(.003))
pr=p.round(atol=.005,rtol=0,max_rank=1); qr=q.round(atol=.007,rtol=0,max_rank=1)
checks=[]
for exact,approx in ((p,pr),(q,qr),(p.add(q),pr.add(qr)),(p.mul(q),pr.mul(qr)),(p.scale(-3),pr.scale(-3))):
    error=np.linalg.norm(exact.to_dense(weighted=True)-approx.to_dense(weighted=True))
    assert error<=approx.error_bound+2e-13,(error,approx.error_bound)
    checks.append((float(error),approx.error_bound))
value,bound=pr.inner(qr,return_error=True); assert abs(value-p.inner(q))<=bound+2e-13
value,bound=pr.expect(return_error=True); assert abs(value-p.expect())<=bound+2e-13
try: one.add(x[0].mul(x[1])).round(atol=1e-12,rtol=0,max_rank=1)
except RankGate: pass
else: raise AssertionError('rank cap did not fail')
try: T.coordinate(Grid([1]),0).norm()
except DegreeGate: pass
else: raise AssertionError('degree gate did not fail')
print({'dense_grid_shape':grid.orders,'weighted_arithmetic':'passed','propagated_errors_and_bounds':checks,'rank_gate':'passed','degree_gate':'passed','trajectory_runs':0})
PY
```

Observed output, exit status zero:

```text
{'dense_grid_shape': (6, 5, 4), 'weighted_arithmetic': 'passed', 'propagated_errors_and_bounds': [(0.00199999999999998, 0.002), (0.0029999999999999988, 0.0029999999999999996), (0.0036055512754639496, 0.004999999999999999), (0.0050000107999883065, 0.012222492088299081), (0.005999999999999972, 0.006)], 'rank_gate': 'passed', 'degree_gate': 'passed', 'trajectory_runs': 0}
```

The independent DAG, source, and degree check was:

```bash
python -B - <<'PY'
import json, sys
from pathlib import Path
import numpy as np
sys.path.insert(0,str(Path('studies/three_input_tp_hitting_20261016').resolve()))
import CIRCLE_WICK_TT_DRIVER as d
from CIRCLE_WICK_TT import Grid,TensorTrain
budget=d.Budget(30); dag=d.DAG(budget,10000); bank=d.SourceBank(3,budget)
bank.append([('G',0)],np.zeros((0,1)),[[1]],'initial')
g0=dag.variable(('G',0)); old=bank.forms[('G',0)].copy()
evaluator=d.Evaluator(dag,bank,Grid([5,5,3]),TensorTrain,budget,atol=1e-13,rtol=0,max_rank=8,max_cache_bytes=1000000,max_evaluations=10000)
assert abs(evaluator.inner(g0,g0)-1)<1e-12
cached=evaluator.evaluate(g0)
bank.append([('G',2)],[[.4]],[[1]],'second')
assert np.array_equal(old,bank.forms[('G',0)]) and evaluator.evaluate(g0) is cached
g2=dag.variable(('G',2)); polynomial=dag.mul(g0,dag.mul(g2,g2))
partial0=dag.derivative(polynomial,('G',0)); partial2=dag.derivative(polynomial,('G',2))
actual=[evaluator.moment(partial0),evaluator.moment(partial2)]
assert np.max(abs(np.array(actual)-[1.,.8]))<1e-12,actual
bank.append([('G',3)],[[.2],[.1]],[[1.2]],'third')
factor=np.vstack([bank.forms[name] for name in bank.names])
expected=np.array([[1,.4,.2],[.4,1,.1],[.2,.1,1.2]])
assert np.max(abs(factor@factor.T-expected))<1e-14
assert evaluator.evaluate(g0) is cached
singular=d.SourceBank(2,d.Budget(5)); singular.append([('a',)],np.zeros((0,1)),[[1]],'a')
try: singular.append([('b',)],[[1]],[[1]],'b')
except d.SourceRankGate: pass
else: raise AssertionError('singular source was silently retained or discarded')
checks=[]
for K in range(1,6):
    schedule=d.degree_schedule(K)
    # Degree propagation after whitening: every new source uses ALL older axes.
    lz=np.zeros(K,dtype=int); lz[0]=1; ld=np.zeros(K,dtype=int)
    lhist=[2*lz]; lmax=2*lz
    times=[0]+list(range(2,K+1)); uz=np.zeros(K,dtype=int); uz[0]=1
    uh=2*uz; uw=np.zeros(K,dtype=int); ud=[]; umax=uh.copy()
    for k in range(1,K+1):
        lz=np.maximum(lz,ld); lh=2*lz; lhist.append(lh); lmax=np.maximum(lmax,lh)
        uw=np.maximum(uw,uh)
        if k>1:
            source=np.zeros(K,dtype=int); source[:times.index(k)+1]=1
            uz=np.maximum(source,np.max(ud,axis=0))
        uh=2*uz; delta=uw+uz; ud.append(delta)
        umax=np.maximum.reduce([umax,uw,uz,uh,delta])
        if k<K:
            source=np.zeros(K,dtype=int); source[1:k+1]=1
            backward=np.maximum(source,np.max(lhist,axis=0)); ld=lz+backward
            lmax=np.maximum(lmax,ld)
    lower_orders=np.array([schedule['lower'][0]]+[schedule['lower'][2+3*j] for j in range(K-1)])
    upper_orders=np.array(schedule['upper_corrected_block_orders'])
    assert np.all(lower_orders>lmax),(K,lower_orders,lmax)
    assert np.all(upper_orders>umax),(K,upper_orders,umax)
    assert np.array_equal(umax,schedule['upper_field_degree_bounds'])
    Grid(schedule['lower']); Grid(schedule['upper'])
    checks.append({'K':K,'lower_max_degree':int(lmax.max()),'upper_max_degree':int(umax.max())})
encoded=json.dumps(d.diagnostic_json({'bound':float('inf'),'nested':[np.float64('nan')]}),allow_nan=False)
assert '+infinity' in encoded and 'NaN_diagnostic' in encoded
print({'formal_named_derivative_expectations':actual,'whitened_derivative_in_g0_would_be':1.32,'source_factor_and_cache':'passed','singular_source_gate':'passed','degree_checks':checks,'infinite_bound_serialization':'passed','trajectory_runs':0})
PY
```

Observed output, exit status zero:

```text
{'formal_named_derivative_expectations': [0.9999999999999993, 0.7999999999999997], 'whitened_derivative_in_g0_would_be': 1.32, 'source_factor_and_cache': 'passed', 'singular_source_gate': 'passed', 'degree_checks': [{'K': 1, 'lower_max_degree': 2, 'upper_max_degree': 3}, {'K': 2, 'lower_max_degree': 6, 'upper_max_degree': 6}, {'K': 3, 'lower_max_degree': 18, 'upper_max_degree': 11}, {'K': 4, 'lower_max_degree': 54, 'upper_max_degree': 22}, {'K': 5, 'lower_max_degree': 162, 'upper_max_degree': 43}], 'infinite_bound_serialization': 'passed', 'trajectory_runs': 0}
```

A final targeted check additionally ran the driver's existing static checks
after the independent checks, validated the repaired diagnostic conversion,
rejected invalid source cutoffs, and pinned the final hash:

```bash
python -B - <<'PY'
import hashlib, json, sys
from pathlib import Path
import numpy as np
source=Path('studies/three_input_tp_hitting_20261016/CIRCLE_WICK_TT_DRIVER.py')
before=hashlib.sha256(source.read_bytes()).hexdigest()
sys.path.insert(0,str(source.parent.resolve()))
import CIRCLE_WICK_TT_DRIVER as d
checks=d.static_algebra_checks()
assert json.loads(json.dumps(d.diagnostic_json({'error':float('inf')}),allow_nan=False))['error']=='+infinity'
for cutoff in (0.,-1.,float('nan'),float('inf'),1.):
    try: d.SourceBank(1,d.Budget(1),rank_cutoff=cutoff)
    except ValueError: pass
    else: raise AssertionError(cutoff)
after=hashlib.sha256(source.read_bytes()).hexdigest(); assert before==after
print({'driver_sha256':before,'static_checks':checks,'infinite_bound_serialization':'passed','invalid_source_cutoffs':'rejected','trajectory_runs':0})
PY
```

Observed output, exit status zero:

```text
{'driver_sha256': '0ab83788ebe8c37c74ceb9b3a49fc69e577acb9e029c795d88cd5d88c09be9da', 'static_checks': {'formal_derivative_error': 0.0, 'source_factor_error': 2.220446049250313e-16, 'checked': 'small DAG/degree/source-factor identities; no trajectory'}, 'infinite_bound_serialization': 'passed', 'invalid_source_cutoffs': 'rejected', 'trajectory_runs': 0}
```

## Separately scoped polynomial-projection helper audit

This follow-up covers the complete source
`CIRCLE_WICK_TT_POLYNOMIAL.py`, SHA256
`1f2caabadcaac370a942803bc2abb6f726ee0b4a944dfe2cfd0e1b024591bfc9`,
with the engine hash recorded above. It does not cover a projection-enabled
driver, any future helper revision, or any trajectory. The supervisor and
helper author disclosed a low-weight-node noise concern before this review;
no trajectory artifacts were read, and the test below was independently
constructed rather than copied from the helper's self-test.

No algebraic defect was found in this helper's stated fixed-polynomial-space
operation. Its numerical stabilization is not a floating-point certificate.

For an axis with standard-normal quadrature nodes \(x_i\), weights \(w_i\),
and known degree bound \(d<n\), the helper constructs
\[
 V_{ik}=\sqrt{w_i}\,\frac{\operatorname{He}_k(x_i)}{\sqrt{k!}},
 \qquad 0\leq k\leq d,
\]
where \(\operatorname{He}_k\) is the probabilists' Hermite polynomial.
The recurrence in `_columns` is the normalized Hermite recurrence applied
directly to weighted columns; it neither divides by small weights nor performs
a nodal QR. Gaussian quadrature exactness through degree \(2n-1\) implies
\(V^\mathsf{T}V=I\) in exact arithmetic, since \(2d\leq 2n-2\).
The finite implementation rejects nonfinite columns and a measured entrywise
orthogonality defect exceeding the specified tolerance.

Each core is transformed on its physical node index by
\(P=VV^\mathsf{T}\). Applying these maps to every core is precisely the
tensor-product map \(P_1\otimes\cdots\otimes P_m\) on the represented weighted
tensor, including for nonminimal or nonorthogonal TT representations. Thus it
fixes every tensor in the specified tensor-product polynomial space. If the
exact target \(F\) belongs to that space and \(\widehat F\) is an approximation,
then in exact arithmetic
\[
 \|F-(P_1\otimes\cdots\otimes P_m)\widehat F\|_2
 \leq \|F-\widehat F\|_2.
\]
Keeping an existing fixed-grid compression bound is therefore valid under the
same exact-arithmetic interpretation as the engine. This does not certify
the implemented approximate projector: finite basis defects, contractions,
node/weight error, and later numerical operations remain outside the bound.

The helper preserves the dynamically loaded TT class, degree metadata,
existing compression bound, and constant metadata, and creates new cores
without mutating its input. Degree and orthogonality failures are explicit.
The removed core Frobenius norms are gauge-dependent local diagnostics, not
an error bound for the represented tensor or a trajectory. Projection is an
identity only for the correctly specified known polynomial space: it cannot
repair an understated degree bound or an incorrect source recurrence.

The time guard is cooperative, as in the engine. The basis cache and temporary
projection arrays are not an aggregate memory certificate; the engine core
shape guard only bounds the represented cores. Supported-order tests below
are small, and no claim about arbitrary public API mutation or unbounded
quadrature orders is made.

### Independent helper unit command and observations

The following command checks a three-axis arbitrary-rank tensor against an
explicit dense tensor-product projection built with an independent polynomial
evaluation API. It also verifies identity on the known space, one explicit
error-norm contraction, a product, dynamic-class preservation, immutability,
basis defects through order 163, and mandatory input/degree/orthogonality
gates. A separate one-axis test adds a deterministic tail perturbation to
\(x^2-1\); its Gaussian fourth moment is
\(105-4\cdot15+6\cdot3-4+1=60\). This is an algebra check, not a population
trajectory or a horizon-feasibility experiment.

```bash
python -B - <<'PY'
import hashlib, importlib.util, math, sys
from pathlib import Path
import numpy as np
folder=Path('studies/three_input_tp_hitting_20261016').resolve()
path=folder/'CIRCLE_WICK_TT_POLYNOMIAL.py'
before=hashlib.sha256(path.read_bytes()).hexdigest()
spec=importlib.util.spec_from_file_location('audit_projection_engine',folder/'CIRCLE_WICK_TT.py')
e=importlib.util.module_from_spec(spec); spec.loader.exec_module(e)
sys.path.insert(0,str(folder))
import CIRCLE_WICK_TT_POLYNOMIAL as h
rng=np.random.default_rng(75219)
g=e.Grid([7,8,6]); degree=(2,3,1)
def basis(j,d):
    v=np.polynomial.hermite_e.hermevander(g.nodes[j],d)
    return g.sqrt_weights[j][:,None]*v/np.sqrt([math.factorial(k) for k in range(d+1)])[None,:]
v=[basis(j,d) for j,d in enumerate(degree)]
shapes=[(1,3,2),(2,4,3),(3,2,1)]
clean=[np.einsum('ik,akb->aib',q,.3*rng.standard_normal(s)) for q,s in zip(v,shapes)]
target=e.TensorTrain(g,clean,degree=degree)
noisy=[a+.02*rng.standard_normal(a.shape) for a in clean]
contaminated=e.TensorTrain(g,noisy,degree=degree)
reference=target.to_dense(weighted=True); noisy_dense=contaminated.to_dense(weighted=True)
true_error=float(np.linalg.norm(noisy_dense-reference))
contaminated=e.TensorTrain(g,noisy,degree=degree,error_bound=true_error)
restored=h.project(contaminated); restored_dense=restored.to_dense(weighted=True)
explicit=noisy_dense.copy()
for j,q in enumerate(v):
    explicit=np.moveaxis(np.tensordot(q@q.T,explicit,axes=(1,j)),0,j)
projection_error=float(np.max(abs(restored_dense-explicit)))
identity_error=float(np.max(abs(h.project(target).to_dense(weighted=True)-reference)))
assert projection_error<2e-15 and identity_error<2e-15
assert np.linalg.norm(restored_dense-reference)<=true_error+1e-14
assert type(restored) is e.TensorTrain and restored.degree==degree
assert restored.error_bound==true_error
assert all(np.array_equal(a,b) for a,b in zip(contaminated.cores,noisy))
squared=h.project(h.project(target).mul(h.project(target)))
sqrt_weight=np.einsum('i,j,k->ijk',*g.sqrt_weights)
assert np.max(abs(squared.to_dense(weighted=True)-reference**2/sqrt_weight))<2e-14
basis_checks=[]
for order in (3,7,19,55,163):
    rule=e.Grid([order]); q,defect=h._columns(rule.nodes[0].tobytes(),rule.weights[0].tobytes(),order-1)
    assert defect<1e-10 and np.isfinite(q).all()
    basis_checks.append((order,defect))
large=e.Grid([83]); x=e.TensorTrain.coordinate(large,0)
p=x.mul(x).add(e.TensorTrain.constant(large,-1))
corrupt=[p.cores[0].copy()]; corrupt[0][0,-1,0]+=2e-14
raw=e.TensorTrain(large,corrupt,degree=(2,)); fixed=h.project(raw)
raw4=raw.mul(raw).mul(raw.mul(raw)).expect()
fixed2=h.project(fixed.mul(fixed)); fixed4=h.project(fixed2.mul(fixed2)).expect()
assert abs(fixed4-60)<2e-10 and abs(raw4-60)>1e3
for tolerance in (0.,-1.,float('nan'),float('inf')):
    try: h.project(target,orthogonality_tolerance=tolerance)
    except ValueError: pass
    else: raise AssertionError(tolerance)
try: h.project(e.TensorTrain(e.Grid([3]),[np.ones((1,3,1))],degree=(3,)))
except e.DegreeGate: pass
else: raise AssertionError('missing degree gate')
try: h.project(target,orthogonality_tolerance=1e-30)
except e.NumericalGate: pass
else: raise AssertionError('missing orthogonality gate')
assert hashlib.sha256(path.read_bytes()).hexdigest()==before
print({'helper_sha256':before,'dynamic_class_identity':'passed','dense_tensor_product_projection_max_error':projection_error,'known_space_identity_max_error':identity_error,'input_error':true_error,'projected_error':float(np.linalg.norm(restored_dense-reference)),'basis_checks':basis_checks,'contaminated_centered_square_fourth_moment':raw4,'restored_centered_square_fourth_moment':fixed4,'invalid_tolerance_degree_orthogonality_gates':'passed','trajectory_runs':0})
PY
```

Observed output, exit status zero:

```text
{'helper_sha256': '1f2caabadcaac370a942803bc2abb6f726ee0b4a944dfe2cfd0e1b024591bfc9', 'dynamic_class_identity': 'passed', 'dense_tensor_product_projection_max_error': 3.469446951953614e-17, 'known_space_identity_max_error': 4.8138576458356397e-17, 'input_error': 0.059683154689466895, 'projected_error': 0.046570581638330485, 'basis_checks': [(3, 2.220446049250313e-16), (7, 5.10702591327572e-15), (19, 1.3387456316968615e-14), (55, 8.892886427247504e-14), (163, 5.484501741648273e-14)], 'contaminated_centered_square_fourth_moment': 3021425316.4697256, 'restored_centered_square_fourth_moment': 60.00000000000015, 'invalid_tolerance_degree_orthogonality_gates': 'passed', 'trajectory_runs': 0}
```

## Separately scoped zip-up multiplication audit

The initial complete reviewed source is `CIRCLE_WICK_TT_ZIP.py`, SHA256
`70e8b171384dc5c2dc39d85fffd23c5ab08adf14243d257b708a160cc798107a`,
with baseline engine SHA256
`4a0f2509ff5442ed6212e81ef45120ad669fe3482ba627493ed406dc174f9c22`.
The author froze this version before review. No trajectories, trajectory
artifacts, or modified driver were inspected. The bounded tests below were
constructed independently of the helper's existing self-test.

No core contraction or exact-arithmetic compression-bound defect was found.
One boundary-input defect was found: for positive subnormal tolerance,
`math.log(tolerance / cuts)` can receive zero after division underflow, raising
an unrelated `ValueError`. This was reported before the author was released
to patch it; the initial tests and any subsequent correction are distinguished
below. At ordinary tested tolerances, insufficient ranks fail explicitly.

### Algebra and bound

Let the weighted cores of the two operands be \(A_j(i)\) and \(B_j(i)\),
where \(j\) indexes axes, \(i\) indexes a node, and the axis weight is
\(w_{j,i}>0\). The uncompressed weighted product core is
\[
 C_j(i)=\frac{A_j(i)\otimes B_j(i)}{\sqrt{w_{j,i}}}.
\]
The two contraction branches correctly form the current compressed-prefix
matrix without materializing all of \(C_j\). In particular, the carry index
order is `(retained_prefix, left_operand_bond, right_operand_bond)`; the
flattened right index pairs the left operand bond before the right operand
bond. This agrees with the subsequent SVD carry reshape.

The helper computes each \(\log\|C_j\|_F\) using the identity
\[
 \|C_j\|_F^2
 =\sum_i\frac{\|A_j(i)\|_F^2\,\|B_j(i)\|_F^2}{w_{j,i}},
\]
with max-scaled slice norms and a log-sum-exp. If \(R_j\) is the unchanged
suffix mapping after cut \(j\), repeated submultiplicativity gives
\[
 \|R_j\|_2\leq\|R_j\|_F
 \leq \prod_{k>j}\|C_k\|_F.
\]
The accepted left-prefix cores are left-orthonormal SVD factors. Therefore a
discarded local SVD tail of Frobenius norm \(\delta_j\) changes the represented
tensor by at most \(\delta_j\prod_{k>j}\|C_k\|_F\). Summing these contributions
bounds the total zip-up compression error by the triangle inequality. This
does not require the original operand cores to be orthonormal, but poor TT
gauges may make the suffix bound very conservative and cause a rank rejection.

The requested absolute budget is explicitly
\[
 \varepsilon=\texttt{atol}
       +\texttt{rtol}\,\|\widehat f\|_2\|\widehat g\|_2,
\]
where \(\widehat f,\widehat g\) are the supplied operand tensors. This is
not a relative-error guarantee with denominator
\(\|\widehat f\widehat g\|_2\); the source and output metadata say so. Each
cut receives \(\varepsilon/(m-1)\), using the suffix bound to determine its
local tolerance. A cap below the required retained rank raises `RankGate`
rather than forcing truncation. The final summed bound is checked against
the budget. Existing operand compression bounds are propagated by the same
fixed-grid product inequality as the baseline engine and then increased by
this operation's discarded-tail sum. The zero-core product branch retains
the propagated input error instead of silently resetting it.

The degree gate \(d_j<n_j\) guarantees exact Gaussian integration of the
product tensor's squared polynomial degree, under the stated polynomial
metadata and exact-arithmetic quadrature model. It is stricter than merely
requiring an expectation to fit the quadrature rule. Floating-point SVD,
underflow/overflow in bound calculations, quadrature error, and external
scalar/covariance feedback are not certified. In particular, a recorded zero
discarded tail does not imply bitwise exact multiplication.

The allocation guards check the explicit contraction intermediates, the local
matrix, the carry, and retained core shapes before the corresponding large
arrays are allocated. For comparable retained and operand ranks, the local
matrix has order \(nr^3\), rather than the raw product core's \(nr^4\).
The `4 * matrix_entries` working-memory estimate is not a hard bound on all
NumPy/LAPACK allocations, allocator retention, or process memory. Time limits
remain cooperative; one dense linear-algebra call is not interrupted.

### Independent initial-version unit command

```bash
python -B - <<'PY'
import hashlib, importlib.util, math, sys
from pathlib import Path
import numpy as np
folder=Path('studies/three_input_tp_hitting_20261016').resolve()
path=folder/'CIRCLE_WICK_TT_ZIP.py'; before=hashlib.sha256(path.read_bytes()).hexdigest()
spec=importlib.util.spec_from_file_location('audit_zip_engine',folder/'CIRCLE_WICK_TT.py')
e=importlib.util.module_from_spec(spec); spec.loader.exec_module(e)
sys.path.insert(0,str(folder)); import CIRCLE_WICK_TT_ZIP as z
rng=np.random.default_rng(91671); g=e.Grid([7,6,5,4]); T=e.TensorTrain
basis=[np.stack([w,w*x],axis=1) for x,w in zip(g.nodes,g.sqrt_weights)]
def random_train(ranks):
    cores=[np.einsum('ik,akb->aib',v,.3*rng.standard_normal((a,2,b))) for v,a,b in zip(basis,ranks[:-1],ranks[1:])]
    return T(g,cores,degree=(1,)*4)
p=random_train([1,2,3,2,1]); q=random_train([1,3,2,2,1]); raw=p.mul(q)
reference=raw.to_dense(weighted=True)
local_logs=[z._log_local_frobenius(a,b,w) for a,b,w in zip(p.cores,q.cores,g.weights)]
for log,c in zip(local_logs,raw.cores):
    assert abs(log-math.log(float(np.linalg.norm(c))))<2e-14
suffix=raw.cores[-1][...,0]
environment_checks=[]
for j in range(g.dimension-2,-1,-1):
    exact_frobenius=float(np.linalg.norm(suffix))
    bound=math.exp(sum(local_logs[j+1:]))
    assert exact_frobenius<=bound*(1+2e-14)
    environment_checks.append((j,exact_frobenius,bound))
    suffix=np.tensordot(raw.cores[j],suffix,axes=(2,0))
checks=[]
for tolerance in (0.,1e-13,1e-5,.002,.05):
    result=z.multiply_round(p,q,atol=tolerance,rtol=0,max_rank=36)
    error=float(np.linalg.norm(reference-result.to_dense(weighted=True)))
    assert error<=result.last_rounding_error+3e-14
    assert result.last_rounding_error<=tolerance*(1+1e-12)
    assert type(result) is T and result.degree==(2,)*4
    assert all(r<=36 for r in result.ranks)
    checks.append((tolerance,error,result.last_rounding_error,result.ranks))
assert any(bound>1e-6 for _,_,bound,_ in checks)
try: z.multiply_round(p,q,atol=1e-13,rtol=0,max_rank=1)
except e.RankGate: pass
else: raise AssertionError('missing rank gate')
scaled=z.multiply_round(p,q,atol=.001,rtol=.2,max_rank=36)
assert abs(scaled.round_info['absolute_budget']-(.001+.2*p.norm()*q.norm()))<1e-15
h=e.Grid([5,5,5]); x=[T.coordinate(h,j) for j in range(3)]; one=T.constant(h,1)
a=one.add(x[0].mul(x[1]).scale(.002)); b=one.scale(2).add(x[1].mul(x[2]).scale(.003))
ahat=a.round(atol=.005,rtol=0,max_rank=1); bhat=b.round(atol=.007,rtol=0,max_rank=1)
product=z.multiply_round(ahat,bhat,atol=1e-12,rtol=0,max_rank=1)
propagated_error=float(np.linalg.norm(a.mul(b).to_dense(weighted=True)-product.to_dense(weighted=True)))
assert propagated_error<=product.error_bound+2e-14
zero_approx=T(h,T.constant(h,0).cores,degree=(1,1,1),error_bound=.001)
zero=z.multiply_round(zero_approx,one.scale(2),atol=0,rtol=0,max_rank=1)
assert zero.norm()==0 and zero.error_bound>=.002-1e-16
bounded=e.Grid([7,7,7],max_core_entries=2000,max_total_entries=50000)
r=T.linear_form(bounded,[1,2,-3]).add(T.linear_form(bounded,[.5,-1,2])).add(T.linear_form(bounded,[2,.3,-.2]))
try: r.mul(r)
except e.ResourceGate: pass
else: raise AssertionError('raw product unexpectedly fits')
compact=z.multiply_round(r,r,atol=1e-9,rtol=0,max_rank=12)
assert abs(compact.expect()-15.38)<2e-10 and compact.round_info['max_matrix_entries']<=2000
try: z.multiply_round(T.coordinate(e.Grid([2]),0),T.coordinate(e.Grid([2]),0))
except e.DegreeGate: pass
else: raise AssertionError('missing degree gate')
for cap in (0,-1,True,1.5):
    try: z.multiply_round(p,q,max_rank=cap)
    except ValueError: pass
    else: raise AssertionError(cap)
assert hashlib.sha256(path.read_bytes()).hexdigest()==before
print({'zip_sha256':before,'local_core_norm_and_suffix_bounds':environment_checks,'dense_errors_and_reported_bounds':checks,'propagated_input_error':propagated_error,'propagated_bound':product.error_bound,'zero_product_bound':zero.error_bound,'raw_product_resource_gate':'raised','zip_max_matrix_entries':compact.round_info['max_matrix_entries'],'mandatory_rank_degree_input_gates':'passed','reference_scale_semantics':'passed','trajectory_runs':0})
PY
```

Observed output, exit status zero:

```text
{'zip_sha256': '70e8b171384dc5c2dc39d85fffd23c5ab08adf14243d257b708a160cc798107a', 'local_core_norm_and_suffix_bounds': [(2, 0.16305788561949858, 0.1630578856194986), (1, 0.024946301076373165, 0.11314559411389198), (0, 0.012283308042065951, 0.1536002329503246)], 'dense_errors_and_reported_bounds': [(0.0, 1.0017316674748403e-17, 0.0, (6, 6, 4)), (1e-13, 8.220313664181025e-18, 1.5303981472359097e-17, (3, 6, 4)), (1e-05, 8.220313664181025e-18, 1.5303981472359097e-17, (3, 6, 4)), (0.002, 0.00047457484254027915, 0.000594773637643013, (3, 6, 3)), (0.05, 0.007553949712594494, 0.030131056894781568, (3, 2, 1))], 'propagated_input_error': 0.005000010799988365, 'propagated_bound': 0.0120233501117911, 'zero_product_bound': 0.0020000000000000005, 'raw_product_resource_gate': 'raised', 'zip_max_matrix_entries': 756, 'mandatory_rank_degree_input_gates': 'passed', 'reference_scale_semantics': 'passed', 'trajectory_runs': 0}
```

### Boundary-input defect reproducer

This command was run against the initial frozen hash, before the above main
test, and triggered the defect reported to the author:

```bash
python -B - <<'PY'
import sys
from pathlib import Path
sys.path.insert(0,str(Path('studies/three_input_tp_hitting_20261016').resolve()))
from CIRCLE_WICK_TT import Grid, TensorTrain
from CIRCLE_WICK_TT_ZIP import multiply_round
g=Grid([3,3,3]); one=TensorTrain.constant(g,1)
try:
    out=multiply_round(one,one,atol=5e-324,rtol=0,max_rank=1)
    print({'tiny_positive_absolute_tolerance':'returned','value':out.expect()})
except Exception as exc:
    print({'tiny_positive_absolute_tolerance':'rejected','exception_type':type(exc).__name__,'message':str(exc)})
PY
```

Observed output, exit status zero:

```text
{'tiny_positive_absolute_tolerance': 'rejected', 'exception_type': 'ValueError', 'message': 'math domain error'}
```

### Corrected zip-up version and regression

The final complete source was reread at SHA256
`72122c3b4c265d83036652afe5af87a3de21e20097d3b5525512d5f01ce6f327`.
The production change replaces `log(tolerance / cuts)` with
`log(tolerance) - log(cuts)` for positive tolerance; a self-test regression was
also added. The independently constructed main test above was rerun against
this final hash with identical numerical observations. Independent subnormal
tests in dimensions one through five returned the constant product correctly,
and a nontrivial product still rejected an insufficient rank cap. Thus the
identified boundary-input defect is repaired in this final version; no
unresolved algebraic defect was found within this audit's scope. This verdict
does not certify floating arithmetic, later driver integration, or trajectories.

The exact follow-up command was:

```bash
awk '/^### Independent initial-version unit command$/ {section=1; next} section && /^python -B -/ {script=1; next} script && /^PY$/ {exit} script {print}' studies/three_input_tp_hitting_20261016/WICK_TT_AUDIT.md | python -B -
python -B - <<'PY'
import hashlib, sys
from pathlib import Path
sys.path.insert(0,str(Path('studies/three_input_tp_hitting_20261016').resolve()))
from CIRCLE_WICK_TT import Grid, TensorTrain, RankGate
from CIRCLE_WICK_TT_ZIP import multiply_round
path=Path('studies/three_input_tp_hitting_20261016/CIRCLE_WICK_TT_ZIP.py')
before=hashlib.sha256(path.read_bytes()).hexdigest()
values=[]
for dimension in range(1,6):
    grid=Grid([3]*dimension); one=TensorTrain.constant(grid,1)
    result=multiply_round(one,one,atol=5e-324,rtol=0,max_rank=1)
    assert abs(result.expect()-1)<3e-15
    values.append((dimension,result.expect(),result.last_rounding_error))
grid=Grid([3,3,3]); p=TensorTrain.linear_form(grid,[1,2,3])
try: multiply_round(p,p,atol=5e-324,rtol=0,max_rank=1)
except RankGate: pass
else: raise AssertionError('subnormal tolerance failed to enforce rank gate')
assert hashlib.sha256(path.read_bytes()).hexdigest()==before
print({'zip_sha256':before,'subnormal_constant_products':values,'subnormal_nontrivial_rank_gate':'passed','trajectory_runs':0})
PY
```

Both checks exited zero. The first output is the initial main-test output
above with only `zip_sha256` changed to the final hash; every reported numeric
value was unchanged. The second output was:

```text
{'zip_sha256': '72122c3b4c265d83036652afe5af87a3de21e20097d3b5525512d5f01ce6f327', 'subnormal_constant_products': [(1, 1.0, 0.0), (2, 1.0, 0.0), (3, 1.0, 0.0), (4, 1.0, 0.0), (5, 1.0, 0.0)], 'subnormal_nontrivial_rank_gate': 'passed', 'trajectory_runs': 0}
```

## Separately scoped direct-function source-factor audit

The complete driver was read at frozen SHA256
`75f495164c2fd7b5e6c322787e010748ca46522e5faa3be15d45f95d9fb24031`.
This follow-up reviews `SourceBank.append_functions`, its evaluator support,
the optional source-factor/projection/zip wiring, historical-source
preservation, and formal-source differentiation. The baseline engine and the
projection/zip helpers retain their separately recorded hashes and caveats.
No trajectory was executed or inspected. This is a scoped implementation
follow-up, not a fresh promotion review or a trajectory-accuracy certificate.

No scoped algebraic defect was found. All three options remain default-off.
The source-factor option explicitly records that the old Schur-complement
`rank_cutoff` is not used; its machine-resolution and orthogonality guards are
reported instead. Zip product compression has its own statistics and retains
its separately stated operand-norm-product reference budget; ordinary output
rounding still follows. Enabled helper sources are included in CLI source
snapshots and hashes.

### Source-factor construction and its limits

Let \(F_j\) be the response functions, all represented in one opposite-layer
Gaussian space. The two-pass modified Gram--Schmidt procedure constructs
orthonormal functions \(Q_i\) and a lower triangular matrix \(L\) such that,
in exact arithmetic without compression,
\[
 F_j=\sum_{i\leq j}L_{ji}Q_i,
 \qquad \mathbb E[Q_iQ_k]=\delta_{ik},
 \qquad \mathbb E[F_jF_k]=(LL^\mathsf T)_{jk}.
\]
Both reorthogonalization passes add their coefficients to the same row of
\(L\); the final residual norm supplies the positive diagonal. These are
uncentered function inner products, not centered covariances of the response
functions. The Gaussian sources themselves are defined separately as
\(G_j=\sum_iL_{ji}\xi_i\) using the destination bank's independent standard
normal coordinates \(\xi_i\). The code does not substitute the functions
\(Q_i\) themselves for those independent Gaussian coordinates.

The integration direction is correct: the upper forward-source bank factors
the lower `H1` functions using the lower evaluator, while the lower reverse
source bank factors the upper `Delta2` functions using the upper evaluator.
The saved orthonormal functions therefore live in the opposite evaluator's
fixed Gaussian grid. The initial lower root offset is respected. Old source
forms and old factor entries are copied without modification; old basis
objects and their immutable cores are retained. Since all grids include fixed
future axes, old cached source tensors remain valid after an extension.

The factorization and acceptance gates run before new coefficient rows and
basis objects are committed; a diagnostic may already have been appended when
one of these gates fails. A final wall-time check follows the commit, so a
wall-time stop need not be an atomic rollback. No persistent restart interface
is claimed. Persistent basis storage is charged to the evaluator's cache
budget, with ordinary cached tensors evicted if necessary. This is a
retained-storage accounting guard, not a bound on all transient tensors during
an extension.

Finite TT subtraction/rounding means the displayed exact factorization may
hold only approximately for the numerical response functions. The code records
residual compression bounds, local rounding additions, orthogonality defects,
and direct-norm-versus-factor discrepancies. Its acceptance floor is a
machine-resolution heuristic, not a bound based on accumulated compression or
floating-point errors. In particular, accepting a small residual does not
prove that the exact mathematical functions have that rank or covariance.
This limitation is explicitly recorded by `residual_rank_certified=False`;
the audit does not strengthen that claim.

The formal DAG is unchanged by the option. Named-source partials are formed
by `DAG.derivative` before the evaluator maps source variables through the
bank. Gram--Schmidt coefficients, covariance parameters, and previously
computed scalar responses are held fixed under these formal partials. The
test below distinguishes this derivative from differentiation in a whitened
coordinate.

### Independent direct-function unit command

For independent standard normals \(X,Y,Z\), the test uses
\[
 F_0=1+X,\qquad F_1=2F_0+10^{-8}Y,
 \qquad F_2=-0.4F_0+0.3Y+Z.
\]
The second innovation has norm \(10^{-8}\), although its squared contribution
is \(10^{-16}\) beside an order-one Gram entry. The nonzero mean in \(F_0\)
also discriminates uncentered Gram factorization from inadvertent centering.
One source is appended first and the remaining two together; historical rows,
basis cores, and a cached old source are then checked for exact preservation.
The checks run with neither helper, with projection alone, and with both
projection and zip multiplication. They never call the trajectory runner.

```bash
python -B - <<'PY'
import hashlib, sys
from pathlib import Path
import numpy as np
folder=Path('studies/three_input_tp_hitting_20261016').resolve(); sys.path.insert(0,str(folder))
import CIRCLE_WICK_TT_DRIVER as d
path=folder/'CIRCLE_WICK_TT_DRIVER.py'; before=hashlib.sha256(path.read_bytes()).hexdigest()
e=d._engine(); eps=1e-8; observations=[]
for projection,zip_product in ((False,False),(True,False),(True,True)):
    budget=d.Budget(20); dag=d.DAG(budget)
    inputs=d.SourceBank(3,budget)
    for j in range(3): inputs.independent(('x',j),j)
    grid=e.Grid([7,6,5]); x=[dag.variable(('x',j)) for j in range(3)]
    kwargs=dict(atol=0.,rtol=1e-14,max_rank=24,max_cache_bytes=2000000,max_evaluations=10000,
                projector=d._projection_helper().project if projection else None,
                zip_multiplier=d._zip_helper().multiply_round if zip_product else None)
    evaluator=d.Evaluator(dag,inputs,grid,e.TensorTrain,budget,**kwargs)
    f0=dag.add(dag.one,x[0]); f1=dag.add(dag.scale(f0,2),dag.scale(x[1],eps))
    f2=dag.add(dag.scale(f0,-.4),dag.scale(x[1],.3),x[2])
    bank=d.SourceBank(4,budget,root_offset=1); bank.independent(('fixed',),0)
    bank.append_functions([('G',0)],[f0],evaluator,'unit_first')
    saved_factor=bank.factor.copy(); saved_form=bank.forms[('G',0)].copy()
    saved_basis=bank.function_basis[0]; saved_cores=[a.copy() for a in saved_basis.cores]
    upper_dag=d.DAG(budget); upper_grid=e.Grid([3,5,5,5])
    upper=d.Evaluator(upper_dag,bank,upper_grid,e.TensorTrain,budget,**kwargs)
    g0=upper_dag.variable(('G',0)); cached=upper.evaluate(g0)
    bank.append_functions([('G',1),('G',2)],[f1,f2],evaluator,'unit_extension')
    assert np.array_equal(saved_factor,bank.factor[:1,:1])
    assert np.array_equal(saved_form,bank.forms[('G',0)])
    assert bank.function_basis[0] is saved_basis
    assert all(np.array_equal(a,b) for a,b in zip(saved_cores,saved_basis.cores))
    assert upper.evaluate(g0) is cached
    assert bank.forms[('fixed',)][0]==1 and all(bank.forms[name][0]==0 for name in bank.names)
    coefficients=np.array([[1,1,0,0],[2,2,eps,0],[-.4,-.4,.3,1.]])
    expected=coefficients@coefficients.T
    error=float(np.max(abs(bank.factor@bank.factor.T-expected)))
    assert error<2e-12 and abs(bank.factor[1,1]-eps)<5e-14
    basis_gram=np.array([[evaluator.tensor_inner(a,b) for b in bank.function_basis] for a in bank.function_basis])
    assert np.max(abs(basis_gram-np.eye(3)))<1e-10
    assert evaluator.source_basis_bytes==sum(a.nbytes for t in bank.function_basis for a in t.cores)
    g1=upper_dag.variable(('G',1)); polynomial=upper_dag.mul(g0,upper_dag.mul(g1,g1))
    partial0=upper_dag.derivative(polynomial,('G',0)); partial1=upper_dag.derivative(polynomial,('G',1))
    derivatives=(upper.moment(partial0),upper.moment(partial1))
    assert abs(derivatives[0]-8)<2e-11 and abs(derivatives[1]-8)<2e-11
    whitened=bank.factor[0,0]*expected[1,1]+2*bank.factor[1,0]*expected[0,1]
    assert abs(whitened-derivatives[0])>20
    old_names=list(bank.names); old_factor=bank.factor.copy(); old_forms={k:v.copy() for k,v in bank.forms.items()}
    try: bank.append_functions([('duplicate_function',)],[f0],evaluator,'unit_dependent')
    except d.ResourceGate:
        # The bank is full; repeat the dependence test below with extra capacity.
        pass
    enlarged=d.SourceBank(5,budget)
    enlarged.append_functions([('A',)],[f0],evaluator,'unit_dependence_initial')
    try: enlarged.append_functions([('B',)],[f0],evaluator,'unit_dependence_repeat')
    except d.SourceRankGate: pass
    else: raise AssertionError('exactly dependent function accepted')
    assert enlarged.names==[('A',)] and enlarged.factor.shape==(1,1)
    assert old_names==bank.names and np.array_equal(old_factor,bank.factor)
    assert all(np.array_equal(v,bank.forms[k]) for k,v in old_forms.items())
    observations.append({'projection':projection,'zip':zip_product,'factor_Gram_max_error':error,
                         'small_innovation':float(bank.factor[1,1]),
                         'basis_orthogonality_max_error':float(np.max(abs(basis_gram-np.eye(3)))),
                         'named_partial_expectations':derivatives,'whitened_coordinate_partial_expectation':float(whitened)})
assert hashlib.sha256(path.read_bytes()).hexdigest()==before
print({'driver_sha256':before,'MGS_checks':observations,'historical_rows_basis_and_cache':'unchanged','root_offset':'preserved','exact_dependence':'mandatory_stop','trajectory_runs':0})
PY
```

Observed output, exit status zero:

```text
{'driver_sha256': '75f495164c2fd7b5e6c322787e010748ca46522e5faa3be15d45f95d9fb24031', 'MGS_checks': [{'projection': False, 'zip': False, 'factor_Gram_max_error': 8.881784197001252e-15, 'small_innovation': 9.999999643632059e-09, 'basis_orthogonality_max_error': 4.1197773256159274e-16, 'named_partial_expectations': (7.9999999999999964, 7.9999999999999885), 'whitened_coordinate_partial_expectation': 33.94112549695429}, {'projection': True, 'zip': False, 'factor_Gram_max_error': 9.769962616701378e-15, 'small_innovation': 1.0000000336988215e-08, 'basis_orthogonality_max_error': 1.5543122344752192e-15, 'named_partial_expectations': (7.999999999999962, 7.999999999999937), 'whitened_coordinate_partial_expectation': 33.94112549695427}, {'projection': True, 'zip': True, 'factor_Gram_max_error': 9.769962616701378e-15, 'small_innovation': 1.0000000336988215e-08, 'basis_orthogonality_max_error': 1.5543122344752192e-15, 'named_partial_expectations': (7.999999999999967, 7.999999999999943), 'whitened_coordinate_partial_expectation': 33.94112549695427}], 'historical_rows_basis_and_cache': 'unchanged', 'root_offset': 'preserved', 'exact_dependence': 'mandatory_stop', 'trajectory_runs': 0}
```

## Exact one-variable conditioning diagnostic

The complete assigned source `WICK_POLYNOMIAL_CONDITIONING.py` was reviewed
at SHA256 `4f896c4c5da1dd31f49d5627c5d6003fc1a34b0a94f91fb7d84b2930e7369caa`.
No algebraic defect was found. This diagnostic does not supply trajectory
evidence or establish that an observed numerical error has its proposed form.

For a standard normal \(X\), let
\(h_n(X)=\operatorname{He}_n(X)/\sqrt{n!}\). The finite product identity is
\[
 \operatorname{He}_m\operatorname{He}_n
 =\sum_{r=0}^{\min(m,n)}r!\binom mr\binom nr
       \operatorname{He}_{m+n-2r}.
\]
Orthogonality, \(\mathbb E[\operatorname{He}_k^2]=k!\), therefore gives
\[
 \mathbb E[h_n^4]
 =\sum_{r=0}^n
   \frac{(n!)^2(2n-2r)!}{(r!)^2((n-r)!)^4},
\]
which is exactly the implemented `Fraction` formula. If a perturbation is
\(\varepsilon h_n\), its Gaussian norm is \(|\varepsilon|\), whereas its
squared function has norm
\(\varepsilon^2\sqrt{\mathbb E[h_n^4]}\). The diagnostic correctly labels
its displayed exponential/logarithm values as binary64 approximations to
quantities defined by exact rational moments.

For later coefficient arithmetic with stored coefficient
\(\widehat c_k=\rho^k c_k\), the normalized product coefficient at
\(\ell=m+n-2r\) is
\[
 \frac{\sqrt{m!n!\ell!}}{r!(m-r)!(n-r)!}\,\rho^{-2r}.
\]
This follows by normalizing the finite identity and multiplying by
\(\rho^{\ell-m-n}\). It is a finite-degree identity, not an assertion that
an infinite Hermite coefficient space is a multiplication algebra with a
degree-independent bound.

The following independent test constructs the Hermite polynomials by their
integer coefficient recurrence, integrates their fourth powers directly using
integer Gaussian moments, and checks all 49 finite product identities with
\(0\leq m,n\leq6\). It does not call `diagnostic()` or any trajectory runner.

```bash
python -B - <<'PY'
from fractions import Fraction
import hashlib, math, sys
from pathlib import Path
folder=Path('studies/three_input_tp_hitting_20261016').resolve(); sys.path.insert(0,str(folder))
import WICK_POLYNOMIAL_CONDITIONING as c
path=folder/'WICK_POLYNOMIAL_CONDITIONING.py'; before=hashlib.sha256(path.read_bytes()).hexdigest()
def add(a,b):
    out=[0]*max(len(a),len(b))
    for j,value in enumerate(a): out[j]+=value
    for j,value in enumerate(b): out[j]+=value
    return out
def scale(a,t): return [t*x for x in a]
def mul(a,b):
    out=[0]*(len(a)+len(b)-1)
    for j,x in enumerate(a):
        for k,y in enumerate(b): out[j+k]+=x*y
    return out
def normal_moment(k):
    return 0 if k%2 else math.factorial(k)//(2**(k//2)*math.factorial(k//2))
hermite=[[1],[0,1]]
for degree in range(1,12): hermite.append(add([0]+hermite[-1],scale(hermite[-2],-degree)))
rows=[]
for degree in range(11):
    square=mul(hermite[degree],hermite[degree]); fourth=mul(square,square)
    expected=Fraction(sum(value*normal_moment(k) for k,value in enumerate(fourth)),math.factorial(degree)**2)
    actual=c.fourth_moment(degree); assert actual==expected
    rows.append((degree,str(actual)))
for m in range(7):
    for n in range(7):
        expansion=[0]*(m+n+1)
        for r in range(min(m,n)+1):
            expansion=add(expansion,scale(hermite[m+n-2*r],math.factorial(r)*math.comb(m,r)*math.comb(n,r)))
        assert expansion==mul(hermite[m],hermite[n])
for bad in (-1,.5,True):
    try: c.fourth_moment(bad)
    except ValueError: pass
    else: raise AssertionError(bad)
assert hashlib.sha256(path.read_bytes()).hexdigest()==before
print({'conditioning_sha256':before,'fourth_moments_from_direct_integer_polynomials':rows,'finite_Hermite_linearization_pairs':49,'invalid_degree_gates':'passed','trajectory_runs':0})
PY
```

Observed output, exit status zero:

```text
{'conditioning_sha256': '4f896c4c5da1dd31f49d5627c5d6003fc1a34b0a94f91fb7d84b2930e7369caa', 'fourth_moments_from_direct_integer_polynomials': [(0, '1'), (1, '3'), (2, '15'), (3, '93'), (4, '639'), (5, '4653'), (6, '35169'), (7, '272835'), (8, '2157759'), (9, '17319837'), (10, '140668065')], 'finite_Hermite_linearization_pairs': 49, 'invalid_degree_gates': 'passed', 'trajectory_runs': 0}
```

## Separately scoped scaled-Hermite coefficient backend audit

The complete initial frozen `CIRCLE_WICK_TT_HERMITE.py` was reviewed at SHA256
`10bc742dd9bc37777e780ebff48f76781372e47fbbcf217d1f970f28e5e35f42`,
with baseline engine `4a0f2509ff5442ed6212e81ef45120ad669fe3482ba627493ed406dc174f9c22`.
The complete coefficient-integrated driver was also read at SHA256
`9846d8a62872648f0b3f1b67691797eba4ac583411596307c41adbf639932bfc`.
The following algebra verdict and initial tests apply to those versions;
resource-accounting corrections and final-version regression are qualified
separately below. No trajectory runner or trajectory output was used.

No coefficient normalization, finite-product, moment, or compression-bound
algebra defect was found. A resource-accounting gap was disclosed by the author
and independently confirmed in the complete source: the initial full-array
Gaunt norm calculation allocates norm scratch absent from the product's
working-entry estimate. For degree bounds four and four, the Gaunt array has
225 entries, while the original product estimate is 252 entries; a limit of
300 admits full-array normalization temporaries exceeding that count. This
is a workspace-guard issue, not an incorrect Gaunt coefficient. It was sent
for correction after initial frozen-source tests.

### Representation, moments, and strong norm

For independent standard normals and normalized Hermite product basis
\(h_\alpha=\prod_j h_{\alpha_j}\), write a finite polynomial as
\(f=\sum_\alpha c_\alpha h_\alpha\). The backend stores the coefficient tensor
\(\widehat c_\alpha=\rho^{|\alpha|}c_\alpha\), where \(\rho\geq1\), and uses
\[
 \|f\|_\rho^2=\sum_\alpha\rho^{2|\alpha|}|c_\alpha|^2,
 \qquad \|f\|_{L^2(\gamma)}^2=\sum_\alpha|c_\alpha|^2
 \leq\|f\|_\rho^2.
\]
The per-core physical scaling correctly realizes this full tensor scaling.
Constants occupy mode zero; a coordinate occupies mode one with coefficient
\(\rho\). Addition and scaling preserve the dynamically generated subclass.
Expectation contracts mode zero. Ordinary Gaussian inner products remove
the per-axis scaling on both operands. `norm()` uses QR on these unscaled
cores, while `strong_norm()` uses QR on the scaled cores. The dense diagnostic
returns unscaled coefficients by default and scaled coefficients only with
`weighted=True`; it is not a nodal-value tensor.

Rounding performs QR/SVD in the strong coefficient norm, but its absolute
budget is \(\texttt{atol}+\texttt{rtol}\|\widehat f\|_{L^2(\gamma)}\), with
the current input polynomial as the reference. It does not use the potentially
much larger strong norm in this relative factor. The retained SVD-tail sum
therefore bounds strong compression error in exact arithmetic, and hence also
ordinary Gaussian error. The input's prior strong compression bound is kept.

Mode counts are coefficient buffer lengths, not quadrature orders. Every
polynomial must satisfy degree \(d_j<n_j\). The constructor rejects any
nonzero core entry above the declared per-axis degree. After rounding, the
known forbidden physical modes are explicitly zeroed: this is an orthogonal
coordinate projection and cannot enlarge exact strong error to the specified
target space. Thus multiplication does not silently ignore nonzero input
coefficients above the metadata bound. Inner products pair coefficients
directly and do not require a buffer large enough for the product degree.
Actual multiplication does require every output degree to fit.

### Finite multiplication and propagated error

The implemented finite Gaunt entries agree with the normalized weighted
formula in the preceding diagnostic section. They are evaluated using binary64
log-factorials and exponentials, not exact integer or interval arithmetic.
The core contraction correctly pairs the two left bonds, then the two right
bonds, and sums over all allowed finite output modes. No nodal transform or
division by a small quadrature weight occurs.

For each axis let \(M_j\) be the finite weighted Gaunt map from a pair of input
mode indices to the output mode. The reported constant
\(C=\prod_j\|M_j\|_F\) bounds the operator norm of the full tensor-product
bilinear multiplication map. If supplied approximations have strong errors
at most \(e_f,e_g\), the product error is bounded in exact arithmetic by
\[
 C\bigl(e_f\|\widehat g\|_\rho
        +e_g\|\widehat f\|_\rho+e_fe_g\bigr).
\]
That is the implemented three-term propagation. The finite input degree
bounds must cover both the exact targets and their approximations; maintained
metadata and post-round mode masks provide that invariant internally. The
constant is conservative and may grow substantially with degree. No fixed
\(\rho\) uniform product-stability theorem follows from these finite bounds.
The implementation correctly declines to claim a finite full-Gaussian-domain
supremum for a general nonconstant polynomial.

Ordinary scalar pairing bounds remain valid because strong error dominates
natural error, so the inherited scalar-error inequality may use ordinary
Gaussian norms of the approximations. These bounds still exclude binary64
factorial evaluation, QR/SVD/contraction error, underflow/overflow in bound
arithmetic, and external scalar or covariance feedback.

### Independent initial-backend unit command

The command below tests 196 normalized-Hermite products against the independent
NumPy Hermite polynomial multiplication API; compares a three-axis random
coefficient-TT product to direct polynomial values and Gaussian quadrature;
checks ordinary moments; and discriminates natural-relative from strong-relative
rounding. In that last test, \(h_5(X)+0.002Y\) has natural norm approximately
one and strong norm approximately 32 when \(\rho=2\). A relative tolerance of
0.001 must reject rank one, whereas 0.01 may remove the strong-norm tail 0.004.
It also checks propagated strong bounds, subclass preservation, exact mode
masks, and mandatory degree/allocation gates.

```bash
python -B - <<'PY'
import hashlib, importlib.util, math, sys
from pathlib import Path
import numpy as np
from scipy.special import roots_hermitenorm
folder=Path('studies/three_input_tp_hitting_20261016').resolve(); sys.path.insert(0,str(folder))
import CIRCLE_WICK_TT_HERMITE as h
path=folder/'CIRCLE_WICK_TT_HERMITE.py'; before=hashlib.sha256(path.read_bytes()).hexdigest()
spec=importlib.util.spec_from_file_location('audit_hermite_engine',folder/'CIRCLE_WICK_TT.py')
e=importlib.util.module_from_spec(spec); spec.loader.exec_module(e)
pair_checks=[]
for rho in (1.,1.5,2.,3.):
    Grid,T=h.make_classes(e,scale=rho); grid=Grid([13]); maximum=0.
    for m in range(7):
        for n in range(7):
            a=np.zeros((1,13,1)); b=a.copy(); a[0,m,0]=rho**m; b[0,n,0]=rho**n
            p=T(grid,[a],degree=(m,)); q=T(grid,[b],degree=(n,)); product=p.mul(q)
            ca=np.zeros(m+1); cb=np.zeros(n+1); ca[m]=1/math.sqrt(math.factorial(m)); cb[n]=1/math.sqrt(math.factorial(n))
            reference=np.polynomial.hermite_e.hermemul(ca,cb)*np.sqrt([math.factorial(k) for k in range(m+n+1)])
            observed=product.to_dense()[:m+n+1]
            discrepancy=float(np.max(abs(observed-reference)/(1+abs(reference))))
            maximum=max(maximum,discrepancy); assert discrepancy<2e-13
            assert abs(p.norm()-1)<3e-14 and abs(p.strong_norm()/rho**m-1)<3e-14
            assert abs(product.expect()-(1 if m==n else 0))<5e-14
    pair_checks.append((rho,49,maximum))
Grid,T=h.make_classes(e,scale=2.); grid=Grid([7,6,5]); rng=np.random.default_rng(61693)
def random_train(degrees,ranks):
    cores=[]
    for n,d,left,right,scales in zip(grid.orders,degrees,ranks[:-1],ranks[1:],grid.mode_scales):
        core=np.zeros((left,n,right)); core[:,:d+1,:]=.3*rng.standard_normal((left,d+1,right))*scales[None,:d+1,None]; cores.append(core)
    return T(grid,cores,degree=degrees)
p=random_train((2,1,2),(1,2,3,1)); q=random_train((1,2,1),(1,3,2,1)); product=p.mul(q)
nodes_weights=[roots_hermitenorm(n) for n in (8,8,8)]
weights=[w/math.sqrt(2*math.pi) for _,w in nodes_weights]
weight=np.einsum('i,j,k->ijk',*weights)
bases=[np.polynomial.hermite_e.hermevander(x,n-1).T/np.sqrt([math.factorial(k) for k in range(n)])[:,None] for (x,_),n in zip(nodes_weights,grid.orders)]
def values(t): return np.einsum('ijk,ia,jb,kc->abc',t.to_dense(),*bases)
pv,qv=values(p),values(q); result_values=values(product)
product_discrepancy=float(np.max(abs(result_values-pv*qv)/(1+abs(pv*qv))))
assert product_discrepancy<2e-12
assert abs(product.expect()-float(np.sum(weight*pv*qv)))<2e-13
assert abs(p.inner(q)-float(np.sum(weight*pv*qv)))<2e-13
assert abs(product.norm()**2-float(np.sum(weight*(pv*qv)**2)))<3e-12
assert abs(p.inner(p)-p.norm()**2)<2e-13
small=Grid([7,5]); a=np.zeros((1,7,1)); a[0,5,0]=32.; b=np.zeros((1,5,1)); b[0,0,0]=1.
high=T(small,[a,b],degree=(5,0)); perturbation=high.add(T.coordinate(small,1).scale(.002))
try: perturbation.round(atol=0,rtol=.001,max_rank=1)
except e.RankGate: pass
else: raise AssertionError('rounding incorrectly uses strong relative reference')
compressed=perturbation.round(atol=0,rtol=.01,max_rank=1)
strong_error=float(np.linalg.norm(perturbation.to_dense(weighted=True)-compressed.to_dense(weighted=True)))
assert .0039<strong_error<.0041 and strong_error<=compressed.last_rounding_error+2e-14
assert abs(compressed.round_info['reference_natural_norm']-math.sqrt(1+.002**2))<2e-14
assert abs(compressed.round_info['requested_tolerance']-.01*math.sqrt(1+.002**2))<2e-14
assert all(np.all(c[:,d+1:,:]==0) for c,d in zip(compressed.cores,compressed.degree))
assert isinstance(compressed.add(T.constant(small,2)).scale(3),T)
g=Grid([5,5,5]); x=[T.coordinate(g,j) for j in range(3)]; one=T.constant(g,1)
f=one.add(x[0].mul(x[1]).scale(.002)); k=one.scale(2).add(x[1].mul(x[2]).scale(.003))
fhat=f.round(atol=.02,rtol=0,max_rank=1); khat=k.round(atol=.03,rtol=0,max_rank=1)
approx=fhat.mul(khat); exact=f.mul(k)
true_error=float(np.linalg.norm(exact.to_dense(weighted=True)-approx.to_dense(weighted=True)))
assert true_error<=approx.error_bound+2e-13
_,pair_bound=fhat.inner(khat,return_error=True)
assert abs(f.inner(k)-fhat.inner(khat))<=pair_bound+2e-13
bad=np.zeros((1,7,1)); bad[0,3,0]=1e-30
try: T(Grid([7]),[bad],degree=(2,))
except e.DegreeGate: pass
else: raise AssertionError('off-degree coefficient accepted')
try:
    gg=Grid([2]); T.coordinate(gg,0).mul(T.coordinate(gg,0))
except e.DegreeGate: pass
else: raise AssertionError('insufficient mode count accepted')
try:
    gg=Grid([5],max_gaunt_entries=10); T.coordinate(gg,0).mul(T.coordinate(gg,0))
except e.ResourceGate: pass
else: raise AssertionError('Gaunt allocation cap ignored')
assert hashlib.sha256(path.read_bytes()).hexdigest()==before
print({'hermite_sha256':before,'normalized_Hermite_pairs':pair_checks,'multiaxis_product_max_scaled_error':product_discrepancy,'ordinary_Gaussian_moments':'passed','strong_rounding_error':strong_error,'strong_rounding_bound':compressed.last_rounding_error,'natural_relative_reference':'passed','propagated_strong_error':true_error,'propagated_strong_bound':approx.error_bound,'degree_mask_type_and_resource_gates':'passed','trajectory_runs':0})
PY
```

Observed output, exit status zero:

```text
{'hermite_sha256': '10bc742dd9bc37777e780ebff48f76781372e47fbbcf217d1f970f28e5e35f42', 'normalized_Hermite_pairs': [(1.0, 49, 3.620903402141445e-15), (1.5, 49, 3.620903402141445e-15), (2.0, 49, 2.941984014239924e-15), (3.0, 49, 3.734056633458365e-15)], 'multiaxis_product_max_scaled_error': 1.777980116904092e-14, 'ordinary_Gaussian_moments': 'passed', 'strong_rounding_error': 0.004, 'strong_rounding_bound': 0.004, 'natural_relative_reference': 'passed', 'propagated_strong_error': 0.020000475194354758, 'propagated_strong_bound': 0.12643199999999993, 'degree_mask_type_and_resource_gates': 'passed', 'trajectory_runs': 0}
```

### Final coefficient resource correction and driver interface

The complete final backend was reread at SHA256
`ff3f8f02213c33dbb2c39aeab378ec751cfc852e381cca41fb1e550395a32d7a`.
An intermediate guard-only version,
`dfee7238632ca4caca2c923b2607fb4ce6f8cd10ff20567bc633f4a245076a87`,
was also read completely. Its chunked norm still retained the previous chunk
until assignment of the next, and retained some evicted/previous-axis Gaunt
references. These concrete lifetime/accounting issues were reported and
corrected before final regression.

The final norm uses chunks of at most 65,536 entries and explicitly releases
each chunk before allocating the next. Gaunt recurrence vectors, evicted
cache arrays, prior-axis Gaunt references, and per-product transformed/update
arrays are released before their next replacement. The scratch allowance is
the larger of the norm chunk and 32 times the number of output modes, covering
the implemented recurrence-vector phase. Both standalone Gaunt allocation and
the product's working-entry guard include this allowance. This repairs the
identified large-array scratch omissions. It is not a certified bound on total
process memory, external retained references, Python object overhead, allocator
retention, or all NumPy/LAPACK workspaces. Time checks remain cooperative; the
new final checks include post-round masking and inherited-error norm work in
the current operation's deadline.

The final backend retains the same polynomial coefficients, normalization,
degree invariants, and tolerance mathematics as the initial version. The full
independent initial-backend test was rerun with identical reported numerical
values. Additional checks verify that a 300-entry custom budget now rejects
the degree-four Gaunt norm and product before allocation, that a multi-chunk
146,412-entry Gaunt norm agrees with an independent norm calculation, and that
the bounded Gaunt cache evicts the prior key.

The complete driver at
`9846d8a62872648f0b3f1b67691797eba4ac583411596307c41adbf639932bfc`
selects the factory-generated grid and TT classes only when the default-off
coefficient option is enabled. It labels axis sizes as mode counts, does not
consult nodal weights in this mode, records the strong rounding/natural-reference
norm distinction, and snapshots the coefficient helper. Both the API and CLI
reject combining this mode with the nodal projection or nodal zip helpers.
The literal DAG recurrence and named-source differentiation remain unchanged.

The interface test below uses
\[
 F_0=X^2,\qquad F_1=0.3X^2+Y,\qquad
 F_2=-0.5X^2+0.2Y+10^{-8}Z.
\]
It discriminates ordinary Gaussian from strong-norm source factorization:
the first source has ordinary norm \(\sqrt3\), whereas its normalized basis
function has strong norm \(\sqrt{11}\) at \(\rho=2\). The small third
innovation is retained, with previous source rows and basis objects unchanged.
For the corresponding Gaussian sources, the expected named-source partials of
\(G_0G_1^2\) are 1.27 and 1.8; the first whitened-coordinate partial instead
has expectation \(1.81\sqrt3\). The measured values distinguish these.
Only fixed grids for degree schedules one through five were allocated; no
source recurrence or trajectory was run for those horizons.

The exact final command was:

```bash
awk '/^### Independent initial-backend unit command$/ {section=1; next} section && /^python -B -/ {script=1; next} script && /^PY$/ {exit} script {print}' studies/three_input_tp_hitting_20261016/WICK_TT_AUDIT.md | python -B -
python -B - <<'PY'
import hashlib, math, sys
from pathlib import Path
import numpy as np
folder=Path('studies/three_input_tp_hitting_20261016').resolve(); sys.path.insert(0,str(folder))
import CIRCLE_WICK_TT_DRIVER as d
paths=[folder/'CIRCLE_WICK_TT_DRIVER.py',folder/'CIRCLE_WICK_TT_HERMITE.py']
hashes={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in paths}
e=d._engine(); Grid,T=d._hermite_helper().make_classes(e,scale=2.)
for direct in (False,True):
    tight=Grid([9],max_total_entries=300)
    try:
        if direct: tight.gaunt(4,4,e._Deadline(2))
        else:
            core=np.zeros((1,9,1)); core[0,4,0]=16.
            f=T(tight,[core],degree=(4,)); f.mul(f)
    except e.ResourceGate: pass
    else: raise AssertionError('Gaunt scratch guard did not reject')
chunked=Grid([83],max_total_entries=500000)
gaunt,bound=chunked.gaunt(41,41,e._Deadline(5))
maximum=float(np.max(gaunt)); reference=maximum*math.sqrt(float(np.sum((gaunt/maximum)**2)))
assert abs(bound/reference-1)<5e-15 and gaunt.size>65536
cached=Grid([9],max_gaunt_cache_entries=230,max_total_entries=1000)
cached.gaunt(3,3,e._Deadline(2)); cached.gaunt(4,4,e._Deadline(2))
assert cached.gaunt_cache_entries==225 and list(cached._gaunt_cache)==[(4,4)]
budget=d.Budget(20); dag=d.DAG(budget); inputs=d.SourceBank(3,budget)
for j in range(3): inputs.independent(('x',j),j)
grid=Grid([5,4,4]); kwargs=dict(atol=0.,rtol=1e-14,max_rank=24,max_cache_bytes=2000000,max_evaluations=10000)
ev=d.Evaluator(dag,inputs,grid,T,budget,**kwargs)
x=[dag.variable(('x',j)) for j in range(3)]; f0=dag.mul(x[0],x[0])
f1=dag.add(dag.scale(f0,.3),x[1]); eps=1e-8
f2=dag.add(dag.scale(f0,-.5),dag.scale(x[1],.2),dag.scale(x[2],eps))
bank=d.SourceBank(3,budget); bank.append_functions([('G',0),('G',1)],[f0,f1],ev,'coefficient_initial')
old_factor=bank.factor.copy(); old_forms=[bank.forms[name].copy() for name in bank.names]
old_basis=list(bank.function_basis)
bank.append_functions([('G',2)],[f2],ev,'coefficient_extension')
expected=np.array([[3,.9,-1.5],[.9,1.27,-.25],[-1.5,-.25,.79+eps**2]])
factor_error=float(np.max(abs(bank.factor@bank.factor.T-expected)))
assert factor_error<3e-13 and abs(bank.factor[0,0]-math.sqrt(3))<2e-13
assert abs(bank.factor[2,2]-eps)<3e-14
assert np.array_equal(old_factor,bank.factor[:2,:2])
assert all(np.array_equal(v,bank.forms[('G',j)]) for j,v in enumerate(old_forms))
assert all(a is b for a,b in zip(old_basis,bank.function_basis))
assert abs(bank.function_basis[0].norm()-1)<2e-13
assert abs(bank.function_basis[0].strong_norm()-math.sqrt(11))<2e-12
upper_dag=d.DAG(budget); upper=d.Evaluator(upper_dag,bank,Grid([5,5,5]),T,budget,**kwargs)
g0,g1=[upper_dag.variable(('G',j)) for j in (0,1)]
polynomial=upper_dag.mul(g0,upper_dag.mul(g1,g1))
partial0=upper_dag.derivative(polynomial,('G',0)); partial1=upper_dag.derivative(polynomial,('G',1))
actual=(upper.moment(partial0),upper.moment(partial1))
assert abs(actual[0]-1.27)<2e-12 and abs(actual[1]-1.8)<2e-12
whitened=1.81*math.sqrt(3); assert abs(actual[0]-whitened)>1
assert upper.evaluate(polynomial).grid.weights is None
for K in range(1,6):
    schedule=d.degree_schedule(K); Grid(schedule['lower']); Grid(schedule['upper'])
assert {p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in paths}==hashes
print({'source_sha256':hashes,'tight_Gaunt_norm_and_product_guards':'rejected_before_allocation','chunked_Gaunt_entries':gaunt.size,'chunked_bound_relative_error':abs(bound/reference-1),'Gaunt_cache_eviction':'passed','natural_MGS_factor_Gram_error':factor_error,'near_dependent_innovation':float(bank.factor[2,2]),'historical_source_rows_and_basis':'unchanged','basis_natural_norm':bank.function_basis[0].norm(),'basis_strong_norm':bank.function_basis[0].strong_norm(),'formal_named_partial_expectations':actual,'whitened_coordinate_partial_expectation':whitened,'coefficient_degree_schedules_1_to_5':'allocated_only','trajectory_runs':0})
PY
```

Both checks exited zero. The first output equals the initial-backend output
above except for the final helper hash. The second output was:

```text
{'source_sha256': {'CIRCLE_WICK_TT_DRIVER.py': '9846d8a62872648f0b3f1b67691797eba4ac583411596307c41adbf639932bfc', 'CIRCLE_WICK_TT_HERMITE.py': 'ff3f8f02213c33dbb2c39aeab378ec751cfc852e381cca41fb1e550395a32d7a'}, 'tight_Gaunt_norm_and_product_guards': 'rejected_before_allocation', 'chunked_Gaunt_entries': 146412, 'chunked_bound_relative_error': 0.0, 'Gaunt_cache_eviction': 'passed', 'natural_MGS_factor_Gram_error': 1.7763568394002505e-15, 'near_dependent_innovation': 1.0000000027680908e-08, 'historical_source_rows_and_basis': 'unchanged', 'basis_natural_norm': 1.0, 'basis_strong_norm': 3.3166247903554007, 'formal_named_partial_expectations': (1.2699999999999985, 1.799999999999998), 'whitened_coordinate_partial_expectation': 3.135011961699668, 'coefficient_degree_schedules_1_to_5': 'allocated_only', 'trajectory_runs': 0}
```

An additional tiny allocation-layout diagnostic checked that the reviewed
product's outer-product/reshape pattern need not make a second full copy in
the exercised layout; this is not a general NumPy allocation certificate:

```bash
python -B - <<'PY'
import numpy as np
a=np.ones((2,3)); b=np.ones((4,5,6))
raw=np.einsum('ac,bkd->abkcd',a,b,optimize=True)
reshaped=raw.reshape(8,5,18)
print({'einsum_C_contiguous':raw.flags.c_contiguous,'reshape_shares_memory':np.shares_memory(raw,reshaped),'shape':raw.shape})
PY
```

Output, exit status zero:

```text
{'einsum_C_contiguous': True, 'reshape_shares_memory': True, 'shape': (2, 4, 5, 3, 6)}
```

Final scoped verdict: no unresolved algebraic defect was found in the pinned
coefficient backend and its tested driver interface; the identified Gaunt
scratch-accounting omissions were corrected. This is not a floating-point
enclosure, a uniform-in-degree stability theorem, a trajectory validation, a
fitting/feasibility result, or a promotion review.

## Separately scoped streamed coefficient-Gaunt product audit

This section does not supersede or broaden the earlier backend verdicts. The
new helper is `CIRCLE_WICK_TT_HERMITE_ZIP.py`; its complete initial frozen source
was read at SHA256
`e57603acb71ef1a2900aa37431d53fca8e4f0830b840333b0833b53316477301`.
The baseline coefficient backend is the separately reviewed
`ff3f8f02213c33dbb2c39aeab378ec751cfc852e381cca41fb1e550395a32d7a`.
No trajectories or trajectory artifacts were inspected or executed.

### Critical initial-version numerical rejection defects

The initial streamed helper is not accepted by this audit: two deterministic
finite-input tests return a false zero product. Both were reported immediately
to the supervisor and author. The source hash was still the initial frozen
hash when checked after both reproductions.

First, `_log_frobenius` initializes its running maximum to zero and combines it
with maxima/minima using Python `max`. A chunk containing NaNs can therefore
leave that maximum zero, so the function returns minus infinity, the sentinel
for an exactly zero local core. Overflow-created NaNs are then classified as
a zero product instead of causing a numerical stop.

This is reachable with finite valid TT inputs of moderate represented norm.
At \(\rho=2\), two-axis cores with first physical coefficient vectors
\([10^{200},2\cdot10^{200},0]\) and
\([10^{200},-2\cdot10^{200},0]\), followed in both cases by the scalar core
\(10^{-200}\), represent \(1+X\) and \(1-X\). Their ordinary norms are
\(\sqrt2\). The true product is \(1-X^2\), also of norm \(\sqrt2\), but the
helper returns a zero polynomial with `zero_product=True`.

Second, even without any NaN, a nonzero local core product can underflow to
zero. Three scalar cores \(10^{-200},10^{100},10^{100}\) represent the constant
one. Squaring this TT underflows in its first local product while the remaining
local products are finite, and again returns a false zero. Merely rejecting
NaNs does not repair this second route. A repair must preserve scale safely or
stop when a nonzero local/streamed quantity cannot be represented.

These defects concern explicit numerical rejection and zero classification;
the exclusion of a general floating-point certificate does not justify the
reported exact-zero shortcut for these inputs. Later revisions, if tested,
are qualified separately rather than silently overwriting this evidence.

The first exact reproducer was:

```bash
python -B - <<'PY'
import sys
from pathlib import Path
import numpy as np
folder=Path('studies/three_input_tp_hitting_20261016').resolve(); sys.path.insert(0,str(folder))
import CIRCLE_WICK_TT as base
import CIRCLE_WICK_TT_HERMITE as hermite
import CIRCLE_WICK_TT_HERMITE_ZIP as zipper
print({'private_nan_norm_log':zipper._log_frobenius(np.array([np.nan]),base._Deadline(2))})
Grid,T=hermite.make_classes(base,scale=2); grid=Grid([3,1])
a=np.zeros((1,3,1)); a[0,:,0]=[1e200,2e200,0]
b=np.zeros((1,3,1)); b[0,:,0]=[1e200,-2e200,0]
tail=np.array([[[1e-200]]])
p=T(grid,[a,tail.copy()],degree=(1,0)); q=T(grid,[b,tail.copy()],degree=(1,0))
print({'operand_norms':[p.norm(),q.norm()]})
try:
    out=zipper.multiply_round(p,q,atol=1e-10,rtol=0,max_rank=4)
    print({'returned_norm':out.norm(),'returned_coefficients':out.to_dense().tolist(),'round_info':out.round_info,'exact_product_norm':2**.5})
except Exception as exc:
    print({'exception_type':type(exc).__name__,'message':str(exc)})
PY
```

Observed output, exit status zero:

```text
{'private_nan_norm_log': -inf}
{'operand_norms': [1.414213562373095, 1.414213562373095]}
{'returned_norm': 0.0, 'returned_coefficients': [[0.0], [0.0], [0.0]], 'round_info': {'method': 'scaled_Hermite_Gaunt_zip', 'zero_product': True}, 'exact_product_norm': 1.4142135623730951}
```

The second exact reproducer was:

```bash
python -B - <<'PY'
import sys
from pathlib import Path
import numpy as np
sys.path.insert(0,str(Path('studies/three_input_tp_hitting_20261016').resolve()))
import CIRCLE_WICK_TT as base
import CIRCLE_WICK_TT_HERMITE as hermite
import CIRCLE_WICK_TT_HERMITE_ZIP as zipper
Grid,T=hermite.make_classes(base,scale=2); grid=Grid([1,1,1])
p=T(grid,[np.array([[[v]]]) for v in (1e-200,1e100,1e100)],degree=(0,0,0))
try:
    out=zipper.multiply_round(p,p,atol=1e-10,rtol=0,max_rank=1)
    print({'operand_norm':p.norm(),'returned_norm':out.norm(),'returned_expectation':out.expect(),'round_info':out.round_info,'exact_product':1})
except Exception as exc:
    print({'exception_type':type(exc).__name__,'message':str(exc)})
PY
```

Observed output, exit status zero:

```text
{'operand_norm': 1.0, 'returned_norm': 0.0, 'returned_expectation': 0.0, 'round_info': {'method': 'scaled_Hermite_Gaunt_zip', 'zero_product': True}, 'exact_product': 1}
```

### Repaired helper and raw-first driver: final scoped verdict

The corrected helper was read completely and independently tested at SHA256
`cce37464b07bddee9d42dfbe99f8e2c242efcdfddb3ec6b8188bd032d0f4c0ca`.
The optional raw-first driver integration was read and tested at SHA256
`e3e1e74dc4ba5d0a8227fbec934b8f501f1fb6f8e4fb1ac2a79e3e0381756945`.
Both hashes were unchanged across the final tests. The coefficient backend
remained the previously reviewed
`ff3f8f02213c33dbb2c39aeab378ec751cfc852e381cca41fb1e550395a32d7a`.
The baseline engine was
`4a0f2509ff5442ed6212e81ef45120ad669fe3482ba627493ed406dc174f9c22`.

No unresolved algebraic defect was found in these pinned versions within this
static/unit scope. The helper now rejects both initial false-zero examples,
and an independent four-axis example in which every local product is
representable but an accumulated prefix underflows. The driver integration
passes independent raw-success, resource-fallback, metadata, and formal
named-source differentiation checks. This is an internal, scoped result—not
a floating-point enclosure, a trajectory validation, a feasibility or fitting
result, or a promotion review. No trajectory or trajectory output was used.

The repair does not implement arbitrary TT gauge rescaling. It rejects
nonfinite physical-QR factors/contractions and rejects a vanished local
product whose two operand cores are nonzero. The latter rejection has an
exact-arithmetic justification: choose a nonzero scalar polynomial slice
from each core; their product cannot vanish because real polynomials have no
zero divisors. Their pair appears among the raw product-core slices, so that
whole core cannot be zero. A vanished streamed prefix is also rejected when
the carry and both input cores are nonzero. Unlike the local-core argument,
this prefix check can reject an exact cancellation, and the implementation
explicitly labels that case unresolved. It is a conservative failure, not a
proof that every such prefix must be nonzero.

These checks close the demonstrated complete-vanishing routes. They do not
bound partial underflow, SVD/QR roundoff, cancellation error, or all possible
floating-point failures. In particular, a reported zero discarded SVD tail
does not imply an exactly represented product in binary64; the tests below
show an approximately \(1.59\times10^{-14}\) dense discrepancy in that case.

### Exact-arithmetic product and compression audit

Let \(X_1,\ldots,X_d\) be independent standard Gaussians and
\(h_n=\operatorname{He}_n/\sqrt{n!}\) the normalized probabilists' Hermite
polynomials. For a finite polynomial
\(f=\sum_\alpha c_\alpha\prod_jh_{\alpha_j}(X_j)\), the ordinary Gaussian
norm is \(\|f\|_2^2=\sum_\alpha c_\alpha^2\). The coefficient backend stores
\(\widetilde c_\alpha=\rho^{|\alpha|}c_\alpha\), and its strong norm is
\(\|f\|_\rho^2=\sum_\alpha\widetilde c_\alpha^2\). Here the tested scale is
\(\rho=2\). Thus strong error is ordinary Euclidean error of the stored
coefficient tensor, not a weighted nodal error.

For input mode degrees \(p,q\) and output mode \(k\), define the finite scaled
Gaunt coefficients by

\[
\Gamma_{pqk}=\rho^{k-p-q}\,\mathbb E[h_p(X)h_q(X)h_k(X)].
\]

The backend's already-reviewed finite Gaunt tensor therefore maps the two
stored coefficient vectors to the stored product coefficients. The streamed
helper uses exactly this tensor. In particular it never divides by small
Gaussian quadrature weights, and its mode counts are degree bounds rather
than positive-weight quadrature requirements.

For one axis, write the two input cores as \(A_{apc}\) and \(B_{bqe}\), where
the outer indices are TT bonds and \(p,q\) are physical modes. The raw product
core is

\[
C_{(a,b),k,(c,e)}=\sum_{p,q}A_{apc}B_{bqe}\Gamma_{pqk}.
\]

Flattening \(A\) with row index \((a,c)\), and similarly flattening \(B\),
gives thin QR factorizations \(A_{(a,c),p}=\sum_uQ^A_{(a,c),u}R^A_{up}\)
and \(B_{(b,e),q}=\sum_vQ^B_{(b,e),v}R^B_{vq}\). Their retained \(Q\)
columns are isometries, also when the flattenings are rank deficient; a
rank-deficient factorization can have zero rows in \(R\). Consequently

\[
\|C\|_F=
\left\|\sum_{p,q}R^A_{up}R^B_{vq}\Gamma_{pqk}\right\|_{F,(u,v,k)}.
\]

This verifies the physical-QR local-core norm calculation: the omitted
\(Q^A\otimes Q^B\) factor preserves the Frobenius norm, and reordering the
bond indices also preserves it. The reduced contraction avoids constructing
the full rank-product core. Independent tests below compare every reported
local norm against the corresponding explicitly constructed raw core.

If the incoming carry is \(M_{sab}\), the streamed tensor before its next SVD
is

\[
V_{skce}=\sum_{a,b,p,q}M_{sab}A_{apc}B_{bqe}\Gamma_{pqk}.
\]

The implementation's three contractions—carry with the selected \(p\)-slice
of \(A\), Gaunt with \(B\), then contraction over \(b\)—have exactly these
indices. Reshaping to rows \((s,k)\), columns \((c,e)\), retaining the left
singular vectors as the new core, and passing singular values times right
singular vectors as the next carry is ordinary left-to-right TT compression.
Only the active modes through the summed declared degree are filled; padding
is zero. The output preserves the dynamic coefficient class and summed degree.

At cut \(j\), let \(\delta_j\) be the discarded matrix Frobenius tail and let
\(C_i\) denote the unmodified raw product cores at later axes. Their contracted
right environment has operator norm at most
\(R_j=\prod_{i>j}\|C_i\|_F\), by repeated Frobenius/operator norm
submultiplicativity. The retained left prefix is isometric, so replacing that
cut contributes at most \(\delta_jR_j\) to the final strong tensor error.
Telescoping the successive replacements and using the triangle inequality
gives the local compression bound

\[
\|fg-\widehat{fg}\|_\rho\leq\sum_j\delta_jR_j.
\]

This is a sum bound, not an assumed orthogonal sum of squared cut errors. The
helper allocates equal shares of the absolute budget to the cuts, compares
in logarithms to avoid explicit extreme environment products, and rejects an
insufficient `max_rank` instead of forcing a smaller rank. The budget is

\[
\varepsilon=\texttt{atol}+\texttt{rtol}\,\|f\|_2\|g\|_2,
\]

where the norms are ordinary Gaussian norms of the represented operands.
This is explicitly not a relative bound using \(\|fg\|_2\), nor one using
the strong operand norms. The independent relative-budget check verifies
this distinction.

If valid prior strong error bounds \(e_f,e_g\) are supplied for the finite
degree envelopes, the finite Gaunt map has a tensor-product norm bound
\(K=\prod_j\|\Gamma^{(j)}\|_F\). Writing the two unknown operand errors as
\(u,v\) gives
\((f+u)(g+v)-fg=ug+fv+uv\), hence the propagated bound is

\[
K\bigl(e_f\|g\|_\rho+e_g\|f\|_\rho+e_fe_g\bigr)
+\sum_j\delta_jR_j.
\]

That is the implemented inherited-error formula, including the cross term.
The formula is conditional on the supplied operand bounds; it cannot turn
uncertified floating arithmetic or external feedback into certified bounds.
The zero-product shortcut retains this inherited error rather than discarding
it. The independent test includes a represented-zero operand with nonzero
prior error.

The inspected resource guards cover the explicitly estimated physical-QR,
Gaunt, streamed-matrix, retained-core, and padded-core arrays. Their purpose
is bounded working allocation, not a complete process-memory or LAPACK
workspace certificate. Deadlines remain cooperative: an individual numerical
library call is not interrupted mid-call. Neither gate is a global resource
guarantee. Rank and degree failures remain mandatory.

### Driver integration audit

`hermite_zip_product` remains default off and requires the coefficient
backend. When enabled, the evaluator first attempts ordinary coefficient
`.mul`. Only the supplied baseline engine `ResourceGate` class triggers ZIP
fallback; numerical errors and the driver's distinct budget/resource class
propagate. The exception handler is exited before fallback, allowing the raw
exception traceback to be released. The fallback receives the remaining
budget and the same rank/tolerance settings. A subsequent normal strong
round remains in place.

The helper's complete latest metadata is copied into separate statistics
before that normal round overwrites the tensor's `round_info`. Thus the
operator constant, natural-operand reference definition, local-tail data,
and no-floating-certificate flags remain available, together with a separate
raw-fallback reason and counters. The helper is included in the enabled-path
source snapshot. Nodal ZIP/projection incompatibilities remain checked.

No recurrence, source-bank orientation, natural-norm MGS, or formal DAG
derivative rule was changed by this delta. The independent correlated-source
test uses \(\mathbb E[G_0^2]=5\),
\(\mathbb E[G_1^2]=10\), and \(\mathbb E[G_0G_1]=5\).
For the formal polynomial \(G_1^2\),
\(\mathbb E[G_0\,\partial_{G_1}(G_1^2)]=10\), while its formal
\(G_0\)-partial is zero. The checked response is 10, not the value
\(10\sqrt5\) obtained by differentiating with respect to the first whitened
coordinate after substitution. This confirms that the tested path still
differentiates named sources before the Gaussian factor map.

### Independent deterministic test commands and results

The repaired-helper test below uses seed 93481 and four unequal-degree,
unequal-rank cores. It independently exercises positive discarded tails,
not merely exact products below full rank. It also checks prior-error
propagation, a represented-zero operand with prior error, all three bad
gauges, raw allocation failure followed by ZIP success, and mandatory gates.

```bash
python -B - <<'PY'
import hashlib, importlib.util, math, sys
from pathlib import Path
import numpy as np
folder=Path('studies/three_input_tp_hitting_20261016').resolve(); sys.path.insert(0,str(folder))
import CIRCLE_WICK_TT_HERMITE as h
import CIRCLE_WICK_TT_HERMITE_ZIP as z
path=folder/'CIRCLE_WICK_TT_HERMITE_ZIP.py'; before=hashlib.sha256(path.read_bytes()).hexdigest()
spec=importlib.util.spec_from_file_location('audit_coefficient_zip_engine',folder/'CIRCLE_WICK_TT.py')
e=importlib.util.module_from_spec(spec); spec.loader.exec_module(e)
Grid,T=h.make_classes(e,scale=2.); g=Grid([5,6,5,4]); rng=np.random.default_rng(93481)
def random_train(degrees,ranks):
    cores=[]
    for n,d,l,r,scale in zip(g.orders,degrees,ranks[:-1],ranks[1:],g.mode_scales):
        a=np.zeros((l,n,r)); a[:,:d+1,:]=.3*rng.standard_normal((l,d+1,r))*scale[None,:d+1,None]; cores.append(a)
    return T(g,cores,degree=degrees)
p=random_train((1,2,1,1),(1,2,3,2,1)); q=random_train((2,1,1,1),(1,3,2,3,1)); raw=p.mul(q)
reference=raw.to_dense(weighted=True); checks=[]
for tolerance in (0.,1e-12,1e-4,.01,.2,1.):
    out=z.multiply_round(p,q,atol=tolerance,rtol=0,max_rank=36)
    actual=float(np.linalg.norm(reference-out.to_dense(weighted=True)))
    assert actual<=out.last_rounding_error+3e-13
    assert out.last_rounding_error<=tolerance*(1+1e-12)
    assert type(out) is T and out.degree==raw.degree
    assert all(np.all(a[:,d+1:,:]==0) for a,d in zip(out.cores,out.degree))
    for log,core in zip(out.round_info['local_core_log_frobenius_norms'],raw.cores):
        assert abs(math.exp(log)/np.linalg.norm(core)-1)<2e-13
    checks.append((tolerance,actual,out.last_rounding_error,out.ranks))
assert any(bound>1e-6 for _,_,bound,_ in checks)
try: z.multiply_round(p,q,atol=1e-13,rtol=0,max_rank=1)
except e.RankGate: pass
else: raise AssertionError('missing rank gate')
relative=z.multiply_round(p,q,atol=.001,rtol=.2,max_rank=36)
assert abs(relative.round_info['absolute_budget']-(.001+.2*p.norm()*q.norm()))<2e-15
small=Grid([5,5,5]); x=[T.coordinate(small,j) for j in range(3)]; one=T.constant(small,1)
f=one.add(x[0].mul(x[1]).scale(.002)); k=one.scale(2).add(x[1].mul(x[2]).scale(.003))
fhat=f.round(atol=.02,rtol=0,max_rank=1); khat=k.round(atol=.03,rtol=0,max_rank=1)
approx=z.multiply_round(fhat,khat,atol=1e-12,rtol=0,max_rank=1)
true_error=float(np.linalg.norm(f.mul(k).to_dense(weighted=True)-approx.to_dense(weighted=True)))
assert true_error<=approx.error_bound+3e-13
zero_approx=T(small,T.constant(small,0).cores,degree=(0,0,0),error_bound=.001)
zero=z.multiply_round(zero_approx,one.scale(2),atol=0,rtol=0,max_rank=1)
assert zero.norm()==0 and zero.error_bound>=.002-1e-15
try: z._log_frobenius(np.array([np.nan]),e._Deadline(2))
except FloatingPointError: pass
else: raise AssertionError('NaN norm accepted')
gauges=[]
bg=Grid([3,1]); tail=np.array([[[1e-200]]])
a=T(bg,[np.array([1e200,2e200,0.]).reshape(1,3,1),tail.copy()],degree=(1,0))
b=T(bg,[np.array([1e200,-2e200,0.]).reshape(1,3,1),tail.copy()],degree=(1,0)); gauges.append((a,b))
for scalars in ((1e-200,1e100,1e100),(1e-90,1e-90,1e90,1e90)):
    gg=Grid([1]*len(scalars)); f=T(gg,[np.array([[[v]]]) for v in scalars],degree=(0,)*len(scalars)); gauges.append((f,f))
rejections=[]
for a,b in gauges:
    try: z.multiply_round(a,b,atol=1e-10,rtol=0,max_rank=4)
    except e.NumericalGate as exc: rejections.append(str(exc))
    else: raise AssertionError('bad gauge silently accepted')
bounded=Grid([7,7,7],max_core_entries=1000,max_total_entries=50000)
r=T.linear_form(bounded,[1,2,-3]).add(T.linear_form(bounded,[.5,-1,2])).add(T.linear_form(bounded,[2,.3,-.2]))
try: r.mul(r)
except e.ResourceGate: pass
else: raise AssertionError('raw product unexpectedly fits')
compact=z.multiply_round(r,r,atol=1e-8,rtol=0,max_rank=12)
assert abs(compact.expect()-15.38)<3e-10
for cap in (0,-1,True,1.5):
    try: z.multiply_round(p,q,max_rank=cap)
    except ValueError: pass
    else: raise AssertionError(cap)
try:
    gg=Grid([2]); z.multiply_round(T.coordinate(gg,0),T.coordinate(gg,0))
except e.DegreeGate: pass
else: raise AssertionError('missing degree gate')
assert hashlib.sha256(path.read_bytes()).hexdigest()==before
print({'helper_sha256':before,'dense_error_bound_rank_checks':checks,'physical_QR_core_norms':'matched_raw','natural_operand_reference':'passed','inherited_strong_error':true_error,'inherited_strong_bound':approx.error_bound,'zero_product_inherited_bound':zero.error_bound,'bad_gauge_rejections':rejections,'raw_resource_gate_and_zip_success':'passed','zip_max_matrix_entries':compact.round_info['max_matrix_entries'],'mandatory_rank_degree_input_gates':'passed','trajectory_runs':0})
PY
```

Output, exit status zero:

```text
{'helper_sha256': 'cce37464b07bddee9d42dfbe99f8e2c242efcdfddb3ec6b8188bd032d0f4c0ca', 'dense_error_bound_rank_checks': [(0.0, 1.588070205182556e-14, 0.0, (4, 6, 6)), (1e-12, 1.588070205182556e-14, 0.0, (4, 6, 6)), (0.0001, 1.588070205182556e-14, 0.0, (4, 6, 6)), (0.01, 1.588070205182556e-14, 0.0, (4, 6, 6)), (0.2, 0.002692553652190529, 0.015624288868401592, (4, 6, 5)), (1.0, 0.08328219759357015, 0.5424851582470951, (4, 5, 3))], 'physical_QR_core_norms': 'matched_raw', 'natural_operand_reference': 'passed', 'inherited_strong_error': 0.020000475194354758, 'inherited_strong_bound': 0.12643199999999993, 'zero_product_inherited_bound': 0.0020000000000000005, 'bad_gauge_rejections': ['nonfinite physical-QR product-core norm', 'nonzero local polynomial product vanished numerically', 'nonzero streamed contraction vanished; underflow/cancellation unresolved'], 'raw_resource_gate_and_zip_success': 'passed', 'zip_max_matrix_entries': 324, 'mandatory_rank_degree_input_gates': 'passed', 'trajectory_runs': 0}
```

The final driver check was:

```bash
python -B - <<'PY'
import hashlib, sys
from pathlib import Path
import numpy as np
folder=Path('studies/three_input_tp_hitting_20261016').resolve(); sys.path.insert(0,str(folder))
import CIRCLE_WICK_TT_DRIVER as d
paths=[folder/'CIRCLE_WICK_TT_DRIVER.py',folder/'CIRCLE_WICK_TT_HERMITE_ZIP.py']
hashes={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in paths}
e=d._engine(); Grid,T=d._hermite_helper().make_classes(e,scale=2); multiplier=d._hermite_zip_helper().multiply_round
budget=d.Budget(20); dag=d.DAG(budget); bank=d.SourceBank(2,budget)
bank.append([('G',0),('G',1)],np.zeros((0,2)),np.array([[5.,5.],[5.,10.]]),'unit_correlated')
g0,g1=[dag.variable(('G',j)) for j in (0,1)]; square=dag.mul(g1,g1)
def evaluator(cap,zipper=multiplier):
    return d.Evaluator(dag,bank,Grid([5,5],max_core_entries=cap,max_total_entries=5000),T,budget,
        atol=1e-12,rtol=0,max_rank=8,max_cache_bytes=100000,max_evaluations=1000,
        hermite_zip_multiplier=zipper,hermite_resource_gate=e.ResourceGate)
raw=evaluator(100); raw_value=raw.moment(square)
assert abs(raw_value-10)<1e-12
assert raw.statistics['hermite_raw_product_successes']==1 and raw.statistics['hermite_zip_product_calls']==0
fallback=evaluator(15); zipped_value=fallback.moment(square)
assert abs(zipped_value-10)<2e-12
assert fallback.statistics['hermite_raw_product_resource_fallbacks']==1
assert fallback.statistics['hermite_zip_product_calls']==1
info=fallback.statistics['hermite_zip_last_product_info']
assert info['method']=='scaled_Hermite_Gaunt_zip' and 'product_error_constant' in info
assert info['reference_scale_definition']=='natural_operand_L2_norm_product'
assert fallback.evaluate(square).round_info['norm']=='rho_weighted_Hermite_coefficient_L2'
partial=dag.derivative(square,('G',1)); formal_response=raw.inner(g0,partial)
assert abs(formal_response-10)<2e-12
assert dag.derivative(square,('G',0))==dag.zero
calls=[]
def spy(*args,**kwargs):
    calls.append(1)
    return multiplier(*args,**kwargs)
original=T.mul
try:
    for exception in (e.NumericalGate,d.ResourceGate):
        def rejected(self,other): raise exception('independent_nonfallback_sentinel')
        T.mul=rejected
        test=evaluator(100,spy)
        try: test.evaluate(square)
        except exception: pass
        else: raise AssertionError('nonselected error swallowed')
        assert not calls and test.statistics['hermite_raw_product_resource_fallbacks']==0
finally:
    T.mul=original
try:
    d.Evaluator(dag,bank,e.Grid([5,5]),e.TensorTrain,budget,
        atol=0,rtol=0,max_rank=8,max_cache_bytes=100000,max_evaluations=1000,
        hermite_zip_multiplier=multiplier,hermite_resource_gate=e.ResourceGate)
except ValueError: pass
else: raise AssertionError('nodal backend accepted coefficient ZIP')
assert {p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in paths}==hashes
print({'source_sha256':hashes,'raw_success_without_zip':raw_value,'resource_fallback_zip_value':zipped_value,'fallback_reason':fallback.statistics['hermite_raw_product_last_resource_gate'],'post_round_operator_metadata':'preserved','named_source_response':formal_response,'whitened_response_would_be':10*np.sqrt(5),'only_supplied_resource_class_triggers_fallback':'passed','nodal_combination_gate':'passed','trajectory_runs':0})
PY
```

Output, exit status zero:

```text
{'source_sha256': {'CIRCLE_WICK_TT_DRIVER.py': 'e3e1e74dc4ba5d0a8227fbec934b8f501f1fb6f8e4fb1ac2a79e3e0381756945', 'CIRCLE_WICK_TT_HERMITE_ZIP.py': 'cce37464b07bddee9d42dfbe99f8e2c242efcdfddb3ec6b8188bd032d0f4c0ca'}, 'raw_success_without_zip': 9.999999999999996, 'resource_fallback_zip_value': 9.999999999999993, 'fallback_reason': 'TT core entry limit before allocation', 'post_round_operator_metadata': 'preserved', 'named_source_response': 10.000000000000002, 'whitened_response_would_be': 22.360679774997898, 'only_supplied_resource_class_triggers_fallback': 'passed', 'nodal_combination_gate': 'passed', 'trajectory_runs': 0}
```

For completeness, the first execution of this driver check used the identical
command except that the formal-response line read
`partial=dag.derivative(square,('G',1)); formal_response=fallback.inner(g0,partial)`.
That execution exited one at this line with
`ResourceGate: TT core entry limit before allocation`: the deliberately tiny
15-entry core cap admits the streamed square but not the unrelated transient
20-entry addition representing its formal derivative \(G_1+G_1\). This was
a valid allocation rejection, not a source defect. The final command retains
the 15-entry forced-fallback check and evaluates the separate formal response
with the already-existing 100-entry raw evaluator. No implementation gate or
trajectory setting was changed to obtain the passing result.

The initial rejected helper evidence above is intentionally retained. Only
the corrected helper and driver hashes in this final subsection receive the
scoped no-unresolved-algebra-defect verdict. All source freezes were released
to their authors after the independent tests completed; this reviewer edited
only this report and performed zero trajectory runs.
