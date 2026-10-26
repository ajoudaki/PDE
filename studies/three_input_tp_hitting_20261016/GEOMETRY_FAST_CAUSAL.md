# Direct causal geometry, Stein reduction, and a tail-aware integration gate

This is scoped theoretical analysis, not a numerical trajectory or a validation
of 50–100 Euler steps. Scientific inputs are the complete supplied `Pasted
text.txt` and, after explicit scope extension, `CIRCLE_REPAIR_RESULT.md`.
The latter already implements causal path integration and exact averaging of
every newest Gaussian block; its sixth-update validation fails. Those operations
are therefore a baseline, not the additional proposal below.

The useful additional exact reduction is that **every contracted formal-source
derivative can be replaced by an ordinary Gaussian-coordinate inner product**.
An orthonormal basis of the corresponding producer fields handles singular
covariances without a covariance inverse. It removes the entire history of
formal sensitivities, reducing direct integration arithmetic from cubic to
quadratic in the number of steps. It does not itself solve old-source tails.

## 1. Target and notation

There are (m=3) unit-circle inputs, (C_{ab}=x_a^\top x_b), labels (y_a),
and activation \(\phi(z)=z^2/\sqrt3\). Put \(\tau=2h/3\). The target is the
population limit of simultaneous raw Euler updates with zero initial readout,
not a continuous-time flow or a modified optimizer. All residuals are
\(r_{a,t}=f_{a,t}-y_a\); the backward fields do not include residual factors.
Write \(\mathbb E_1,\mathbb E_2\) for lower- and upper-population expectation.
The relevant fields satisfy

\[
\begin{aligned}
w_{t+1}&=w_t-\tau\sum_b r_{b,t}H_b^{(2),t},\\
Z_a^{(1),t+1}&=Z_a^{(1),t}
 -\tau\sum_b C_{ab}r_{b,t}\Delta_b^{(1),t},\\
H_a^{(\ell),t}&=(Z_a^{(\ell),t})^2/\sqrt3,\\
\Delta_a^{(2),t}&=2w_tZ_a^{(2),t}/\sqrt3,\\
\Delta_a^{(1),t}&=2Z_a^{(1),t}B_{a,t}/\sqrt3,\\
f_{a,t}&=\mathbb E_2[w_tH_a^{(2),t}].
\end{aligned}
\]

The initial lower field is \(X\sim N(0,C)\); the upper initialization has
covariance \(S_{ab}=(1+2C_{ab}^2)/3\). Circle inputs allow a two-dimensional
Gaussian representation of \(X\). The precise initial formulas are those of
the supplied construction.

The requested output comprises both complete historical Gram matrices of
the supplied lists \(\mathcal F_1,\mathcal F_2\), including means, and the
predictions. One possible explicit accuracy target at horizon \(T\) is

\[
\max_{\ell,i,j}
\frac{|\widehat{\mathcal G}_{\ell,ij}-\mathcal G_{\ell,ij}|}
 {\sqrt{(1+\mathcal G_{\ell,ii})(1+\mathcal G_{\ell,jj})}}
\le\varepsilon,
\qquad
\max_{a,t\le T}\frac{|\widehat f_{a,t}-f_{a,t}|}{1+|y_a|}
\le\varepsilon.
\]

This target is stronger than checking prediction or loss alone. No moment
expansion is required to evaluate these quantities by integration.

## 2. Exact elimination of contracted source derivatives

Consider any finite producer list \(U_1,\ldots,U_q\) in one population and
its centered Gaussian source list \(g_1,\ldots,g_q\) in the other, with
\(\mathbb E[g_i g_j]=\mathbb E[U_iU_j]\). Producer inner products are
**uncentered**; the producer fields need not have zero mean.

Choose an orthonormal basis \(e_1,\ldots,e_r\) of their span in \(L^2\),
write \(U_i=\sum_k R_{ik}e_k\), and realize
\(g_i=\sum_kR_{ik}\xi_k\) with independent standard Gaussian coordinates
\(\xi_1,\ldots,\xi_r\). For a polynomial \(F(g)\), define its formal
derivatives before identifying any coincident sources. Gaussian integration
by parts in the independent coordinates gives

\[
\mathbb E[\xi_k F(R\xi)]
=\mathbb E[\partial_{\xi_k}F(R\xi)]
=\sum_iR_{ik}\mathbb E[\partial_{g_i}F(g)].
\]

The boundary term vanishes because a polynomial times the Gaussian density
tends to zero at infinity; integration over the other coordinates is justified
by their finite polynomial moments. Multiplying by \(e_k\) and summing proves

\[
\sum_iU_i\mathbb E[\partial_{g_i}F]
=\sum_{k=1}^r e_k\mathbb E[\xi_kF].
\]

The identity is valid for singular source covariance. A formal derivative
component in \(\ker R^\top\) multiplies a zero producer combination, so it
does not affect the field on the left. The construction recovers every physical
field and its geometry; it does not claim to identify unobservable individual
formal derivative coefficients in that nullspace.

At step \(t\), let \(e_k^\Delta\) be an orthonormal basis of the upper
producer fields \(\{\Delta_b^{(2),s}:1\le s<t\}\), and let
\(\xi_k^T\) be their lower Gaussian source coordinates. Let \(e_k^H\)
be an orthonormal basis of the lower producers
\(\{H_b^{(1),s}:0\le s\le t\}\), with upper Gaussian coordinates
\(\xi_k^G\). The exact reconstruction becomes

\[
\begin{aligned}
Z_a^{(2),t}
={}&G_{a,t}
+\sum_k e_k^\Delta\,\mathbb E_1[\xi_k^T H_a^{(1),t}]\\
&-\tau\sum_{s=1}^{t-1}\sum_b r_{b,s}\Delta_b^{(2),s}
   \mathbb E_1[H_b^{(1),s}H_a^{(1),t}],\\
B_{a,t}
={}&T_{a,t}
+\sum_k e_k^H\,\mathbb E_2[\xi_k^G\Delta_a^{(2),t}]\\
&-\tau\sum_{s=1}^{t-1}\sum_b r_{b,s}H_b^{(1),s}
   \mathbb E_2[\Delta_b^{(2),s}\Delta_a^{(2),t}].
\end{aligned}
\]

The two sums with \(\xi\) retain the full Gaussian-reuse corrections.
Both trained-matrix sums also remain. Removing either changes the dynamics.
The current upper producer list is enlarged after computing
\(\Delta^{(2),t}\), before constructing \(T_t\) and \(B_t\).

The derivation holds every previously computed residual, covariance, and scalar
coefficient fixed. Differentiating the numerical sampler, covariance factor, or
residual estimates would compute a different derivative. No such differentiation
appears in the final inner-product formulas.

## 3. Online direct integration and its true costs

An exact online orthogonalization of a new producer block \(U\in\mathbb R^m\)
against an existing basis \(e\in\mathbb R^r\) uses

\[
A=\mathbb E[eU^\top],\qquad V=U-A^\top e,\qquad
Q=\mathbb E[VV^\top].
\]

Factor \(Q=LL^\top\) on its range and append the orthonormal residual fields
\(L^\dagger V\). The matching new Gaussian source is
\(A^\top\xi+L\eta\), with \(\eta\) an independent standard Gaussian block
of the retained exact rank. This makes the extended covariance positive
semidefinite and preserves its old block. Zero residual directions add no new
source. In finite arithmetic, weighted producer QR/SVD implements this update;
reorthogonalization and residual checks are necessary near dependent directions.
Discarding a nonzero residual because it is small is an approximation whose
effect must be included in the error budget.

One causal step now consists of the Euler updates, lower-producer
orthogonalization, the upper-source construction, the two upper reconstruction
sums, upper-producer orthogonalization, and the lower reconstruction sums. All
remaining operations are ordinary scalar products, squares, products, and
Gaussian sampling or quadrature. All historical fields are retained.

For \(N\) direct integration records per population and \(T\) steps, with
\(m\) displayed to expose the dependence:

| Operation | Total arithmetic through \(T\) |
|---|---:|
| Euler local field updates | \(O(Nm^2T)\) |
| All learned-memory and Stein reconstruction sums | \(O(Nm^2T^2)\) |
| Incremental weighted producer QR and source evaluation | \(O(Nm^2T^2)\) |
| Every new–old and new–new historical Gram entry | \(O(Nm^2T^2)\) |
| Small new-block factorizations | \(O(m^3T)\) |

Record storage is \(O(NmT)\); deterministic coefficients, source factors,
and the requested complete Gram matrices occupy \(O(m^2T^2)\). The output
itself has quadratic size. Dense covariance refactorization would add
\(O(m^3T^3)\) work and is unnecessary when producer QR is used.

For comparison, retaining every formal sensitivity requires
\(O(Nm^2T^2)\) record storage and \(O(Nm^3T^3)\) arithmetic: each new
history sum acts on a gradient of length \(O(mt)\). Reverse differentiation
of every new output has the same cubic total scaling in a straightforward
implementation. The Stein representation removes that additional history
factor. These counts do not include a number of quadrature records growing
with degree, accuracy, or rare-event difficulty.

This is a population integral computation. Records contain Gaussian path
coordinates and local response values, coupled only through integrated
coefficients; no finite-width middle matrix or pairwise neuron interactions
exist. Nevertheless they are sampled representative population paths. Calling
them quadrature records does not exempt them from sampling error or a prohibition
on population-particle methods, if the user intended such a prohibition.

Newest-block conditional integration remains valid and should be retained. For
example \(Z_a=\mu_a+\eta_a\), with \(w\) independent of the newest
innovation, gives \(\mathbb E[wZ_a^2\mid\text{old}]=w(\mu_a^2+Q_{aa})\).
It is already implemented in the scoped repair and cannot resolve dependence
on older sources. Moreover a Stein integrand \(\xi_kF\) can have larger
variance than the derivative integrand it replaces: its formal degree is two
higher. The computational reduction is exact; a variance improvement is not
claimed.

## 4. A genuinely additional tail-aware integration layer

Fixed Gaussian broadening and agreement between repeated finite clouds do not
certify high-degree Gaussian integrals. A directly computable alternative
proposal family uses polynomial-tilted Gaussian shells. For a standard Gaussian
coordinate \(\zeta\), any \(p\ge0\) has

\[
M_p=\mathbb E|\zeta|^p
=\frac{2^{p/2}\Gamma((p+1)/2)}{\sqrt\pi},\qquad
q_p(\zeta)=\frac{|\zeta|^p\varphi(\zeta)}{M_p}.
\]

Sample \(q_p\) by a fair sign and a squared radius with chi-square law of
\(p+1\) degrees of freedom. For the illustrative integrand
\(a\zeta^{2d}\), importance sampling from \(q_{2d}\) gives the exactly
constant weighted value \(aM_{2d}\). This targets the saddle at
\(|\zeta|\simeq\sqrt{2d}\) that a fixed small Gaussian scale misses.

For a \(k\)-dimensional Gaussian subspace, replace \(|\zeta|\) by its
radius \(R\). Its normalizer is
\(\mathbb E R^p=2^{p/2}\Gamma((k+p)/2)/\Gamma(k/2)\), and the tilted
squared radius has chi-square law with \(k+p\) degrees of freedom; direction
remains uniform. The original two-dimensional lower root is a natural first
subspace. Old upper innovations or selected linear combinations can supply
other components.

Use a finite mixture containing the original Gaussian with positive weight,
plus selected tilted components, and evaluate its complete known density in
every importance weight. The Gaussian component prevents zeros of a tilted
density from creating a new singular importance ratio. Degrees and directions
can be chosen from the leading-sector calculation below or from an independently
discarded pilot; production draws must use the frozen proposal. This is an
explicit sampler with computable normalization, unlike merely naming the ideal
integrand-proportional density.

It remains a candidate. Multivariate angular concentration, several unrelated
old-source sectors, cancellations, and large covariance-response amplification
can defeat a small mixture. A single radial tilt is not a theorem for an
arbitrary polynomial circuit, and a fixed mixture cannot be assumed to cover
all directions introduced over 100 steps.

There is a precise useful ideal behind leverage-aware integration. If
\(e_1,\ldots,e_r\) are exact orthonormal producers, then

\[
q(g)=\frac{1+\sum_k e_k(g)^2}{r+1}\varphi(g)
\]

is normalized and bounds each weighted squared basis norm by \(r+1\).
If independent samples from this density were available, writing
\(\rho=q/\varphi\) and \(v=e/\sqrt\rho\) gives
\(\mathbb E_q[vv^\top]=I\) and

\[
\mathbb E\|N^{-1}\textstyle\sum_n v_nv_n^\top-I\|_F^2
\le r^2/N.
\]

Indeed \(\|v\|^2\le r+1\), its mean is \(r\), and the variance of the
independent average is \(N^{-1}(\mathbb E\|v\|^4-r)\).
This bound is independent of polynomial degree. But sampling that high-degree
density is a real unresolved task; a Markov chain needs a justified mixing
bound. Also old-producer leverage need not dominate a newly created response.
It would be circular to assume normalized new producer fields before computing
their required norms. The explicit tilted-mixture family is a possible way to
approximate such a density, not a proof that this sampling obstacle is solved.

## 5. Cheap old-source tail falsifier

The exact fixed-coefficient lower fields have degree at most
\(d_t=3^{t-1}\) for \(t\ge1\), and generic nonvanishing coefficients
attain this bound. In particular the current-source term in the backward
correction is

\[
\mathbb E_2[\partial_{G_{b,t}}\Delta_a^{(2),t}]
=\frac2{\sqrt3}\mathbb E_2[w_t]\,\mathbf1_{a=b}.
\]

Consequently \(B_{a,t}\) contains
\((2/3)\mathbb E_2[w_t](Z_a^{(1),t})^2\). Once the current lower degree
strictly exceeds previous lower degrees, its highest-degree Euler contribution
is cubic in the current lower field.

Choose one standardized Gaussian direction of the original root, so
\(X=x\zeta+X_\perp\), with \(\zeta\sim N(0,1)\) independent of
\(X_\perp\) and all \(T\) sources. Let \(L_{a,t}\) be the coefficient
of \(\zeta^{d_t}\) in \(Z_a^{(1),t}\). When the degree grows cubically,

\[
L_{a,t+1}
=-\frac{4\tau}{3\sqrt3}\mathbb E_2[w_t]
  \sum_b C_{ab}r_{b,t}L_{b,t}^3.
\]

Initialize the first cubic coefficient from the supplied explicit \(P_a\):

\[
L_{a,2}=-\frac{2\tau}{3}
 \sum_{b,c}C_{ab}r_{b,1}\alpha_{bc}x_bx_c^2.
\]

The scalar vector recursion costs \(O(m^2T)\) once the previously computed
means and residuals are available. It uses neither a polynomial coefficient
array nor new empirical trajectories. Symmetries or exact cancellations may
annihilate this sector; a zero bound is inconclusive, not evidence that every
tail is small.

For the probabilists' Hermite polynomial \(H_d\), repeated Gaussian
integration by parts gives
\(\mathbb E[Z_a^{(1),t}H_{d_t}(\zeta)]=d_t!L_{a,t}\), while
\(\mathbb E H_{d_t}^2=d_t!\). Cauchy–Schwarz therefore proves

\[
\mathbb E_1[(Z_a^{(1),t})^2]\ge d_t!L_{a,t}^2.
\]

Applying the same argument to its square yields the stronger sampling diagnostic

\[
\operatorname{Var}_1((Z_a^{(1),t})^2)
\ge (2d_t)!L_{a,t}^4.
\]

Thus an ordinary independent Gaussian sample mean of that norm has RMS error
at least \(\sqrt{(2d_t)!}\,|L_{a,t}|^2/\sqrt N\). Compute these bounds
in logarithms. The first inequality can directly contradict a purported small
geometry; the second can rule out a proposed ordinary-Monte-Carlo RMS budget.
Neither is a lower bound for every possible importance sampler. Newest-block
averaging cannot remove this original-root Hermite sector, because the root
coordinate remains conditioned upon.

The recursion depends on valid earlier scalar coefficients. If they are known
only within intervals, propagate intervals and make a decisive claim only when
the coefficient interval excludes zero. It is not an independent certificate
when fed unvalidated point estimates from the failed trajectory.

## 6. What would turn the method into a guarantee

For a frozen proposal and frozen previous coefficients, a scalar integrand
\(F\) has an unbiased direct estimator
\(N^{-1}\sum_n F(g_n)\varphi(g_n)/q(g_n)\), with variance

\[
\frac1N\left(
\int F(g)^2\frac{\varphi(g)^2}{q(g)}\,dg
-(\mathbb EF)^2\right).
\]

A sample variance or scramble agreement is not an upper bound on this integral.
If certified upper bounds \(V_{k,j}\) exist for every coefficient integrand
at stage \(k\), independent production batches and Chebyshev's inequality give
\(\Pr(|\widehat I_{k,j}-I_{k,j}|>\delta_{k,j})
\le V_{k,j}/(N_k\delta_{k,j}^2)\). Their sum controls the simultaneous
failure probability. The tilted mixture's Gaussian component makes the variance
finite for each fixed finite polynomial, but does not make this bound small or
computable at acceptable cost.

Numerical coefficient errors then have to be propagated through the causal
solver. If a verified neighborhood admits stage Lipschitz constants \(L_k\),
a conservative accumulated error recurrence is
\(E_k\le(1+L_k)E_{k-1}+\eta_k\), hence
\(E_T\le\sum_k\eta_k\prod_{j>k}(1+L_j)\). The perturbations \(\eta_k\)
must include integration, factorization, discarded directions, and any
historical-covariance correction. Near rank changes, a uniform Lipschitz bound
for whitening is unavailable without further structure; small positive
innovation directions need explicit treatment.

Persistent quadrature records have adaptive dependencies through their own
estimated coefficients. The independent-batch variance statement must not be
applied to them unchanged. Fresh batches can replay the causal graph and allow
conditional concentration. Replaying its length-\(t\) graph costs
\(O(Nm^2t^2)\); fresh batches of size \(N\) at every stage therefore cost
\(O(Nm^2T^3)\) in total. The quadratic cost claim is for retained records,
whose statistical justification instead needs a uniform empirical-process or
coupled-particle error proof. Fresh covariance
estimates must also preserve, or explicitly account for correcting, the old
covariance block. Positive semidefiniteness by itself establishes no accuracy.

Established here: exact full-history reconstruction without formal derivatives;
quadratic direct-integration history costs; exact Gaussian-shell importance
densities; and rigorous leading-sector lower bounds. Open: a tractable sampler
and error certificate controlling every old-source tail and the numerical
conditioning through 50–100 raw Euler steps. The precise next theoretical gate
is the leading-sector bound followed by a weighted-second-moment and causal
stability certificate, not another assertion that increasing record count will
resolve the sixth-step discrepancy.
