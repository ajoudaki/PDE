# An arbitrarily long delay followed by fitting on the same three inputs

Let the unhalved loss be the mean squared error of three predictions. The two hidden layers use tanh, the readout is initially zero and equals the upper feature inner product with the readout vector divided by width, and the simultaneous Euler mobilities are (n,1,n). The first and second raw weight matrices have independent centered Gaussian entries of variances 1 and 1/n. The symbols in this note refer to the coordinates and exact raw updates in [the local Euler lemma](arbitrary_warm.md).

**Theorem.** Fix any physical time D>0, scale s>0, and fraction 0<kappa<1. There are distinct fixed unit inputs and three distinct nonzero labels of the form

$$
x_1=e_1,\qquad x_2=\cos\theta\,e_1+\sin\theta\,e_2,\qquad x_3=e_3,
\qquad y=(\eta,-b\eta,s),\qquad 0<b<1.
$$

There is a width-independent step bound h0>0 such that at every fixed node kh≤D and every 0<h≤h0, the width-limit predictions obey

$$
|f_{k,1}-f_{k,2}|\le\kappa (1+b)\eta .
$$

On **the same fixed data**, for every accuracy epsilon>0 there is a finite time T_epsilon such that the width-limit loss is at most epsilon at every finite K with Kh≥T_epsilon, for every 0<h≤h0. The trained tail decays exponentially in physical time. The angle may be chosen arbitrarily small subject to an upper bound depending on D,s,kappa. The admissible positive contrast may shrink with angle and scale. No numerical estimate on its maximum size is part of the theorem.

**Proof of the delay.** We use the one-active-input reference of [the collision proof](collision.md), in physical time with coefficients p_1^*=p_2^*=0 and p_3^*=2(s-f_3^*)/3. This is an auxiliary trajectory. In the actual Euler updates p_i=2(y_i-f_i)/3 on all three samples. Write g=tanh', q_i=tanh(a_i), a_i=Ax_i, z_i=Wq_i, v_i=tanh(z_i), d_i=w g(z_i), c_i=W^T d_i, and use normalized Euclidean norms for all width vectors. All constants denoted by C in this proof may depend on s,D and the fixed number of samples. They can be chosen independently of angle, 0<eta≤min(1,s/2), b∈[1/2,1], width and step h≤1. To see this, the readout recurrence gives a deterministic sup-norm bound on [0,D+1] from bounded labels. The rank-one updates then bound the middle matrix operator norm and the normalized Frobenius movement of A, on the Gaussian initial norm event. The same bounds hold for the reference. In particular

$$
\|a_1-a_2\|_n+\|q_1-q_2\|_n+\|z_1-z_2\|_n+
\|v_1-v_2\|_n+\|d_1-d_2\|_n+\|c_1-c_2\|_n\le C\theta.
$$

For the first term use the operator norm of A divided by the square root of width and the Euclidean input distance. For each subsequent term use the preceding one, bounded operator norms, pointwise bounded w and Lipschitz gates.

On the scalar reference the two passive lower features are frozen and independent of the active path. Section [Collision](collision.md) proves that the supremum of the two passive prediction magnitudes on this interval, denoted by xi, tends to zero in probability. For each sufficiently large fixed R, the reference backward tails have normalized norm at most C exp(−cR²) uniformly in time, with probability tending to one. All constants for this marginal tail estimate are independent of theta: the one-active trajectory is the same for all angles, each passive marginal has the same Gaussian law and the finite union over probes has size two. We fix the angle before taking the width limit.

Put H(t)=t/2+sinh(2t)/4. The reference active coordinate obeys (H(a_3^*))'=p_3^* c_3^* and its active feature is 1-Lipschitz in H. At Euler nodes let I be the lower rows on which the maximum of both |a_3| and |c_3| over [0,D] is at most M. The complementary fraction is at most C/M². Indeed the normalized norm of each vector of running maxima is bounded by its initial norm plus the sum of its normalized increments. These increments cost Ch by the raw updates, Lipschitz tanh and gate, including for c_3=W^T d_3. On I, because x_3 is orthogonal to both other inputs, the Euler step in H(a_3) differs from h p_3 c_3 by at most C_M h² pointwise. In physical time the reference H coordinate, readout and middle matrix have local Euler defects Ch² in their respective norms; all their velocities are products of bounded, time-Lipschitz factors in these norms. The reference a_1,a_2 are constant.

Let E be the sum of the discrepancies between the two states in w (normalized norm), W (operator norm), a_1,a_2 (normalized norms) and H(a_3) restricted to I (normalized norm). They start equal. At every node the feature differences, including that of q_3, cost C(E+1/M); use bounded tanh on discarded rows. Expanding the upper fields and the corresponding predictions gives the same bound for each of their discrepancies and for c_i−c_i^*. Thus the coefficient discrepancies after subtracting the explicit forcing (2eta/3,−2b eta/3,0) cost C(E+1/M+xi).

It remains to bound the explicit forcing in a single update. In readout and middle matrix its size per unit time is at most C eta(theta+|1−b|), since the two feature vectors and their two rank-one gradients differ by O(theta). In the passive lower updates the coefficient of the opposite-sign forcing involves G_{i1}g(a_1)c_1−G_{i2}g(a_2)c_2 for i=1,2, where G_{ij}=x_i^T x_j. The Gram difference costs O(theta²) and the c difference costs O(theta). In the remaining product write c_2=(c_2−c_2^*)+c_2^*. Bounded gates, the R-tail estimate and the input difference then give

$$
\|[g(a_1)-g(a_2)]c_2\|_n
\le C(E+M^{-1})+CR\theta+C e^{-cR^2}.
$$

The force proportional to 1−b costs C eta |1−b|, and the explicit forcing on the transformed active lower coordinate is zero. All feedback terms in the passive lower updates cost C(E+1/M+xi) by the bounded normalized individual backward fields. For the active lower, matrix and readout updates the reference vector fields differ at the two states by at most this same quantity after accounting for the explicit forcing; in the active lower coordinate there is no factor H' multiplying a state discrepancy. Therefore, for steps ending at or before D,

$$
 E_{k+1}\le(1+Ch)E_k+
 h\left[C(M^{-1}+\xi)+C_M h+
 C\eta\{(1+R)\theta+e^{-cR^2}+|1-b|\}\right].
$$

The coefficient of E_k is independent of R and M. Summation and the prediction comparison give the same expression in brackets times a constant depending only on D,s for the absolute passive prediction gap, with the reference gap bounded by 2xi. First choose R large, theta>0 small, and 0<1−b small so that the terms proportional to eta use less than half of the claimed budget. By [the collision fitting theorem](collision.md) there is a positive eta_0 for this fixed geometry; choose any 0<eta<min(eta_0,1,s/2). Then choose M large and h0 small relative to eta. Finally xi tends to zero in probability. These choices can give strict slack, so the width-first deterministic predictions obey the displayed bound. The collision fitting theorem gives the all-later-step conclusion, after taking the smaller step bound. This completes the proof.

At every node in the delay window the MSE is therefore at least (1−kappa)²(1+b)² eta²/6, by applying the two-coordinate Cauchy–Schwarz inequality to the residual difference. The delay concerns this specified error component; the third prediction can already be close to its target. The theorem gives no plateau of a uniform, angle-independent fraction of the initial total loss.

The [population and scale corollary](population.md) shows that for any finite prescribed upper scale one may choose a single input triple and label direction that fit over the whole scale interval and still exhibit this delay at its upper endpoint.
