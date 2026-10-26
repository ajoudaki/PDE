# The updated numerical-stability requirement

The user added a substantive requirement on 2026-10-16: a successful
initializer must use sensible precision, such as logarithmic in width, and
must not be an exact-arithmetic construction that cannot realistically run.
The exact-real theorem in RESULT.md does **not** settle this requirement.
This note supersedes any interpretation of that theorem as a practical
initializer. It does not alter the theorem's restricted mathematical claim.

## 1. The existing estimator has an actual conditioning problem

Use the current candidate's local notation: `N` is the highest recovered
order, `h` the common Euler step, and `R_0` the time-radius used to normalize
the origin jet. The estimated normalized coefficient is

\[
\frac{R_0^N}{N!h^N}
 \sum_{i=0}^N(-1)^{N-i}{N\choose i}g_i.
\]

For scalar observations whose individual absolute errors are at most `u`,
its worst-case error is exactly

\[
u\frac{(2R_0/h)^N}{N!}.
\tag{1}
\]

The upper bound is the triangle inequality; equality is attained by choosing
error signs to match the binomial weights. Thus this is not merely a loose
upper estimate of a benign calculation. If the physical window satisfies
`Nh<=1/n`, then `N!<=N^N` gives amplification at least `(2nR_0)^N`.
At fixed positive problem parameters the paper's capped initial radius
satisfies `R_0` comparable to `1/sqrt(log(en))`. Therefore its logarithmic
amplification is at least a fixed positive multiple of `N log n` eventually.

The candidate has `N>=c log n`, and in fact uses a larger sufficient order
of the form `16^J O(log n+J)`. Even constant coefficient accuracy already
requires at least order `(log n)^2` accuracy bits in this observation-error
model. Its specified tiny jet tolerance requires more. Smaller `h` worsens
this conditioning. The two fresh independent audits both verified this
calculation in addition to the exact-real positive theorem.

This is a limitation of this finite-difference estimator under bounded
observation errors. It is **not** a lower bound for every initializer that
also knows the initialized weights and training vector field. Structured,
correlated-error arithmetic is not ruled out by (1).

## 2. Why changing the polynomial basis is insufficient

There is also an information issue for generic local-observation recovery,
independent of using Taylor, Chebyshev, or Legendre coordinates. Here is a
simple exact example which even flattens at infinity.

For a fixed positive integer `k`, define

\[
g(t)=\left(\frac{1-e^{-t}}{1+e}\right)^k.
\]

It is entire and has modulus at most one on `Re(t)>=-1`. It converges to
`(1+e)^{-k}` as real time tends to infinity, with exponentially decaying
derivative. On the real interval `[0,1/n]`, its modulus is at most `n^{-k}`,
whereas at time one its value is the positive width-independent constant
`[(1-e^{-1})/(1+e)]^k`.

Suppose a reconstruction has only source observations in that short interval,
with adversarial absolute errors bounded by `n^{-c}`, where `c` is fixed.
Take any integer `k>c`. Both the zero source and this source admit the
identical all-zero observation transcript. No such reconstruction can
approximate both to vanishing error at time one, regardless of how many
local samples it takes or which basis it uses.

This is a **generic analytic-function observation-model obstruction**, not a
counterexample in the neural family. It does not include the network's
known parameter arrays and equations as additional information. Its role
is to identify the needed new ingredient: a positive stable initializer
must exploit those equations beyond generic analytic extrapolation, or use
a materially different observation window/information source. Regularity
and eventual flattening alone do not supply the desired stability theorem.

## 3. Which alternatives remain genuinely open

Normalized automatic differentiation or polynomial arithmetic avoids (1),
but does not by itself close the new target: the present recentering proof
requires origin accuracy exponentially small in the temporary order `N`.
Removing the differencing factor is not a proof that continuation is stable.

A local source-span method might avoid accurate coefficient recovery, but it
must prove that its computed span captures the later forward and backward
sources, not just the directions visible in the short prefix. No such
certificate has yet been established under the original general scope.

The current paper also proves selection and implicit Gaussian execution in
exact real arithmetic. An end-to-end numerically stable implementation needs
a perturbation-safe treatment of basis/rank decisions and selected metrics,
in addition to accurate source construction. Approximate activation bit-oracle
costs must also be specified for a concrete implementation; analyticity alone
does not supply a uniform algorithm for arbitrary abstract activations.

The accepted partial result remains a vanishing-window **exact-real**
initializer. A genuinely practical, modest-precision local initializer with
the unchanged cubic-logarithmic guarantee remains unproved. No paper or book
change is authorized by this partial result.
