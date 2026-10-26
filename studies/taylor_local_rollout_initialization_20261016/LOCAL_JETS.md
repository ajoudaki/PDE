# Initialization jets from a short Euler rollout

This is a scoped theoretical route. Its inputs are the current paper's network,
source-to-runtime interface and initialization bounds. No experiments or dense
training runs were performed. The statements below are internal results, not
promoted book material.

The main local conclusion is positive: $N$ tiny Euler steps recover every
initialization derivative through order $N$, with a proved error bound. Euler
discretization does **not** leave a nonzero high-order differentiation bias as
the step tends to zero at fixed $N$. The required precision grows with $N$,
but remains $n^{o(1)}$ bits when $N=n^{o(1)}$ and the requested jet accuracy
has logarithm polynomial in $N$ and $\log n$. This is a local compiler
lemma; continuation from these jets to the paper's complete source interval is
a separate obligation.

## 1. Model and the exact target

The paper uses $L$ hidden layers of width $n$, normalized input
$v=x/\sqrt d$, matrices $W^{(1)}\in\mathbb R^{n\times d}$,
$W^{(\ell)}\in\mathbb R^{n\times n}$ for $2\le\ell\le L$, and
readout $w\in\mathbb R^n$. Its equations are

\[
z^{(1)}=W^{(1)}v,\qquad
z^{(\ell)}=W^{(\ell)}h^{(\ell-1)},\qquad
h^{(\ell)}=\phi_\ell(z^{(\ell)}),\qquad
f_n(x)=\frac{w^\top h^{(L)}(x)}n.
\]

For training samples $a=1,\ldots,m$, the residual and loss are
$r_a=f_n(x_a)-y_a$ and $\mathcal L=m^{-1}\sum_a r_a^2$. The
residual-free backward responses are

\[
\delta_a^{(L)}=w\odot\phi_L'(z_a^{(L)}),\qquad
\delta_a^{(\ell)}=\phi_\ell'(z_a^{(\ell)})\odot
 W^{(\ell+1)\top}\delta_a^{(\ell+1)}.
\]

The normalized parameter vector is

\[
\theta=(W^{(1)}/\sqrt n,W^{(2)},\ldots,W^{(L)},w/\sqrt n),
\]

with ordinary Euclidean/Frobenius product norm. The paper's block mobilities
give the autonomous equation

\[
\dot\theta=F(\theta)=-\frac2m\sum_{a=1}^m r_a\nabla_\theta f_n(x_a).
\]

An observable $G(\theta)\in\mathbb C^n$ below is a forward source
$h^{(\ell)}(x)$, a backward source $\delta_a^{(\ell)}$, or its paired
initialized matrix image. Write $g(t)=G(\theta(t))$. Derivatives are with
respect to physical training time, not a residual-rescaled clock. Raw Euler
steps in the paper's weights are exactly Euler steps in $\theta$, because
the normalization is linear.

The selected-model transfer theorem requires coordinate source accuracy

\[
\eta=\min\left\{1,Y,\frac{16Ym}\gamma,
\frac{\gamma}{2Cmn(1+\sqrt{m/\gamma})
 (1+\sqrt{\log(en)})e^{\sqrt{\log(en)}}}\right\}
\]

on $0\le t\le T=32(m/\gamma)\log(en)$, with exact initialized-image
pairing. At fixed positive problem parameters, $\log(1/\eta)=O(\log n)$.
The existing Taylor construction uses $J=O(\sqrt{\log n}+\log\log n)$
adaptive panels and degree $K=O(\log n)$ on each, giving source rank
$O(JK)$ and total retained state $O((JK)^2)$, with the more precise
parameter-dependent inventory in the paper. Initialization jets are temporary
inputs to this construction; retaining all of them instead could change the
retained-state claim.

Source references: `paper/main.tex`, equations `cp:network`, `cp:backward`,
`cp:flow`; `paper/compact_selected.tex`, propositions `cp:selected`, `cp:jets`
and `cp:panel`; `paper/compact_initialization.tex`, equations
`cp:init:eq:field`, `cp:init:eq:restart-radius` and `cp:init:eq:taylor-panels`.

## 2. Exact flow samples and Euler samples

Fix an integer $N\ge1$. Euler states with a common step $h$ are

\[
\theta_0(h)=\theta_0,\qquad
\theta_{j+1}(h)=\theta_j(h)+hF(\theta_j(h)),\quad 0\le j<N.
\]

Let $E_h(\theta)=\theta+hF(\theta)$, and let $P_h$ act on observables by
$P_hG=G\circ E_h$. For $1\le q\le N$, define the finite difference

\[
D_q(h)=h^{-q}\sum_{j=0}^q(-1)^{q-j}\binom qj G(\theta_j(h)).
\]

The identity

\[
D_q(h)=h^{-q}(P_h-I)^qG(\theta_0)
\]

is exact: the binomial expansion applies to powers of one operator, and
$P_h^jG(\theta_0)=G(E_h^j\theta_0)$.

Define the derivative along the vector field by

\[
\mathcal D_FG(\theta)=DG(\theta)[F(\theta)].
\]

Taylor expansion in $h$ gives

\[
P_hG=G+h\mathcal D_FG+O(h^2).
\]

As a formal operator power series, each factor $P_h-I$ has zero constant
term and linear coefficient $\mathcal D_F$. Consequently

\[
(P_h-I)^qG=h^q\mathcal D_F^qG+O(h^{q+1}).
\]

The ordinary chain rule, applied $q$ times along the exact ODE, gives
$g^{(q)}(0)=\mathcal D_F^qG(\theta_0)$. Thus

\[
\lim_{h\longrightarrow0}D_q(h)=g^{(q)}(0).
\]

This also proves that the numerator's coefficients of $h^0,\ldots,h^{q-1}$
vanish exactly. Bounding the Euler state error separately at each sample and
then dividing by $h^q$ loses these cancellations and cannot establish the
actual high-order bias.

Euler and exact-flow finite differences have different *vanishing* biases.
For example, for $\dot\theta=\theta^2$, $\theta(0)=1$, $G(\theta)=\theta$,
two Euler steps give $\theta_1=1+h$,
$\theta_2=1+2h+2h^2+h^3$. Hence $D_2(h)=2+h$, whereas exact samples of
$g(t)=(1-t)^{-1}$ give $D_2(h)=2+6h+O(h^2)$. Both converge to $g''(0)=2$.

For comparison, if exact $g$ is holomorphic and bounded by $M$ on
$|t|\le R$, the normalized coefficients $a_q=R^qg^{(q)}(0)/q!$ obey a
particularly direct bound. Repeated use of the fundamental theorem of calculus
gives

\[
h^{-q}\Delta_h^qg(0)
=\int_{[0,1]^q}g^{(q)}(h(s_1+\cdots+s_q))\,ds.
\]

Cauchy's derivative estimate and the mean $\int\sum s_i=q/2$ give

\[
\left\|\frac{R^q\Delta_h^qg(0)}{q!h^q}-a_q\right\|
\le \frac{Mq(q+1)h}{2R}
 \left(1-\frac{qh}{R}\right)^{-(q+1)},\qquad qh<R.
\]

When $h\le R/[q(q+1)]$, the last factor is at most four, so this is at
most $2Mq(q+1)h/R$. This exact-flow estimate is not an Euler estimate; the
next proposition provides the latter without substituting one for the other.

## 3. A quantitative local Euler lemma

Assume $F$ and $G$ are holomorphic on a neighborhood of the complex
closed parameter ball $\|\theta-\theta_0\|\le b$, and satisfy

\[
\|F(\theta)\|\le V,\qquad \|G(\theta)\|_2\le M.
\]

The same proof applies coordinatewise, but Euclidean accuracy is convenient for
the paper's paired images. Put $\bar V=\max(1,V)$,

\[
\rho=\frac{b}{2N\bar V}.
\]

For complex $h$ with $|h|\le\rho$, induction gives

\[
\|\theta_j(h)-\theta_0\|\le j|h|V\le b/2,
\qquad 0\le j\le N.
\]

Every Euler state and sample is holomorphic in $h$ on a neighborhood of
this disk. The numerator

\[
H_q(h)=\sum_{j=0}^q(-1)^{q-j}\binom qjG(\theta_j(h))
\]

is bounded by $2^qM$ there. Its first nonzero possible coefficient is
$[h^q]H_q=g^{(q)}(0)$. Cauchy's coefficient formula therefore gives, for
$0<h<\rho$,

\[
\begin{aligned}
\|D_q(h)-g^{(q)}(0)\|_2
&\le \sum_{s=1}^\infty 2^qM\rho^{-(q+s)}h^s\\
&=\frac{2^qM}{\rho^q}\frac{h/\rho}{1-h/\rho}.
\end{aligned}
\]

Let $R>0$ be the desired normalization radius, independently of the
smaller parameter-ball sampling radius $\rho$. Define

\[
a_q=\frac{R^q}{q!}g^{(q)}(0),\qquad
\widehat a_q=\frac{R^q}{q!}D_q(h).
\]

For $h\le\rho/2$,

\[
\|\widehat a_q-a_q\|_2
\le \frac{2^{q+1}M}{q!}
 \left(\frac R\rho\right)^q\frac h\rho,
\qquad 1\le q\le N.
\]

This bound is conservative but its logarithm has only polynomial dependence
on $N$, which is the relevant feature for the proposed initializer.

## 4. One step size, all jets, and the precision budget

Suppose every recorded sample is within Euclidean error $\varepsilon_s$
of $G(\theta_j(h))$. The induced error in the normalized finite difference
is at most

\[
\frac{2^qR^q}{q!h^q}\varepsilon_s.
\]

For independent scalar sample errors bounded in absolute value, this norm of
the linear estimator is exact: choose their signs to agree with the finite
difference coefficients. Thus shrinking $h$ improves bias while amplifying
worst-case sample error. Numerical precision is a substantive resource.

Fix the desired common jet error $0<\delta\le1$, and put

\[
\bar M=\max(1,M),\qquad A=\max\left(1,\frac{2R}\rho\right).
\]

Choose a positive dyadic $h$ with $h_*/2<h\le h_*$, where

\[
h_* = \rho\min\left\{\frac12,
 \frac{\delta}{8\bar M A^N}\right\}.
\]

Then the bias is at most $\delta/4$ simultaneously for $q=1,\ldots,N$.
Indeed $2^q(R/\rho)^q/q!\le A^N$, so the preceding bound is at most
$2\bar M A^Nh/\rho\le\delta/4$. Define

\[
B=\max\left(1,\frac{2R}{h}\right),\qquad
\varepsilon_s=\frac{\delta}{4B^N}.
\]

Every sample-error contribution is at most $\delta/4$, including $q=0$.
The resulting jets have error at most $\delta/2$, leaving a budget for
arithmetic in the final scaling. No separate rollout is needed for each order:
one table of $N+1$ samples supplies all the differences.

The logarithmic accuracy costs are explicit:

\[
\begin{aligned}
\log_2(\rho/h)
&=O\!\left(1+\log_2(\bar M/\delta)+N\log_2 A\right),\\
\log_2(1/\varepsilon_s)
&=O\!\left((N+1)\log_2(\bar M/\delta)
            +N(N+1)\log_2 A+N\right).
\end{aligned}
\]

For the second line, $B\le A(\rho/h)$; substitute the first line into
$\log_2(4/\delta)+N\log_2B$. These are bounds on sufficient accuracy,
not a claim that every implementation must use this many bits.

The numerical rollout itself can meet this sample contract. Cauchy's formula
along complex lines bounds the derivative norms on the ball of radius $3b/4$
by $4V/b$ for $F$ and $4M/b$ for $G$. Write $e_0$ for the
initial parameter error and $\zeta$ for a bound on the absolute defect of
each computed Euler update. Since $h\le\rho/2$,

\[
Nh\frac{4\bar V}{b}\le1,
\qquad
\max_{j\le N}e_j\le e(e_0+N\zeta).
\]

Choose

\[
e_0\le\frac{\varepsilon_s b}{16e\bar M},\qquad
\zeta\le\frac{\varepsilon_s b}{16e\bar M N},
\]

and evaluate $G$ at the computed state to error at most
$\varepsilon_s/2$. The parameter error is then at most
$\varepsilon_s b/(8\bar M)\le b/8$. Exact Euler points lie in the
radius-$b/4$ ball, so this bound closes the neighborhood induction, and the
source perturbation is at most $\varepsilon_s/2$. Total sample error is at
most $\varepsilon_s$, as required. Conversion from normalized parameter
accuracy to entrywise input and arithmetic accuracy adds only logarithms of
the parameter dimension and the displayed polynomial-sized bounds.

Finite differences can be computed exactly on dyadically rounded samples by
integer additions, followed by sufficiently accurate scaling. This avoids a
second unaccounted cancellation error. Ordinary floating-point differences are
also possible, but their roundoff must be included in $\varepsilon_s$.
Arbitrary exponent range is required when $h^N$ is extremely small.

## 5. Application to the neural initialization neighborhood

The local assumptions above are available at initialization from the paper's
complex-restart construction. Its equation `cp:init:eq:restart-radius` gives

\[
b_n=\min\left\{\frac14,\frac{a}{16\sqrt nP_*},
                    \frac1{\sqrt n\kappa_*(M_c)}\right\},
\qquad V=2G_*(2Y+G_*),
\]

where $G_*$ here denotes the paper's scalar gradient bound called $G$,
not the observable $G(\theta)$ used in this note. Its finite-depth
recurrences give $M_c=O(\sqrt{\log n})$, $P_*=O(1)$,
$\kappa_*(M_c)=O(1+M_c)$ and $G_*=O(1)$ at fixed problem parameters.
One may shrink $b_n$ by a fixed factor to ensure a neighborhood of the
closed ball. Therefore

\[
b_n^{-1}=O(\sqrt n\sqrt{\log(en)}),\qquad V=O(1).
\]

On that ball, forward feature and backward-response RMS bounds are constants
depending on the fixed problem. Thus their Euclidean bounds are
$M=O(\sqrt n)$; an initialized image increases this by at most the proved
operator cap eight. The same observations apply to the finite declared query
panel. These estimates concern the actual nonlinear, feature-learning network,
with the paper's original initialization and mobilities.

If $R$, $R^{-1}$, $b_n^{-1}$, $V$ and $M$ have at most polynomial
growth in $n$, then

\[
\log A=O(\log n+\log N).
\]

Consequently a sufficient working precision is

\[
P=O\!\left((N+1)\log(\bar M/\delta)
       +N^2(\log n+\log N)+\log n\right)
\]

bits, up to fixed-problem constants and polynomial-size operation-error
allowances. In particular, if

\[
N=n^{o(1)},\qquad
\log(1/\delta)\le\operatorname{poly}(N,\log n),
\]

then $P=n^{o(1)}$. The entire prefix satisfies
$Nh\le b_n/(4\bar V)$, and the specified accuracy normally makes it much
shorter. It is a near-initialization computation, not a continuation through
$T=\Theta(\log n)$.

At fixed depth, sample count, input dimension and declared query count,
one dense Euler step and all necessary forward/backward source evaluations
cost $O(n^2)$ arithmetic operations. The $N$-step rollout costs
$O(n^2N)$; a difference table for the fixed number of vector sources costs
$O(nN^2)$. Storing the dense parameters and the sample table costs
$O(n^2+nN)$ real scalars. Therefore the local stage has

\[
O(n^2N+nN^2)=n^{2+o(1)}
\]

arithmetic cost and $O(n^2)$ real-scalar scratch for $N=n^{o(1)}$.
With polynomial-cost $P$-bit arithmetic and appropriately efficient scalar
activation oracles, the local bit cost also remains $n^{2+o(1)}$.

The oracle qualification is necessary. The paper's arbitrary fixed analytic
activation class does not itself supply a uniform bit-complexity bound for
evaluating the activation or even for reading an arbitrary exact-real supplied
matrix entry to requested precision. The unconditional conclusion in that
model is an arithmetic/oracle count plus an explicit precision requirement.
Only first activation derivatives are needed for backpropagation here; no
high-order activation-derivative oracle is used. If only accurate activation
values are supplied, first derivatives can be approximated by centered
differences using the strip's Cauchy bound on the third derivative, at the
cost of more requested scalar precision.

This local numerical analysis does not certify the conditioning of the later
coordinate-selection or exact-metric construction. Exact-real assembly can
use the approximate source vectors as its exact inputs, but an end-to-end
finite-precision selected-model theorem needs its own stability argument.

## 6. Fixed order, continuation, and constructive alternatives

A fixed $N$ produces only $N$ derivative orders by this procedure.
Arbitrarily small $h$ does not create additional orders. Under a generic
bounded-analytic-function contract, fixed jets do not determine later values
to arbitrarily small accuracy: on $|t|\le R$, the functions $0$ and
$M(t/R)^{N+1}$ have identical derivatives through order $N$, while their
values at $R/2$ differ by $M2^{-(N+1)}$.

Likewise, $N+1$ exact near-zero samples alone do not determine an arbitrary
bounded analytic function. For $Nh\le R$, compare zero with

\[
\frac{M}{2^{N+1}R^{N+1}}\prod_{j=0}^N(t-jh).
\]

The second function vanishes at all sampled points and is bounded by $M$ on
the radius-$R$ disk, because every factor has modulus at most $2R$.
For fixed $N$, its value at $R/2$ tends to $M2^{-2N-2}$ as $h\to0$.
These examples delimit an analytic recovery claim. They are **not** a lower
bound for the paper's neural family, and they do not exclude an algorithm that
uses the known vector field and initialization in additional ways.

To preserve the existing retained-state bound, a successful full initializer
must convert its temporary origin jets into the same $J(K+1)$ per-source
panel coefficient vectors used by the paper, then discard the origin data.
Retaining all $N$ samples as the final source space is a different count.
The bridge still needed from a continuation argument is quantitative:

* an origin order $N$ sufficient for all desired panel coefficients;
* a sufficient origin-coefficient error $\delta$;
* an arithmetic construction and its error propagation;
* $N=n^{o(1)}$ and $\log(1/\delta)=\operatorname{poly}(N,\log n)$ if the
  intended initialization cost is $n^{2+o(1)}$.

Under those bounds, Sections 3–5 provide the local Euler component. They do
not by themselves imply $n^2\operatorname{polylog}n$ work: that stronger
claim would need a polylogarithmic origin order and appropriately smaller
continuation cost.

Two corrections are available if one wants less raw cancellation. First,
$2D_q(h/2)-D_q(h)$ cancels the linear Euler-difference bias, because $D_q$
has a convergent power series in $h$ near zero. Higher Richardson orders
use additional step scales and cancel additional powers. They do not remove
the need to control amplified sample error or the origin order required for
continuation. Second, the exact identity

\[
[h^q](P_h-I)^qG(\theta_0)=g^{(q)}(0)
\]

can be evaluated in the truncated polynomial ring
$\mathbb R[h]/(h^{N+1})$. This replaces cancellation among tiny values by
polynomial arithmetic. Generic polynomial state evaluation needs polynomial
work in $N$, with dense leading cost at most $O(n^2N^3)$ by naive
convolution, plus the cost of activation composition. It requires a suitable
activation jet evaluator or a certified polynomial activation approximation;
the latter is supplied by the current paper's initialization construction.
Neither correction is necessary for the existence and arithmetic bound of the
small-step local compiler proved above.

## 7. Claim status

| Claim | Status and scope |
| --- | --- |
| Euler finite differences converge to exact physical-time initialization derivatives at every fixed order. | Proved, with the operator identity and explicit analytic remainder. |
| One $N$-step prefix recovers all normalized jets through $N$ to specified accuracy. | Proved under the stated local analytic bounds and sample-accuracy contract. |
| The neural initialization satisfies polynomial-width local bounds. | Supplied by the current paper's explicit complex-restart neighborhood; the specialization is given above. |
| $N=n^{o(1)}$, exponentially accurate jets can be obtained in $n^{2+o(1)}$ local arithmetic work and $n^{o(1)}$ bits. | Proved when $\log(1/\delta)=\operatorname{poly}(N,\log n)$, with the stated oracle qualification. |
| Fixed order alone gives the paper's all-time accuracy as $n\to\infty$. | Not established; generic analytic recovery does not provide it. |
| The full near-initialization compiler preserves the original $\log^3n$ retained-state leading order. | Conditional on quantitative continuation into the original panel coefficient spaces and the existing source-to-runtime contract. |
| Uniform floating-point stability of the final selected metric and runtime. | Not proved by this local route. |
