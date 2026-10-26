# Canonical early-geometry oracle adapter

`CIRCLE_STEIN_ORACLE.py` exposes complete physical response geometry through
Euler step two and can expose complete forward/reverse source geometry through
step three. The literal polynomial recurrence remains the oracle; this adapter
does not use the new Stein solver. A fresh independent two-step comparison on
all three prescribed cases passes for every retained physical Gram,
source Gram, source/response cross Gram and prediction. The largest normalized
Gram discrepancy is `8.522100126279193e-16`.

No fresh fourth-step trajectory was executed in this subtask. The two existing
fourth-step records are identified below, including their source versions.
There is no equal-label fourth-step result in the inspected continuation report.

## Model, scaling and indexing

The lower and upper fields live on separate Gaussian probability spaces, with
expectations respectively `E_1` and `E_2`. For sample `a=0,1,2` and integer
Euler time `t`, the physical fields are

    H1[t,a] = Z1[t,a]^2/sqrt(3),
    H2[t,a] = Z2[t,a]^2/sqrt(3),
    D1[t,a] = 2 Z1[t,a] B[t,a]/sqrt(3),
    D2[t,a] = 2 w[t] Z2[t,a]/sqrt(3),
    prediction[t,a] = E_2[w[t] H2[t,a]].

The physical step `h` gives `tau=2h/3`; loss is the unhalved mean squared
error. Step `t` includes the simultaneous Euler update from `t-1`, its forward
pass and its backward pass. The original sparse driver stops after the final
forward pass. The adapter finishes that backward pass using the same formal
named-source derivatives and all history terms, without beginning step `t+1`.

For Gaussian forward sources `G[t,a]` and reverse sources `T[t,a]`,

    E_2[G[s,a] G[t,b]] = E_1[H1[s,a] H1[t,b]],
    E_1[T[s,a] T[t,b]] = E_2[D2[s,a] D2[t,b]].

The exported `T` is physical. The specialized code's lower variables `U,V,W`
equal `T[1,:]/sqrt(3)`, `T[2,:]/sqrt(3)`, `T[3,:]/sqrt(3)`, respectively.
Its reverse covariance blocks therefore multiply by three when compared with
the adapter. The exact causal duplicates `G[1,a]=G[0,a]` and `T[0,a]=0` appear
explicitly in exported all-time source Grams; they are not new independent
Gaussian coordinates. Lower initial roots are independent of every `T`.

## Callable interface and output

From the study directory:

```python
import CIRCLE_STEIN_ORACLE as oracle
reference = oracle.run([2., 4.2], [1, -1, 1], h='.1', max_steps=2)
assert reference['complete']
```

To request source geometry through complete backward three with physical
geometry through two, use `max_steps=3, geometry_steps=2, library=...`, where
`library` is the compiled `CIRCLE_WICK_NATIVE.cpp` library. The Python backend
is sufficient for two steps. Root owns and budgets the longer oracle calls;
this subtask did not execute a three-step trajectory.

The principal keys are:

| Keys | Meaning |
|---|---|
| `predictions`, `losses` | Every time from zero through `max_steps` |
| `lower_labels`, `lower_gram` | `1`, then time-major `Z1,H1,B,D1`, each with three sample entries |
| `upper_labels`, `upper_gram` | `1`, then time-major `w,Z2,H2,D2`, with scalar `w` |
| `forward_source_labels`, `forward_source_gram` | Every `G[t,a]`, including time-one duplicates |
| `reverse_source_labels`, `reverse_source_gram` | Every physical `T[t,a]`, including zero time |
| `reverse_source_lower_cross` | `E_1[T[t,a] F_j]`, with `F_j` in `lower_labels` order |
| `forward_source_upper_cross` | `E_2[G[t,a] F_j]`, with `F_j` in `upper_labels` order |
| `literal_forward_times`, `literal_forward_source_gram` | Sparse source ordering, normally times `0,2,3` |
| `literal_reverse_source_gram` | Nonzero-time physical reverse source Gram |

Labels use `Z1[t,a]`, `D2[t,a]`, `w[t]`, and analogous strings, with zero-based
sample indices. `geometry_steps` is the explicit physical-history cutoff.
At cutoff two, the lower and upper physical Grams are `37x37` and `31x31`.
At source cutoff two, both source Grams are `9x9`; at cutoff three, `12x12`.
No cross-population coordinate coupling is silently introduced.

`complete` is true only if every requested contraction finished. Separate
flags report `terminal_backward_complete` and `source_geometry_complete`.
Failures retain the precise phase and reason. Polynomial counts, moments,
convolution pairs and the shared trajectory-plus-contraction wall time are
guarded. `literal_run` preserves the original driver's summary, explicitly
labelled as preceding adapter backward completion. It is not a second
summary of the finished adapter.

CLI output uses a fresh `--out` directory, stores long-double arrays in
`geometry.npz`, JSON metadata and source snapshots. Library and source hashes
are recorded. Exactness means finite polynomial identities in exact arithmetic;
these numerical arrays use floating arithmetic and are not interval enclosures.

## Fresh independent two-step checks

`validate_two_step(angles, labels)` independently constructs the same physical
fields using `CIRCLE_GRID_EXACT.two_steps` and the conditional formulas in
`WICK_STEP4_SPECIALIZED.upper_fields2`. Upper products have degree at most
12 in the initial Gaussian block and four in the next block, requiring product
Gaussian orders `(7,7,7,3,3,3)`, or 9,261 nodes. Lower fields are affine in the
newest reverse source. Its analytic elimination leaves product degrees at most
18 in the two initial root coordinates and six in the first three-dimensional
reverse block; orders `(10,10,4,4,4)`, or 6,400 nodes, suffice.

This reference does not use the adapter's completed backward polynomials.
It compares every retained physical Gram and source/response cross term,
including means from the constant coordinate. The diagonal normalization is
`abs(actual_ij-reference_ij)/sqrt((1+reference_ii)(1+reference_jj))`, using
the respective source/response diagonals for cross matrices. Predictions
additionally use relative denominator `max(1e-12,abs(reference))`. The
diagnostic tolerance is `1e-10`, tighter than the campaign's `1e-4` criterion.

| Case | Maximum physical Gram normalized error | Maximum source Gram normalized error | Maximum source/response normalized error | Prediction maximum absolute error |
|---|---:|---:|---:|---:|
| `(0,2,4.2)`, `(1,1,1)` | `7.668884978352405e-16` | `2.7475484223946344e-16` | `4.3255168895391693e-16` | `1.6263032587282567e-19` |
| `(0,2,4.2)`, `(1,-1,1)` | `6.471945434201231e-16` | `2.223698655767769e-16` | `2.223698655767769e-16` | `2.710505431213761e-20` |
| `(0,3.2,6.2)`, `(1,-1,1)` | `8.522100126279193e-16` | `3.45264181828009e-16` | `4.1409729927758875e-16` | `1.2197274440461925e-19` |

Reproduction command, from the study directory:

```bash
PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 python - <<'PY'
import json
import CIRCLE_STEIN_ORACLE as oracle
for angles, labels in (([2.,4.2],[1,1,1]),
                       ([2.,4.2],[1,-1,1]),
                       ([3.2,6.2],[1,-1,1])):
    print(json.dumps(oracle.validate_two_step(angles, labels)), flush=True)
PY
```

The three-case check used 3.03 CPU seconds. Earlier one-case checks used
1.53 CPU seconds. Total diagnostic computation in this subtask was below
five CPU seconds at that point, against a 30-second budget. All three cases
also verify exact `G[1]=G[0]` and exact zero `T[0]`. No later population
trajectory or finite network was executed. This validates the adapter's
two-step physical geometry; it does not establish accuracy of the new
numerical integration solver or any longer horizon.

The checked computation source hash was
`d805e03843cd20a6cc2b50bd90d38057fbd290ffa9f57c37036ff594af4bdc12`.
The final adapter changes only completion metadata and has hash
`707856b08629a2304c87379c41d1f0839157dcea4dc40f3798f5560ea17c8d35`.
Independent input hashes are
`CIRCLE_GRID_EXACT.py: 0e239308cf4e955cab12e0abfbc2e9fd5333b13d48f3576acec9e568141b3485`,
`CIRCLE_THREE_STEP.py: 95effe2ec5ffb289b8688f3086e5a192b3d86d398c6df31d35fb36dca0d22487`,
`WICK_STEP4_SPECIALIZED.py: 2646fe11c590d78ed77e27a50de84951babac615fccbf70b3df5d2a21ae58723`.

## Prior fourth-step oracle provenance

The following two existing records were inspected directly under
`data/generated/three_input_tp_hitting_20261016/`, following the separately
authorized `WICK_CONTINUATION_RESULT.md`. Both report complete fourth steps,
20,748,475 lower nodes and 614,125 upper nodes, at physical `h=0.1`.

| Existing record | Fourth prediction | Fourth loss |
|---|---|---:|
| `wick_hermite_step4_mixed/result.json` | `(1.408658997030061689, -0.059990088201839032565, 1.2339031003747039909)` | `0.36844382349910039336` |
| `wick_hermite_step4_near/result.json` | `(0.3491575897789129018, 0.33648019905169646574, 0.36243818747915618146)` | `0.872086743394839876` |

Their record SHA-256 values are, respectively,
`e859c206de0b75254971b306d980db6a79a9429f7d48b242b8db8e1ed5245ff6`
and `a58cfe19c88edeae434510cba5e7b110b8a5fa206203ca30425b323439d26b4a`.
Both bind the native source to
`d203e7e55b8ecc49b57686570dbed64a6179bd2f9a0fe3b2a1a12a8b510c5a6b`,
which equals the current native source hash. Their specialized Python source
hash is `4a3175b93e511df27b1062880fd5540739277d2b435146fe62d9254453cf0bfa`,
different from the current `2646fe11...` version. The continuation report
attributes intervening changes to guards; this subtask did not compare the
old snapshot against the new file and does not turn that account into a new
current-code fourth-step reproduction.

The continuation report describes independent source-geometry validation
through backward three on all three cases, but fourth-step trajectories only
on the two mixed-label cases. Equal-label fourth-step availability must not be
inferred from the three-case source-geometry statement. The direct fourth-step
call sequence is `prepare_step3`, `lower_step4_hermite`, `upper_step4`; the
full lower quadrature is outside this subtask's unit budget.

Required canonical-notation and research-investigation guidance kept physical
responses, scaled specialized sources, exact identities, floating checks and
prior evidence distinct. No maintained code, book, other study, Git index or
existing source file was changed.
