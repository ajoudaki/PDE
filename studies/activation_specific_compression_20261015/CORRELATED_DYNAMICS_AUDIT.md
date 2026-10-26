# Independent audit of the correlated-input dense fitting theorem

Reviewed file: `CORRELATED_DYNAMICS.md`, SHA256
`21c422f79e6b607f7c661de806178d0e09e3acae1fd67696aff1453b47b0ed41`.
The entire frozen file was read. This audit concerns its mathematical theorem,
not a compression theorem or promotion into the maintained sources. Scientific
inputs were the frozen file itself and the study's stated model; no other
study or review was used. The frozen file was not edited.

**Verdict: the stated dense fitting theorem passes this audit.** No missing
assumption, circular estimate, or incorrect quantitative step was found. The
conclusion applies to every fixed finite set of unit inputs without duplicate
or antipodal pairs, including linearly dependent input sets, and every fixed
label vector. Constants may be extremely small or large and depend on the
fixed data. The proof does not establish a useful width threshold uniformly
over input configurations or labels.

## Exact dynamics and energy bookkeeping

For loss \(\mathcal L=\|r\|_2^2/m\) and mobilities \((n,1,n)\), the three
equations (11) have the stated factors. Differentiating the observations gives
the full kernel (12), including the factor \(G_{ab}=v_a^\top v_b\) in the
first-layer contribution. Its quadratic form is the squared Frobenius norm
of \(\sum_a h_a\delta_a^{(1)}v_a^\top/\sqrt n\), so correlations cause no
loss of positive semidefiniteness. Formula (13) correctly implies (14).

The mobility norm (5) gives
\(\dot{\mathcal L}=-\|\dot\theta\|_{\rm mob}^2\). Writing
\(R=\|r\|_2\), \(ds/dt=R\), and \(h=r/R\), direct substitution gives

\[
\frac{dR}{ds}=-\gamma h^\top Kh,
\qquad
\|\theta_s\|_{\rm mob}^2=\gamma^2h^\top Kh
   =-\gamma R_s.
\]

This checks both factors in (16), hence the travel bounds (17). At any fixed
width, finite-time travel is bounded by
\(\sqrt{t\mathcal L(0)}\); equivalence of finite-dimensional norms and the
smooth real vector field rule out finite-time parameter blow-up. This global
existence argument precedes and does not require kernel coercivity.

## Input geometry and initialization

Condition (1) is exactly what the sign-spanning construction needs. When
\(m>1\), each \(v_a^\perp\cap v_b^\perp\) is a proper subspace of
\(v_a^\perp\). A finite union cannot exhaust that hyperplane. Perturbing a
point outside this union in the two directions \(\pm v_a\) changes only the
\(a\)-th sign. Thus the two sign vectors differ by \(2e_a\). After repeated
sign vectors are removed, each retained vector occurs at most \(m\) times
in the displayed sum over pairs, proving the exact lower bound \(2I_m/m\)
in (9). The case \(m=1\) is handled separately and correctly.

The positive definiteness of \(Q\) in (10) follows without any unproved
analytic nondegeneracy statement. A zero quadratic form forces the continuous
function \(h^\top u(z)\) to vanish everywhere under the full-support Gaussian
law. Sending \(z\) along each sign center then forces \(h=0\). In particular,
\(q_*\) is fixed before the later protection radius is chosen.

The entrywise concentration calculation (39) uses bounded products in
\([-1,1]\) and gives the displayed exponent. Conditional on \(U(0)\), the
rows of \(W(0)U(0)\) are independent Gaussians of covariance \(C=G_U(0)\).
Gaussian integration by parts yields
\(\mathbb E[\phi_2(Z)Z^\top]=D_CC\), and expanding
\(\mathbb E[(\phi_2(Z)-D_CZ)(\phi_2(Z)-D_CZ)^\top]\) proves (40).
The derivative lower bound and Jensen's inequality give
\(D_C\succeq[2\,2^{1/4}]^{-1}I_m\), hence the constant
\(c_H=q_*/(8\sqrt2)\).

The concentration argument for the second layer is valid uniformly in the
conditional covariance. Indeed,
\(|\phi_2(Z_a)\phi_2(Z_b)|\le(Z_a^2+Z_b^2)/2\), and the coordinate
variances are at most one. This verifies (41). The centered moment series
is bounded by \(16K_0^2t^2\) for \(|t|\le1/(4K_0)\); its Chernoff
optimization gives the conservative constants in (42). Equations (43) and
(44) and the protected-ball binomial bounds therefore yield the claimed
\(Ce^{-c_*n}\) total failure probability. The events need not be independent.

## Initial progress and the residual budget

The decomposition used in (21), together with the Lipschitz constants of both
activations and (17), gives the displayed \(D_0\sqrt s\) bound. The first
choice in (22) ensures \(K\succeq h_0I_m/4\) while \(s\le s_0\).
Consequently, if \(s_0\) is attained, \(R(s_0)\le R_0-\delta\), and
\(\|f(s)\|_2\ge R_0-R(s)\ge\delta\) for all later attained residual
times.

The comparison between an arbitrary backward vector \(\delta_a\) and a
possibly different nonzero output \(f_b\) is legitimate because
\(\phi_2'(z)>0\) on the real line. Weighted Cauchy--Schwarz and (19) give

\[
\frac1n\sum_i\frac{\phi_2(Z_{ib})^2}{\phi_2'(Z_{ia})^2}
\le4\left[\frac{\|z_b\|_2^2}{n}
      \left(1+\frac{\|z_a\|_2^2}{n}\right)\right]^{1/2}.
\]

This checks (24), then (25), for every sample \(a\). Combining it with
\(G_U\succeq\lambda I_m\) gives the logarithmic decrease (27). The
strict upper bound (28) is valid even if the endpoint of the residual-time
range is never attained: pass to the supremum through attained values. Its
right-hand side is strictly below \(\mathcal B(\lambda)\).

## Protected rows and absence of circularity

Before selecting a protection radius, the constants \(h_0,s_0,\delta,a_0\)
depend only on the fixed data. The forcing estimate (32) uses only (17),
\(\|W(0)\|_{\rm op}\le10\), and \(\phi_2'\le1\). In particular it
does not use a feature Gram lower bound.

For each protected row, the first-exit argument in (33)--(34) is valid in the
original Euclidean first-layer row coordinates. Until the row travels unit
distance, all its preactivations stay at least \(\alpha R_*/2\) from zero
with their prescribed signs. If it exits, its accumulated forcing is at least
\(1/g_*\). Thus the number of rows that have ever exited is bounded by
\(g_*^2\|b(t)\|_2^2\). Counting first exits makes later returns irrelevant.

The choice (35) permits at most \(pn/16\) escaped rows across all groups.
Each group initially has at least \(pn/2\) rows, so the more conservative
surviving count \(pn/4\) is valid. For \(n\ge8/p\),
\(\lfloor pn/4\rfloor\ge pn/8\). The rowwise outer-product error is at
most \(1/(mL)\); summing the \(L\) groups and applying (9) gives (36)
with exactly \(\lambda=p/(8m)\).

The apparently large residual budget does not obstruct the choice of radius.
The Gaussian-ball lower bound gives
\(\log B_*=O(e^{(R_*+1)^2/2})\), and the polynomial formula for \(J\)
gives the same order for \(\log[4J(B_*)/\sqrt p]\). Meanwhile
\(\log(1/g_*)=\exp((\alpha R_*/2)^4)-\log c\). For every fixed
\(\alpha>0\), the latter eventually dominates. This verifies the decisive
comparison (37)--(38), with no width-dependent protection radius.

The logical order closes: unconditional forcing bounds protect enough rows
up to \(S=B_*\); those rows imply the feature lower bound up to that budget;
the residual inequality prevents the budget from being reached. Therefore
both bounds hold for all physical time.

## Final conclusions and limits of the audit

The two alternatives \(S\le s_0\) and \(S\ge s_0\) give the positive
constant \(\kappa\) in (45), so the residual equation proves exponential
fitting. Integrating (16) over a suffix gives energy \(\gamma R(t)\), while
the remaining residual time is at most \(R(t)/(\gamma\kappa)\).
Cauchy--Schwarz yields the exact tail travel bound \(R(t)/\sqrt\kappa\)
in (7). Finite travel proves parameter convergence at every fixed width.
The normalized fourth-moment estimate (8) follows from
\(|\phi_2(z)|^4\le z^2\) and the integrated readout equation. The zero-label
case is stationary and is correctly treated without dividing by \(R_0\).

The theorem therefore supplies the dense hypotheses needed by a subsequent
compression argument. It does not supply a sub-\(\sqrt n\) coordinate bound
for the reused Gaussian transpose carrier, a quantitative general-input
analytic source radius, or a subquadratic compression count. None of these
additional conclusions should be inferred from this audit.
