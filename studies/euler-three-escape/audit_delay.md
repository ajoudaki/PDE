# Audit of delayed fitting on three inputs

The finite-width probabilistic statement in [the delay proof](delay_proof.md) follows for the full simultaneous Euler updates. For every prescribed physical time $D>0$, label scale $s>0$, and $0<\kappa<1$, one can choose $0<\theta<\pi$, $0<b<1$ arbitrarily near one and $0<\eta<s/2$ for the inputs $(e_1,\cos\theta\,e_1+\sin\theta\,e_2,e_3)$ and labels $(\eta,-b\eta,s)$. There is a positive step bound such that, with probability tending to one in width, every Euler node through $D$ satisfies

\[
 |f_{k,1}-f_{k,2}|<\kappa(1+b)\eta .
\]

On the same event all sufficiently small positive steps lead to an exponentially decaying residual after a common finite physical entrance time. The constants can depend on the chosen data. In particular $\kappa=1/2$ gives a strict half-contrast bound. All random events below concern the shared initialization of the Euler trajectories for the different steps.

## Finite window

Write $g=\tanh'$, $a_i=Ax_i$, $q_i=\tanh a_i$, $z_i=Wq_i$, $v_i=\tanh z_i$, $d_i=wg(z_i)$, and $c_i=W^\top d_i$, with coordinatewise products. The prediction is $f_i=w^\top v_i/n$, and $\|u\|_n^2=u^\top u/n$. Along the scalar reference only the third column of $A$ changes. Its dynamics depend on the third Gaussian column, $W_0$, and zero initial readout. The first two Gaussian columns remain independent of the entire active path. Their simultaneous sign reversal negates each passive prediction while leaving the conditioned path fixed. For a passive unit input the conditional Lipschitz constant as a function of these columns is bounded by $\|w\|_n\|W\|_{\rm op}/\sqrt n$. Gaussian Poincaré and a finite time net yield $\xi_n=\sup_t\max_{i=1,2}|f_i^*(t)|\to0$ in probability on the fixed reference interval. This argument allows different passive row vectors and correlated passive predictions.

The actual first-layer matrix satisfies $\|A_k\|_{\rm op}/\sqrt n\le C_{D,s}$ on the initial matrix event through $D+1$, by summing its normalized Frobenius increments. Hence $\|a_1-a_2\|_n\le C_{D,s}\theta$. The pointwise readout bound, Lipschitz activations, and middle operator bound transfer this estimate to $q,z,v,d,c$. The signed passive label forcing in the readout and middle updates therefore costs $C\eta(\theta+|1-b|)$ per unit time.

In the passive lower updates the remaining product is $[g(a_1)-g(a_2)]c_2$. With $E_k$ the state discrepancy of the delay proof and $M$ its active-row cutoff, one has $\|c_2-c_2^*\|_n\le C(E_k+1/M)$. Splitting $c_2^*$ at $R$ gives an additional $CR\theta+Ce^{-cR^2}$. This product is multiplied by $\eta$. Every other passive coefficient discrepancy is already bounded by $C(E_k+1/M+\xi_n)$ and multiplies a field bounded in normalized norm. The active physical coefficient can be order one. Here orthogonality removes both passive lower updates from $a_3$, and the variable $H(a_3)$, where $H(t)=\int_0^t1/g(a)\,da$, removes the active gate in its reference equation. On rows where the nodal maxima of $|a_3|,|c_3|$ are at most $M$, Taylor's formula gives a one-step Euler defect $C_Mh^2$. The complement has empirical fraction $O(M^{-2})$ by the initial second moments and the uniformly summable normalized increments over the finite window. Its bounded feature contribution is $O(M^{-1})$. These facts justify the recurrence in the proof with a coefficient of $hE_k$ independent of both cutoffs.

One may first choose $R$, then the angle and $0<1-b$, so the terms multiplied by $\eta$ are strictly inside the desired relative tolerance. The collision fitting neighborhood supplies $\eta_0>0$ at that fixed angle. Choose $0<\eta<\min(\eta_0,1,s/2)$, then $M$ large and $h_0$ small, all before taking the width limit. This order allows $\eta_0$ to shrink arbitrarily rapidly as $\theta\downarrow0$. The concentration event and deterministic comparison work simultaneously for all $0<h\le h_0$.

## Entrance and all later nodes

On the scalar reference the two passive lower features are frozen. Their limiting Gram is positive definite at every fixed $0<\theta<\pi$, since the initial nondegenerate Gaussian pair has full support. Each cross inner product with the active lower feature tends uniformly to zero on the compact ascent interval by conditional variance and a time net. At $|f_3^*|\ge s/2$, bounded reference $\|w^*\|_n,\|W^*\|_{\rm op}$ give a positive lower bound for $\|q_3^*\|_n$. Thus the full lower Gram $Q=(\langle q_i^*,q_j^*\rangle_n)_{ij}$ is bounded below by $\gamma I$ with $\gamma>0$. At the same times $\|w^*\|_n\ge s/2$. Deleting the rows with $|z_i^*|>L$ costs at most $\|w^*\|_\infty^2\|z_i^*\|_n^2/L^2$ in squared readout norm. Since $g$ has a positive minimum on $[-L,L]$, a fixed sufficiently large $L$ gives $\min_i\|d_i^*\|_n\ge\beta>0$.

For a vector $t\in\mathbb R^3$ and masses $\mu_i=1/3$, the middle-block Gram quadratic form is the row average of $v^\top Qv$ with $v_i=\sqrt{\mu_i}t_i d_{i,p}^*$ at row $p$. It is at least $\gamma\beta^2\min_i\mu_i\,|t|^2$. This gives the required trained margin. The tail event used by the local Euler lemma is uniform on the same bounded ascent interval. Both margins can be chosen before selecting the physical entrance time.

One extra bound makes the dependence of the entrance constants explicit. Let $S$ bound the total scalar exposure $\int_0^\infty p_3^*(t)\,dt$, where $p_3^*(t)=2(s-f_3^*(t))/3\ge0$. For actual Euler coefficients $p_{i,j}=2(y_i-f_{j,i})/3$, put $B_k=h\sum_{j<k}\sum_i|p_{i,j}|$. The raw increments give

\[
 \|w_k\|_\infty\le B_k,\qquad
 \|W_k-W_0\|_{\rm op}\le
 \sum_{j<k} B_j(B_{j+1}-B_j)\le B_k^2/2 .
\]

For any fixed comparison horizon $H_0$, the finite-time transfer makes the coefficient discrepancies at nodes of $[0,H_0]$ uniformly as small as desired by choosing the transfer cutoff, then the labels and step, then the width. The Lipschitz reference coefficient gives a Riemann-sum error bounded by $C H_0 h$. Thus $B_k\le S+1$ through $H_0$ once the sum of the coefficient error and step error is smaller than $1/H_0$, with constants adjusted for the three samples. Choose a deterministic $L_0$ with $\mathbb P(\|W_0\|_{\rm op}\le L_0)\to1$. Then $M_0=1+\max\{S+1,L_0+(S+1)^2/2\}$ bounds the required parameter norms independently of $H_0$.

Choose this deterministic $M_0$, the Gram margin, the backward-field tolerance, and the entrance radius $\rho>0$ first. Then take $T_0$ so late that the scalar residual is sufficiently small, and apply the transfer through $H_0=T_0+1$, improving its accuracy sufficiently to obtain the exposure bound just proved. At node $k_0=\lceil T_0/h\rceil$, the parameter bounds, residual, Gram margin and normalized distance to the reference backward fields meet all hypotheses of [the arbitrary-angle local Euler theorem](arbitrary_warm.md). The comparison works for every $h\le h_0\le1$ on a common initial event. Put $e_{k,i}=(f_{k,i}-y_i)/\sqrt3$. The local estimate is

\[
 |e_{k_0+j}|\le\rho e^{-\lambda hj},\qquad j\ge0.
\]

Consequently $T_\epsilon=T_0+1+(2\lambda)^{-1}\log^+(\rho^2/\epsilon)$ suffices for every subsequent node $K h\ge T_\epsilon$, where $\log^+(x)=\max(0,\log x)$. The delay itself concerns nodes $kh\le D$. If a node at or immediately after $D$ is desired, the same construction with window $D+1$ covers $\lceil D/h\rceil$ for $h\le1$.

## Width-first interpretation

Fix $h>0$ and a finite update count $K$. The initial lower preactivations $(A_0x_i)_{i=1}^3$ form a Gaussian root tuple with independent rows and covariance $(x_i^\top x_j)_{ij}$. The zero readout is a constant on the upper vector type. For Euler coefficients $p_{i,j}$ and node fields $d_{i,j},q_{i,j}$, the trained middle matrix has the exact representation

\[
 W_k=W_0+\sum_{j<k}\sum_{i=1}^3 hp_{i,j}d_{i,j}q_{i,j}^\top/n.
\]

Both its action and transpose action expand using the named initial Gaussian matrix and normalized same-layer pairings. The lower preactivation updates use the fixed input inner products and coordinate products with $g(a_i)c_i$. Every scalar output and the squared residual therefore belong to the [fixed finite Gaussian program theorem](../../docs/02-gaussian-reuse.qmd#thm-mfp-finite-derivative-program), which gives deterministic scalar limits in every finite $L^p$. Combining this theorem individually at each fixed $(h,K)$ with the all-node bounds above proves the assertions for width-limit predictions and loss. The parameter block convergence is a finite-width consequence of the summable local fitting steps.
