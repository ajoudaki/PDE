# Gaussian capture: the missing row-occupation estimate

2026-10-13. Scoped theory continuation. Scientific inputs are the assignment,
`docs/notation.qmd`, `SLOW_RATE_ROUTE.md`, `GAUSSIAN_SIGN_AND_SHAPE.md`, and
the supervisor's proposed compact-second-activation/simple-first-zero
variation. No other study, simulation, or external scientific source was
used. The proof, conjecture, and canonical-notation instructions, including
the neural-network reference, were applied.

**Conclusion.** This round does not prove canonical Gaussian capture or
eliminate either activation candidate. It establishes a new obstruction to
one proposed all-time estimate: compact support of the second activation,
uniform exponential contraction of first features in feature time, and a
bounded condition number do not give a width-independent bound on every
readout coordinate's integrated decrement. A complete Gaussian construction
below has all contraction rates in `[1,2]`, yet its maximum row occupation
integral diverges in probability with width. The construction concerns a
prescribed linear feature flow, not the coupled trained network. Its role is
to show precisely why a contraction-only proof of capture cannot close.

## 1. Exact coupled equations and the proposed estimate

Use the assignment's unit-input convention with `X=I_3`, without inserting
the book's alternative input normalization. For width `n`, let

\[
 A\in\mathbb R^{n\times3},\qquad W\in\mathbb R^{n\times n},\qquad
 w\in\mathbb R^n,
\]

\[
 U=\phi_1(A),\qquad Z=WU,\qquad H=\psi(Z),\qquad
 f=H^\top w/n,\quad r=f-Ye_3,\quad \mathcal L=\|r\|_2^2/3.
\]

The mobilities are `(n,1,n)` and the initialization is independent
`A_{ja}~N(0,1)`, `W_{ij}~N(0,1/n)`, and exactly `w=0`.
Write `u_a=U_{:a}`, `z_a=Z_{:a}`, and define the diagonal matrix

\[
 D_a(t)=\operatorname{diag}\bigl(\phi_1'(A_{:a}(t))^2\bigr).
\]

The exact first-feature and second-preactivation equations are

\[
 \dot u_a=-\frac23 r_aD_aW^\top
                   \bigl(w\odot\psi'(z_a)\bigr),
 \tag{1}
\]

\[
 \dot z_a=-\frac23r_aWD_aW^\top
                   \bigl(w\odot\psi'(z_a)\bigr)
 -\frac{2}{3n}\sum_{b=1}^3r_b(u_b^\top u_a)
                   \bigl(w\odot\psi'(z_b)\bigr).
 \tag{2}
\]

Indeed, multiply the exact first-column parameter equation by
`diag(phi_1')` to obtain (1), and substitute the middle-layer equation
into `dot z_a=dot W u_a+W dot u_a` to obtain (2). In particular, the
off-diagonal entries of `WD_aW^T` transport the effects of other rows into
row `i`; they cannot be discarded in a tagged-row argument.

For the original first activation,

\[
 \phi_1(s)=\sin^2(ks),\qquad
 D_a=4k^2\operatorname{diag}(u_a\odot(1-u_a)).
 \tag{3}
\]

For the proposed simple-zero variation, suppose an active coordinate lies
in an exactly linear interval `phi_1(s)=ks`. Its diagonal mobility is
`k^2` while it stays in that interval. On an interval where a zero-label
residual `r_a=f_a` is positive, define feature time by

\[
 \frac{ds}{dt}=\frac{2k^2}{3}r_a(t).
 \tag{4}
\]

The contribution of this sample to readout coordinate `i` is exactly

\[
 \Delta w_{i,a}=-\frac1{k^2}\int\psi(z_{ia}(s))\,ds.
 \tag{5}
\]

This is an identity for that sample's contribution; the other samples
still contribute to the actual readout and to the trajectory in (2).
No identification of (1) with an autonomous linear flow is made here.

The suggested sufficient estimate is therefore a bound

\[
 \sup_i\int_0^\infty\psi(z_{ia}(s))\,ds\le C
 \tag{6}
\]

with `C` independent of width, on the proposed collapse trajectory.
Compact support does prove (6) for an exactly radial path. If
`z_{ia}(s)=R_i exp(-lambda s)`, `lambda>=lambda_0>0`, and `psi` is even,
nonnegative, compactly supported, and `psi(z)=O(z^2)` at zero, then

\[
 \int_0^\infty\psi(R_ie^{-\lambda s})\,ds
 =\frac1\lambda\int_0^{|R_i|}\frac{\psi(z)}z\,dz
 \le\frac1{\lambda_0}\int_0^\infty\frac{\psi(z)}z\,dz<\infty.
 \tag{7}
\]

For a noneven activation one uses the corresponding integral on the
initial projection's half-line. Both integrals are finite under the same
local and support assumptions. The distinction between (7) and mere norm
contraction is substantive.

## 2. Gaussian occupation can be arbitrarily large under uniform contraction

The following result concerns a prescribed feature flow and its Gaussian
row projections. It does not change the status of the full network.

**Proposition.** Let `psi:R -> [0,infinity)` be continuous, compactly
supported, nonzero, and `psi(z)=O(z^2)` at zero. There are deterministic
diagonal matrices `Lambda_n`, with every diagonal entry in `[1,2]`, such
that the feature paths and Gaussian row projections

\[
 u_n(s)=e^{-\Lambda_n s}\mathbf1\in\mathbb R^n,\qquad
 z_{i,n}(s)=W_{i:}(0)u_n(s),\qquad W_{ij}(0)\overset{\rm iid}{\sim}N(0,1/n)
 \tag{8}
\]

satisfy both of the following statements:

1. Every individual occupation integral
   `I_{i,n}=integral_0^infinity psi(z_{i,n}(s)) ds` is finite almost surely.
2. For every fixed `M<infinity`, there is `p_M>0` such that

\[
 \mathbb P\!\left\{\#\{i:I_{i,n}>M\}\ge p_M n\right\}
 \longrightarrow1.
 \tag{9}
\]

In particular,

\[
 \forall M<\infty:\qquad
 \mathbb P\!\left\{\max_{1\le i\le n}I_{i,n}>M\right\}
 \longrightarrow1.
 \tag{10}
\]

The feature contraction is uniform in every width:

\[
 -4\|u_n\|_2^2\le\frac d{ds}\|u_n\|_2^2
                         \le-2\|u_n\|_2^2,
 \qquad
 e^{-2s}\le\frac{\|u_n(s)\|_2}{\sqrt n}\le e^{-s}.
 \tag{11}
\]

Thus neither a vanishing contraction rate nor a growing condition number
causes the failure of (6).

### Construction and proof

Enumerate the rational numbers in `[1,2]` without repetition as
`lambda_1,lambda_2,...`, and set

\[
 p_\ell=3\,4^{-\ell},\qquad \ell\ge1.
\]

These probabilities sum to one and their square roots have a finite sum.
For `ell>=2`, give `Lambda_n` exactly `floor(n p_ell)` copies of
`lambda_ell`; only finitely many such copies occur. Give all remaining
coordinates the value `lambda_1`. Denote the resulting proportions by
`p_ell(n)`. Then `p_ell(n)->p_ell` for every `ell`, and

\[
 \sum_{\ell\ge1}
       |\sqrt{p_\ell(n)}-\sqrt{p_\ell}|\longrightarrow0.
 \tag{12}
\]

To verify this, use convergence on any fixed finite set of indices. For
`ell>=2`, `p_ell(n)<=p_ell`, so the remaining square-root sum is bounded
by `sum_{ell>L}sqrt(p_ell)`, which tends to zero. The special first
proportion converges because the tail masses tend to zero and every
finite collection of floors has vanishing normalized error.

Grouping the Gaussian entries of a single row by their rates shows that
its entire path has the law

\[
 Z_n(s)=\sum_{\ell\ge1}\sqrt{p_\ell(n)}\,g_\ell e^{-\lambda_\ell s},
 \qquad g_\ell\overset{\rm iid}{\sim}N(0,1).
 \tag{13}
\]

Define the limiting Gaussian path

\[
 Z(s)=\sum_{\ell\ge1}\sqrt{p_\ell}\,g_\ell e^{-\lambda_\ell s}.
 \tag{14}
\]

The random variable `B=sum sqrt(p_ell)|g_ell|` is integrable, because its
expectation is `sqrt(2/pi)sum sqrt(p_ell)<infinity`. Hence the series is
absolutely and uniformly convergent almost surely for `s>=0`, and
`|Z(s)|<=B exp(-s)`. On the common coupling in (13)--(14), (12) gives

\[
 \mathbb E\sup_{s\ge0}|Z_n(s)-Z(s)|
 \le\sqrt{2/\pi}\sum_\ell
     |\sqrt{p_\ell(n)}-\sqrt{p_\ell}|
 \longrightarrow0.
 \tag{15}
\]

The key fact is that `Z` has positive probability of staying in a fixed
positive part of the bump for any prescribed finite duration. Choose a
real `c` and numbers `delta,eta>0` such that

\[
 \psi(z)\ge\eta\quad\text{whenever }|z-c|\le\delta.
 \tag{16}
\]

Such a choice exists because `psi` is continuous and positive somewhere.
We next verify directly that a finite linear combination of the
exponentials in (14) can uniformly approximate the constant `c` on any
fixed `[0,T]`.

First approximate `c exp(s)` by a Taylor polynomial on `[0,T]`, and
multiply by `exp(-s)`. Each required function `s^q exp(-s)` is the
uniform limit of finite differences of `exp(-lambda s)` at `lambda=1`.
In detail, for positive rational `h` with `qh<=1`,

\[
 h^{-q}\sum_{j=0}^q(-1)^{q-j}\binom qj e^{-(1+jh)s}
 =\int_{[0,1]^q}(-s)^q
              e^{-(1+h(v_1+\cdots+v_q))s}\,dv.
 \tag{17}
\]

The difference between the right side and `(-s)^q exp(-s)` has absolute
value at most `qh T^{q+1}` on `[0,T]`, which tends to zero. Every rate
in (17) appears in the rational enumeration. Consequently there is a
finite combination

\[
 g(s)=\sum_{\ell=1}^{L}b_\ell e^{-\lambda_\ell s}
 \quad\text{with}\quad
 \sup_{0\le s\le T}|g(s)-c|<\delta/8.
 \tag{18}
\]

Increase `L`, setting extra coefficients to zero, until
`E sum_{ell>L}sqrt(p_ell)|g_ell|<delta/16`.
The event

\[
 |\sqrt{p_\ell}g_\ell-b_\ell|<\frac{\delta}{8L}
       \quad(1\le\ell\le L)
 \tag{19}
\]

has positive probability, since each of these finitely many independent
Gaussian variables has a strictly positive density. The independent tail
has total absolute size at most `delta/8` with probability at least
one half, by Markov's inequality. On the intersection, (18)--(19) imply

\[
 \sup_{0\le s\le T}|Z(s)-c|<3\delta/8.
 \tag{20}
\]

Call this event's positive probability `q_T`. Equation (15) then shows
that, for all sufficiently large `n`,

\[
 \mathbb P\left\{\sup_{0\le s\le T}|Z_n(s)-c|<\delta\right\}
 \ge q_T/2>0.
 \tag{21}
\]

On this event, the occupation integral is at least `eta T`. For a
specified `M`, choose `T>M/eta`. The `n` row paths in (8) are independent,
so their event indicators are independent Bernoulli variables with a
success probability at least `q_T/2`. Their count has variance at most
`n/4`; Chebyshev's inequality gives a count at least `q_T n/4` with
probability tending to one. This proves (9), with `p_M=q_T/4`, and hence
(10).

For finiteness of each integral, write the finite Gaussian sum as in
(13) and set `B_n=sum sqrt(p_ell(n))|g_ell|<infinity`. Since `psi` is
continuous, compactly supported, and `O(z^2)` at zero, some finite `C`
satisfies `psi(z)<=Cz^2` for every real `z`. Thus

\[
 I_{i,n}\le C B_n^2\int_0^\infty e^{-2s}\,ds
             =CB_n^2/2<\infty.
\]

Finally (11) follows by differentiating the squared norm and using
`1<=lambda_j<=2`. This completes the proposition.

## 3. Implications and limits for the compact-bump proposal

The obstruction is a rare path event, not a large initial projection:
the row stays in the positive part of the bump through cancellation
among different decaying modes. Its probability for a large prescribed
duration can be extremely small. It is nevertheless strictly positive
at each fixed duration, so a fixed choice of a large first-layer slope
cannot remove it from a maximum over an increasing number of independent
Gaussian rows.

For example, if the readout contribution in the controlled feature flow
is `dw_i/ds=-psi(z_{i,n})/k^2`, (10) says

\[
 \forall C<\infty:\qquad
 \mathbb P\{\max_i(w_i(0)-w_i(\infty))>C\}\longrightarrow1
\]

for every fixed `k>0`. This is an exact statement for the controlled
system. It is **not** a statement about the canonical coupled readouts:
their positive-label forcing, row feedback, and changing shape can
interrupt the prescribed path.

The proposition therefore refutes the inference

> Compact second activation + simple first zero + uniform contraction
> and bounded spectral condition number imply a uniform all-head
> correction budget.

It does not refute a proof that obtains a substantially stronger,
trajectory-specific row-occupation estimate from (1)--(2). In particular,
the constructed `Lambda_n` is not claimed to equal the trained network's
linearized operator. Independence of its Gaussian test rows was built
into the construction; establishing an analogous path-support statement
for rows that also participate in training is a separate problem.

There is a second, independent issue with a sparse smooth first
activation. Exact compact support makes its outer zero boundary flat,
so its squared derivative cannot have a positive lower bound there.
Consequently the reduction of `D_a` to a constant active-coordinate
mobility does not hold for every initially active coordinate. A
Gaussian initialization assigns positive probability to each nonempty
outer transition interval. This does not itself prove failure or slow
fitting; it identifies coordinates that the simple-zero calculation
does not cover. They cannot be dropped from an all-time assertion.

## 4. What remains open

For the original `sin^2/tanh^2` candidate, neither Gaussian capture into
a mixed-sign slow-collapse sector nor escape from every such sector is
proved. The existing early Gaussian sign theorem and the existing local
polynomial basins retain their previous status.

For the compact-top/simple-zero variation, the smallest missing bridge
is an estimate for the actual coupled paths in (2) that controls the
row occupation integral, or an alternative stability argument that
does not need a uniform row bound. A norm-contraction estimate alone
cannot supply that bridge by the proposition above. A prescribed
radial path alone also cannot establish it.

No event `E_n` with `liminf_n P(E_n)>0` on which the canonical training
has positive limiting loss or a vanishing asymptotic exponential
exponent has been constructed in this round. Nor has a width-uniform
all-time exponential theorem for arbitrary labels been proved. The
new proved result concerns the logical sufficiency of the proposed
capture estimates, not the main learning claim.

## 5. All-time Gaussian protection does not follow from finite kinetic energy

Root continuation after the scoped route. The following auxiliary
construction isolates another missing implication; it is not an actual
training trajectory.

For the exact network with orthogonal unit inputs, the constant block
mobilities give the dissipation identity

\[
 -\dot{\mathcal L}
 =\frac{\|\dot A\|_F^2}{n}+\|\dot W\|_F^2
       +\frac{\|\dot w\|_2^2}{n}.
\]

If the first activation has derivative bounded by \(M\), the chain rule
therefore yields

\[
 \int_0^\infty\frac{\|\dot U(t)\|_F^2}{n}\,dt
 \le M^2\mathcal L(0).
\tag{22}
\]

This is a kinetic-energy bound, not a bound on path length or the number
of statistically distinct directions visited by the features.

Here is a bounded-coordinate counterexample to the latter inference.
Take widths \(n=2^k\). The recursive matrices

\[
 H_1=(1),\qquad
 H_{2n}=\begin{pmatrix}H_n&H_n\\H_n&-H_n\end{pmatrix}
\]

have entries in \(\{-1,1\}\), first column \(\mathbf1\), and
\(H_n^\top H_n=nI_n\), as direct block multiplication verifies.
Write their other columns as \(h_1,\ldots,h_{n-1}\), and set

\[
 u_j=\tfrac12\mathbf1+\tfrac14h_j,\qquad 1\le j<n.
\]

Every feature coordinate lies in \([1/4,3/4]\).
Join successive \(u_j\)'s by a smooth convex interpolation, assigning
duration \(2^j\) to the transition from \(u_j\) to \(u_{j+1}\).
Use one fixed smooth increasing function \(\chi:[0,1]\to[0,1]\),
flat to all orders at both endpoints, with endpoint values zero and
one. Such a function is given by
\(\chi(s)=b(s)/(b(s)+b(1-s))\), where
\(b(s)=\exp(-1/s)\) for \(s>0\) and \(b(s)=0\) otherwise.
Let \(J=\int_0^1|\chi'(s)|^2\,ds<\infty\).
After the final visit, hold the curve fixed.

On transition \(j\), its normalized kinetic energy is exactly

\[
 \frac{J}{2^j}\frac{\|u_{j+1}-u_j\|_2^2}{n}
 =\frac{J}{8\,2^j}.
\]

Thus the whole curve is smooth, has coordinates in \([1/4,3/4]\),
has uniformly bounded normalized speed, and has total normalized
kinetic energy at most \(J/8\), independently of width. It nevertheless
visits \(n-1\) distinct Gaussian projection directions.
Multiplying all transition durations by a fixed constant makes this
energy smaller than any prescribed positive budget, without changing
the visited vectors.

Indeed, for a single independent canonical row \(v\sim N(0,I_n/n)\),
orthogonality gives independent standard normal random variables

\[
 G_0=v^\top\mathbf1,\qquad G_j=v^\top h_j,\quad 1\le j<n,
\]

and at the visit times

\[
 v^\top u_j=\tfrac12G_0+\tfrac14G_j.
\]

For any fixed \(\varepsilon>0\), condition on \(G_0\).
Among intervals of a fixed length, a centered interval has the largest
standard Gaussian probability: differentiating
\(\int_{a-r}^{a+r}\exp(-s^2/2)\,ds\) with respect to \(a\) proves this
directly. Consequently, writing
\(p_\varepsilon=\mathbb P\{|G|\le4\varepsilon\}<1\),

\[
 \mathbb P\left\{\sup_{t\ge0}|v^\top u(t)|\le\varepsilon\right\}
 \le p_\varepsilon^{\,n-1}.
\tag{23}
\]

In particular, among \(n\) independent canonical rows, the probability
that even one stays in this critical band for the entire curve is at
most \(n p_\varepsilon^{\,n-1}\), which tends to zero.

The coordinates can also be realized as bounded first-layer parameters
for the squared-tanh activation: put
\(A_{i1}(t)=\operatorname{artanh}\sqrt{u_i(t)}\), where here \(u_i(t)\)
denotes a coordinate of the interpolated vector. This inverse and its
derivative are bounded on \([1/4,3/4]\), so the corresponding normalized
parameter kinetic energy is bounded as well. If desired, prepend a
smooth unit-duration interpolation in parameter space from canonical
independent Gaussian first-layer coordinates. Its normalized energy is
bounded with probability tending to one, its initial velocity can be
zero, and it does not change the upper bound (23), which uses only the
later prescribed visits. The Gaussian middle rows remain independent
of this auxiliary first-layer path.

These curves do not satisfy the network gradient equations or its
entire collection of balance identities. They prove only that bounded
features, bounded parameters after an initial segment, zero initial
hidden velocity, and the available kinetic-energy bound do not
supply an all-time Gaussian near-critical subpopulation. The growing
time required to visit the directions is essential: this construction
does not contradict positive Gaussian small-ball probabilities on a
fixed finite time interval.

A proof using persistent rare correcting neurons must control the
actual feature path more strongly, or exploit additional coupled
gradient structure. Conversely, (23) is not a mechanism establishing
that the trained network follows such a path. Neither side of the
requested learning dichotomy is resolved by this construction.
