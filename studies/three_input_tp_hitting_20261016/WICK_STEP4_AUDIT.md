# Scoped step-four Hermite audit

Date: 2026-10-18. The native conditional contraction and the conversion of
innovation scores to named-source responses passed static derivation and
independent deterministic algebra checks at the hashes below. This is a
scoped implementation audit, not a trajectory reproduction, runtime-feasibility
finding, fitting result, or promotion review. No trajectory or trajectory
output was read or run, and the author's supplied check function was not used.

## Inputs and version

The supervisor assigned `CIRCLE_WICK_STEP4_HERMITE.cpp` and
`WICK_STEP4_SPECIALIZED.py`, then explicitly authorized the complete
`CIRCLE_THREE_STEP.py` and `CIRCLE_GRID_EXACT.py` dependencies. These files were
read in full. The already assigned explicit recurrence and user attachment
from `WICK_SPARSE_AUDIT.md` remain the mathematical inputs. No other study
material or report was read. Required skills and process instructions were
reused from the preceding audit. The source hashes were unchanged during
the checks.

| File | SHA256 |
|---|---|
| `CIRCLE_WICK_STEP4_HERMITE.cpp` | `d203e7e55b8ecc49b57686570dbed64a6179bd2f9a0fe3b2a1a12a8b510c5a6b` |
| `WICK_STEP4_SPECIALIZED.py` | `4a3175b93e511df27b1062880fd5540739277d2b435146fe62d9254453cf0bfa` |
| `CIRCLE_THREE_STEP.py` | `95effe2ec5ffb289b8688f3086e5a192b3d86d398c6df31d35fb36dca0d22487` |
| `CIRCLE_GRID_EXACT.py` | `0e239308cf4e955cab12e0abfbc2e9fd5333b13d48f3576acec9e568141b3485` |
| Audit-only `lower4_hermite.so` | `185453db9d932c657a69e6d5eb4ed46fafd0080d54724c472db01b32f072f353` |

The assignment disclosed that an author check had passed; that outcome was not
used as evidence. The independent tests below use new artificial coefficients
and points, direct integration over both remaining innovation groups, and
complex-step differentiation of the original named sources.

## Mathematical correspondence

Write \(U=T_1/\sqrt3\), \(V=T_2/\sqrt3\), and \(W=T_3/\sqrt3\) for the three
scaled lower reverse-source triples. Write \(P_2,P_3,P_4\) for the lower
preactivation triples at steps two, three, and four. All squares and products
of triples below are componentwise. Set
\((R_s)_{ab}=-2\tau C_{ab}r_{b,s}\), where \(\tau=2h/3\) and
\(r_{b,s}=f_{b,s}-y_b\). The implementation evaluates

\[
\begin{aligned}
P_2&=X+R_1\{X\odot(U+\alpha X^2/3)\},\\
P_3&=P_2+R_2\{P_2\odot(V+\beta X^2/3+\kappa_2P_2^2)\},\\
P_4&=P_3+R_3\{P_3\odot(W+D_{30}X^2/3+D_{32}P_2^2/3
                              +\kappa_3P_3^2)\}.
\end{aligned}
\]

Here \(\alpha,\beta,D_{30},D_{32}\) are the previously evaluated formal
response coefficients, \(\kappa_2=2\tau\sum_a(y_a-r_{a,1})/9\), and
\(\kappa_3\) is one third of the common diagonal entry of \(D_{33}\).
`complete_backward3` produces \(D_{33}=(2\tau/3)\mathbb E[R_3^{\rm readout}]I\),
so the scalar-diagonal requirement is consistent with this recurrence.
The readout polynomial in that expression is the code's `R3`, which is
distinct from the matrix \(R_3\) defined above. The first two backward
coefficient blocks retain the learned-matrix transpose terms and all old
formal-source derivatives. The derivatives in `upper_fields3` correctly hold
the new named source fixed instead of differentiating its conditional mean.

The independent innovation representation has column-vector form

\[
\begin{pmatrix}U\\V\\W\end{pmatrix}
=L\begin{pmatrix}\xi_U\\\xi_V\\\xi_W\end{pmatrix},\qquad
L=\begin{pmatrix}
L_U&0&0\\
A_{UV}^{\top}&L_V&0\\
A_{UW}^{\top}&A_{VW}^{\top}&L_W
\end{pmatrix},
\]

where the \(\xi\) blocks are independent standard-normal triples. These
blocks correspond respectively to `root_u`, `root_v`, `root_w` and the three
`coefficient_*` arrays. The covariance assembly in `_native_parameters` has
the displayed orientations. Its inverses are used only after the inherited
full-rank gates; this specialized evaluator is therefore narrower than the
singular-safe sparse Wick evaluator.

At fixed \((X,\xi_U)\), \(P_3\) is affine in \(\xi_V\). Conditional on
\(\xi_V\), write \(P_{4,a}=m_a+\sum_j A_{aj}\xi_{W,j}\). Then \(m_a\) is
cubic in \(\xi_V\), and the conditional covariance
\(K_{ab}=\sum_jA_{aj}A_{bj}\) is quadratic in \(\xi_V\). For standard-normal
probabilists' Hermite polynomials,

\[
H_pH_q=\sum_{j=0}^{\min(p,q)}
 {p\choose j}{q\choose j}j!H_{p+q-2j},
\qquad
\mathbb E[H_\alpha H_\beta]=\alpha!\,\mathbf1_{\alpha=\beta}.
\]

The native tables implement the product identity in each coordinate, with
20 coefficients through total degree three and 84 through degree six.
The cubic coefficients and affine-product coefficients match expansion of
the defining polynomials. The conditional fourth-square identity is

\[
\mathbb E[P_{4,a}^2P_{4,b}^2\mid\xi_V]
=m_a^2m_b^2+m_a^2K_{bb}+m_b^2K_{aa}
 +4m_am_bK_{ab}+K_{aa}K_{bb}+2K_{ab}^2.
\]

The code evaluates every term by the Hermite inner product; retaining only
the degree-at-most-two part of \(m_am_b\) in its product with \(K_{ab}\)
is exact orthogonality, not a polynomial approximation. The other returned
blocks are \(\mathbb E[P_{s,b}^2P_{4,a}^2]/3\) for \(s=0,2,3\), the new
feature Gram, and the three innovation-score matrices.

For the score conversion, define
\(D_{ia}=\mathbb E[\partial_{S_i}P_{4,a}^2]\), with
\(S=(U,V,W)\). Gaussian integration by parts gives
\(\mathbb E[\xi P_4^2]=L^\top D\). The wrapper's backward block solve
is precisely this triangular system. The response coefficient then equals
\(D_{ia}/3\), because
\(\partial_{T_i}(P_{4,a}^2/\sqrt3)=\partial_{S_i}P_{4,a}^2/3\).
The final transpose and the subtraction
\(-\tau r_{b,s}\mathbb E[H_b^{(1),s}H_a^{(1),4}]\) therefore have the
correct normalization and orientation. The score identity is applied after
integration over all innovations, as required.

The degree bounds also support the default quadrature sizes. The block
degrees of \(P_4\) are at most 27 in the two initial-root coordinates and
9 in \(\xi_U\); fourth moments have bounds 108 and 36. Innovation scores
require no larger bound than these. A Gaussian rule of order \(n\) integrates
polynomials through degree \(2n-1\), so orders 55 and 19 suffice. The eliminated
\(\xi_V\) fourth-moment degree is at most 12, explaining the independent
seven-node conditional oracle. The upper step-four integrand has block
degrees at most 32 in the initial upper roots and 8 in the second upper
innovation, supporting its orders 17 and 5. Backward-three covariance needs
degrees at most 22 and 6, supporting its orders 12 and 4.

## Remaining qualifications at the audited hashes

1. `extra_order` is not validated as a nonnegative integer. A negative value
   can reduce a quadrature below its proven degree requirement while the
   wrapper still labels a fully enumerated rule complete. This is an input
   guard defect; default `extra_order=0` is unaffected.
2. `max_seconds` rejects nonpositive values but accepts NaN and infinity.
   The native positive-time comparison then need not stop execution. Require
   a finite positive budget. The actual time check occurs every 128-node
   chunk, so even a valid finite budget is cooperative, not a strict hard
   deadline. Setup and factorization precede the measured native interval.
3. Floating eigensystems and quadrature nodes are binary64 even though
   polynomial arithmetic and accumulation use `longdouble`. Full-rank and
   covariance gates do not supply a forward error bound for an eventual
   trajectory. Parallel summation order can change rounding. No full-case
   convergence or numerical-accuracy conclusion follows from this audit.
4. The native interface trusts the wrapper's array lengths, valid orders,
   source-block shapes, and node-count bounds; it is not a validated public
   C API. Full outputs are checked for finiteness; timed partial outputs are
   discarded by the wrapper and are not returned as valid lower moments.

The supervisor was notified of the first two defects and will own any patch.
No author source was edited by this reviewer. The full finite-network
identification theorem was not re-audited, and no training-state constructor
was executed.

## Independent checks and reproduction

The GCC 11.4.0 build used:

```bash
g++ -std=c++17 -O3 -Wall -Wextra -Wconversion -fPIC -shared -fopenmp studies/three_input_tp_hitting_20261016/CIRCLE_WICK_STEP4_HERMITE.cpp -o data/generated/three_input_tp_hitting_20261016/native_audit_xWlBxY/lower4_hermite.so
```

It succeeded with four conversion warnings for modulo results assigned from
`long long` to `int`. For the wrapper's positive integer orders and bounded
flat index, each remainder is between zero and its `int` divisor minus one;
these warnings do not indicate a truncation in the audited enumeration.

The first exact command independently integrates both innovation groups. It
uses no conditional-moment helper from the implementation as its oracle.

```bash
python -B - <<'PY'
import itertools, sys
from pathlib import Path
import numpy as np
from scipy.special import roots_hermitenorm
sys.path.insert(0,str(Path('studies/three_input_tp_hitting_20261016').resolve()))
import WICK_STEP4_SPECIALIZED as s
D=np.longdouble; rng=np.random.default_rng(581)
lib=s._load_lower4_native('data/generated/three_input_tp_hitting_20261016/native_audit_xWlBxY/lower4_hermite.so')
def normal(orders):
    axes=[roots_hermitenorm(n) for n in orders]
    ix=np.array(list(itertools.product(*(range(n) for n in orders))))
    z=np.column_stack([axis[0][ix[:,j]] for j,axis in enumerate(axes)]).astype(D)
    w=np.ones(len(ix),dtype=D)
    for j,axis in enumerate(axes): w*=np.asarray(axis[1][ix[:,j]]/np.sqrt(2*np.pi),dtype=D)
    return z,w
def matrix(scale=.2): return np.asarray(rng.normal(size=(3,3))*scale,dtype=D)
def root(): return np.tril(matrix(.1))+np.eye(3,dtype=D)*D('.7')
Ru,Rv,Rw=root(),root(),root(); cuv,cuw,cvw=matrix(),matrix(),matrix()
state=dict(tau=D('.17'),diagnostics={},xroot=np.asarray([[1,0],[.8,.6],[-.6,.8]],dtype=D),
    C=np.asarray([[1,.8,-.6],[.8,1,0],[-.6,0,1]],dtype=D),
    r1=np.asarray([.3,-.4,.2],dtype=D),r2=np.asarray([-.2,.5,.35],dtype=D),
    r3=np.asarray([.6,-.15,-.4],dtype=D),alpha=matrix(),beta=matrix(),
    kappa=D('.13'),D30=matrix(),D32=matrix(),D33=np.eye(3,dtype=D)*D('.21'),
    root_u=Ru,inverse_u=np.asarray(np.linalg.inv(np.asarray(Ru,float)),dtype=D),
    coefficient_uv=cuv,innovation_v=Rv@Rv.T,covariance_uw=Ru@cuw,
    covariance_vw=cuv.T@cuw+Rv@cvw,covariance_w=cuw.T@cuw+cvw.T@cvw+Rw@Rw.T)
parameters,context=s._native_parameters(state)
R1,R2,R3=[-2*state['tau']*state['C']*state[k][None,:] for k in ('r1','r2','r3')]
def fields(X,U,V,W):
    P=X+(X*(U+X**2@state['alpha'].T/3))@R1.T
    P3=P+(P*(V+X**2@state['beta'].T/3+state['kappa']*P**2))@R2.T
    Q=P3+(P3*(W+(X**2@state['D30'].T+P**2@state['D32'].T+P3**2@state['D33'].T)/3))@R3.T
    return P,P3,Q
z,weights=normal([7]*3+[3]*3); errors=[]
for case in range(4):
    xx=np.asarray(rng.normal(size=2)*.7,dtype=D); uu=np.asarray(rng.normal(size=3)*.8,dtype=D)
    out=np.zeros(63,dtype=D); lib.lower4_node(parameters,xx,uu,out)
    X=xx@state['xroot'].T; U=uu@Ru.T
    V=uu@cuv+z[:,:3]@context['root_v'].T
    W=uu@context['coefficient_uw']+z[:,:3]@context['coefficient_vw']+z[:,3:]@context['root_w'].T
    P,P3,Q=fields(X,U,V,W); Q2=Q**2
    expected=np.zeros((7,3,3),dtype=D)
    for j,H in enumerate((np.broadcast_to(X**2,Q2.shape),np.broadcast_to(P**2,Q2.shape),P3**2)):
        expected[j]=(H.T*weights)@Q2/3
    expected[3]=(Q2.T*weights)@Q2/3
    expected[4]=uu[:,None]*(weights@Q2)[None]
    expected[5]=(z[:,:3].T*weights)@Q2
    expected[6]=(z[:,3:].T*weights)@Q2
    error=np.max(abs(out.reshape(7,3,3)-expected)); scale=1+np.max(abs(expected))
    assert error<D('1e-11')*scale,(case,error,scale)
    errors.append(float(error/scale))
# A separate reduced-degree artificial state permits a full source-score check.
state['kappa']=D(0); state['D32']=np.zeros((3,3),dtype=D); state['D33']=np.zeros((3,3),dtype=D)
parameters,context=s._native_parameters(state)
z,weights=normal([4]*3+[3]*3+[2]*3)
X=np.asarray([.4,-.6,.3],dtype=D)
U=z[:,:3]@Ru.T; V=z[:,:3]@cuv+z[:,3:6]@context['root_v'].T
W=z[:,:3]@context['coefficient_uw']+z[:,3:6]@context['coefficient_vw']+z[:,6:]@context['root_w'].T
P,P3,Q=fields(X,U,V,W); scores=(z.T*weights)@Q**2
actual_w=context['inverse_w'].T@scores[6:]
actual_v=context['inverse_v'].T@(scores[3:6]-context['coefficient_vw']@actual_w)
actual_u=state['inverse_u'].T@(scores[:3]-cuv@actual_v-context['coefficient_uw']@actual_w)
actual=np.vstack((actual_u,actual_v,actual_w)); expected=np.zeros((9,3),dtype=D)
step=D('1e-24')
for coordinate in range(9):
    args=[np.asarray(v,dtype=np.clongdouble) for v in (U,V,W)]
    args[coordinate//3][:,coordinate%3]+=1j*step
    Qcomplex=fields(X,*args)[2]
    expected[coordinate]=weights@(np.imag(Qcomplex**2)/step)
score_error=np.max(abs(actual-expected)); assert score_error<D('1e-10'),score_error
print({'conditional_cases':4,'nodes_per_conditional_case':7**3*3**3,'max_scaled_conditional_error':max(errors),'all_63_outputs_checked':True,'source_score_nodes':len(z),'source_score_derivatives':27,'max_source_score_error':float(score_error),'trajectory_runs':0})
PY
```

Observed output, exit status zero:

```text
{'conditional_cases': 4, 'nodes_per_conditional_case': 9261, 'max_scaled_conditional_error': 1.1535323363892165e-16, 'all_63_outputs_checked': True, 'source_score_nodes': 13824, 'source_score_derivatives': 27, 'max_source_score_error': 7.714098457234364e-17, 'trajectory_runs': 0}
```

The next command checks discrete node enumeration, weighting, thread reduction,
a requested prefix, and the time gate. Its deliberately small outer rule is
only a finite-sum implementation check, not an exact full model integral.

```bash
python -B - <<'PY'
import ctypes, itertools, sys
from pathlib import Path
import numpy as np
from scipy.special import roots_hermitenorm
sys.path.insert(0,str(Path('studies/three_input_tp_hitting_20261016').resolve()))
import WICK_STEP4_SPECIALIZED as s
D=np.longdouble
lib=s._load_lower4_native('data/generated/three_input_tp_hitting_20261016/native_audit_xWlBxY/lower4_hermite.so')
# Direct parameter packing avoids training-state construction entirely.
xroot=np.asarray([[1,0],[.6,.8],[-.8,.6]],dtype=D)
R=np.asarray([[.1,.02,-.01],[.03,-.1,.01],[.04,.02,.05]],dtype=D)
zero=np.zeros((3,3),dtype=D); eye=np.eye(3,dtype=D)
parameters=np.concatenate([xroot.ravel(),R.ravel(),(2*R).ravel(),(-R).ravel(),
                          zero.ravel(),zero.ravel(),zero.ravel(),zero.ravel(),
                          np.asarray([.02,-.03],dtype=D),eye.ravel(),R.ravel(),
                          eye.ravel(),(R/2).ravel(),(-R/3).ravel(),eye.ravel(),eye.ravel()])
x,w=roots_hermitenorm(3); x=np.asarray(x,dtype=D); w=np.asarray(w/np.sqrt(2*np.pi),dtype=D)
expected=np.zeros(63,dtype=D); prefix=np.zeros(63,dtype=D)
for count,index in enumerate(itertools.product(range(3),repeat=5)):
    at=np.asarray(index); point=x[at]; weight=np.prod(w[at]); values=np.zeros(63,dtype=D)
    lib.lower4_node(parameters,np.ascontiguousarray(point[:2]),np.ascontiguousarray(point[2:]),values)
    expected+=weight*values
    if count<17: prefix+=weight*values
errors=[]
for requested,threads,reference in ((243,1,expected),(243,2,expected),(17,2,prefix)):
    out=np.zeros(63,dtype=D); visited=ctypes.c_longlong(); elapsed=ctypes.c_double()
    complete=lib.lower4_integrate(parameters,3,3,x,w,x,w,requested,10.,threads,out,ctypes.byref(visited),ctypes.byref(elapsed))
    assert complete==1 and visited.value==requested
    error=np.max(abs(out-reference)); assert error<1e-14,error; errors.append(float(error))
out=np.full(63,D(7)); visited=ctypes.c_longlong(); elapsed=ctypes.c_double()
complete=lib.lower4_integrate(parameters,3,3,x,w,x,w,243,1e-12,2,out,ctypes.byref(visited),ctypes.byref(elapsed))
assert complete==0 and visited.value<243
print({'full_discrete_grid_nodes':243,'thread_counts':[1,2],'prefix_nodes':17,'max_enumeration_error':max(errors),'time_gate_incomplete':True,'trajectory_runs':0})
PY
```

Observed output, exit status zero:

```text
{'full_discrete_grid_nodes': 243, 'thread_counts': [1, 2], 'prefix_nodes': 17, 'max_enumeration_error': 5.421010862427522e-19, 'time_gate_incomplete': True, 'trajectory_runs': 0}
```
