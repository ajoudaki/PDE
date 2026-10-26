# Independent audit of correlated first-layer row confinement

Reviewed file: `CORRELATED_ROW_GEOMETRY.md`, SHA256
`95c3b23336c700da0772c7f463ab1a5e85a2d7b301f8238848c9019cdee0653a`.
The entire frozen file was read. The only additional scientific input was the
same-study dense theorem `CORRELATED_DYNAMICS.md`, SHA256
`21c422f79e6b607f7c661de806178d0e09e3acae1fd67696aff1453b47b0ed41`,
which was separately checked in full. No other study or review was used.
Neither frozen input was edited.

**Verdict: the deterministic confinement theorem and its dense-network
corollary pass this audit.** No missing hypothesis or invalid step was found.
The argument accommodates correlated, dependent, repeated, and antipodal
directions. The application to arbitrary-label fitting additionally uses the
nonduplicate, nonantipodal hypotheses of the dense fitting theorem.

## The slab lemma

For every nonempty sublist \(I\), its directions span \(L_I\). Hence
\(z\mapsto\max_{i\in I}|v_i^\top z|\) is strictly positive on the unit
sphere of \(L_I\), even if the list is linearly dependent. Compactness proves
the finite projection constant \(D_I\) in (6). There are finitely many
sublists, so the maximum \(D\) in (9) is finite.

The induction uses a norm bound for each proper sublist, and correctly turns
it into a displacement bound. If a trajectory starts at \(x_*\) with one
projection above \(Q^mR\), at most \(m-1\) projection magnitudes lie in the
\(m\) displayed geometric bins. One bin \((Q^jR,Q^{j+1}R]\) is empty.
The sublist with magnitudes at most \(Q^jR\) is proper; every excluded
magnitude is strictly larger than \(Q^{j+1}R\). The half-open endpoints are
consistent with this strict inequality.

Before any excluded projection first reaches its active slab, its coefficient
vanishes almost everywhere by (7). The component in \(L_I^\perp\) is
constant. For \(i\in I\), \(v_i^\top P_Ix=v_i^\top x\), so the projected
trajectory satisfies the induction hypothesis with the same threshold.
Consequently,

\[
\|x(t)-x_*\|_2
\le2\|P_Ix_*\|_2+C_IR
\le (2D+C_<)Q^jR=AQ^jR.
\]

The same bound holds at a proposed first hitting time by continuity. Every
excluded projection would instead remain strictly larger than
\((Q-A)Q^jR=2Q^jR\ge2R\), a contradiction. The empty sublist gives zero
displacement and is covered separately. Thus the trapping statement applies
for every subsequent time, regardless of how many switches occur among the
remaining directions.

If the starting point has no projection above \(Q^mR\), then up to the first
projection magnitude \((Q^m+1)R\), the projection bound controls the full
moving component by \(D(Q^m+1)R\). The orthogonal component remains its
initial value. At that first threshold, the already-proved strict trapping
case applies. This proves the explicit constant (10). A threshold that is
never reached needs no further case. The proof works on each finite interval;
it therefore also controls the supremum over infinite time.

Local integrability of the coefficients and absolute continuity are sufficient
throughout. The proof neither replaces the trajectory by sequential
projections nor presupposes finite control variation uniformly in time.

## Superflat leakage and the control-budget bound

The derivative \(g(z)=c e^{-e^{z^4}}\) is positive, even, and nonincreasing
as a function of \(|z|\). In (17), the integrated velocity outside the active
slabs therefore has total variation at most
\(\varepsilon=g(R)U\); in particular \(\|h(t)\|_2\le\varepsilon\).
For \(z=a-h\), every nonzero active coefficient has

\[
|v_b^\top z|\le |v_b^\top a|+\|h\|_2\le R+\varepsilon.
\]

Thus the new trajectory satisfies exactly the slab lemma's condition at
threshold \(R+\varepsilon\), even though its coefficient was originally
selected using \(a\). This verifies the reduction and all terms in (3).
The integral defining \(h\) and the active coefficients are well-defined
under the assumed finite \(L^1\) control budget, since \(g\le c/e\).

For \(\rho(U)=[\log\log(e^e+cU)]^{1/4}\), direct substitution gives
\(g(\rho(U))U=cU/(e^e+cU)\le1\). Its domain is valid also at \(U=0\).
Equation (5) therefore follows without an implicit large-budget assumption.
The note correctly claims bounded positions, not a comparable bound on the
total length of arbitrary controlled trajectories.

## Dense-network application and probability

The first-layer equation (20) has the form required by the deterministic
theorem with controls \(u_a=-\gamma r_a k_{ja}\). Equation (32) of the
frozen dense theorem supplies the normalized \(\ell^2\) bound on their
integrated magnitudes up to each finite time. Monotone convergence of the
nonnegative integrals, or passage through increasing finite times at fixed
width, gives (21) with \(S_\infty<S_*\). Therefore
\(U_j\le\sqrt n J(S_*)\) for every row, and substitution gives (22).

The Gaussian coordinate union bound (23) is valid with its stated constants.
For fixed \(d\) and \(q>0\), choosing \(\eta=n^{-q}\) bounds the maximum
initialized row norm by \(O(\sqrt{\log n})\), whereas the additional
confinement term is only \(O((\log\log n)^{1/4})\). A union bound with the
dense fitting event proves (24) at the stated probability. No independence
between the two good events is required. Since
\(|B_{j:}v|\le\|B_{j:}\|_2\) for each unit vector \(v\), the same event
controls every unit query direction simultaneously.

The distinction between polynomial failure at the Gaussian maximum threshold
and exponential failure for dense fitting is accurate. The zero-label case
is stationary and is explicitly covered.

This result removes the real first-layer maximum as an obstruction to the
correlated Taylor route. It supplies no estimate stronger than normalized
\(\ell^2\) control of the backward carriers themselves, and it does not
bound sensitivity to perturbations of the controls. Those are separate
compression questions.
