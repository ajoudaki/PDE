# Bounded canonical-flow diagnostic

## Preregistered design

This screening experiment is authorized only as a local numerical diagnostic.
It cannot establish an asymptotic rate or a probability bound.

The decision question is whether canonical trajectories show the candidate
collapse mechanism before reaching the numerical loss floor. H1 predicts
decreasing first features at the zero-labeled samples, a decreasing
instantaneous exponential loss-decay rate, and an effective power exponent
near the local-basin value 4/3. H0 predicts regular interpolation with a
nonvanishing observed exponential decay rate, or loss cancellation that
avoids first-feature collapse. Other or insufficiently long behavior is
inconclusive.

The exact model is X=I3, y=Y e3, U=phi1(A), H=phi2(WU),
f=H^T w/n, loss=||f-y||^2/3, and block mobilities (n,1,n).
A has independent N(0,1) entries, W has independent N(0,1/n) entries,
and w is exactly zero. The two activation pairs are
(tanh^2,tanh^2) and (sin^2(10 z),tanh^2). All layers are trained.
The eight fixed configurations are both activation pairs, both widths
24 and 48, and both labels Y=1 and Y=10. Seed 17013 is used at each width;
activation/label comparisons reuse the same realized initialization.

The main observable is
lambda_inst=-d log(loss)/dt=(4/3) r^T K r/||r||^2.
The effective power exponent is t*lambda_inst. Secondary observables are
the RMS zero-sample first and second features, residual coordinates,
readout signs, and a positive-orthant search for small values of v^T B v
with B=W^T diag(w) W and v>=0, ||v||=1. A negative search value is a
numerical obstruction to copositivity; a positive search value is not a
copositivity certificate.

The finite-window H1 screen requires a time span of at least a factor four,
loss above 1e-14*max(1,initial loss), both zero-sample first-feature RMS
values decreasing over that window, and effective powers in [0.8,2.0]
with coefficient of variation at most 0.35. H0's regular-rate screen
requires a factor-four time window above that same loss floor with
lambda_inst coefficient of variation at most 0.20 and effective powers
increasing by at least a factor two. These are descriptive finite-window
classifications only; failure of both screens is inconclusive.

Integration uses scipy.solve_ivp DOP853, rtol=2e-8 and atol=1e-10,
with checkpoints up to physical time 200. An additional ODE coordinate
integrates the exact nonnegative dissipation
||A_dot||_F^2/n+||W_dot||_F^2+||w_dot||^2/n.
Validity gates are finite states, no loss increase larger than
1e-7*max(1,initial loss), and maximum integrated energy defect at most
2e-5*max(1,initial loss). The independent instantaneous kernel/dissipation
identity is also checked. No tolerance replication is included in the
eight-trajectory budget, so passing these gates is an internal consistency
check rather than a demonstrated solver-convergence result.

The run stops early at loss below 1e-16*max(1,initial loss), at a 30-second
per-trajectory wall limit, or at the global wall limit of 270 seconds.
There are at most eight trajectories, no adaptive parameter sweep, and no
additional branch after observing results. All BLAS thread counts are one.
The terminal output records every attempted run, including truncations or
failures. Only this note, the study-owned script, and its named generated
JSON are written.

## Results

All eight runs reached physical time 200. Execution took 3.576 seconds in
total, with individual integration times from 0.24 to 0.95 seconds. There
were no failures, exclusions, truncations, or additional trajectories.

The four periodic-first-activation runs all passed the preregistered
finite-window collapse screen. Their endpoint effective powers were
1.35--1.41, near the local polynomial prediction 4/3. Their final readouts
were all strictly positive in the stored numerical states. This is the
strongest diagnostic observation; it does not establish asymptotic
polynomial fitting or a probability bound as width increases.

In the following table, $p(200)=200[-\dot{\mathcal L}/\mathcal L]$ and the
orthant column is the smallest value found by the prescribed search for
$v^\top Bv$, $v\ge0$, $\|v\|_2=1$, where
$B=W^\top\operatorname{diag}(w)W$. Positive search values are not
copositivity certificates.

| First activation | Width | Y | Loss at 200 | p(200) | Minimum readout | Orthant search | Screen |
|---|---:|---:|---:|---:|---:|---:|---|
| tanh² | 24 | 1 | 1.8142e-7 | 7.0345 | -1.0475 | -0.34021 | Inconclusive |
| sin²(10z) | 24 | 1 | 1.0306e-7 | 1.4065 | 0.01121 | 0.07309 | Collapse |
| tanh² | 24 | 10 | 8.0214e-6 | 1.4080 | -0.07660 | 0.02380 | Collapse |
| sin²(10z) | 24 | 10 | 1.5002e-8 | 1.3536 | 3.7849 | 1.00187 | Collapse |
| tanh² | 48 | 1 | 1.2744e-9 | 10.0828 | -1.2401 | -0.44447 | Inconclusive |
| sin²(10z) | 48 | 1 | 6.5781e-8 | 1.3753 | 0.001608 | 0.09547 | Collapse |
| tanh² | 48 | 10 | 3.9111e-6 | 1.8160 | -0.27167 | 0.02280 | Inconclusive |
| sin²(10z) | 48 | 10 | 6.8642e-9 | 1.3510 | 0.05187 | 2.50962 | Collapse |

Every screen used the last admissible time window, 43.381--200. The
periodic-first runs' effective powers ranged, respectively, over
[1.4065,1.6355], [1.3536,1.4264], [1.3753,1.5566], and
[1.3510,1.4308] in the table's order. Their instantaneous exponential
decay rates fell substantially over these windows; endpoint rates were
0.00703, 0.00677, 0.00688, and 0.00675. This is the expected finite-window
signature of a power law, but a later crossover remains possible.

The tanh²/tanh² runs at Y=1 produced explicit numerical negative orthant
directions, with values -0.340 and -0.444. They also retained substantial
zero-sample first features and developed negative readouts. This behavior
does not support the proposed strictly copositive collapse mechanism.
Neither passed the separately preregistered regular-rate screen, so these
data are not labeled proof or confirmation of exponential fitting.
At Y=10 the tanh²/tanh² outcomes were mixed: one passed the collapse
screen, and the other failed the requirement that both zero-sample first
features decrease over the final window.

The endpoint residuals and first-feature RMS values make the contrast
explicit:

| First activation | Width | Y | (r1,r2,r3) at 200 | First-feature RMS, samples 1 and 2 |
|---|---:|---:|---|---|
| tanh² | 24 | 1 | (-2.064e-4, 7.081e-4, -1.783e-5) | (0.3347, 0.4089) |
| sin²(10z) | 24 | 1 | (4.074e-4, 3.784e-4, -3.798e-7) | (0.06941, 0.06027) |
| tanh² | 24 | 10 | (4.266e-3, 2.422e-3, -5.115e-6) | (0.09455, 0.3003) |
| sin²(10z) | 24 | 10 | (1.529e-4, 1.471e-4, -4.922e-9) | (0.01209, 0.01144) |
| tanh² | 48 | 1 | (5.329e-5, -3.135e-5, -9.029e-7) | (0.3590, 0.4398) |
| sin²(10z) | 48 | 1 | (2.854e-4, 3.405e-4, -2.728e-7) | (0.04543, 0.05541) |
| tanh² | 48 | 10 | (2.650e-3, 2.171e-3, -6.991e-6) | (0.1214, 0.3441) |
| sin²(10z) | 48 | 10 | (1.017e-4, 1.012e-4, -3.086e-9) | (0.005524, 0.005550) |

All runs had strictly negative computed initial loss derivatives and
positive empirical initial feature-Gram eigenvalues. The smallest initial
eigenvalue across the runs was 0.01395. Both feature layers moved in every
run; their per-sample RMS displacements are retained in the JSON.

## Numerical validity and limits

The largest normalized integrated energy defect was 1.03e-9, well below
the preregistered 2e-5 gate. The largest absolute defect was 3.43e-8,
on the width-24, Y=10 periodic run. The maximum discrepancy between the
independent kernel formula for loss dissipation and the sum of squared
parameter velocities was 1.07e-14. No checkpoint showed a loss increase.
All eight runs passed the internal gates.

The absolute accumulated-energy defect can exceed the final small loss;
these gates control integration consistency against the initial energy,
not relative accuracy of an arbitrarily small loss. The dominant
zero-sample residuals in the periodic runs remain of order 1e-4 at the
endpoint, above the absolute state tolerance. No tighter-tolerance or
independent-method replication was performed. The numerical states also
place some target-sample first features extremely close to activation
maxima, where finite precision can round activation values to one.
These facts prevent interpreting the computed endpoint as a validated
asymptotic state.

The positive readouts in the four periodic runs give additional numerical
support for a positive semidefinite endpoint B. Its computed minimum
ordinary eigenvalues were 1.17e-5, 1.37e-3, 1.18e-8, and 6.17e-5 in the
table's periodic-run order. These floating-point eigenvalues are not
interval certificates, and the small width-48, Y=1 value illustrates why
an endpoint eigenvalue alone is not a width-uniform argument.

Only one seed was used at each width, and activation/label comparisons
share the corresponding initial arrays. Consequently the four periodic
observations are not four independent estimates of a success probability.
The observations cannot establish the user's required nonvanishing
failure probability as n tends to infinity.

## Research consequence

The periodic first activation is a stronger empirical candidate than
tanh² for the proposed collapse mechanism on this screening set. The
local t^(-4/3) proof in SLOW_RATE_ROUTE.md extends near any quadratic zero
of sin²(10z) by translating that zero and changing the local constants.
The missing mathematical step remains canonical Gaussian capture of a
suitable basin with probability bounded below independently of width.
These diagnostics do not close that step.

The experiment stops here under its eight-trajectory preregistration.
No follow-up parameter search, longer continuation, or tolerance rerun was
performed.

## Reproduction

Command, from the repository root:

    python studies/three_input_activation_boundary_20261013/DIAGNOSTIC_FLOW.py

Versions: Python 3 as recorded in the JSON, NumPy 1.26.4, SciPy 1.13.0.
The script sets OPENBLAS_NUM_THREADS, OMP_NUM_THREADS, MKL_NUM_THREADS,
NUMEXPR_NUM_THREADS, and VECLIB_MAXIMUM_THREADS to one before numerical
imports. The exact platform and Python patch version are stored in the
output.

Script SHA-256:

    0c18dd3fb54221aebbccbecc8302152a2f0b37177ff8aeb7d8c6d93c8f416bfd

Raw checkpoint observations, final parameter arrays, numerical gates,
solver counts, search directions, and configuration metadata:

    data/generated/three_input_activation_boundary_20261013/diagnostic_flow.json
