# Scoped sparse-Wick implementation audit

Audit date: 2026-10-18. This is a fresh scoped, non-author static audit with
small deterministic algebra checks. No trajectory was run and no numerical
trajectory outputs or earlier reports were read. This report makes no fitting,
loss-decay, numerical-feasibility, or promotion claim.

The audited implementation correctly transcribes the supplied finite-step
polynomial recurrence in its source ordering, response derivatives, history
ranges, simultaneous updates, and covariance extensions. Its Wick arithmetic
passed the independent algebra checks below. Resource handling and output
completeness have the qualifications listed below; this is not an unconditional
certification of the driver.

## Inputs and version

The only scientific inputs were the three files explicitly supplied by the
supervisor:

| Input | SHA256 |
|---|---|
| `CIRCLE_WICK_SPARSE.py` in this study | `5ba7116835c5b725842bf2d28a09b8f02036f578ef0924cda4bb79860e50de3a` |
| `studies/three_input_explicit_tp_geometry_20261016/RESULT.md` | `d589d4de7d01c21c8592cd96651284434dc5b09ced6ac46295a3fcbd480aa3bc` |
| `/home/codex-b/.codex/attachments/3cfefcad-61f7-4d70-bc39-b758c77acb51/Pasted text.txt` | `5d20d8d379038e4020f926e39391533ffce5854ecb5384df233632ed79146292` |

The source hash was checked again after the deterministic checks and was
unchanged. HEAD was `108d315b740d8ac2d5d25947cadc4af7b42ed57f`; the shared
index was empty. Concurrent working-tree changes were preserved. Required
process, rigorous-mathematics, research-audit, and canonical-notation instructions
were read, including the neural-network notation reference.

The allowed `RESULT.md` itself ends with a sentence reporting an earlier audit
verdict. That sentence was encountered while reading the complete allowed
input. No referenced audit was opened and its verdict was not used. This is
therefore a scoped implementation check, not a blind promotion review.

The finite Gaussian-program theorem cited by `RESULT.md` was outside this
assignment's input scope. Identification of the recurrence with the network's
population limit is taken from the supplied recurrence, not independently
reproved here.

## What the implementation preserves

Write \(k\) for the current Euler step, \(\tau=2h/3\), and
\(r_{a,k}=f_{a,k}-y_a\). The network activation is
\(\phi(z)=z^2/\sqrt3\), and the supplied backward coordinates are
\(\Delta_a^{(2),k}=2w_kZ_a^{(2),k}/\sqrt3\) and
\(\Delta_a^{(1),k}=2Z_a^{(1),k}B_{a,k}/\sqrt3\).

**Independent roots.** The lower initial variables are two independent
standard Gaussians \(\xi_0,\xi_1\), with
\(X_a=\cos(\theta_a)\xi_0+\sin(\theta_a)\xi_1\). Consequently
\(\mathbb E[X_aX_b]=\cos(\theta_a-\theta_b)=C_{ab}\). The entire reverse-source
group is independent of these roots: the initial covariance is the identity,
and every later extension prepends exactly two zero cross rows (lines 175 and
245). Thus for any monomial in these sources,

\[
\mathbb E[\xi_0^{p}\xi_1^{q}T^{\alpha}]
=\mathbb E[\xi_0^p]\mathbb E[\xi_1^q]\mathbb E[T^{\alpha}],
\qquad
\mathbb E[\xi_i^{2j}]=(2j-1)!!,
\quad \mathbb E[\xi_i^{2j+1}]=0.
\]

Lines 116–127 implement this identity correctly. The optimization requires
independent *standard* roots; the general `Wick` class does not validate that
precondition, but this driver constructs it correctly.

**Wick recursion and cache growth.** For an exponent vector \(\alpha\), pick
an index \(i\) with \(\alpha_i>0\). Gaussian integration by parts gives

\[
\mathbb E[g^\alpha]
=\sum_j (\alpha_j-\mathbf1_{i=j})\Sigma_{ij}
   \mathbb E[g^{\alpha-e_i-e_j}].
\]

Lines 139–145 use this multiplicity, remove the selected occurrence and its
partner, and suppress zero-covariance terms. Odd total degree and constants
are handled correctly. The formula permits singular covariance. `extend`
copies the old covariance block unchanged, so a moment involving only old
source indices cannot change; retaining its cache entry is valid. New source
indices are first used after extension. A covariance edit to an old entry
would invalidate the cache, but the audited driver makes no such edit.

**Cached initial forward query.** Since \(w_0=0\), both initial backward
responses vanish, and step one leaves both hidden matrices unchanged.
Reusing `z2` at step one and keeping `forward_times=[0]` is therefore an exact
reuse of the same finite-network call. It is not an identification of
unrelated sources merely because their covariance is singular. If the two
identical calls were formally retained as \(G_0,G_1\), substitution
\(G_0=G_1=G\) satisfies

\[
\partial_G P(G,G)
=(\partial_{G_0}P+\partial_{G_1}P)(G,G).
\]

Their feature multipliers also coincide. Thus the single cached derivative
used in the reverse response is exactly the sum of the two distinct-call
response derivatives. Subsequent genuinely new forward calls remain
distinct even if their covariance becomes singular.

**All-history ranges and scalar derivatives.** The lower source index
`2+3*(s-1)+b` identifies \(T_{b,s}\). The upper source index `3*query+b`
identifies the forward query with time `forward_times[query]`, namely
\(0,2,3,\ldots,k\). Forward response and learned-matrix terms use
\(1\le s<k\) (lines 218–222). Reverse response derivatives use every forward
query through \(k\), and reverse learned-matrix terms use \(1\le s<k\)
(lines 253–260). These are the ranges in the supplied recurrence after
caching the duplicate initial query. `derivative` acts only on monomial
exponents; all previously evaluated coefficients, residuals, and covariance
entries remain fixed as required.

**Simultaneous updates.** `wnew` uses \(H^{(2),k-1}\), and `z1new` uses
\(\Delta^{(1),k-1}\), both with \(r_{k-1}\). New upper responses are then
constructed using the trained-matrix history through \(k-1\), and new
backward responses use the new readout and new forward fields. The old state
is replaced only after this backward pass. There is no use of a same-step
new residual in a stored-parameter update.

**Covariance extension.** The upper blocks are uncentered pairings of lower
features, and the lower blocks are uncentered pairings of upper backward
responses. The new-old orientations and dimensions agree with the source
ordering. These are Gram extensions and hence positive semidefinite in exact
arithmetic; subtracting feature means would have been wrong. No covariance
inverse or sampled Gaussian integration appears. Floating-point roundoff is
not controlled by this algebraic positivity argument.

**Packed monomials.** A key is
\(\sum_i\alpha_i2^{16i}\). Adding keys gives exponent-vector addition whenever
each resulting exponent is below \(2^{16}\); differentiating subtracts one
unit at the selected index and multiplies by its exponent. For this driver,
let \(d_k\) bound the total degree of \(Z^{(1),k}\). Then
\(d_1=1\), \(\deg B_k\le2d_k\), and
\(d_{k+1}\le3d_k\), so \(d_k\le3^{k-1}\).
Every lower moment actually evaluated through step eight has total degree
at most \(4\cdot3^7=8748\). Upper degrees are smaller: the successive bounds
for \(Z^{(2),k}\), \(k=1,\ldots,8\), are
\(1,3,5,11,21,43,85,171\); the largest evaluated upper moment degree is at
most 512. Thus the configured horizon of at most eight cannot cause a
16-bit exponent carry. There is no general carry check in `Algebra.mul`,
so this conclusion is specific to the audited horizon and recurrence.

## Defects and limits of the driver

1. **The moment-count guard is periodic, not a strict cap** (lines 109–113).
   The comparison occurs only when the miss counter is a multiple of 4096.
   A deterministic check with `max_moments=2` completed ten cache misses
   without raising. Each cache can exceed its configured threshold until
   the next check. This affects resource promises, not the value of a
   completed contraction. The time guard is also cooperative, not a hard
   wall-clock deadline.

2. **High-degree contractions can raise an unhandled `RecursionError`**
   (line 145 versus the exception list at line 267). With the default
   Python recursion limit 1000, contracting the single monomial \(g^{1200}\)
   under \(g\sim N(0,1)\) raised after 499 uncached calls. Its true moment
   is within this platform's `longdouble` range; the obstruction is stack
   depth. A trajectory reaching such a contraction would terminate without
   the driver's structured incomplete-result record. The static degree
   bounds do not rule out this obstruction. This check does not assert that
   any particular trajectory reaches it.

3. **The final requested step has no lower backward pass** (lines 240–241).
   Its prediction and upper backward fields are evaluated, but \(T_k\),
   \(B_k\), and \(\Delta^{(1),k}\) are not constructed. The returned record
   correctly says `backward_complete=False`. This does not change the
   computed prediction at that step; it means the result is not the complete
   final-step geometry described in the supplied mathematical construction.

4. **The returned artifact is a summary, not the closed polynomial state.**
   `all_fields_lower`, `all_fields_upper`, the source covariances, and the
   residual history are local variables and are discarded on return.
   `result.json` therefore does not contain enough information to query an
   arbitrary historical pairing or restart the recurrence. The final
   `geometry_scope` string should be read as an internal algebra capability,
   not a statement that every historical Gram entry or its state was saved.

5. **The initial loss is hardcoded to 1** (line 192), although the callable
   and CLI permit arbitrary integer labels. Its correct general value is
   \((y_1^2+y_2^2+y_3^2)/3\). The current value is correct for labels in
   \(\{-1,1\}\). This does not affect the subsequent recurrence because
   `residual_history` is initialized independently to `-y`.

Initialization precedes the protected exception block, so a resource failure
during initialization likewise need not produce a structured result. Finite
precision, cancellation, underflow, and Gram roundoff remain numerical issues;
these tests establish neither a trajectory error bound nor the feasibility of
large sparse convolutions. No source changes were made by this audit.

## Deterministic checks and exact commands

Working directory: `/home/amir/Codes/PDE`. NumPy was 1.26.4; `longdouble` had
18 decimal digits of precision on this platform. Both commands exited zero.
The first oracle expands each correlated Gaussian as an integer linear image
of independent standard normals and integrates the resulting polynomial by
one-variable moments. It therefore does not reuse the production covariance
recursion as its reference. The singular-Gaussian and independent-root suites
each contain all 1287 five-variable monomials of total degree at most eight.

```bash
python -B - <<'PY'
import importlib.util, itertools, math
import numpy as np
spec=importlib.util.spec_from_file_location('sparse','studies/three_input_tp_hitting_20261016/CIRCLE_WICK_SPARSE.py')
m=importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
alg=m.Algebra(np.longdouble,100000,1000000,1000000,60)
def pack(a): return sum(int(v)<<(m.BITS*i) for i,v in enumerate(a))
def tuples(n,d):
    return (a for a in itertools.product(range(d+1),repeat=n) if sum(a)<=d)
def df(n): return 0 if n%2 else math.prod(range(1,n,2))
def oracle(a,L):
    p={(0,)*len(L[0]):1}
    for row,power in zip(L,a):
        for _ in range(power):
            q={}
            for alpha,c in p.items():
                for j,v in enumerate(row):
                    if v:
                        beta=list(alpha); beta[j]+=1; beta=tuple(beta)
                        q[beta]=q.get(beta,0)+c*int(v)
            p=q
    return sum(c*math.prod(df(e) for e in a) for a,c in p.items())
L=np.array([[1,0,1],[0,1,-1],[1,1,0],[2,-1,1],[-1,0,2]],dtype=int)
C=L@L.T
w=m.Wick(alg,C[:3,:3]); old=list(tuples(3,6))
for a in old: assert w.moment(pack(a))==oracle(a,L[:3]),a
before=w.calls
w.extend(C[:3,3:],C[3:,3:])
for a in old: assert w.moment(pack(a))==oracle(a,L[:3]),a
assert before==w.calls
count=0
for a in tuples(5,8):
    assert w.moment(pack(a))==oracle(a,L),a
    count+=1
R=np.array([[1,0,0,0],[0,1,0,0],[0,0,1,1],[0,0,1,-1],[0,0,2,1]],dtype=int)
r=m.Wick(alg,R@R.T,independent_roots=2)
for a in tuples(5,8): assert r.moment(pack(a))==oracle(a,R),a
rng=np.random.default_rng(592)
def random_poly():
    p={}
    for _ in range(15):
        a=tuple(rng.multinomial(int(rng.integers(0,11)),np.ones(6)/6))
        p[a]=p.get(a,0)+int(rng.integers(-4,5))
    return {a:c for a,c in p.items() if c}
for _ in range(30):
    p,q=random_poly(),random_poly(); expected={}
    for a,x in p.items():
        for b,y in q.items():
            c=tuple(v+u for v,u in zip(a,b)); expected[c]=expected.get(c,0)+x*y
    expected={pack(a):v for a,v in expected.items() if v}
    pp={pack(a):np.longdouble(v) for a,v in p.items()}
    qq={pack(a):np.longdouble(v) for a,v in q.items()}
    assert alg.mul(pp,qq)==expected
    for i in range(6):
        derivative={}
        for a,v in p.items():
            if a[i]:
                b=list(a); b[i]-=1; derivative[pack(b)]=v*a[i]
        assert alg.derivative(pp,i)==derivative
# A supported-horizon degree bound is below the first 16-bit carry.
assert 4*3**7==8748 < 2**m.BITS
boundary={pack((65534,0)):np.longdouble(1)}
assert alg.mul(boundary,alg.var(0))=={pack((65535,0)):np.longdouble(1)}
assert alg.derivative(boundary,0)=={pack((65533,0)):np.longdouble(65534)}
# Verify the documented cache guard is only periodic, using no run() calls.
small=m.Algebra(np.longdouble,1000,10000,2,60)
g=m.Wick(small,np.eye(1))
for e in range(10): g.moment(pack((e,)))
assert g.calls>small.max_moments
print({'generic_gaussian_cases':count,'independent_root_cases':count,'old_cached_cases_preserved':len(old),'packed_products':30,'packed_derivatives':180,'max_supported_moment_degree_bound':8748,'guard_counterexample_calls':g.calls,'guard_limit':small.max_moments,'trajectory_runs':0,'status':'PASS'})
print({'python_numpy':np.__version__,'longdouble_precision':np.finfo(np.longdouble).precision})
PY
```

Observed output:

```text
{'generic_gaussian_cases': 1287, 'independent_root_cases': 1287, 'old_cached_cases_preserved': 84, 'packed_products': 30, 'packed_derivatives': 180, 'max_supported_moment_degree_bound': 8748, 'guard_counterexample_calls': 10, 'guard_limit': 2, 'trajectory_runs': 0, 'status': 'PASS'}
{'python_numpy': '1.26.4', 'longdouble_precision': 18}
```

The stack-depth check was:

```bash
python -B - <<'PY'
import importlib.util, sys
import numpy as np
spec=importlib.util.spec_from_file_location('sparse','studies/three_input_tp_hitting_20261016/CIRCLE_WICK_SPARSE.py')
m=importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
a=m.Algebra(np.longdouble,10000,10000,10000,10)
w=m.Wick(a,np.eye(1))
try:
    result=w.moment(1200)
except RecursionError:
    print({'monomial':'g^1200','recursion_limit':sys.getrecursionlimit(),'uncached_calls_before_error':w.calls,'error':'RecursionError','run_catches_error':False,'trajectory_runs':0})
else:
    print({'finite':bool(np.isfinite(result)),'uncached_calls':w.calls,'trajectory_runs':0})
PY
```

Observed output:

```text
{'monomial': 'g^1200', 'recursion_limit': 1000, 'uncached_calls_before_error': 499, 'error': 'RecursionError', 'run_catches_error': False, 'trajectory_runs': 0}
```

## Native backend and repaired driver: follow-up audit

The supervisor explicitly expanded this same scoped audit to
`CIRCLE_WICK_NATIVE.cpp`, `CIRCLE_WICK_NATIVE.py`, and the changed
`CIRCLE_WICK_SPARSE.py`. No trajectory or trajectory output was inspected.
The final unit-checked hashes were:

| File | SHA256 |
|---|---|
| `CIRCLE_WICK_NATIVE.cpp` | `49a4a31135678a346f19626b4a19992be922fd1314c84bf4fc16ef79f1a1f214` |
| `CIRCLE_WICK_NATIVE.py` | `3c3daaecb7d040c8c4be5a55b3593d707fb19bf273ed3c4aa6388d1c771d1556` |
| `CIRCLE_WICK_SPARSE.py` | `b6ba656bbcf90c2b82990f5eca66fda27037c0833fe2ef038757456e48929eee` |
| Audit-only `library.so` | `a82fb857788bb998be683b06abab733749c8d27e301aa3c54eef796815e1d013` |

The original audit above remains attached to its original hash. At the new
sparse hash, the moment cap is strict, initial loss uses the actual labels,
`return_state=True` exposes retained fields and covariances, and the driver
catches `RecursionError`. These changes supersede the corresponding original
defects. The final lower backward omission is an explicitly accepted scope:
the final prediction is computed, with `backward_complete=False`. State return
is optional and is not a validated restart API or default CLI serialization.

The native arithmetic preserves the monomial and Wick identities reviewed
above. It supports 32 coordinates, which covers the driver's at-most-eight
steps. Per-coordinate maxima prevent 16-bit exponent carries before any
convolution, and the eight-limb addition implements the packed sum. Moment
recursion uses the same multiplicities and ascending partner order as Python.
Covariance replacement clears old moments if any old covariance entry changes;
an unchanged old block preserves them. Independent roots are now explicitly
validated as an identity block independent of all other coordinates. Strict
moment and recursion-depth guards fail before returning an incomplete numerical
answer. Numerical overflow receives a finite-value check.

The native code compiled without warnings using GCC 11.4.0 and the command
below. Independent linear-image integration agreed exactly on all 1287
five-variable monomials through degree eight for each of a singular covariance
and an independent-root covariance. Thirty random integer-coefficient products
using all 32 coordinates agreed exactly with tuple-exponent convolution.
Cache extension and cache invalidation passed. The native calculation of
the single standard-normal moment of order 1200 was finite and agreed with
the double factorial within relative error `1e-17`; an order-9000 request
stopped at the explicit depth guard. This is an arithmetic check, not a claim
that a trajectory can reach either degree within its resources.

Two wrapper defects were found and repaired by the supervisor during this
audit. The initial native wrapper hash
`d55dffe0223570acc8653fc61ed85b5484d014fecf05abd70553af459314becb`
silently returned `inf` when a finite `longdouble` product was cast to
`float64`, even inside `np.errstate(over='raise')`; it also classified native
numerical overflow as `ResourceGate`. The final wrapper explicitly checks
finiteness after both product and Wick-result casts, removes zeros after
casting, and maps native status -3 to `FloatingPointError`. Both cast failures
and native multiplication overflow passed the corrected exception checks.
One first test run ended with an assertion exposing the silent cast; a second
run encountered the just-applied fix; the final run below exited zero.

The hash-provenance path now records the library hash before execution,
compares it after execution, imports optional build metadata, and reports
whether its source and binary hashes match. This fixes the original absence
of any declared source-to-binary binding. A missing or mismatching manifest
is explicitly reported as unverified; the wrapper does not enforce provenance
as a run gate. This audit independently built the tested binary from the
hashed C++ source. The host was little-endian, and NumPy and ctypes both used
16-byte `longdouble`; cross-platform ABI and endianness portability were not
established.

One remaining conditional output issue at the final hashes is conversion of
finite `longdouble` predictions and losses to Python `float` in the sparse
driver's records. Values beyond the binary64 range become `inf`, after which
the CLI's `allow_nan=False` JSON write raises `ValueError`. The decimal strings
can remain finite. No trajectory evidence is claimed for this edge case.
Initialization also remains outside the driver's structured exception block.
Malformed covariance shapes are not validated by the Python native wrapper;
the driver's internally constructed square covariances meet the required
shape, but this is not a general safe foreign-function API for arbitrary
caller-provided arrays.

The audit-only directory was created with:

```bash
mktemp -d data/generated/three_input_tp_hitting_20261016/native_audit_XXXXXX
```

It returned `data/generated/three_input_tp_hitting_20261016/native_audit_xWlBxY`.
The exact build command was:

```bash
g++ -std=c++11 -O3 -Wall -Wextra -Wconversion -fPIC -shared studies/three_input_tp_hitting_20261016/CIRCLE_WICK_NATIVE.cpp -o data/generated/three_input_tp_hitting_20261016/native_audit_xWlBxY/library.so
```

The final exact unit command was:

```bash
python -B - <<'PY'
import ctypes as ct, itertools, math, sys
from pathlib import Path
import numpy as np
sys.path.insert(0,str(Path('studies/three_input_tp_hitting_20261016').resolve()))
import CIRCLE_WICK_NATIVE as n
import CIRCLE_WICK_SPARSE as p
library=Path('data/generated/three_input_tp_hitting_20261016/native_audit_xWlBxY/library.so')
A,W=n.setup(library); a=A(np.longdouble,100000,1000000,1000000,60)
def pack(alpha): return sum(int(v)<<(16*i) for i,v in enumerate(alpha))
def alphas(d): return (x for x in itertools.product(range(d+1),repeat=5) if sum(x)<=d)
def df(k): return 0 if k%2 else math.prod(range(1,k,2))
def oracle(alpha,L):
    out={(0,)*len(L[0]):1}
    for row,power in zip(L,alpha):
        for _ in range(power):
            nxt={}
            for exponent,c in out.items():
                for j,v in enumerate(row):
                    if v:
                        b=list(exponent); b[j]+=1; b=tuple(b)
                        nxt[b]=nxt.get(b,0)+c*int(v)
            out=nxt
    return sum(c*math.prod(df(k) for k in exponent) for exponent,c in out.items())
L=np.array([[1,0,1],[0,1,-1],[1,1,0],[2,-1,1],[-1,0,2]]); C=L@L.T
w=W(a,C[:3,:3]); old={pack((2,2,0)):np.longdouble(1)}
assert w(old)==oracle((2,2,0),L[:3]); before=w.calls
w.extend(C[:3,3:],C[3:,3:]); assert w(old)==oracle((2,2,0),L[:3]) and w.calls==before
count=0
for alpha in alphas(8):
    assert w({pack(alpha):np.longdouble(1)})==oracle(alpha,L),alpha
    count+=1
R=np.array([[1,0,0,0],[0,1,0,0],[0,0,1,1],[0,0,1,-1],[0,0,2,1]])
r=W(a,R@R.T,2)
for alpha in alphas(8): assert r({pack(alpha):np.longdouble(1)})==oracle(alpha,R),alpha
w.covariance=2*C; w.update(); assert w.calls==0
assert w(old)==4*oracle((2,2,0),L[:3])
rng=np.random.default_rng(592); products=0
for _ in range(30):
    polys=[]
    for side in range(2):
        q={}
        for row in range(15):
            alpha=tuple(rng.multinomial(int(rng.integers(0,11)),np.ones(32)/32))
            q[alpha]=q.get(alpha,0)+int(rng.integers(-4,5))
        polys.append({alpha:c for alpha,c in q.items() if c})
    q,s=polys; expected={}
    for alpha,x in q.items():
        for beta,y in s.items():
            key=pack(tuple(v+u for v,u in zip(alpha,beta)))
            expected[key]=expected.get(key,0)+x*y
    expected={key:c for key,c in expected.items() if c}
    assert a.mul({pack(alpha):np.longdouble(c) for alpha,c in q.items()},
                 {pack(alpha):np.longdouble(c) for alpha,c in s.items()})==expected
    products+=1
errors={}
def failure(label,fn,kind=p.ResourceGate):
    try: fn()
    except kind as e: errors[label]=(type(e).__name__,str(e))
    else: raise AssertionError('Expected failure: '+label)
failure('packed_overflow',lambda:a.mul({65535:np.longdouble(1)},a.var(0)))
failure('outside_covariance',lambda:W(a,np.eye(1))({1<<16:np.longdouble(1)}))
failure('invalid_root_block',lambda:W(a,np.array([[2.]]),1))
failure('numeric_overflow',lambda:a.mul({0:np.finfo(np.longdouble).max},{0:np.longdouble(2)}),FloatingPointError)
small=A(np.longdouble,100,100,2,60); capped=W(small,np.eye(1))
assert capped({0:np.longdouble(1)})==1 and capped({1:np.longdouble(1)})==0
failure('native_moment_cap',lambda:capped({2:np.longdouble(1)})); assert capped.calls==2
pa=p.Algebra(np.longdouble,100,100,2,60); pw=p.Wick(pa,np.eye(1))
assert pw.moment(0)==1 and pw.moment(1)==0
failure('python_moment_cap',lambda:pw.moment(2)); assert pw.calls==2
high=W(a,np.eye(1)); value=high({1200:np.longdouble(1)}); expected=np.longdouble(1)
for k in range(1,1200,2): expected*=k
assert np.isfinite(value) and abs(value/expected-1)<np.longdouble('1e-17')
failure('native_recursion_cap',lambda:W(a,np.eye(1))({9000:np.longdouble(1)}))
a64=A(np.float64,100,100,1000,60)
assert a64.mul({0:np.float64(1e-200)},{0:np.float64(1e-200)})=={}
with np.errstate(over='raise'):
    failure('float64_product_cast',lambda:a64.mul({0:np.float64(1e200)},{0:np.float64(1e200)}),FloatingPointError)
    failure('float64_Wick_cast',lambda:W(a64,np.eye(1))({400:np.float64(1)}),FloatingPointError)
print({'generic_gaussian_cases':count,'independent_root_cases':count,'packed_products_32_coordinates':products,'cache_extension_preserved':True,'cache_covariance_change_cleared':True,'high_degree_1200_finite':bool(np.isfinite(value)),'numpy_longdouble_bytes':np.dtype(np.longdouble).itemsize,'ctypes_longdouble_bytes':ct.sizeof(ct.c_longdouble),'byteorder':sys.byteorder,'trajectory_runs':0})
print({'error_checks':errors})
print({'bundled_small_tests':n.small_tests(library)})
PY
```

Observed final output:

```text
{'generic_gaussian_cases': 1287, 'independent_root_cases': 1287, 'packed_products_32_coordinates': 30, 'cache_extension_preserved': True, 'cache_covariance_change_cleared': True, 'high_degree_1200_finite': True, 'numpy_longdouble_bytes': 16, 'ctypes_longdouble_bytes': 16, 'byteorder': 'little', 'trajectory_runs': 0}
{'error_checks': {'packed_overflow': ('ResourceGate', 'packed_exponent_overflow'), 'outside_covariance': ('ResourceGate', 'wick_key_outside_covariance'), 'invalid_root_block': ('ResourceGate', 'independent_roots_require_identity_covariance_block'), 'numeric_overflow': ('FloatingPointError', 'nonfinite_polynomial_product'), 'native_moment_cap': ('ResourceGate', 'gaussian_moment_cache_limit'), 'python_moment_cap': ('ResourceGate', 'gaussian_moment_cache_limit: 2'), 'native_recursion_cap': ('ResourceGate', 'wick_recursion_depth_limit'), 'float64_product_cast': ('FloatingPointError', 'nonfinite_after_selected_precision_cast'), 'float64_Wick_cast': ('FloatingPointError', 'nonfinite_after_selected_precision_cast')}}
{'bundled_small_tests': {'passed': True, 'convolution_error': 0.0, 'maximum_Wick_error': 0.0, 'polynomial_degrees_checked': [0, 1, 2, 3, 4, 5, 6, 7, 8], 'singular_covariance_checked': True}}
```
