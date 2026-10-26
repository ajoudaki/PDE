# An unconditional positive class at large width

The superflat-tail route is complete. It gives an all-time Gaussian-start
fitting theorem without a small-label condition, assumed bounded parameters,
or exactly frozen neurons. It does not resolve the original tanh/tanh
question. The full proof is in
[SUPERFLAT_POSITIVE_ROUTE.md](SUPERFLAT_POSITIVE_ROUTE.md), with the complete
same-study check in
[SUPERFLAT_POSITIVE_AUDIT.md](SUPERFLAT_POSITIVE_AUDIT.md).
These are internally checked research results, not promoted book material.

## Headline theorem

Fix any finite number \(m\ge2\) of unit inputs
\(x_1,\ldots,x_m\in\mathbb R^d\), no two parallel or antiparallel, and any
fixed labels \(y\in\mathbb R^m\). In particular this includes every admissible
three-input configuration, whether its span has dimension two or three.
Input rank \(m\) is not required.

Use the two-hidden-layer network

\[
U=\phi_1(AX),\qquad H=\phi_2(WU),\qquad
f=H^\top w/n,\qquad
\mathcal L_n(t)=\|f(t)-y\|_2^2/m,\qquad X=[x_1,\ldots,x_m].
\]

Here \(A\) has size \(n\times d\), \(W\) has size \(n\times n\), and
\(w\in\mathbb R^n\). The two Gaussian matrices are independent, with
entry variances \(1\) and \(1/n\), respectively; \(w(0)=0\) exactly.
All three blocks train with the canonical mobilities \((n,1,n)\).
Unit inputs absorb the original sphere normalization \(x/\sqrt d\).

For the activation class below, there are positive constants \(C,c\),
depending on the fixed inputs, labels and activations but not on \(n,t\),
such that

\[
\mathbb P\!\left\{
 \mathcal L_n(t)\le C\mathcal L_n(0)e^{-ct}
 \text{ for every }t\ge0
\right\}\ge1-Ce^{-cn}.
\]

On this event the entire parameter path has finite length in the metric

\[
\|dA\|_F^2/n+\|dW\|_F^2+\|dw\|_2^2/n,
\]

bounded independently of width. At each finite width the parameters converge
to a finite, exactly fitting endpoint. Consequently

\[
\lim_{n\to\infty}\mathbb P\!\left\{
 \lim_{t\to\infty}\mathcal L_n(t)=0
\right\}=1.
\]

The time limit is taken first. The labels may have arbitrary signs and
arbitrary fixed magnitudes. The probability event can depend on the chosen
label vector; this does not assert one finite-width event covering all
unbounded label vectors simultaneously. Zero labels are already fitted.
The constants can be extremely poor, so this is not a practical-width claim.
Nor does it assert a decay rate growing with width: the rate stays positive
independently of width, while the exceptional probability decreases.

## The activation class

The first activation is any odd smooth function with positive derivative
everywhere, limits \(\pm1\), bounded derivative, and sufficiently rapidly
flattening tails.
Precisely, set

\[
\delta_R=\sup_{|z|\ge R}\phi_1'(z).
\]

The required tail condition is

\[
\frac{\log\log(1/\delta_R)}{R^2}\longrightarrow\infty.
\]

The second activation is any odd smooth function with positive, even
derivative, nonincreasing on the positive half-line, and with a fixed
finite constant \(C_{\phi_2}\) such that

\[
\frac{\phi_2(R)}{\phi_2'(R)}
\le C_{\phi_2}(1+R)\qquad(R\ge0).
\]

These hypotheses describe a class, not a single designed pair. Both
activations are at most linearly growing. One explicit fixed example is

\[
\phi_1(z)=
\frac{\displaystyle\int_0^z e^{-e^{u^4}}\,du}
     {\displaystyle\int_0^\infty e^{-e^{u^4}}\,du},
\qquad
\phi_2(z)=\frac{z}{(1+z^2)^{1/4}}.
\]

Both are nonlinear and have positive derivatives at every finite real
argument. In particular, no exact plateau or imposed feature freezing is
used. Positive derivatives alone are not a claim that every individual
neuron has nonzero velocity at every time.

## Why Gaussian diversity survives

The proof supplies the missing all-time bridge rather than merely observing
initial full rank.

1. Adjacent input sign cells differ in one coordinate. Their sign vectors
   therefore span all of sample space, including when the inputs themselves
   are linearly dependent.
2. Gaussian initialization supplies a positive fraction of rows in finitely
   many distant cells. At a fixed protection radius \(R\), their probabilities
   are bounded below by a constant times \(e^{-C R^2}\).
3. If enough such rows remain, the first-feature Gram has a positive gap.
   The true middle-layer tangent kernel and the already achieved initial
   loss improvement then bound the total parameter path length. This
   calculation includes both trained hidden layers and does not assume
   that the upper derivatives have a positive uniform floor.
4. In the analysis only, record each selected row up to its first exit
   from the protected region; training itself is never stopped or changed.
   The actual gradient equations bound their combined stopped displacement
   by \(\delta_R\) times a finite training integral. The possible integral
   grows too slowly to overcome the assumed tail flatness.
5. Choosing \(R\) after the fixed labels but before taking width large makes
   a first loss of the protective Gram impossible. The gap persists for
   all time, closing the finite-length and exponential-fitting estimates.

Individual selected rows may leave; the argument preserves enough mass,
not every row. It does not assume that trained rows remain independent
Gaussians.

## Real-analytic pairs locally approaching tanh/tanh

There is a useful additional corollary. For any fixed \(\varepsilon>0\), define

\[
\begin{aligned}
\phi_{1,\varepsilon}(z)
&=
\frac{\displaystyle\int_0^z
 \operatorname{sech}^2u\,e^{-\varepsilon e^{u^4}}\,du}
 {\displaystyle\int_0^\infty
 \operatorname{sech}^2u\,e^{-\varepsilon e^{u^4}}\,du},\\
\phi_{2,\varepsilon}(z)
&=\tanh z+\varepsilon\frac{z}{(1+z^2)^{1/4}}.
\end{aligned}
\]

Every fixed member satisfies the theorem, for all the stated datasets and
arbitrary fixed labels. These activations are real analytic and strictly
increasing. For every fixed finite \(M\) and derivative order \(k\),
both converge to tanh in \(C^k([-M,M])\) as \(\varepsilon\downarrow0\).

Here are the assumption checks, also reconstructed in the audit. The first
derivative is the normalized positive integrand, and its tail supremum is
its value at \(R\). Its logarithmic tail condition follows from the term
\(\varepsilon e^{R^4}\). Dominated convergence gives convergence of the
normalizing integral to \(1\); differentiation on compact intervals gives
the stated convergence for every finite \(k\).

For \(p(z)=z/(1+z^2)^{1/4}\), one has
\(p'(R)\ge\tfrac12(1+R^2)^{-1/4}\) and
\(p(R)/p'(R)\le2R\). Its derivative is even and positive, and its second
derivative is negative for positive arguments. The same properties hold
for \(\phi_{2,\varepsilon}\). Moreover,

\[
\frac{\phi_{2,\varepsilon}(R)}
     {\phi_{2,\varepsilon}'(R)}
\le\frac1{\varepsilon p'(R)}+\frac{p(R)}{p'(R)}
\le2(1+\varepsilon^{-1})(1+R).
\]

Thus the complete theorem applies, rather than only a finite-time
perturbation estimate.

There is no uniformity in \(\varepsilon\). Passing to
\(\varepsilon=0\), or to infinite training time simultaneously with that
limit, is not justified. This corollary is not the tanh/tanh theorem.

## Exact boundary of this resolution

The current superflat-tail path is resolved. The unconditional theorem
containing tanh/tanh itself, or a negative example whose failure probability
stays positive with width, is still unresolved.

The new class belongs to the permitted smooth, at-most-linear setting.
Its first activation need not satisfy the original uniform complex-strip
bounds. The explicit example above is entire but its derivative is unbounded
in every horizontal complex strip: at
\(z_R=(\log R+i\pi)^{1/4}\), its imaginary part tends to zero while the
derivative magnitude grows as a positive constant times \(e^R\).
For the locally tanh-like first activation, the corresponding magnitude is
the normalization constant times
\(|\operatorname{sech}^2z_R|e^{\varepsilon R}\), which also diverges.
Thus neither real analyticity nor local approximation to tanh is being
substituted for the original bounded-strip hypothesis.

No compression theorem is altered or inferred from this fitting result.
There were no new network simulations, no maintained-book edits, and no
commit in this continuation.

## Check record

The root read and reconstructed the complete source proof and both relevant
same-study audits. The superflat audit checked the frozen source hash
\(\texttt{7f6bcf1026dc06031f2e6bff6b347aaa40d37b83973b372513214c5c18567972}\).
The source's subsequent status-only wording changes are recorded there.
The locally tanh-like corollary was derived by the checker and reconstructed
here by the root. These checks are not promotion approval.

The related exact-plateau extension, including an asinh upper activation,
is retained in [PROTECTED_MASS_EXTENSION.md](PROTECTED_MASS_EXTENSION.md)
and [PROTECTED_MASS_INEQUALITY_AUDIT.md](PROTECTED_MASS_INEQUALITY_AUDIT.md).
It is a separate valid extension; its general asinh case does not claim
the width-independent rate proved above.
