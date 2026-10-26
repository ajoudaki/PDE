# Strip-admissible rapidly saturating activations

Started 2026-10-14 as a separate continuation of the user's original request
for one fixed nonlinear activation pair that fits arbitrary fixed labels under
canonical Gaussian two-hidden-layer muP gradient flow. This is distinct from
the later existential failure conjecture: a fitting example does not refute
that conjecture.

## Question and scope

The successful first activation is the normalized primitive of
`exp(-cosh(z))`. The successful second activation is `z + tanh(z)`.
Both layers train, the readout starts exactly at zero, and the initialization,
normalizations, and gradient-flow mobilities are exactly those in the user's
statement. One fixed pair must work for every fixed compatible triple and
every fixed label vector. No dataset-dependent activation tuning is allowed.

Scientific inputs are the user-supplied problem and maintained `docs/`.
Other studies' unpromoted proofs are not inputs. Scoped agents derive their
assigned arguments from the self-contained assignment; no training
experiments are authorized here.

## Current positive result

For the single fixed pair

\[
\phi_1(z)=\frac{\int_0^z e^{-\cosh u}\,du}
{\int_0^\infty e^{-\cosh u}\,du},\qquad
\phi_2(z)=z+\tanh z,
\]

every fixed triple of unit inputs in R3 with no parallel or antiparallel
pair, and every fixed label vector, satisfies

\[
\mathbb P\bigl[\mathcal L_n(t)\le C\mathcal L_n(0)e^{-ct}
\text{ for all }t\ge0\bigr]\ge1-Ce^{-cn}.
\]

The constants may depend on the inputs and labels, but not on width or
time. Both hidden layers and the readout follow the prescribed canonical
gradient flow from independent Gaussian hidden weights and exactly zero
readout. Normalized total parameter travel is bounded independently of
width; at every finite width on this event the parameters converge to a
finite exactly fitting limit. Both hidden feature layers move almost
surely when labels are nonzero. The population feature Gram is positive
definite, and every label vector is realizable at every width at least
three. Linearly dependent permitted triples are included.

The complete author proof is `NEAR_LINEAR_FITTING.md`, frozen at SHA256
`ec941cf4b3bd9422a4c379875c545c816176f506e7d86b58a33c7bc5b3fb12b3`.
`NEAR_LINEAR_PATH.md` gives a second derivation of the central path bound.
An independent, prompt-scoped audit in `NEAR_LINEAR_AUDIT.md` found no gap
in the complete self-contained proof supplied to it. Its follow-up check
read all 782 lines of this exact frozen file, verified the hash, and found
no unresolved gap in the fitting proof or added side conditions. The
audit is frozen at SHA256
`a2308321e41898b14d82b79a444ba8a036ec5712263ca274279fabf9c6d721ad`.
These are internally checked research results, not promoted book theorems.

Both activations are nonlinear and holomorphic on every common strip of
width less than pi/2, with bounded first derivatives there. In particular,
`|exp(-cosh(x+iy))| = exp(-cosh(x) cos(y))`. The first real derivative
decays doubly exponentially; the second stays between one and two.

The proof preserves Gaussian first-layer sign reservoirs. Their mass is
at least `c exp(-C R^2)` at saturation threshold R. The bounded Euler
defect of `z+tanh(z)` gives a polynomial bound in inverse reservoir mass
for the entire forcing of those rows. The first derivative
`exp(-cosh R)` then beats this polynomial bound and closes an all-time
first-exit argument. Parameter boundedness is a conclusion of that
argument, not an assumption.

## What this does and does not resolve

This proves the earlier requested **positive fitting example with a fixed
strip-admissible nonlinear pair**. It does not refute the later
existential conjecture, which permits a different pair to fail.

`COMPRESSION_BRIDGE.md` checks the maintained Taylor theorem in
`docs/08b-trajectory-compression.qmd`. The pair meets its activation,
architecture, initialization and population-gap assumptions (one may
take strip width one and activation constant sixteen). However, that
theorem also uses small labels in cavity estimates, analytic-source
domains, selected-model fitting and comparison stability. Arbitrary-label
dense fitting does not discharge those additional hypotheses. The
existing Taylor-compression conclusion therefore remains proved here
only within its existing small-label interval. Its arbitrary-label
extension is open.

## Historical candidate

`PATH_BOUNDS.md` and `BOOTSTRAP.md` concern the earlier second activation
`z / (1 + z^2)^(1/4)`. Their displayed sufficient estimate does not close:
its path bound is exponential in inverse square-root reservoir mass,
which outgrows the first activation's tail suppression. These files are
retained as historical partial calculations; they are not the proof of
the positive theorem above.

## Ownership and next action

Root owns this README. Scoped authors and reviewers own their assigned
reports. The frozen full proof and side conditions have passed the
independent mathematical check. Any extension to arbitrary-label Taylor
compression is a distinct proof obligation. No promotion or shared-book
edit is requested.
