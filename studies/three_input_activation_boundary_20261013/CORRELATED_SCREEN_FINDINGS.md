# Correlated-triple finite-time screen

All eight tanh/tanh configurations fitted to normalized loss at most
\(10^{-12}\). The shifted second-layer activation
\(1+\tanh^2z\) gave a candidate plateau in all four width-48 screens.
The selected planar 60-degree case retained this behavior under tighter
tolerances and the width-96/new-seed check. The planar 30-degree case retained
it under tighter tolerances but escaped the near-one-third loss transient in
the width-96/new-seed check, together with the appearance of one negative
readout entry.

The campaign implements `CORRELATED_SCREEN_PROTOCOL.md` with no additional
training branch: sixteen screens and four validations used 226.66 seconds.
These results are finite-width, finite-horizon diagnostics; they establish
neither an infinite-time loss limit nor a Gaussian failure probability.

## Exact model and numerical implementation

Write the trained matrices as
\(A=W^{(1)}\in\mathbb R^{n\times3}\),
\(W=W^{(2)}\in\mathbb R^{n\times n}\), and the stored readout as
\(w=W^{(3)}\in\mathbb R^n\). The three columns of
\(X\in\mathbb R^{3\times3}\) are the normalized input vectors
\(x_a/\sqrt d\), so their actual input Gram is \(G=X^\top X\).
The planar triples are embedded in \(\mathbb R^3\) with zero third
coordinate. This leaves their predictions and training unchanged and permits
exact matching of all Gaussian arrays across geometries at fixed width and
seed. The unused column of \(A\) has zero velocity for the planar cases.

For sample \(a\in\{1,2,3\}\), the forward and backward quantities are

\[
\begin{aligned}
z_a^{(1)}&=AX_{:a},& h_a^{(1)}&=\phi^{(1)}(z_a^{(1)}),\\
z_a^{(2)}&=Wh_a^{(1)},&h_a^{(2)}&=\phi^{(2)}(z_a^{(2)}),\\
f_a&=w^\top h_a^{(2)}/n,& r_a&=f_a-y_a,
\qquad \mathcal L=\tfrac13\sum_a r_a^2,\\
\delta_a^{(2)}&=w\odot(\phi^{(2)})'(z_a^{(2)}),&
\delta_a^{(1)}&=(\phi^{(1)})'(z_a^{(1)})\odot W^\top\delta_a^{(2)}.
\end{aligned}
\]

The canonical block mobilities \((n,1,n)\) give

\[
\dot A=-\tfrac23\sum_a r_a\delta_a^{(1)}X_{:a}^\top,
\qquad
\dot W=-\tfrac{2}{3n}\sum_a r_a\delta_a^{(2)}h_a^{(1)\top},
\qquad
\dot w=-\tfrac23\sum_a r_a h_a^{(2)}.
\]

Differentiating the forward pass with respect to each trained block gives
\(\dot f_a=-\frac23\sum_b K_{ab}r_b\), where

\[
K_{ab}=
\frac{h_a^{(2)\top}h_b^{(2)}}n
+\frac{\delta_a^{(2)\top}\delta_b^{(2)}}n
 \frac{h_a^{(1)\top}h_b^{(1)}}n
+G_{ab}\frac{\delta_a^{(1)\top}\delta_b^{(1)}}n.
\]

Thus the velocity and kernel calculations independently evaluate

\[
-\dot{\mathcal L}
=\frac{\|\dot A\|_F^2}{n}+\|\dot W\|_F^2
 +\frac{\|\dot w\|_2^2}{n}
=\frac49r^\top Kr.
\]

The solver integrates the left expression as an additional state coordinate.
The energy defect is loss plus accumulated dissipation minus initial loss.
The first and second feature Grams have entries
\(h_a^{(\ell)\top}h_b^{(\ell)}/n\). Stored raw checkpoints also contain
predictions, residuals, feature RMS and RMS motion, all requested parameter
norms and readout signs, and both dissipation evaluations.

All scientific runs use float64 DOP853, the protocol's fixed 101 checkpoints,
and initial independent entries \(A_{ij}\sim N(0,1)\),
\(W_{ij}\sim N(0,1/n)\), \(w=0\). Tolerances are
`rtol=2e-8`, `atol=1e-10`, divided by ten for the tolerance checks.
The early-fitting stopping threshold is \(\mathcal L/\mathcal L(0)\le10^{-12}\).
The candidate slow-window calculation uses the last available window spanning
at least a factor of four in physical time, above normalized numerical floor
\(10^{-14}\). Screening labels and gates otherwise match the protocol.

Before any scientific trajectory, sixteen deterministic directional
finite-difference checks covered all four activation/label choices at width
seven, nonzero readout, and the nonorthogonal Gram with off-diagonal entries
0.8. The directions separately tested \(A\), \(W\), \(w\), and all blocks.
All passed; the largest absolute directional-derivative discrepancy was
\(4.99\times10^{-9}\).

## Results

Every attempted trajectory passed the internal numerical gates. Across all
twenty runs, the maximum energy defect divided by
\(\max(1,\mathcal L(0))\) was \(2.8822\times10^{-8}\), versus the gate
\(2\times10^{-5}\). There were no sampled loss increases. The largest
kernel-versus-velocity dissipation discrepancy divided by one plus their
absolute magnitudes was \(1.0610\times10^{-13}\), versus the gate
\(10^{-10}\). There were no solver failures or skipped trajectories.
Three runs reached their wall cap and are identified below.

All screened runs use width 48 and seed 271013. Choices 1--4 are, respectively:

1. \(\tanh/\tanh\), labels \((20,-10,15)\).
2. \(\tanh/\tanh\), labels \((0,0,20)\).
3. \(\sin^2(10z)/\tanh^2z\), labels \((0,0,20)\).
4. \(\tanh^2z/(1+\tanh^2z)\), labels \((0,0,20)\).

Here the slash separates the two layer activations, not a quotient.
In the table, the rate is \(-\dot{\mathcal L}/\mathcal L\), evaluated at the
reported endpoint. “Fitted” means the precommitted stopping threshold, not
exact interpolation.

| Run | Geometry | Choice | Endpoint time | Normalized loss | Rate | Outcome |
|---|---|---:|---:|---:|---:|---|
| 00 | Orthogonal | 1 | 21.9942 | 2.37052e-13 | 1.32468 | Fitted |
| 01 | Orthogonal | 2 | 21.9942 | 2.19947e-13 | 4.90415 | Fitted |
| 02 | Orthogonal | 3 | 200 | 2.23295e-11 | 0.00675150 | Candidate slow window |
| 03 | Orthogonal | 4 | 200 | 0.3333459075 | 1.91465e-7 | Candidate plateau |
| 04 | Planar 60-degree | 1 | 21.9942 | 2.28823e-13 | 1.26186 | Fitted |
| 05 | Planar 60-degree | 2 | 21.9942 | 2.26928e-13 | 1.33471 | Fitted |
| 06 | Planar 60-degree | 3 | 30.8890 | 2.59898e-14 | 0.889078 | Fitted |
| 07 | Planar 60-degree | 4 | 200 | 0.3333564767 | 3.53712e-7 | Candidate plateau |
| 08 | Planar 30-degree | 1 | 26.0649 | 1.29128e-13 | 1.30821 | Fitted |
| 09 | Planar 30-degree | 2 | 21.9942 | 2.63820e-13 | 1.32861 | Fitted |
| 10 | Planar 30-degree | 3 | 200 | 1.55719e-10 | 0.00858261 | Candidate slow window |
| 11 | Planar 30-degree | 4 | 60.9250 | 0.3334114966 | 3.86903e-6 | Candidate plateau; wall cap |
| 12 | Equicorrelated 0.8 | 1 | 26.0649 | 3.79029e-14 | 1.31067 | Fitted |
| 13 | Equicorrelated 0.8 | 2 | 21.9942 | 2.36416e-13 | 1.34368 | Fitted |
| 14 | Equicorrelated 0.8 | 3 | 200 | 1.02032e-10 | 0.00643690 | Candidate slow window |
| 15 | Equicorrelated 0.8 | 4 | 200 | 0.3333466925 | 2.03951e-7 | Candidate plateau |

The protocol's selection rule found no eligible tanh/tanh case above the
fitting threshold. Among the remaining activation choices, runs 11 and 07
had the largest attained terminal normalized losses and were selected in
that order. Run 11's endpoint is earlier because of its wall cap; selection
does not assert that its loss would be largest at a common horizon.
The orthogonal shifted-activation case was not selected, and no unplanned
validation was added.

| Parent | Validation | Endpoint time | Normalized loss | Rate | Outcome |
|---|---|---:|---:|---:|---|
| 11 | Width 48, tenfold tighter tolerances | 85.5640 | 0.3333888945 | 1.95664e-6 | Candidate plateau; wall cap |
| 11 | Width 96, seed 271014 | 101.4002 | 0.00772601465 | 0.0412320 | Regular-rate window; wall cap |
| 07 | Width 48, tenfold tighter tolerances | 200 | 0.3333564767 | 3.53712e-7 | Candidate plateau |
| 07 | Width 96, seed 271014 | 200 | 0.3333544699 | 3.21245e-7 | Candidate plateau |

Both same-width tolerance checks passed the precommitted agreement gates.
For run 11, the common recorded horizon is 60.9250019; normalized losses
differ by \(7.77\times10^{-15}\), and rates by \(2.46\times10^{-12}\).
For run 07, the common horizon is 200; those differences are
\(1.28\times10^{-15}\) and \(4.83\times10^{-16}\). This confirms numerical
agreement on those finite common horizons only.

The planar 30-degree sensitivity check also differs at a common horizon:
at time 60.9250019, width 48 has normalized loss 0.3334114966 and rate
\(3.86903\times10^{-6}\), whereas width 96 has normalized loss 0.0409964539
and rate 0.0412332. At that time, the width-48 readout is entirely positive;
the width-96 readout has one negative entry with value approximately
\(-415.70\). The first checkpoint recording a negative readout in the
width-96 trajectory is time 4.7706646, with normalized loss 0.3343267971.
At its last saved time 101.4002171, the readout minimum is \(-542.68\), and
predictions are approximately \((1.00955,1.00959,18.97435)\).
These observations connect escape from the finite-time plateau to readout
sign change in this trajectory; they do not isolate a causal width effect
because the prescribed sensitivity check changes both width and seed.

The planar 60-degree width-96 endpoint still has an entirely positive
readout, with minimum 1.44035, and predictions approximately
\((6.66677,6.66677,13.33290)\). Thus the candidate plateau survives the
prescribed sensitivity check for one selected geometry and not the other.
The oscillatory cases' slow-window labels occur at small losses and were
not selected for tolerance validation. No asymptotic rate is inferred.

## Saved-state inspection of the orthogonal shifted-activation case

For `screen_03`, the activations are
\(\phi^{(1)}(z)=\tanh^2z\),
\(\phi^{(2)}(z)=1+\tanh^2z\), and labels are \((0,0,20)\).
At physical time 200, the predictions were
\((6.6667291249,6.6667291249,13.3330810312)\), normalized loss was
0.3333459075, and instantaneous rate was \(1.91465\times10^{-7}\).
The readout ranged from 5.5528004 to 7.6142648, with no negative entry and
RMS 6.6926076.

The first-feature RMS values were \((0.4065514,0.3721138,0.8598360)\);
the second-feature RMS values were approximately \((1,1,1.99994298)\).
The first feature Gram's minimum eigenvalue was 0.0211167. The second
feature Gram's minimum eigenvalue was \(-8.6\times10^{-16}\), consistent
with a zero eigenvalue at floating-point precision; the tangent Gram's
minimum eigenvalue was \(4.24\times10^{-9}\).

Direct algebraic evaluation of \(z_a^{(2)}=W\tanh^2(AX_{:a})\) from the saved
final state, with no new training trajectory, gives the following ranges
of absolute second preactivations across neurons:

| Sample | Minimum \(\lvert z_a^{(2)}\rvert\) | Maximum \(\lvert z_a^{(2)}\rvert\) |
|---|---:|---:|
| First zero-label sample | 5.03e-7 | 2.008e-5 |
| Second zero-label sample | 1.65e-7 | 1.932e-5 |
| Label-20 sample | 5.47895 | 5.66520 |

At this endpoint, the first features remain nonzero; the second preactivations
are close to zero on the two zero-label samples and lie in the saturated
portion of tanh-squared on the label-20 sample. This describes the saved
finite-time state and does not determine its eventual loss limit.

## Provenance

All raw outputs, configurations, final states, the immutable implementation,
and the exact protocol snapshot are in
`data/generated/three_input_activation_boundary_20261013/correlated_screen_20261013T180918771856Z/`.
`campaign.json` records every attempted or skipped case, selection, comparison,
environment, hashes, and stopping reason. Each attempted trajectory has its
own JSON containing the raw checkpoints and final parameter state.

The exact recorded command was

```text
/usr/bin/python studies/three_input_activation_boundary_20261013/CORRELATED_SCREEN.py
```

The environment was Python 3.10.12, NumPy 1.26.4, and SciPy 1.13.0.
Six BLAS/OpenMP thread-control environment variables were fixed to one before
NumPy/SciPy imports. `threadpoolctl` was unavailable, which is recorded in the
environment metadata. The script enforces 30 seconds per screened trajectory,
45 seconds per validation, and 480 seconds for the entire numerical campaign.

Implementation SHA-256:
`73e024305b163e077f2c3d82ce0ac3e2c7f5bd2d0d49fc841785088af6cd80ce`.
Protocol SHA-256:
`876e4d853fc3d899d9737d10bdf3c2f046d6d06c5a218eb66e473fc872a33c2d`.
