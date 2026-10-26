# Independent negative search for bounded-strip activations

**Status: the requested width-uniform counterexample is open.** The construction
below proves nonfitting local minima and a positive failure probability at every
fixed width $n\geq 3$, with realizable labels, a positive-definite initial
population Gram, initial loss decrease, and motion in both hidden feature
arrays. It does **not** prove a lower bound on that probability independent of
width. The distinction is decisive.

This was a fresh prompt-only theoretical search. No other research artifacts,
external scientific sources, or numerical experiments were used. The
canonical-notation and conjecture-investigation skills and their applicable
process references were read. Nothing here is promoted material.

## Contract and exact flow

Choose the three unit inputs $x_\alpha=e_\alpha\in\mathbb R^3$,
$\alpha\in\{1,2,3\}$. Thus $X=I_3$. At width $n$, the parameters are
$A\in\mathbb R^{n\times3}$, $W\in\mathbb R^{n\times n}$, and
$w\in\mathbb R^n$, and

\[
 U=\phi_1(A),\qquad Z=WU,\qquad H=\phi_2(Z),\qquad
 f=\frac1nH^\top w,\qquad r=f-y,\qquad L=\frac13\|r\|^2.
\]

Activations and their derivatives act entrywise. The prescribed initialization
is independent $A_{j\alpha}(0)\sim N(0,1)$,
$W_{ij}(0)\sim N(0,1/n)$, and $w(0)=0$. With
$D=(wr^\top)\odot\phi_2'(Z)$, the exact prescribed flow is

\[
 \dot w=-\frac23Hr,\qquad
 \dot W=-\frac{2}{3n}DU^\top,\qquad
 \dot A=-\frac23\bigl(W^\top D\bigr)\odot\phi_1'(A).
\]

In particular,

\[
 \dot L=-n\|\nabla_A L\|_F^2-\|\nabla_WL\|_F^2
          -n\|\nabla_wL\|^2\leq0.
\]

Finite-time parameter blowup cannot occur: on every finite interval the
weighted squared speed is integrable by this identity, and Cauchy--Schwarz
bounds the parameter displacement. The smooth vector field then extends the
solution. Consequently $\lim_{t\to\infty}L(t)$ always exists.

The unresolved target is to find fixed admissible activations and labels and
$p>0$, independent of $n$, such that

\[
 \Pr\!\left[\lim_{t\to\infty}L_n(t)>0\right]\geq p
 \quad\text{for all sufficiently large }n.
\]

The fixed-width statement below must not be substituted for this target.

## An explicit admissible family with nonfitting local minima

Fix $M>3$, and set

\[
 \phi_1(s)=\sin s,\qquad \phi_2(s)=2+\cos s,\qquad
 y=(M,1,1)^\top.
\]

Both activations are nonlinear, entire, real on the real axis, and bounded,
together with every derivative, on every fixed horizontal strip of finite
width. They satisfy the bounded-strip hypothesis in particular.

### Initial population Gram and realizability

For independent standard Gaussian $g_1,g_2,g_3$, the first-layer population
second-moment matrix is

\[
 G_1=\mathbb E[\sin(g)\sin(g)^\top]=vI_3,
 \qquad v=\frac{1-e^{-2}}2>0.
\]

If $z\sim N(0,vI_3)$, then the second-layer population second-moment matrix is

\[
 G_2=\mathbb E[(2+\cos z)(2+\cos z)^\top]
 =\frac{(1-e^{-v})^2}{2}I_3
  +(2+e^{-v/2})^2\mathbf1\mathbf1^\top.
\]

Thus both population matrices are positive definite. At finite width
$n\geq3$, $U(0)$ has column rank three almost surely. Conditional on this,
the independent rows of $Z(0)$ have a nondegenerate three-dimensional
Gaussian density. The rows of $H(0)$ are not supported on any proper linear
subspace: a relation $c^\top(2+\cos z)=0$ on an open set would, after
differentiating each coordinate, force $c=0$. The corresponding analytic
determinant is therefore nonzero almost surely, so $H(0)$ also has rank
three almost surely.

The labels are realizable at every $n\geq3$. Choose $U$ with its first
three rows equal to $I_3/2$ and all remaining rows zero; this is realized by
finite entries of $A$. Since $U$ has full column rank, each desired row of
$Z=WU$ can be assigned arbitrarily using $W$. Assign the first three rows
of $H$ to the rows of

\[
 C=\begin{pmatrix}3&1&1\\1&3&1\\1&1&3\end{pmatrix}
 =2I_3+\mathbf1\mathbf1^\top.
\]

These values are realized by $Z$-entries in $\{0,\pi\}$. Give the first
three readouts the values $nC^{-1}y$ and the others zero. Then $f=y$.

### The local minimum

Define

\[
 h_*=(3,1,1)^\top,\qquad
 s_* =\frac{3M+2}{11},\qquad f_*=s_*h_*.
\]

Take any $A_*,W_*$ with $U_*=\sin A_*$ of column rank three and every
row of $Z_*=W_*U_*$ equal to $(0,\pi,\pi)$. Set every $w_i=s_*>0$.
The residual and loss are

\[
 r_*=f_*-y
 =\frac1{11}(6-2M,\,3M-9,\,3M-9)^\top,
 \qquad
 L_* =\frac{2(M-3)^2}{33}>0.
\]

Here $r_{*,1}<0$, $r_{*,2}=r_{*,3}>0$, and $r_*^\top h_*=0$.
For every $h\in[1,3]^3$,

\[
 r_*^\top h\geq r_*^\top h_*=0.
\]

Hence $f_*$ is the Euclidean projection of $y$ onto the cone generated
by $[1,3]^3$. Whenever all readouts are nonnegative, the network output
belongs to this cone. In a neighborhood of the displayed parameter point
all readouts remain strictly positive, so $L\geq L_*$. This proves an
actual local minimum of the complete network, not merely a stationary point
of a frozen-feature or modified flow.

### A locally attracting manifold

The nearby minimizers form the smooth manifold

\[
 Z=Z_*,\qquad \sum_iw_i=ns_*,\qquad w_i>0,
\]

with the remaining parameters free locally. Smoothness follows because the
map $W\mapsto WU$ is onto $\mathbb R^{n\times3}$ when $U$ has column
rank three.

At one such minimizer, write $\delta Z$ and $\delta w$ for first
variations. The quadratic part of the loss increment is

\[
 \frac{11}{3n^2}\left(\sum_i\delta w_i\right)^2
 +\frac1{3n}\sum_{i,\alpha}
 w_i r_{*,\alpha}\phi_2''(Z_{*,i\alpha})
 (\delta Z_{i\alpha})^2.
\]

Every coefficient in the second sum is strictly positive because
$\phi_2''(0)=-1$ and $\phi_2''(\pi)=1$. Its kernel is exactly the
tangent space to the manifold. Thus the Hessian is positive in all normal
directions.

For completeness, local attraction follows directly from this quadratic
structure. In local tangent and normal coordinates, on a sufficiently small
patch, $L-L_*$ is comparable to the squared normal distance and
$\|\nabla L\|^2\geq c(L-L_*)$. The fixed, positive definite mobility of
the prescribed flow gives exponential decay of $L-L_*$. The local upper
bound $\|\nabla L\|\leq C\sqrt{L-L_*}$ makes the remaining path length
integrable. Taking the initial point sufficiently close to an interior
point of the patch keeps the trajectory inside it and makes it converge to
the local minimizer manifold. All constants here may depend on $n$.

## Positive probability at each fixed width

The initialization constraint $w(0)=0$ cannot be ignored when using an
open local basin. It can nevertheless be met exactly for this construction.
Start at the displayed $A_*,W_*$, but set every $w_i(0)=0$. Because
$\phi_2'(Z_*)=0$, the two hidden parameter arrays remain fixed on this
particular trajectory. Every readout follows the same scalar equation,

\[
 \dot s=\frac23(3M+2-11s),\qquad s(0)=0,
 \qquad
 s(t)=s_*\bigl(1-e^{-22t/3}\bigr).
\]

The trajectory therefore enters a local attracting neighborhood of the bad
minimum at a finite time $T$. Continuous dependence on the initial
parameters supplies an open neighborhood of $(A_*,W_*)$, with the
readouts still initialized **exactly** at zero, whose trajectories enter
the same basin. The Gaussian law of $(A(0),W(0))$ has a strictly positive
density everywhere at each finite $n$, so this neighborhood has positive
probability.

The exact reference trajectory has frozen hidden arrays, but this defect is
removed by arbitrarily small perturbations inside that open basin. To check
actual feature motion rather than merely parameter motion, define

\[
 D_0=\bigl((H(0)y)y^\top\bigr)\odot\phi_2'(Z(0)).
\]

At zero initial readout,

\[
 \dot U(0)=\dot H(0)=0,\qquad
 \ddot U(0)=\frac49\phi_1'(A(0))^2\odot W(0)^\top D_0,
\]

\[
 \ddot H(0)=\phi_2'(Z(0))\odot
 \left[\frac{4}{9n}D_0U(0)^\top U(0)+W(0)\ddot U(0)\right].
\]

For an explicit perturbation, take $U_*=(I_3/2;0)$, so $A_*$ has
diagonal entries $\pi/6$ in its first three rows and zeros elsewhere, and
take every row of $W_*$ to be $(0,2\pi,2\pi,0,\ldots,0)$. Change
one $W_{i1}$ from zero to a sufficiently small nonzero $\varepsilon$.
Then the only nonzero entry of $D_0$ is $D_{0,i1}\ne0$. The displayed
formula gives $\ddot U_{11}(0)\ne0$, while

\[
 \ddot Z_{i1}(0)
 =\frac49D_{0,i1}
 \left[\frac1{4n}+\sum_jW_{ij}(0)^2\phi_1'(A_{j1}(0))^2\right]\ne0.
\]

Since $\phi_2'(Z_{i1}(0))\ne0$, also
$\ddot H_{i1}(0)\ne0$. These inequalities persist on an open
neighborhood of the perturbed initialization. Make it small enough to stay
inside the previously obtained bad basin. Thus both hidden feature arrays
move on an open event of positive Gaussian probability.

Finally,

\[
 \dot L(0)=-\frac4{9n}\|H(0)y\|^2<0,
\]

indeed deterministically here because $H_{i\alpha}(0)\in[1,3]$ and every
label is positive. Almost sure full initial rank established above also
holds after restricting to the positive-probability open event.

We have therefore proved, for every fixed $n\geq3$, the existence of
$p_n>0$ such that the prescribed random initialization has loss decrease,
motion of both hidden feature arrays, and limiting loss $L_*>0$ with
probability at least $p_n$.

## Why this does not provide a uniform probability

No lower bound on $\inf_n p_n$ follows from Gaussian full support or local
attraction. The natural initialization neighborhood requires all $n$
second-layer feature rows to lie near $h_*$. This is a rowwise rare-event
construction.

More precisely, conditional on $U(0)$, the rows of $Z(0)$ are independent
$N(0,Q_n)$ with $Q_n=U(0)^\top U(0)/n$. Here $Q_n\to vI_3$ almost
surely. Fix any sufficiently small feature neighborhood $B$ of $h_*$.
A nonempty open set of preactivation triples maps outside $B$; a
nondegenerate Gaussian assigns this set positive probability. Uniformly
for $Q_n$ in a sufficiently small compact neighborhood of $vI_3$, this
probability is at least some $\epsilon>0$. Therefore

\[
 \Pr[H_{i:}(0)\in B\text{ for every }i]
 \leq (1-\epsilon)^n
   +\Pr[Q_n\text{ is outside that covariance neighborhood}]
 \longrightarrow0.
\]

This does not upper-bound the full bad basin or prove that its probability
vanishes. It does prove that the displayed all-rows-near-the-bad-feature
event cannot establish the requested uniform $p>0$.

## Other mechanisms checked and the remaining bottleneck

1. **All-positive readouts.** The construction makes the obstruction exact:
   positive readouts constrain outputs to a cone that excludes the target,
   and the cone projection is dynamically stable locally. Initial
   positivity of $\dot w_i$, however, does not prove invariance of
   $w_i\geq0$. At a boundary point $w_i=0$, other neurons contribute to
   $f$, and $\dot w_i=\frac23h_i^\top(y-f)$ can be negative. A
   width-uniform basin proof must control these potential escaping neurons.

2. **Periodic critical-point barriers.** For orthogonal inputs, each
   first-layer coordinate satisfies
   $\dot A_{j\alpha}=b_{j\alpha}(t)\phi_1'(A_{j\alpha})$, with the
   multiplier supplied by the exact flow. Zeros of $\phi_1'$ are invariant
   barriers at finite time. The corresponding claim for $Z_{i\alpha}$ is
   false: $\dot Z=\dot WU+W\dot U$, so lower-layer motion can move a
   second-layer preactivation even when its own $\phi_2'$ is zero.
   Treating the second layer as independent scalar cells silently changes
   the model.

3. **Local minima versus random accessibility.** A stable nonfitting
   manifold, even one accessible from a zero-readout deterministic path,
   gives only fixed-width positive probability. Its Gaussian measure and
   the width dependence of transient dynamics are separate obligations.

4. **Collective escape to infinity.** The loss identity excludes finite-time
   blowup, but it does not exclude infinite-time divergence. No invariant or
   trapping inequality was found that yields nonfitting divergence on an
   event whose probability stays bounded below with width. Slow decay or
   tiny derivatives alone would not establish a strictly positive limiting
   loss.

The highest-leverage unresolved step for this candidate is a proof or
disproof that its *entire* bad basin, intersected with $w(0)=0$, has
width-uniform Gaussian measure. The local construction supplies no such
estimate. Consequently this report does not refute the specified universal
bounded-strip fitting statement with its requested probability quantifier.

## Additional audit: infinity and collective rank collapse

The following facts constrain, but do not close, an escape-to-infinity route.

First suppose an outer activation is bounded below by $a>0$ and all
readouts stay nonnegative. Bounded loss bounds every output coordinate by
$C_y=\|y\|+\sqrt{3L(0)}$, while

\[
 f_\alpha(t)\geq \frac an\sum_iw_i(t).
\]

Consequently $n^{-1}\sum_iw_i(t)\leq C_y/a$. A positive-readout mechanism
cannot use divergence of its average readout in this case. This leaves
individual weights of order $n$, divergence of hidden parameters, and
signed-readout cancellation untouched.

If instead the activation range has infimum zero and contains the interval
$(0,b)$, the closure of the cone generated by its three-coordinate cube is
the nonnegative orthant. Every target with a negative component has a
nonempty open cube region satisfying $h^\top y<0$: make that component
of $h$ large and all positive-label components small. The initial
nondegenerate Gaussian preactivation law assigns this region positive
probability. Thus such a target seeds negative initial readout velocities
with positive population probability. A putative all-positive infinity
trap cannot discard these neurons. Conversely, a target with all components
positive is already inside the cone, so a nonzero error would require a
further dynamical restriction of the available feature directions.

These observations explain why a scalar feature-curve escape mechanism
does not transfer immediately. Independent inputs make the initial feature
support a full three-dimensional cube, and the first-layer updates provide
three independent sample-coordinate descent channels. To display the latter
exactly, set

\[
 Q=\frac1nU^\top U,\qquad
 E=\frac1n\phi_2'(Z)^\top\operatorname{diag}(w_i^2)\phi_2'(Z),
\]

and for each sample define the nonnegative scalar

\[
 \kappa_\alpha
 =\frac1n\sum_j\phi_1'(A_{j\alpha})^2
 \left[W^\top\bigl(w\odot\phi_2'(Z_{:\alpha})\bigr)\right]_j^2.
\]

The exact output equation for orthogonal inputs is

\[
 \dot f=-\frac23Kr,\qquad
 K=\frac1nH^\top H+Q\odot E
   +\operatorname{diag}(\kappa_1,\kappa_2,\kappa_3).
\]

Each term is positive semidefinite. In particular, the entire contribution
from learning $A$ is diagonal in sample space; it is absent from an
artificially constrained feature-curve model. The loss identity gives

\[
 \int_0^\infty r_\alpha(t)^2\kappa_\alpha(t)\,dt
 \leq\frac94L(0).
\]

If a proposed trap has a convergent residual with
$r_\alpha(t)\to r_{*,\alpha}\ne0$, it must therefore establish
$\int_0^\infty\kappa_\alpha(t)\,dt<\infty$ for every such sample. It
must also account for the two remaining positive semidefinite kernel
contributions. Merely exhibiting a curve of network outputs approaching a
bad limit proves none of these integrability conditions.

There is also a useful conditional obstruction. If, along a trajectory,
$Q\succeq qI_3$ and every $E_{\alpha\alpha}\geq e$ for fixed
$q,e>0$, then the Schur product identity gives

\[
 Q\odot E=(Q-qI_3)\odot E+q\operatorname{diag}(E_{\alpha\alpha})
 \succeq qeI_3,
\]

so the loss decays exponentially to zero. Thus an infinity construction
using the $W$-channel must defeat at least one of these uniform bounds.
Neither is known to persist under the hypotheses of the target problem.

No width-uniform collective collapse or infinity construction was proved in
this independent search. Full initial cube support blocks the elementary
one-sign substitutions above, but it is not by itself a theorem preventing
later support collapse or parameter escape.

## Follow-up: the balance invariant and a finite-collapse obstruction

This follow-up addresses whether first-layer rank collapse can bypass the
rare-row limitation. It adds an exact obstruction and an exact limitation
of that obstruction; it still gives no width-uniform bad-basin probability.

### The invariant, with its actual domain

On a connected interval where $\phi_1'$ does not vanish, define an
antiderivative $F_1$ by
$F_1'(s)=\phi_1(s)/\phi_1'(s)$. For each first-layer neuron $j$,

\[
 \sum_{\alpha=1}^3F_1(A_{j\alpha}(t))
       -\frac n2\|W_{:j}(t)\|^2
 =
 \sum_{\alpha=1}^3F_1(A_{j\alpha}(0))
       -\frac n2\|W_{:j}(0)\|^2.
\]

Indeed both time derivatives before subtraction equal
$-\frac23\sum_\alpha U_{j\alpha}(W^\top D)_{j\alpha}$.
The possibly different derivative-nonzero branches for different
coordinates may use separate additive constants, which cancel in the
identity. Starting away from a zero of $\phi_1'$, a coordinate cannot
cross such a zero in finite time: that coordinate hyperplane is invariant
under the smooth full ODE, and uniqueness prevents crossing. For a
nonconstant analytic activation the excluded initial points have Gaussian
probability zero.

For $\phi_1(s)=\sin s$, one can take
$F_1(s)=-\log|\cos s|\geq0$. If the column $W_{:j}$ stays bounded, the
identity bounds the sum of these three nonnegative quantities, and hence
each one. In particular, for a finite constant $C_j$,

\[
 |\phi_1'(A_{j\alpha}(t))|=|\cos A_{j\alpha}(t)|
 \geq e^{-C_j}>0\qquad\text{for every }t.
\]

Thus finite first-layer saturation of a sine coordinate requires
divergence of the corresponding $W$-column norm. For
$\phi_1(s)=\tanh s$, take $F_1(s)=\tfrac12\sinh^2s\geq0$; bounded
$W_{:j}$ instead bounds all three $A_{j\alpha}$ and excludes saturation
at infinity. These constants may depend badly on $n$. These statements do
not prove that $W$ is bounded.

### Rank collapse alone cannot hide a gradient at a regular finite minimum

There is a separate obstruction that does not assume a rank bound on $U$.
At a finite critical point where every $\phi_1'(A_{j\alpha})\ne0$,
the entries of $U$ are valid local coordinates. Define the outer
preactivation gradient, keeping $w$ fixed, by

\[
 G=\nabla_ZL=\frac{2}{3n}
       \bigl((wr^\top)\odot\phi_2'(Z)\bigr).
\]

**Claim.** If $G\ne0$, this critical point is a strict saddle.

To prove it, stationarity in $U$ gives $W^\top G=0$. Hence the square
matrix $W$ is singular. Choose nonzero $x\in\ker W$ and
$b\in\mathbb R^3$ with $Gb\ne0$, and put $c=Gb$. Consider the two
parameter directions

\[
 \Delta U=xb^\top,\qquad
 \Delta W=\frac{cx^\top}{\|x\|^2}.
\]

The $U$-only variation keeps $Z$ exactly fixed because $W\Delta U=0$,
so its second derivative of the loss is zero. The mixed second derivative
is

\[
 \langle G,\Delta W\Delta U\rangle_F
 =\langle G,cb^\top\rangle_F
 =\|Gb\|^2>0.
\]

There is no second-derivative contribution from the outer loss Hessian in
this mixed term, since the first variation of $Z$ in the $U$ direction
vanishes. Therefore the Hessian on these two directions has the form

\[
 \begin{pmatrix}a&\|Gb\|^2\\\|Gb\|^2&0\end{pmatrix}
\]

for some finite $a$, and its determinant is negative. The local change
from $A$ to $U$ preserves this Hessian inertia at a critical point.
This proves the claim for the prescribed model.

Consequently every finite local minimum with regular first-layer
coordinates must satisfy $G=0$, even if $U$ has collapsed rank. At
nonzero residual this forces outer critical-point or zero-readout
degeneracy in the entries
$w_i r_\alpha\phi_2'(Z_{i\alpha})$. First-layer rank collapse, by itself,
cannot create a finite local minimum that hides a nonzero $G$.
For sine with bounded $W$, the balance invariant prevents the first-layer
derivative degeneracy that could evade this argument. A random
zero-readout initialization is supported on a lower-dimensional parameter
set, so this strict-saddle calculation alone is not a justified
probability-zero convergence theorem for that initialization.

### Why the full bounded-strip class escapes the invariant argument

The nonnegativity of $F_1$ is essential. For the equally admissible
activation $\phi_1(s)=2+\sin s$, take

\[
 F_1(s)=2\log|\sec s+\tan s|-\log|\cos s|.
\]

On $(-\pi/2,\pi/2)$ this function tends to $+\infty$ at the upper
feature value $3$ and to $-\infty$ at the lower feature value $1$.
Equivalently, in terms of $u=2+\sin s\in(1,3)$,

\[
 F_1(s)=\frac12\log(u-1)-\frac32\log(3-u).
\]

This is a strictly increasing bijection from the feature interval
$(1,3)$ to $\mathbb R$. For any prescribed constant $C$, choose
$A_1\uparrow\pi/2$ and select $A_2=A_3\downarrow-\pi/2$ so that

\[
 F_1(A_1)+2F_1(A_2)=C.
\]

The selection exists uniquely near the endpoint. It gives
$(U_1,U_2,U_3)\to(3,1,1)$ while the sum in the invariant remains
exactly constant. In terms of distances to the endpoints, the leading
logarithms cancel, for example, at rates
$\delta_1=\varepsilon^2$ and
$\delta_2=\delta_3=\varepsilon^3$; the inverse construction makes the
cancellation exact rather than just asymptotic.

Applying this construction row by row shows that every set of balance
constants is compatible with a path along which all rows of $U$ approach
$(3,1,1)$ and every $W$-column norm remains fixed. The derivative branches
of the initial coordinates do not obstruct this level-set construction,
since each branch covers the same feature interval. The resulting
first-layer limit has rank one.

This is a statement about the level sets of the complete invariant
family. It is **not** a gradient-flow trajectory, a stability proof, or
a Gaussian basin estimate. It demonstrates precisely why the balance
invariant cannot, without an additional dynamical argument, exclude
bounded-weight collective rank collapse for the full activation class.
