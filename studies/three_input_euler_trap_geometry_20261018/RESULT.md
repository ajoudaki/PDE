# Current-state geometry of positive-loss Euler traps

This note separates three questions: exact stationarity, attraction to a
positive-loss equilibrium, and membership of an arbitrary state's entire
future basin. It gives an exact answer to the first, a local conditional
answer to the second, and does **not** claim a global necessary-and-sufficient
answer to the third. Canonical-initialization reachability is not addressed.

## 1. Model and meaning of geometry

There are three unit inputs $x_a\in\mathbb R^3$, no two parallel or
antiparallel, and fixed real labels $y_a$. At finite width $n$,

\[
z_a^{(1)}=Ax_a,\quad h_a^{(1)}=(z_a^{(1)})^2/\sqrt3,\quad
z_a^{(2)}=Wh_a^{(1)},\quad h_a^{(2)}=(z_a^{(2)})^2/\sqrt3,
\qquad f_a=\frac1n w^\top h_a^{(2)}.
\]

Here $A\in\mathbb R^{n\times3}$, $W\in\mathbb R^{n\times n}$,
$w\in\mathbb R^n$, and squares are coordinatewise. Set
$r_a=f_a-y_a$ and $\mathcal L=\sum_a r_a^2/3$; a nonzero residual need
not have positive sign. The backward responses, excluding residuals, are

\[
\delta_a^{(2)}=2w\odot z_a^{(2)}/\sqrt3,\qquad
\delta_a^{(1)}=2z_a^{(1)}\odot W^\top\delta_a^{(2)}/\sqrt3.
\]

For physical step $h>0$, the simultaneous muP Euler update is

\[
\begin{aligned}
w^+&=w-\frac{2h}{3}\sum_a r_a h_a^{(2)},\\
W^+&=W-\frac{2h}{3n}\sum_a r_a\delta_a^{(2)}h_a^{(1)\top},\\
A^+&=A-\frac{2h}{3}\sum_a r_a\delta_a^{(1)}x_a^\top.
\end{aligned}
\tag{1}
\]

Equivalently, these are gradient steps with block mobilities $(n,1,n)$
for $(A,W,w)$. No layer is frozen. Canonical initialization, when discussed,
means independent $A_{ij}\sim N(0,1)$, $W_{ij}\sim N(0,1/n)$, and $w=0$.
The current-state theorems below do not assume that initialization.

Use normalized neuron inner products $\langle u,v\rangle=u^\top v/n$.
Population statements replace these by expectations, with separate lower
and upper neuron spaces, and use the actual current middle operator and
its adjoint. They require the displayed moments and finite-rank operator
actions to exist. An independent fresh matrix is never substituted for a
reused matrix.

The full historical TP state can supply these current responses, but the
stationarity test itself needs only the following current Gram entries:

\[
K_{ab}=\langle h_a^{(2)},h_b^{(2)}\rangle
+\langle\delta_a^{(2)},\delta_b^{(2)}\rangle
 \langle h_a^{(1)},h_b^{(1)}\rangle
+\langle\delta_a^{(1)},\delta_b^{(1)}\rangle x_a^\top x_b.
\tag{2}
\]

Each summand is a Gram matrix: respectively of readout features, tensor
products of upper backward and lower forward features, and tensor products
of first-layer backward features with inputs. Consequently all are positive
semidefinite. This is not a claim that current pairwise response Grams close
future nonlinear updates. Full laws or polynomial Gaussian representations
can contain information missing from those Grams.

## 2. Exact fixed-point characterization, without rank assumptions

**Theorem 1.** A positive-loss current state is left unchanged by every
positive Euler step if and only if

\[
r\ne0,\qquad r^\top K r=0.
\tag{3}
\]

Equivalently, each of the three residual-weighted sums on the right of (1)
is zero. This holds both at finite width and for a well-defined population
state with the corresponding tensor-product inner products.

**Proof.** Direct differentiation of the loss gives

\[
\|D^{1/2}\nabla\mathcal L\|^2=\frac49r^\top K r,
\tag{4}
\]

where $D$ is the stated positive block mobility. For the middle block,
the squared Frobenius norm of $\sum_a r_a\delta_a^{(2)}h_a^{(1)\top}/n$
is exactly the middle quadratic form in (2). The other two blocks give
the other terms with the same factor $4/9$. A sum of squared norms is
zero precisely when each update vanishes. At that point all future
responses and updates are unchanged, for every choice of step sizes.
Conversely, any unchanged positive-step update has zero gradient. No
infinite-time limit or future trajectory appears in this criterion. $\square$

Small $r^\top K r$ only describes small present gradient. It does not imply
that the next state has a small gradient, or that the total future decrease
is insufficient to fit.

## 3. Full lower-feature rank forces sample-wise collapse

Write $Q_{ab}=\langle h_a^{(1)},h_b^{(1)}\rangle$ and suppose $Q\succ0$.
For population formulas below, write $z_a=z_a^{(2)}$ on the upper neuron
space. Coordinatewise statements mean almost surely; at finite width they
mean every neuron.

**Theorem 2.** Under $Q\succ0$, the necessary-and-sufficient stationarity
conditions reduce to

\[
r_a w z_a=0\quad\text{for each }a,
\qquad \sum_a r_a z_a^2=0.
\tag{5}
\]

In particular, every stationary prediction satisfies

\[
f_a\in\{0,y_a\}\quad\text{for every }a.
\tag{6}
\]

More explicitly, choose the nonempty set $B$ of unfitted samples. An exact
bad equilibrium is equivalent to the following conditions:

\[
\begin{array}{ll}
f_a=y_a,&a\notin B,\\
y_a\ne0,\quad f_a=0,\quad w z_a=0,&a\in B,\\
\displaystyle\sum_{a\in B}y_a z_a^2=0.&
\end{array}
\tag{7}
\]

Its loss is $\mathcal L=\sum_{a\in B}y_a^2/3$. If $w\ne0$ almost surely,
then (7) further reduces to complete upper-preactivation collapse
$z_a=0$ almost surely for every unfitted sample; the last sum is automatic.

**Proof.** The squared middle-block update, apart from its nonzero step
factor, is

\[
\mathbb E\left[(r_a\delta_a^{(2)})_{a=1}^3{}^\top
 Q(r_a\delta_a^{(2)})_{a=1}^3\right].
\]

Positive definiteness of $Q$ makes it zero precisely when every
$r_a\delta_a^{(2)}=0$ almost surely, equivalently the first condition in
(5). This also makes the first-layer update zero: pull $r_a$ inside
$W^\top\delta_a^{(2)}$ separately for each sample. The readout update is
zero precisely when the second condition in (5) holds. This proves (5)
in both directions.

If $r_a\ne0$, then $wz_a=0$ and therefore
$f_a=\mathbb E[wz_a^2]/\sqrt3=0$. Hence $r_a=-y_a\ne0$.
Substitution in (5) gives (7), whose converse also follows immediately.
$\square$

Thus in the full-rank regime, cancellation across training samples cannot
conceal a nonzero middle-layer gradient. The lower feature Gram separates
the sample contributions before readout cancellation is considered.

### A quantitative version

If $\max_a\mathbb E z_a^2>0$, then

\[
r^\top K r\ \ge\
4\lambda_{\min}(Q)\sum_{a:\mathbb E z_a^2>0}
\frac{(r_af_a)^2}{\mathbb E z_a^2}
\ \ge\
\frac{4\lambda_{\min}(Q)}{\max_a\mathbb E z_a^2}
\sum_a(r_af_a)^2.
\tag{8}
\]

Indeed the middle term of (2) is at least
$(4/3)\lambda_{\min}(Q)\sum_a r_a^2\mathbb E[w^2z_a^2]$, and
$3f_a^2\le\mathbb E[w^2z_a^2]\mathbb E z_a^2$ by Cauchy--Schwarz.
When $\mathbb E z_a^2=0$, $f_a=0$ and its contribution is zero.

Consequently, on any sequence with $\lambda_{\min}(Q)$ bounded below,
$\max_a\mathbb E z_a^2$ bounded above, and $r^\top K r\to0$, every
convergent prediction subsequence has the form (6). If the loss itself
converges, its limit belongs to the finite list
$\{\sum_{a\in B}y_a^2/3:B\subseteq\{1,2,3\}\}$.
This conclusion is conditional on the three stated estimates, not a
proof that they persist during canonical training.

## 4. Stability is a separate question

At finite width, full lower-feature rank yields the following exact local
landscape statement, proved in [STATIONARY_GEOMETRY.md](STATIONARY_GEOMETRY.md).

**Theorem 3.** A positive-loss state with $Q\succ0$ is a local minimum
in ordinary parameter topology if and only if there is a sign
$s\in\{-1,1\}$ such that

\[
s w_i>0\quad\text{for every neuron }i,
\qquad f_a=s\max(sy_a,0)\quad\text{for every sample }a,
\tag{9}
\]

and at least one label has the opposite sign. Its loss is
$\sum_{a:sy_a<0}y_a^2/3$.

Sufficiency follows because a small neighborhood preserves all readout
signs, so every prediction has sign $s$ or is zero; (9) minimizes loss
coordinatewise subject to that constraint. Necessity uses the fact that
rank-three lower features permit independently changing each neuron's
three upper preactivations by changing its middle-layer row. A wrong
readout sign supplies a quadratic descent direction; a zero readout
coordinate supplies a coupled higher-order descent path. The complete
proof, including degenerate stationary points, is in the linked note.

A local minimum is not itself a basin theorem. [EULER_BASIN.md](EULER_BASIN.md)
derives a local excess-loss gradient inequality and finite path-length
bound near (9), including a separate bound when some labels are zero. This gives an open neighborhood
and a positive step cap such that **every** future step sequence below
that cap stays at loss at least $\sum_{a:sy_a<0}y_a^2/3$. If the sum of
steps diverges, the loss converges to exactly that positive value.
All three blocks continue to train. The radius and step cap depend on
the finite-width equilibrium; no width-uniform population basin follows.

The basin test does not need an unknown future equilibrium. From a current
state with full-rank $H=[h_1^{(1)},h_2^{(1)},h_3^{(1)}]$ and strict common
readout sign $s$, keep $A,w$ fixed and construct upper columns $z_{*,a}$:
set them to zero when $sy_a\le0$, and, when $sy_a>0$ and $sf_a>0$, set
$z_{*,a}=\sqrt{sy_a/(sf_a)}\,z_a^{(2)}$. If $sy_a>0$ but $f_a=0$,
use the explicit column $e_1\sqrt{n\sqrt3\,sy_a/(sw_1)}$ instead,
where $e_1$ is the first coordinate vector. With
$Z_*=[z_{*,1},z_{*,2},z_{*,3}]$, the matrix

\[
W_*=W+(Z_*-WH)(H^\top H)^{-1}H^\top
\]

realizes those columns and is a certified equilibrium of type (9).
The linked proof gives explicit, current-state-computable inequalities on
the distance to this constructed equilibrium and the excess loss which
guarantee the entire future trapping property. Passing the test is sufficient,
not necessary for membership in every possible bad basin.

### What changes in a nonatomic population

Suppose the upper neuron space is nonatomic and $Q\succ0$. Allow readout
and upper forward-response perturbations small in any fixed finite collection of
finite-$L^p$ norms, and finite-rank middle-operator perturbations small in
Hilbert--Schmidt norm. Then **no positive-loss population state is a
local minimum** in this topology.

Here is the construction at a stationary point, sufficient for the bad
equilibrium question. Choose an unfitted sample $b$ and a positive-measure
set on which $w,z_1,z_2,z_3$ are bounded. Inside it choose a set $E$ of
arbitrarily small measure. On $E$, replace the readout by
$-\operatorname{sign}(r_b)$ and the upper responses by $z_b=1$, $z_a=0$
for $a\ne b$. Leave them unchanged off $E$.

The old contribution on $E$ had zero residual pairing, because stationarity
gives $\sum_a r_a z_a^2=0$ pointwise. The new prediction change therefore
satisfies

\[
\sum_a r_a\Delta f_a=-\frac{|r_b|}{\sqrt3}\,\mathbb P(E),
\qquad \sum_a(\Delta f_a)^2=O(\mathbb P(E)^2).
\]

The exact squared-loss expansion
$\Delta\mathcal L=(2/3)\sum_a r_a\Delta f_a+(1/3)\sum_a(\Delta f_a)^2$
is strictly negative for small enough $\mathbb P(E)$.
All the specified finite-$L^p$ readout and upper forward-response perturbation
norms tend to zero. No analogous assertion about all backward-field norms
is implicit here.

To realize the response changes through the actual middle operator, set
$v_a=\sum_b(Q^{-1})_{ab}h_b^{(1)}$ on the lower neuron space. Then
$\mathbb E[v_a h_b^{(1)}]=\mathbf1_{a=b}$, and

\[
\Delta W g=\sum_a\Delta z_a\,\mathbb E[v_a g]
\tag{10}
\]

gives exactly the prescribed $\Delta z_a$. Moreover
$\|\Delta W\|_{\mathrm{HS}}^2
\le\lambda_{\min}(Q)^{-1}\sum_a\|\Delta z_a\|_2^2\to0$.
The original Gaussian operator, if present, is untouched; (10) is a
finite-rank increment. A nonstationary state can be treated by choosing
the replacement readout magnitude large enough to dominate the bounded
old residual pairing on $E$; it remains fixed as $\mathbb P(E)\to0$.
See [POPULATION_GEOMETRY.md](POPULATION_GEOMETRY.md) for full qualifications.

This is an ambient perturbation result, **not** a claim that Euler updates
can implement that perturbation or that a finite TP history has reached it.
If these perturbations are admissible restart states for the dynamics,
it rules out an equilibrium attracting an open neighborhood under a
loss-nonincreasing evolution with loss continuous in this topology (for
example, readout $L^2$ and upper preactivation $L^4$ control the outputs). A nearby
state with lower loss cannot converge to the equilibrium's higher loss.
This admissibility is an additional domain condition: a forward-defined
finite-rank perturbation need not automatically preserve all backward
moment domains of a particular population Euler construction.

The same argument excludes a compact positive-loss attracting set when
one of its loss-minimizers has $Q\succ0$: start nearby below the minimum
loss on the set and use monotonicity. Continuity of loss and compactness
contradict convergence of the distance to that set. The same admissible-restart
condition is required here. These are conditional
statements about attraction, not proofs of global Euler fitting.

### Why pairwise historical Grams do not by themselves classify stability

Keep full-rank lower features, take all labels positive, and set $W=0$.
All upper responses and all backward responses are zero. Compare readout
laws

\[
w\in\{-1,-3\}\text{ with probabilities }(1/2,1/2),\qquad
w\in\{1,-7/3\}\text{ with probabilities }(1/10,9/10).
\]

Both have mean $-2$ and second moment $5$. Their current forward/backward
response Grams, their readout pairings, and the tangent Gram (2) agree.
Take readout and lower fields independent if cross-space pairings are also
retained. Both are exact fixed states, so repeating them gives the same
pairwise response Gram history for arbitrarily many steps. The first is
a local minimum in the uniform topology, because its readout is uniformly
negative. The second has a negative-curvature direction: activate only
one sample on its positive-readout set. This follows directly from
the one-sample expansion in the stationary-geometry proof.

Thus the full joint law, not merely norms and pairwise inner products,
can be needed to distinguish local stability. This example concerns
arbitrary states, not states known to arise from canonical Gaussian
initialization. It does not disprove a stronger closure on that particular
reachable class. It also does not contradict the fixed-point criterion:
both examples really are fixed points.

## 5. Boundary of what is resolved

The geometry of **exact** bad equilibria is completely characterized by
(3), and much more explicitly by (7) under full lower-feature rank.
Finite-width stable local minima are classified by (9), with genuine
local Euler basins under the conditions in the separate proof.

This does not classify every nonstationary state that eventually approaches
positive loss. Remaining possibilities include approach to a singular
lower feature Gram, unbounded parameters or moments, attraction along a
thin set rather than an open neighborhood, and equilibria outside the
full-rank regime. Population topology and admissible perturbations matter.
Small present gradients alone do not settle any of these possibilities.

No canonical-Gaussian failure probability, width-uniform bad basin,
unconditional fitting theorem, or finite-history global basin test is
claimed here. Quadratic activations are the user's current research model;
they are not in the earlier at-most-linear-growth compression class.
