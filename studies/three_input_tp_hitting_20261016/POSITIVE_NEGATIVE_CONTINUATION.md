# Stronger canonical escape geometry, but no unconditional hitting theorem

**Outcome.** The requested fitting theorem remains unresolved. This round
proves stronger facts about the actual canonical finite-Euler trajectories,
repairs an adverse initial alignment in the full-history potential, and
identifies a genuine quadratic-Gaussian tail mechanism. None is presented
as a proof that the specified updates reach the target. No counterexample
to that existence statement has been constructed either.

## Unchanged question

There are three unit inputs in \(\mathbb R^3\), with no parallel or
antiparallel pair, and arbitrary fixed labels \(y\in\mathbb R^3\).
Both hidden activations are \(z^2/\sqrt3\). In

\[
z_a^{(1)}=Ax_a,\quad h_a^{(1)}=(z_a^{(1)})^2/\sqrt3,\quad
z_a^{(2)}=Wh_a^{(1)},\quad h_a^{(2)}=(z_a^{(2)})^2/\sqrt3,
\qquad f_a=w^\top h_a^{(2)}/n,
\]

the independent initial entries have laws \(A_{ij}\sim N(0,1)\),
\(W_{ij}\sim N(0,1/n)\), and \(w_0=0\). All three blocks train
simultaneously with mobilities \((n,1,n)\). One common Euler step
\(h>0\) is used throughout. Write \(\tau=2h/3\) and
\(r_t=f_t-y\). Each finite program is taken to infinite width only
after its step and number of updates have been fixed.

The target is still

\[
\text{for every admissible }(x,y),\qquad
\exists h>0,\ K<\infty:\quad
\mathcal L_K=\frac13\|f_K-y\|^2\le\frac12.
\]

Both choices may depend on all fixed data, but not on width. A failure
at one step size, or a different optimizer that succeeds, does not settle
this question. Nor does a hypothetical positive-loss state that canonical
training has not been shown to reach. The polynomial activation here is
the user's explicitly selected diagnostic model; no claim is made that
it satisfies the original compression theorem's linear-growth assumptions.

## 1. The canonical population really retains escape directions

The following is new relative to mere positive definiteness of the current
feature Gram. Suppose every label is nonzero. For all sufficiently small
positive steps outside a countable exceptional set, the complete cached
Gaussian forward-source history and complete reverse-source history have
positive definite covariance at every finite stage. This includes planar
input triples. The countable exception arises from zeros of finite-stage
residual polynomials in the step; each has nonzero value \(-y_a\) at
zero step.

The mechanism is bidirectional. A fresh forward innovation enters the
upper backward response multiplied by the current readout. Its conditional
variance cannot be removed by projection onto older responses. Conversely,
the new reverse innovation enters the lower preactivation affinely. Its
square creates a second Gaussian-chaos component that no older lower
feature can remove. The three distinct input lines make the resulting
Hadamard-square covariance positive definite. These statements are proved
from the actual transpose-response formula, including Gaussian reuse.

If the labels also have both signs, the actual readout has unbounded
support of both signs at each finite stage:

\[
\mathbb P(w_t>b)>0,\qquad \mathbb P(w_t<-b)>0
\quad(t\ge1,\ b>0).
\]

These probabilities refer to the neuron-coordinate population law, not
to a width-uniform failure probability for an entire initialized network.

This follows because the source-to-upper-preactivation history map is
triangular with a polynomial inverse. The cumulative readout update,
expressed in those preactivation coordinates, retains mixed-sign
coefficients of the initial squared coordinates. It is not an assertion
that the learned matrix is an independent fresh Gaussian at every update.

At any of these nonfitting finite states, there are normalized
middle-matrix variations with strictly negative loss curvature. In fact,
their directional second derivatives are unbounded below in the
population limit. One selects neurons with readout sign opposite to a
nonzero residual, cancels the first-order output variation, and changes
only that sample's second-layer preactivation. Quadratic activation then
gives an exact negative quadratic loss term and a positive quartic term.
The finite-width realizations use compactly supported source functions
and have the stated limiting normalization.

**What this does not say:** the probabilities above are not bounded below
uniformly in time, and the prescribed gradient is not the selected
variation. The assertions exclude certain local-minimum explanations;
they do not exclude asymptotic concentration near a saddle or prove that
Euler exploits the available directions.

There is also an actual-gradient estimate, valid at every finite state,
without the nonzero/mixed-label qualifications. Define the lower feature
Gram and the full residual-direction tangent energy by

\[
S_{ab,t}=\mathbb E[H_a^{(1),t}H_b^{(1),t}],\qquad
E_t=r_t^\top K_t r_t,
\]

where \(K_t\) is the three-block tangent Gram in the exact model.
Then

\[
E_t\ge
\frac{4\lambda_{\min}(S_t)}
     {\max_a\mathbb E[(Z_a^{(2),t})^2]}
\sum_a r_{a,t}^2 f_{a,t}^2.
\]

The middle-matrix gradient alone proves this: use
\(\Delta_a^{(2)}=2wZ_a^{(2)}/\sqrt3\), lower-bound its quadratic
form by \(\lambda_{\min}(S_t)\), and apply Cauchy--Schwarz to
\(f_a=\mathbb E[w(Z_a^{(2)})^2]/\sqrt3\).
Consequently, *if* the lower Gram stays uniformly conditioned, these upper
second moments stay bounded, and the gradient energy tends to zero,
any limiting output must either fit each label exactly or drop it to
zero. Those trajectory bounds remain unproved; this conditional
classification is not a positive or negative resolution.

Complete statements and proofs: [CANONICAL_ESCAPE_ATTACK.md](CANONICAL_ESCAPE_ATTACK.md).

## 2. A richer comparator repairs the first adverse historical alignment

The previous minimum-norm initial comparator can have the wrong signed
feature drift even at the first hidden update. This is not an inherent
obstruction to all comparators. For every admissible geometry and every
nonzero label vector, an initialization-only comparator of Gaussian
polynomial degree at most four can make that first alignment strictly
favorable.

The construction is explicit. The initialized mixed hidden-gradient
pairing is a bounded linear functional of the comparison readout, with
a degree-four polynomial representer. Project that representer off the
three initial output features. Its remaining degree-four coefficient is
nonzero whenever the labels are nonzero. Adding a suitable positive
multiple of this orthogonal component therefore preserves initial label
interpolation and imposes any specified finite positive alignment
margin. Orthogonal projection and Cauchy--Schwarz give the exact
minimum additional norm for that constraint.

With the margin chosen to be \(\|y\|^4\), the signed history term
in the existing distance identity satisfies

\[
M_2\le-\tau^2\|y\|^4+O_{x,y}(\tau^3)<0
\]

for every sufficiently small positive step. Here \(M_t\) is precisely
the comparator-feature drift plus past-current hidden-gradient work,
defined explicitly in the proof report. This is a fixed-stage statement;
its remainder is not claimed uniform in the number of updates. The
comparison readout is used only in the proof and does not alter training.

Extending the comparator one new direction at a time has a sharp cost.
Locally, let \(V\) be the current readout gradient after projection off
the old comparison/history span, and let \(\delta>0\) be the required
reduction in its signed comparator defect. The cheapest orthogonal
correction has squared norm \(\delta^2/\|V\|^2\). Including the
simultaneous readout update, its exact change to the next distance is

\[
\frac{\delta^2}{\|V\|^2}-2\tau\delta
=\frac{(\delta-\tau\|V\|^2)^2}{\|V\|^2}
 -\tau^2\|V\|^2.
\]

Thus this class of corrections can recover at most its own second-order
Euler innovation cost. Merely proving a new direction exists cannot pay
an arbitrary first-order historical deficit. This is a limitation of that
specific comparator-update strategy, not of every full-state potential.

Complete formulas, optimality proof and exact rational checks:
[UNCONDITIONAL_HISTORY_BUDGET.md](UNCONDITIONAL_HISTORY_BUDGET.md).

## 3. Quadratic Gaussian tails give a distinct actual-model obstruction

For the admissible orthogonal input triple, the transpose-response formula
contains an exact current-feature term. Consequently the lower
preactivation update contains

\[
-\frac{4\tau}{3\sqrt3}\,r_{a,t}\mathbb E[w_t]
          (Z_a^{(1),t})^3.
\]

This term is present in canonical training, not in a surrogate model.
For \(t\ge2\), put \(d_t=3^{t-1}\) and let \(c_{a,t}\) be the
pure \(X_a^{d_t}\) coefficient in that lower preactivation. Its exact
recursion, and Hermite projections onto its highest degree, give

\[
c_{a,t+1}=-\frac{4\tau}{3\sqrt3}r_{a,t}\mathbb E[w_t]c_{a,t}^3,
\qquad
S_{aa,t}\ge\frac{(2d_t)!}{3}|c_{a,t}|^4,
\qquad
E_t\ge\frac{(3d_t)!}{\tau^2}|c_{a,t+1}|^2.
\]

The final bound is the actual first-layer gradient contribution, not just
a large unused moment. If the initial retained coefficient is nonzero
and \(|r_{a,t}\mathbb E[w_t]|\) stays bounded away from zero, the
factorial forces both the moment and that gradient contribution to
diverge. This rules out a vanishing-gradient stall *under that explicit
condition*. It does not establish the condition or guarantee Euler loss
decrease when the gradient becomes large.

An unconditional finite-prefix consequence is available for orthogonal
inputs and strictly positive labels. For every positive step, within an
explicit finite number of updates, either

- the loss reaches \(1/2\), or
- some prediction crosses above its label.

As \(\tau\downarrow0\), the proved bound is at most
\(12\log_3(1/\tau)+O_y(1)\) updates. The proof tracks nonnegative
polynomial coefficients before the first crossing and applies the
factorial Gaussian moment formula. Every program involved is finite;
there is no interchange of width and time limits.

A crossing can occur while the other samples remain poorly fitted. It
can also be followed by successful fitting. Therefore the alternative
does not resolve either side of the requested theorem. It does show why
uniform high-moment control cannot be taken for granted just because
each fixed finite TP program is explicit and its step is small.

Complete recursion, explicit stopping bound, and proofs:
[EULER_TAIL_OBSTRUCTION.md](EULER_TAIL_OBSTRUCTION.md).

## 4. The moving feature span contributes an explicit extra term

A final cross-pollinated attempt examines a balance involving the entire
trained middle matrix, rather than the last feature Gram alone. At finite
width, let \(\Pi_t\) be the orthogonal projector onto the span of the
three current lower-feature vectors. Write \(E_t^W\) and \(E_t^w\)
for the middle and readout contributions to the update energy: explicitly,
\(E_t^W=\|(W_{t+1}-W_t)/\tau\|_F^2\) and
\(E_t^w=\|(w_{t+1}-w_t)/\tau\|^2/n\). Direct expansion gives

\[
\begin{aligned}
&\left(\|W_{t+1}\Pi_{t+1}\|_F^2
           -\frac{2\|w_{t+1}\|^2}{n}\right)
 -\left(\|W_t\Pi_t\|_F^2-\frac{2\|w_t\|^2}{n}\right)\\
&\qquad=\tau^2(E_t^W-2E_t^w)
 +\operatorname{tr}\!\left[
 W_{t+1}^\top W_{t+1}(\Pi_{t+1}-\Pi_t)\right].
\end{aligned}
\]

All terms have the stated fixed-program population limits. The two
first-order residual-output terms cancel exactly; what remains, besides
the discrete squared-update correction, is motion of the lower-feature
span against the trained matrix. Treating this span as fixed would
silently remove a real term in the dynamics.

A direct absolute bound on the extra term requires mixed higher moments
of the lower preactivations and their updates. Even a supplementary
bound proportional to \(\tau\sqrt{E_t^A}\) would give accumulated
parameter travel, not a horizon-independent consequence of squared-gradient
summability. An exact first-update example also disproves paying a
decreasing logarithmic feature variance solely from
\(\tau E_t^A\), uniformly over small steps. The moving-span term
in that example is positive; it is not a counterexample to a possible
favorable *signed* balance. This route therefore identifies a missing
amortized estimate rather than disproving one for all richer potentials.

The full identity, its finite-width proof, population passage, and exact
example are in [MOVING_SUBSPACE_BALANCE.md](MOVING_SUBSPACE_BALANCE.md).
Root checked this extension; it is outside the two frozen independent
candidate audits.

## 5. Exact remaining obligation

The full-history candidate still satisfies an exact identity of the form

\[
D_{t+1}-D_t=-2\tau\|r_t\|^2+2\tau M_t+\tau^2E_t.
\]

Here \(D_t\) is the nonnegative three-block distance to the fixed
initial comparator; changing to the repaired comparator changes its
finite initial value but not the identity. A finite-stage favorable
alignment, a nonzero innovation, or a strict escape direction does not
bound the cumulative signed term. Subtracting its accumulated value to
force a negative drift destroys the established nonnegativity and is
not a solution.

To complete this route one must prove, on a single actual constant-step
trajectory before hitting, a usable accumulated history/escape bound and
control the exact higher-order Euler terms. Alternatively, a different
nonnegative potential could bypass those separate estimates, but its
contraction must be derived rather than defined through an unknown future
hitting time. No such inequality was obtained in this round.

The opposite search has therefore supplied genuine new positive geometry
and genuine numerical-growth constraints, but not a logical implication
from failure to construct a counterexample to universal convergence.

## Evidence and review status

The two initial comparison/escape routes were independently derived in
fresh scoped contexts. The tail route continued its own previous source
analysis. Cross-pollination began only after concrete route claims had
been returned. No stochastic training experiment was run. Root read the
complete reports, checked their displayed proofs, and independently
reproduced the orthogonal comparator coefficient \(6500/147\) by
exact rational arithmetic.

The escape report received an author-independent scoped internal audit,
[CANONICAL_ESCAPE_AUDIT.md](CANONICAL_ESCAPE_AUDIT.md). It found and
repaired a real degeneracy in the empirical bump normalization; the
corrected argument chooses nonzero population normalizing coefficients.
The audit certifies the finite-stage statements, not fitting or a
complete external TP theorem proof. Reviewers reused existing agent
contexts and are not described as fresh history-blind reviewers.

[BUDGET_TAIL_AUDIT.md](BUDGET_TAIL_AUDIT.md) separately checks the
comparator representer and minimum-norm repair, exactly recomputes its
rational examples, and checks the halfspace cost, cubic recursion,
Hermite estimates, fit-or-crossing theorem, and conditional gradient
extension. Its two presentation corrections were incorporated: the
signed history term is now explicitly defined in the budget report,
and the retained-readout tail argument explicitly starts at step one,
not at zero readout. The audit excludes a quoted historical numerical
claim whose proof was outside its assigned inputs; that claim is not
used in this synthesis.

The original frozen RESULT.md and its audit are left intact. This
continuation does not change the integrated compression results, the
maintained book, or the paper, and no commit is made.
