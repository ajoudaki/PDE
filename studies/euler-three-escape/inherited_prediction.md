# How an inherited change of lower weights reaches the three outputs

Take inputs \(e_1,e_2,(3e_1+4e_2)/5\), targets \(y=(3,4,-5)^\top\), two trained tanh layers and the canonical zero-readout Gaussian initialization. At any width let \(V_j\) be the matrix of upper features at node \(j\), one column per example. Regard it as a map from \(\mathbb R^3\) to upper rows with inner product \(u^\top v/n\). Then \(V_j^*w\) is the vector of predictions and \(\|V_j\|\le\sqrt3\). With physical step \(h\), put \(\eta=2h/3\). The readout obeys
\[
 f_j=V_j^* w_j,\qquad r_j=y-f_j,\qquad w_{j+1}=w_j+\eta V_jr_j.
\]
Both hidden layers update from the same departing state. All identities below pass to population separately at fixed step and fixed finite program length. Jointly queried branches use the same Gaussian initialization.

## An exact signed contribution from each interval

At node \(a\), perturb only the lower weights. Prime denotes the resulting trajectory trained by the same original rule. Write \(\Delta V_j=V'_j-V_j\). For a terminal node \(k\) and a unit output test \(u\in\mathbb R^3\), initialize \(q_k=V'_k u\) and run backwards
\[
 q_j=(I-\eta V'_j{V'_j}^*)q_{j+1},\qquad a\le j<k .
\]
These factors are contractions if \(3\eta\le 2\). Exactly,
\[
 u^\top(f'_k-f_k)=
 \langle w_k,\Delta V_k u\rangle+
 \eta\sum_{j=a}^{k-1}\!\left[
 \langle q_{j+1},\Delta V_j r_j\rangle
 -({V'_j}^*q_{j+1})^\top\Delta V_j^*w_j\right].                 \tag{1}
\]
Indeed the difference of the two readout updates equals
\[
 \Delta w_{j+1}=(I-\eta V'_j{V'_j}^*)\Delta w_j+
 \eta(\Delta V_jr_j-V'_j\Delta V_j^*w_j).
\]
Pairing with \(q_{j+1}\) telescopes and \(\Delta w_a=0\). For the three coordinate tests one obtains the full prediction vector. The sum can be split at arbitrary physical times. Its terms use perturbed features and the original residuals. They account for all readout feedback after the release.

Use normalized row norms in what follows. For a forcing sequence \(d\) on the past nodes put \(\|d\|_\eta^2=\eta\sum_j\|d_j\|^2\). If a three-vector error \(p\) satisfies
\[
 p_j+\eta\sum_{a\le l<j} V_j^* V_l p_l=d_j,
\]
then, writing \(c=1-3\eta/2>0\), on every prefix
\[
 \|p\|_\eta\le c^{-1}\|d\|_\eta,\qquad
 \|p_k\|\le\|d_k\|+
 \frac{\|V_k\|}{\sqrt{2c}}\|d_{[a,k)}\|_\eta .                 \tag{2}
\]
To verify this, pair the equation with \(p\) in time. The strictly lower Gram contributes half the difference of \(\|\eta\sum V_jp_j\|^2\) and \(\eta^2\sum\|V_jp_j\|^2\). Consequently \(c\|p\|_\eta^2+\|\eta\sum V_jp_j\|^2/2\le\langle p,d\rangle_\eta\). Maximizing \(\|p\|_\eta\|d\|_\eta-c\|p\|_\eta^2\) gives the second estimate from the endpoint equation. There is one squared-error sum across the entire history.

For the numerical bound after a lower-weight release, drive a trial readout with the original residual and the perturbed features, starting at the common readout. Let \(d^0_j\) be its prediction minus the original prediction. The true prediction change satisfies the preceding causal equation with \(V'\) and \(d^0\). To retain part of the feedback, let \(P_j\) project onto the span of perturbed features stored at times \(a h,2.4,3,4.2,6\) through node \(j\). Set \(t_a=0,\ \hat p_j=d^0_j+{V'_j}^*t_j,\ t_{j+1}=t_j-\eta P_j V'_j\hat p_j\). Subtract the equations. The remaining forcing for \(p-\hat p\) is exactly
\[
 d_j=-{V'_j}^*\eta\sum_{a\le l<j}(I-P_l)V'_l\hat p_l .
\]
It is known from the trial and the feature histories. Applying (2) bounds the terminal error of this finite-rank correction.

## The original prediction from a fixed table of time functions

On nodes \(0,\ldots,k-1\) define \((A v)_j=v_j+\eta\sum_{l<j}V_j^*V_l v_l\). The initialized residual obeys \(Ar=b\) where \(b_j=y\) because \(w_0=0\). Define \(L:\mathbb R^3\to(\mathbb R^3)^k\) by \((Lu)_j=V_j^*V_k u\), and take time adjoints using \(\langle\cdot,\cdot\rangle_\eta\). Hence \(f_k=L^*r\). Select **any** three-component trial residual \(\rho\) and three time-dependent test columns \(Z\). Compute
\[
 B=b-A\rho,\qquad D=L-A^*Z,\qquad m=y-L^*\rho-Z^*B .
\]
Here \(\|D\|\) is the operator norm from the three-dimensional output space to histories with the time norm. Then
\[
 \boxed{\displaystyle
 \|r_k-m\|\le\frac{\|B\|_\eta\|D\|}{1-3\eta/2}.}                \tag{3}
\]
Indeed \(r_k=m-D^*A^{-1}B\) and (2) bounds \(A^{-1}\). The three corrections in \(Z^*B\) must be kept when the table was constructed on a different trajectory or step size. For fixed trial functions all the inputs to (3) are contractions of the *original* trained upper features. No observed prediction after initialization is an input to the test.

One choice of trial functions uses an orthogonal time projection \(P\) onto constants or affine functions on intervals of maximum physical length \(d\), including a shorter last interval where necessary. Solve \(PA\rho=Pb\) and \(PA^*Z=PL\) on its range. The two compressed systems are invertible by (2) and \(Z^*B=0\). An unconditional time approximation statement for cell constants is
\[
 \|r_k-(y-L^*\rho)\|=O_T(d^2),\qquad kh\le T ,
\]
uniformly over sufficiently small \(h\) along the true initialized trajectories. To see this, \(\|A\|\le 1+3\eta k\) and accretivity on the full space implies \(\|r-\rho\|_\eta\le(\|A\|/c)\|(I-P)r\|_\eta\) by pairing \(A(r-\rho)\) with \(r-\rho\) and using Galerkin orthogonality. The same inequality holds for \(Z\) against \((A^*)^{-1}L\). The finite-time velocity bounds for the initialized network imply \(\|V_{j+1}-V_j\|+\|r_{j+1}-r_j\|\le C_T h\). For an explicit bound on the variation of the exact adjoint for unit \(u\), its value at \(j\) is \(V_j^*q_{j+1}\), with \(q_k=V_ku,\ q_j=(I-\eta V_jV_j^*)q_{j+1}\). Thus its adjacent differences are at most \((C_T h+3\sqrt3\eta)\sqrt3\). The best constant approximations cost \(O_T(d)\) in time norm on both sides. Applying (3) gives the asserted product. The coarse coefficients here are computed from the actual fine hidden path. For the finite-time velocity bounds and their transfer to population see [the original-mesh estimates](overlap_limit.md). A second derivation using only mean feature columns appears in [the time-average proof](readout_averages.md).

## What the Gaussian integrations found

The integration evolves forward and transpose queries of the same Gaussian matrix by conditioning. Each row is a quadrature point for a population law. The integrations use floating-point scrambled Sobol quadrature and discard innovations below the reported RMS tolerance. All numeric bounds below evaluate exact inequalities on the arrays returned by the integration. A deterministic error enclosure for their true population inputs would be an additional result.

On the \(h=.06\) path with scramble 241, changing only the lower weights at time 1.8 moved the three predictions at time 2.4 by \((-0.011395,-0.012014,0.014079)\). At time 3 the changes were \((-0.010840,-0.009937,0.011645)\). The table gives Euclidean norms of the **signed vector contributions** from (1). A dash denotes an interval later than the checkpoint. The last row first adds the three-component vectors, then takes the norm.

| Source of the change | At time 2.4 | At time 3 | At time 12 |
|---|---:|---:|---:|
| Updates during 1.8–2.4 | .009357 | .008672 | .00003694 |
| Updates during 2.4–3 | — | .001258 | .00005916 |
| Updates during 3–4.2 | — | — | .00004711 |
| Updates during 4.2–6 | — | — | .00003425 |
| Updates during 6–12 | — | — | .00088003 |
| Changed endpoint features paired with the original readout | .012470 | .009139 | .00091279 |
| **Total prediction change** | **.021735** | **.018758** | **.00000154** |

Early error is transmitted initially. By time 12 its direct contribution from the first interval is smaller by a factor exceeding 250. The larger late contribution from training also compensates for the changed endpoint features. On the separate \(h=.03\), refresh-spacing .12 integration, the first interval contributed \(6.02\times10^{-7}\) at time 12. The last interval and endpoint terms had norms \(3.19\times10^{-5}\) and \(3.54\times10^{-5}\), with total \(7.14\times10^{-8}\). The different refresh spacings induce different perturbation sizes. [Signed interval decompositions](../../data/generated/euler-three-escape/inherited-intervals/)

In two \(h=.06\) releases at time 1.8, the lower-weight RMS gap at time 12 was .142 and .159. The maximum measured prediction gaps were .02217 and .02102. At time 12 the right side of (2) plus the estimated change gave upper bounds .000859 and .000796 using all five feature checkpoints. A single checkpoint gave .01003 and .00768. At \(h=.03\) with refresh spacing .12 the five-checkpoint bounds were below .000010 on both scrambles. The zero-perturbation run gave only roundoff. [Release trajectories](../../data/generated/euler-three-escape/inherited-release/) · [Readout bounds](../../data/generated/euler-three-escape/inherited-readout/)

For the unperturbed trajectory, twenty intervals of length .6 with affine trial functions gave upper bounds .000955 and .000956 for the entire time-12 residual on the \(h=.06,.03\) integrations, respectively. Using constants on the **same** twenty intervals gave .07279 and .07162. The mathematical error allowance in (3), rather than the central prediction estimate, accounts for most of this difference. The terminal upper Gram minima were .3046 and .3027. [Original-trajectory table](../../data/generated/euler-three-escape/inherited-blocks/)

Freezing the .06 affine table and evaluating it on a different trajectory was a harder test. At step .03 the upper bound rose to .02442, and at step .015 to .05759. Doubling the number of time cells gave .02405 and .05723. This failure isolates a systematic change in the trajectory data used by the table that reducing the cell length on the *source* does little to address. [Frozen-table tests](../../data/generated/euler-three-escape/inherited-transfer/)

## A width-first numerical constant for the unresolved part of the readout

There is a deterministic error bound through time three that does not use quadrature. Its subject is the part of the inherited prediction change omitted by projecting the readout. The size of the *resolved* change still requires information about the original trained features.

At physical time \(a=1.8\), keep the middle operator and readout fixed and replace the lower weights by the lower weights of any jointly defined program. Include the original trajectory as a separate branch. On each branch put feature checkpoints at fixed physical times through \(T\le3\), including both ends, with spacing at most \(d\). Use the nearest actual node at each checkpoint. On that branch let \(P\) contain the incoming readout and the three actual upper features at every checkpoint. As a diagnostic train a readout on \(PV_j\) along the genuine hidden trajectory, starting with \(w_a\). The hidden layers in the genuine trajectory continue with the original rule. This diagnostic requires overlaps of current features against the stored columns.

For one branch suppose the limiting entry loss is bounded above by \(E\) and the entry middle operator norm by \(B_a\), and set \(B=B_a+\sqrt{(T-a)E}\). At **any terminal checkpoint** \(T\) the diagnostic prediction obeys
\[
 \limsup_{h\downarrow0}\|\hat f_{k_T}-f_{k_T}\|
 \le
 \frac{2}{3\sqrt2\pi^2}(3+2B^2)E\sqrt{3E(T-a)}\,d^2 .          \tag{4}
\]
The width limit is taken first at each finite program. All reference to \(w_a\) at positive mesh means the readout at its entry node.

Here are the energy and approximation details for the new initial state at release. The incoming readout has a uniformly bounded supremum and the incoming middle operator norm is bounded with probability tending to one. On a fixed horizon the raw velocities are bounded in their training norms uniformly for small steps. This follows in order from a scalar Grönwall bound on the readout supremum, the middle update as a sum of three rank-one terms, and the RMS bound on the reverse fields. These estimates use bounded tanh and unit inputs and hold for any incoming lower weights. The same estimates bound the total variation in RMS of each reverse field \(c_i=W^*(w\odot(1-V_i^2))\). On the full suffix discard lower indices for which any of these fields ever exceeds \(R=h^{-1/2}\) in magnitude. Their fraction is \(O_T(R^{-2})\) by bounding the temporal maximum in RMS by initial RMS plus total variation. Write \(S\) for the fixed projection onto retained lower indices. The trimmed upper columns \(\tilde V=\tanh(WSH)\) are within \(O_T(R^{-1})\) of \(V\) in normalized Hilbert–Schmidt norm uniformly in time. The projected-loss Taylor estimate of the finite-window proof, now started at the release node, gives
\[
 \sum_{j} h\big(\|S\Delta A_j/h\|_{2,n}^2+
            \|(\Delta W_j/h)S\|_F^2+
            \|\Delta w_j/h\|_{2,n}^2\big)\le E+o(1).
\]
Indeed summing its one-step error on this bounded duration costs \(O_T(R^{-1}+Rh)\); the two endpoint losses differ from the original losses by \(O_T(R^{-1})\). The same prefix estimate bounds the original loss at every node by \(E+o(1)\). The full middle velocity differs from its retained-column part by \(O_T(R^{-1})\) in Frobenius norm, directly from the bounded operands of its three rank-one terms. Cauchy–Schwarz in time therefore gives \(\|W_j\|_{\rm op}\le B+o(1)\). These are deterministic estimates on the uniform initial norm event. [Projected Taylor estimate and finite-window energy](triplet_window.md)

The physical-time linear interpolant of \(\tilde V\) consequently has integrated squared Hilbert–Schmidt speed at most \((3+2B^2)E+o(1)\). For each step expand the change of \(WSH\) as \(\Delta W\,S H_{\rm new}+W S\Delta H\). The two terms are bounded by \(\sqrt3\,\|\Delta W S\|_F\) and \(B\sqrt2\,\|S\Delta A\|_{2,n}\) respectively, using \(\|X\|_{\rm op}=\sqrt2\). Interpolating between its checkpoint values has squared integrated error bounded by \((d+O(h))^2/\pi^2\) times the squared-speed integral. This is the Dirichlet Poincaré inequality on each interval applied to the difference from the chord. Subtracting the constant mean velocity on a cell only lowers the derivative norm. Replacing the trimmed chords by chords between actual checkpoint features costs \(o(1)\) in RMS uniformly. These last chords lie in \(\operatorname{ran}P\). With \(Q=I-P\) this proves
\[
 \limsup h\sum_{a\le jh<T}\|QV_j\|_{\rm HS}^2
 \le d^2(3+2B^2)E/\pi^2 .
\]
The difference between the linear interpolants and the nodewise constant sampling is \(O_T(h)\) in RMS. The bound can first be applied at finite width on the initial norm event. For passage to population on potentially singular checkpoint Grams, one may upper-bound the omitted norm using the explicit chords themselves, whose errors are finite-program contractions. Projection is at least as accurate as these chords. Equivalently take a finite ridge and then its decreasing limit in the population Gram.

The two readout equations have the same entering term since \(Pw_a=w_a\). Subtracting them gives the forcing \(\eta\sum_{l<j}(QV_j)^*(QV_l)r_l\) in the equation for the residual difference with features \(PV\). The norm of this strictly triangular operator in the weighted time space is at most \(\eta\sum\|QV_j\|_{\rm HS}^2/\sqrt2\), by summing squares on half of the full symmetric Gram and dropping the diagonal. At a checkpoint its forcing is exactly zero. Apply (2) on the prefix with \(\|PV_k\|\le\sqrt3\) and \(\|r\|_\eta\le\sqrt{2/3}\sqrt{3E(T-a)}+o(1)\). This yields (4). This proof also explains why counting a fresh error at every time checkpoint can grossly overestimate what reaches the predictions.

For the original branch take \(E=E_0=50/3\), and on both branches \(B_a=2+\sqrt{a E_0}\). The Gaussian initial middle norm allowance tends to 2. For the perturbed branch take \(E=(\sqrt{50}+\sqrt{3aE_0})^2/3\), since \(\|w_a\|_2\le\sqrt{aE_0}+o(1)\) and every new feature column has norm at most one. These conservative choices hold at arbitrary lower displacement. Add the two bounds in (4). With \(d=1/4000\) the respective limsup allowances for **reconstructing the three-component change** at \(2,2.4,3\) are less than \(0.000592,\ 0.001624,\ 0.003315\). These are analytic bounds on the discarded part. They give no upper bound of those sizes on the total change itself.

A joint use of the entry energy budget improves these constants. Put \(u=\|w_a\|_2,\ b=\|W_a-W_0\|_{\rm HS}\). Then \(u^2+b^2\le aE_0+o(1)\) by the same integrated loss estimate and Cauchy–Schwarz. The post-replacement loss satisfies \(\sqrt{E_{\rm new}}\le\sqrt{E_0}+u\). On a suffix of duration \(\tau=T-a\) this gives
\[
 B_{\rm new}\le 2+\sqrt{\tau E_0}+\sqrt{(1+\tau)a E_0}+o(1).
\]
For the whole original path \(B_{\rm orig}\le 2+\sqrt{TE_0}+o(1)\). With the same loss ceilings as before, the combined allowances at the three times improve to **.000416, .001073, .002188**. The bounds concern the width-first limsup as \(h\downarrow0\). At finite sufficiently small step one can use any strictly larger allowance. When a checkpoint bank is singular the diagnostic is defined by projection onto the actual *population* span.

## A table that transfers across two finer meshes

Take the time-cell trial and adjoint coefficients from two source integrations, with steps .06 and .03. Twice the .03 coefficients minus the .06 coefficients gives one fixed collection of piecewise-affine functions of physical time. Once recorded, the decimal coefficients can be treated as exact real constants in (3). No accuracy claim about either source integration is needed to make them admissible tests. The evaluation of the *new* path's weak moments remains essential.

| Frozen functions, cell length .30 | At \(h=.015\) | At \(h=.0075\) |
|---|---:|---:|
| Bound from frozen .03 functions | .007683 | .012587 |
| Norm of corrected residual estimate, extrapolated functions | .001031 | .000874 |
| Primal defect norm, extrapolated functions | .16343 | .14951 |
| Adjoint defect norm, extrapolated functions | .02628 | .01656 |
| **Upper bound from (3), extrapolated functions** | **.005390** | **.003367** |
| Computed original residual norm | .000659 | .000685 |
| Computed terminal smallest readout Gram eigenvalue | .30208 | .30394 |

Rounding of the upper bounds is outward. Each test integrates both trained layers by two-sided Gaussian conditioning. The finer runs use independent scrambles 9713 and 7703. Only the extrapolated functions pass the preselected residual threshold on both new integrations. [Fixed controls and evaluated errors](../../data/generated/euler-three-escape/inherited-extrapolation/)

One explicit proof obligation now uses a single fixed table, degree one on forty cells. Evaluate that table on the original initialized population programs at the nodes through \(k=\lceil12/h\rceil\). Use the last affine piece on the last partial cell if needed. Uniform small-step limiting upper bounds of .0013, .17 and .027 on \(\|m\|,\|B\|_\eta,\|D\|\), together with a limiting lower bound of .25 on the terminal Gram minimum, would suffice. Their combined limiting bound in (3) is .00589, strictly below .006. The existing [entrance theorem](triplet_window.md) would then cover every required later finite step. Neither numerical refinement nor the \(d^2\) reconstruction theorem establishes these four inequalities on the actual trained laws.

As a check on whether the early history can be dropped altogether, allow the readout at a cut to be any vector of norm at most \(\sqrt{aE_0}\), retaining the true subsequent features. Pair its contribution with the backward sequence in (1). Its norm is bounded by \(\|u\mapsto q_a(u)\|\sqrt{aE_0}\), and the remaining prediction can be computed by starting a readout at zero at the cut. The two terms at \(a=1.8,T=12\) give .39683 in a separate numerical integration. In fact a possible readout in this ball gives at least \(.07222\sqrt{30}-.001251>.39\) by choosing a maximizing singular direction. Even at \(T=24\) the upper bound was .03299. This fails the .006 test while the actual incoming readout contributed only .000953 at time 12. Thus a worst-case RMS allowance loses information that the signed projections retain. [Suffix transfer measurements](../../data/generated/euler-three-escape/inherited-suffix/)

There is also an analytic limit on what initialization and readout stability alone can certify. If one freezes the upper features at initialization, every readout identity above still holds. In the small-step limit its time-12 residual is \(e^{-8G_0}y\). Jensen's inequality for the spectral weights of \(y\), and the [validated initial contraction](overlap_gaussian.md) \(y^\top G_0y\le .58681252\), give
\[
 \|e^{-8G_0}y\|\ \ge\ \sqrt{50}\exp[-8(.58681252)/50]\ >6.43 .
\]
This example is a check on the sufficiency of the readout argument. It changes the hidden dynamics. For the actual initialized network the unverified ingredient is how the trained upper features enter the four signed-moment tests. A separate [Gaussian response calculation](inherited_tail.md) gives an alternative estimate up to a local lifespan whose lower bound does not reach physical time two.
