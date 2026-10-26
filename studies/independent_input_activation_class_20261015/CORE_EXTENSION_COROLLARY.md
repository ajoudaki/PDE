# Arbitrary smooth behavior on a bounded activation interval

This is a corollary of the sufficient theorem in
[TAIL_CLASS_ROUTE.md](TAIL_CLASS_ROUTE.md), derived in this study. It describes
the breadth of that smooth class without changing its tail assumptions or
claiming a theorem for the original bounded-strip class.

**Corollary.** Fix a number $B>0$ and two smooth real functions
$\psi_1,\psi_2$. Suppose $\psi_2'(x)>0$ on $[-B-1,B+1]$.
There are two fixed smooth nonlinear activations $\phi_1,\phi_2$ such that

\[
\phi_j(x)=\psi_j(x)\qquad (|x|\le B,\ j=1,2),
\]

and the canonical training theorem of TAIL_CLASS_ROUTE.md holds for this
one pair on every fixed finite linearly independent unit dataset, with every
fixed label vector. Both functions have bounded real derivatives and at most
linear growth. If also $\psi_1'>0$ on $[-B-1,B+1]$, the construction can ensure
strictly positive derivatives everywhere in both layers.

The pair is chosen from $B$ and the prescribed functions, before choosing the
training inputs, labels, width, or initialization. No parameter block is frozen
and the initialization and gradient flow remain those in the theorem.

**Proof.** Choose an integer $k\ge2$ and $\alpha\in(0,1)$. There is a smooth
cutoff $\chi$ with values in $[0,1]$, equal to one on $[-B,B]$ and zero outside
$[-B-1,B+1]$. For example, put $\eta(t)=e^{-1/t}$ for $t>0$ and $\eta(t)=0$
for $t\le0$, and set

\[
\chi(x)=
\frac{\eta((B+1)^2-x^2)}
{\eta((B+1)^2-x^2)+\eta(x^2-B^2)}.
\]

The denominator never vanishes, and the flatness of $\eta$ at zero makes this
cutoff smooth.

Define a first-layer reference function and its modified version by

\[
g(x)=\int_0^x e^{-\exp(u^{2k})}\,du,
\qquad
\phi_1(x)=g(x)+\chi(x)\bigl(\psi_1(x)-g(x)\bigr).
\]

This function equals $\psi_1$ on $[-B,B]$ and equals $g$ outside
$[-B-1,B+1]$. It is bounded, smooth, has bounded derivative, and has the same
distinct finite limits as $g$. For every $R>B+1$ its derivative tail is exactly

\[
\delta(R)=\sup_{|x|\ge R}|\phi_1'(x)|=e^{-\exp(R^{2k})}.
\]

In particular, for every $D>0$,
$e^{-DR^2}\log(1/\delta(R))=e^{R^{2k}-DR^2}\to\infty$.
The first activation therefore meets the data-independent tail condition.
No monotonicity of $\psi_1$ is needed for this construction.

For the second activation set

\[
h(x)=\chi(x)\psi_2'(x)(1+x^2)^{\alpha/2}+1-\chi(x),
\qquad
\phi_2(x)=\psi_2(0)+\int_0^x h(u)(1+u^2)^{-\alpha/2}\,du.
\]

The function $h$ is smooth, bounded above, and bounded below by a positive
constant: on the cutoff's compact support it is a convex combination of two
strictly positive continuous functions, and outside that support it is one.
This is exactly the admissible second-activation family in the theorem. For
$|x|\le B$, its derivative is $\psi_2'(x)$ and its value at zero is
$\psi_2(0)$, proving the desired equality throughout the interval. Its
derivative decays like $|x|^{-\alpha}$ at infinity, so it is nonlinear.

If strict positivity of the first derivative is desired and $\psi_1'>0$ on
the larger interval, instead set

\[
a(x)=\chi(x)\psi_1'(x)e^{\exp(x^{2k})}+1-\chi(x),
\qquad
\phi_1(x)=\psi_1(0)+\int_0^x a(u)e^{-\exp(u^{2k})}\,du.
\]

Again $a$ is smooth and bounded above and below by positive constants. The
potentially very large factor $e^{\exp(x^{2k})}$ appears only on a fixed compact
interval. Thus this is the strictly increasing first-activation family of the
theorem, and it equals $\psi_1$ on $[-B,B]$ by its value and derivative there.
Its finite distinct limits make it nonlinear. All theorem hypotheses now
hold, which proves the claimed training conclusion.

For example, take $\psi_1=\psi_2=\tanh$. For each prescribed finite $B$ this
produces two smooth strictly increasing activations that agree **exactly** with
$\tanh$ on $[-B,B]$ and have the all-time fitting guarantee for every fixed
independent dataset and every fixed label vector. Their tails are modified;
the proof needs the Gaussian population of first-layer neurons in those tails.
It does not prove the theorem for exact tanh/tanh. These compact modifications
also do not produce globally analytic functions: the identity theorem would
force a holomorphic function agreeing with tanh on an interval to agree with
it throughout a common connected strip. The separate strip-tail obstruction
applies to every first activation in the sufficient tail class.
