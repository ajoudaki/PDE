# Audit of the independent-initialization comparison

Verdict: **PASS.** The stated probability, deterministic positive witness
time, denominator scale, and vanishing relative-error ratio follow from the
argument. No substantive mathematical gap was found.

The complete frozen input was INDEPENDENT_RUN_COMPARISON.md, SHA256
576539294f2b56e887ad8a340ed0f0ec9e20e928b47596d1c0412899c2053ad2.
Its three same-study dependencies were already read completely in the scoped
dynamics and Taylor audits. The reviewed Taylor construction also has a
separately checked terminal linear-correction replacement; either terminal
construction gives the accuracy used here. No other study, experiment,
central limit theorem, or external source was used. Required proof and
canonical-notation instructions were applied.

This is a same-study mathematical audit, not promotion approval. The reviewer
authored the dense fitting dependency and previously audited the transformed
coordinates and Taylor extension; those roles do not alter the conditioning
or algebra checked below.

## Conditional Gaussian projection density

Fix \(a\) with \(y_a\ne0\). For a covariance
\(c_-I\preceq C\preceq c_+I\), the conditional coordinate
\(Z_a\mid Z_{-a}\) has variance
\[
\sigma^2=((C^{-1})_{aa})^{-1}\in[c_-,c_+].
\]
Its conditional mean \(\mu\) is a centered Gaussian linear function of
\(Z_{-a}\), with
\(\mathbb E\mu^2=C_{aa}-\sigma^2\le c_+\). The empty conditioning convention
when \(m=1\) is correct.

The outer activation is strictly increasing and onto, and
\[
\frac1{\phi_2'(z)}
\le2(1+z^2)^{1/4}\le2(1+|z|^{1/2}).
\]
The absolute Jacobian includes \(1/|y_a|\), as required for either sign of
the nonzero label. Replacing the conditional Gaussian prefactor by
\((2\pi c_-)^{-1/2}\) and its exponent denominator by \(c_+\) gives a valid
upper density bound.

The split \(|z|^{1/2}\le|\mu|^{1/2}+|z-\mu|^{1/2}\) and the maximum
\[
\sup_{u\ge0}u^{1/2}e^{-u^2/(2c_+)}
=(c_+/2)^{1/4}e^{-1/4}
\]
are correct. Averaging the resulting conditional densities by Tonelli is
legitimate. The inequality
\(\mathbb E|\mu|^{1/2}\le(\mathbb E\mu^2)^{1/4}\) controls the realized
conditioning mean without truncating it. Thus the explicit \(L_y\) in
equation (9) is a uniform density bound for the scalar row projection.

Squaring a variable with that density gives
\(p_V(v)\le L_y/\sqrt v\) for \(v>0\), and no atom at zero. Two independent
copies have convolution density at most
\[
L_y^2\int_0^s[v(s-v)]^{-1/2}\,dv=\pi L_y^2.
\]
Further convolution cannot increase the essential supremum. This proves the
claimed sum-density bound for every \(n\ge2\), without a central limit
argument or a variance lower bound for the squared projection.

## Covariance event, slope normalization, and conditioning order

Orthogonality gives independent standard Gaussian first-layer training
coordinates. Each entry of \(U(0)^\top U(0)/n\) is an average of independent
variables bounded in absolute value by one, with the stated expectation.
Chebyshev at tolerance \(q_0/(2m)\), unioned over \(m^2\) entries, gives
exactly \(4m^4/(nq_0^2)\). The resulting entrywise error bounds operator
error by \(q_0/2\), yielding the covariance interval used in the density
lemma.

Conditional on the first-layer initialization, middle-matrix rows are
independent Gaussian vectors with covariance \(C_n\). At zero readout,
the first and middle velocities vanish and
\[
\dot w(0)=\frac2m H(0)y,\qquad
y^\top\dot f(0)=\frac2{mn}\sum_i(y^\top H_{i:}(0))^2.
\]
The density scaling factor is therefore \(mn/2\). An interval of length
\(2\varepsilon\) gives the small-ball bound
\(m\pi L_y^2n\varepsilon\), with no missing factor of two.

Conditioning on the first run's first-layer initialization and the complete
independent second initialization leaves the first run's middle rows
independent. This is the correct conditioning order. The fitting event
depends on those rows and is deliberately not included in this conditioning;
its failure probability is added afterward. Choosing
\(\varepsilon=n^{-2}\) proves the \(O(n^{-1})\) failure estimate in (16).

## From initial slope to the norm denominator

On each dense good event, the transformed-coordinate proof gives a
complex-time disk of radius \(r_n=c_*n^{-1/2}\) around zero. Its scalar output
bound is width independent: the output is a normalized pairing of two
bounded-RMS vectors,
\[
|w^\top H_a|/n\le
(\|w\|_2/\sqrt n)(\|H_a\|_2/\sqrt n).
\]
This remains valid for complex vectors with the absolute-value
Cauchy--Schwarz inequality. The \(C\sqrt n\) coordinate source bound is not
incorrectly used as the scalar output bound.

For real \(0\le t\le r_n/4\), the circle of radius \(r_n/2\) about \(t\)
lies inside the analytic disk. Cauchy's formula yields
\[
|f_a''(t)|\le2!F_*/(r_n/2)^2=8F_*/r_n^2=O(n).
\]
The same constants apply to both runs on their good events. Projection
against the fixed \(y\) only changes the constant.

At the deterministic time \(t_n=n^{-4}\), the slope gap \(>n^{-2}\)
produces a linear term \(>n^{-6}\), whereas the integral Taylor remainder
is at most \(C_y n t_n^2/2=O(n^{-7})\). For all sufficiently large widths,
\[
|y^\top(f_n(t_n)-\widetilde f_n(t_n))|\ge n^{-6}/2.
\]
Dividing by \(\|y\|_1>0\) gives the stated training-panel maximum lower
bound, hence the same lower bound on every larger declared finite panel.
The witness is at positive time and makes no endpoint fluctuation claim.

The two dense fitting events fail with exponentially small probability.
Unioning those failures with (16) preserves an \(O(n^{-1})\) failure bound.
On this intersection the complete trajectories, fitted limits, and finite
panel norm are well-defined. No independence of the fitting events from the
slope event is required.

## Approximation scale and ratio

Increasing the fixed Taylor accuracy exponent changes its switching horizon
only by a constant multiple of \(\log(en)\). Choosing the source tolerance
with
\[
\eta e^{C(T+1+n^{1/4})}\le n^{-D}
\]
still gives \(\log(1/\eta)=O(n^{1/4}+\log(en))\).
Consequently every fixed inverse-polynomial target, including \(n^{-8}\),
has the same source-rank and retained-state powers. The model remains
compiled from the first initialization and fixed data only.

The passive Gaussian maximum event has failure
\(2(m+p)n e^{-3\log(en)}=O(n^{-2})\), which is smaller than the slope
failure probability. All required events can therefore be intersected
without changing the \(O(n^{-1})\) bound. On the intersection,
\[
\frac{\|F_n-f_n\|_{\mathcal X}}
{\|f_n-\widetilde f_n\|_{\mathcal X}}
\le\frac{n^{-8}}{n^{-6}/(2\|y\|_1)}
=2\|y\|_1n^{-2}.
\]
This proves convergence of the ratio to zero in probability. Existence,
fitted-limit, and zero-denominator failures are correctly counted outside
the claimed success event.

The fixed nonzero-label assumption is necessary: zero labels give two
identically zero predictors and an undefined ratio. Constants and eventual
width thresholds may depend on the fixed labels, sample count, and panel.
No optimal fluctuation rate, width-dependent-label uniformity, whole-sphere
claim, finite-bit guarantee, or original-paper storage exponent is implied.
No mathematical revision is required.
