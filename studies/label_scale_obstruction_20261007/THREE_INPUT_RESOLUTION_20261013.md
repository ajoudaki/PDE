# Three inputs: a positive exponential-fitting resolution

2026-10-13. This resolves the activation-search version of the user's
three-input question. The user explicitly authorized smooth activations beyond
the original bounded-complex-strip class and allowed different nonlinear
activations in the two hidden layers. This is a fitting theorem, not a new
compression theorem or a theorem for tanh/tanh. It changes neither the
integrated compression statement nor the maintained book.

## Result and exact scope

Fix three unit inputs \(x_1,x_2,x_3\in\mathbb R^d\) with
\(x_a\ne\pm x_b\) whenever \(a\ne b\), and any fixed labels
\(y\in\mathbb R^3\). In particular, the inputs may be linearly dependent,
nonorthogonal, and contained in a plane, and the labels may have arbitrary
magnitudes and signs. Choose the following activation pair once, independently
of all data, labels, and widths:

\[
 \phi_1(z)=
 \frac{\displaystyle\int_0^z e^{-e^{s^4}}\,ds}
      {\displaystyle\int_0^\infty e^{-e^{s^4}}\,ds},
 \qquad
 \phi_2(z)=z+\arctan z.
\]

Both are nonlinear and real analytic. On the real line,
\(|\phi_1|<1\), \(\phi_1'>0\), and \(1\le\phi_2'\le2\).
There is no activation plateau.

For \(A\in\mathbb R^{n\times d}\), \(W\in\mathbb R^{n\times n}\),
and \(w\in\mathbb R^n\), use the dense two-hidden-layer network

\[
 f_n(t,x)=\frac1n w(t)^T
       \phi_2\!\left(W(t)\phi_1(A(t)x)\right),
 \qquad
 \mathcal L_n(t)=\frac13\sum_{a=1}^3(f_n(t,x_a)-y_a)^2.
\]

Initialize independent entries with
\(A_{jk}(0)\sim N(0,1)\), \(W_{ij}(0)\sim N(0,1/n)\), and exactly
\(w(0)=0\). Train every block with the canonical mobilities:

\[
 \dot A=-n\nabla_A\mathcal L_n,\qquad
 \dot W=-\nabla_W\mathcal L_n,\qquad
 \dot w=-n\nabla_w\mathcal L_n.
\]

The unit-input convention is exactly the maintained model after replacing its
radius-\(\sqrt d\) input by \(x/\sqrt d\); no parameter normalization or
learning-rate scaling is changed.

**Theorem.** For every fixed admissible triple and fixed labels there is
\(c>0\), depending on that dataset and the fixed activation pair but not on
width, confidence, or time, such that, with probability tending to one as
\(n\to\infty\),

\[
 \mathcal L_n(t)\le \mathcal L_n(0)e^{-ct}
 \qquad\text{for every }t\ge0.
\]

On the same event all parameter blocks converge to finite limits at that
finite width, and the limiting predictions equal the three labels.
Equivalently, for every \(\delta>0\), all sufficiently large individual widths
have probability at least \(1-\delta\) of satisfying the same all-time bound.
Data and labels are fixed before width is sent to infinity. The limit in
training time is taken in the actual finite network, not in an infinite-width
surrogate.

There is no small-label assumption, input independence assumption, assumed
trajectory bound, or imposed feature-Gram condition during training.
All-zero labels give the trivial stationary zero-loss trajectory.
For nonzero labels, the initial loss decreases strictly. Both hidden feature
matrices also genuinely move: their first time derivatives vanish at zero
readout, but their second derivatives are nonzero almost surely for each
fixed \(n\ge3\); the separate feature-motion proof is linked below.

The width threshold can be enormous and the decay constant can be extremely
small. Neither is claimed to be practically favorable, uniform over datasets,
or uniform over label amplitudes.

## Why the proof closes

The complete proof, including every bootstrap estimate and initialization
argument, is in
[THREE_POSITIVE_ACTIVATION_20261013.md](THREE_POSITIVE_ACTIVATION_20261013.md).
Its argument does not use any previous landscape or saddle-avoidance theorem.

### 1. Three protected sign patterns are available from Gaussian initialization

The vectors
\((\operatorname{sign}(a^Tx_1),\operatorname{sign}(a^Tx_2),
\operatorname{sign}(a^Tx_3))\) span \(\mathbb R^3\). To see this,
cross one of the three distinct hyperplanes \(a^Tx_b=0\) at a point on
neither of the others. Only sign \(b\) changes. A vector orthogonal to every
feasible sign pattern must therefore have zero \(b\)-th coordinate, for each
\(b\).

Pick three independent patterns. For any fixed large \(R\), each pattern has
a Gaussian cohort with all three initial signed preactivations at least
\(2R\). Each cohort has a positive probability bounded below by
\(c_1e^{-C_1R^2}\), where \(c_1,C_1>0\) depend on the inputs.
Consequently it supplies a positive fraction of the neurons with high
probability as width grows. This is not a rare event for the whole network.

### 2. A feature-Gram floor controls the actual nonlinear trajectory

Write \(U=[\phi_1(Ax_a)]_a\), \(H=[\phi_2(W\phi_1(Ax_a))]_a\),
and temporarily suppose \(U^TU/n\succeq\gamma I_3\).
For \(v=\|w\|_2/\sqrt n\) and \(B=1+\|W\|_{\rm op}\), the exact
gradient-flow equations give

\[
 -\dot{\mathcal L}_n\ge\frac{4\gamma}{3}v^2\mathcal L_n,
 \qquad
 \|\dot W\|_F\le4v\sqrt{\mathcal L_n},
 \qquad
 \|f\|_2\le2\sqrt3 Bv.
\]

Initialization concentration gives a strict loss decrease at a deterministic
time \(t_0>0\), independently of the rare cohorts and of width. Afterwards
monotonicity implies \(\|f(t)\|_2\ge a>0\). Thus
\(v\ge a/(2\sqrt3 B)\), and the preceding estimates imply

\[
 \frac{d}{dt}\log B
 \le\frac{12\sqrt3}{a\gamma}
             \left(-\frac{d}{dt}\sqrt{\mathcal L_n}\right).
\]

The right-hand side has finite integral. Hence \(B\) stays bounded and \(v\)
stays bounded away from zero. This gives exponential fitting and finite total
parameter motion, provided the provisional Gram floor is justified.

### 3. The fast tail closes that provisional condition

A cohort row would have to move by at least \(R\) to leave the region in
which all three preactivations have magnitude at least \(R\). In that
region its activation derivative is at most
\(c_0\exp(-\exp(R^4))\), with the fixed normalizing constant \(c_0\)
specified by \(\phi_1\).

Stop each row when it first leaves this region. The matrix of stopped-row
displacements satisfies the exact aggregate bound

\[
 \frac{\|A^{\rm stop}(T)-A^{\rm stop}(0)\|_F}{\sqrt n}
 \le 4c_0e^{-e^{R^4}}
                  \int_0^T Bv\sqrt{\mathcal L_n}\,dt.
\]

Using the previous trajectory estimate, the logarithm of this integral is
bounded by a constant times \(\exp(C_1R^2)\). The negative logarithm
contributed by the activation derivative is \(\exp(R^4)\), which dominates
that bound for every fixed dataset and label vector. Choose \(R\) large
enough once, before choosing width. Too few rows can then exit to destroy the
Gram floor. A first-exit contradiction closes the bootstrap for all time.

This is the step replacing the earlier small-label condition. Large labels
can worsen the protected fraction and the resulting rate, but cannot defeat
the sufficiently fast derivative tail.

### 4. The headline bound starts at time zero

The full proof denotes the initial feature-Gram lower bound by \(\kappa>0\).
On \([0,t_0]\) it proves
\(-\dot{\mathcal L}_n\ge(2\kappa/3)\mathcal L_n\); after \(t_0\)
it proves the same inequality with another positive constant independent of
width. Taking the smaller constant yields the displayed all-time exponential
bound with prefactor exactly \(\mathcal L_n(0)\).

## Checks and boundaries

- Full isolated proof reconstruction:
  [THREE_POSITIVE_ACTIVATION_CHECK_20261013.md](THREE_POSITIVE_ACTIVATION_CHECK_20261013.md).
- Separate stopped-row, quantifier, and rate check:
  [THREE_STRICT_TAIL_RATE_CHECK_20261013.md](THREE_STRICT_TAIL_RATE_CHECK_20261013.md).
- Genuine hidden-feature motion:
  [THREE_ACTIVATION_FEATURE_MOTION_20261013.md](THREE_ACTIVATION_FEATURE_MOTION_20261013.md).

These are internal mathematical checks, not promotion or formal verification.
The first activation has bounded real derivatives of every order, but its
complex derivative is unbounded on every horizontal strip. The user approved
this broader activation scope. The result does not settle tanh/tanh, does not
assert fitting for every initialization, and does not lift the small-label
hypothesis from the existing compression theorems.
