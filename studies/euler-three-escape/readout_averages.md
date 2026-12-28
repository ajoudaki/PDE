# Fitting tests from averages of the actual upper features

For the original initialized scale-one triplet write \(V_k:\mathbb R^3\to L^2_{\rm upper}\) for the operator with the three trained upper tanh features as columns. The readout \(w_k\) starts at zero and satisfies \(w_{k+1}=w_k+\eta V_k r_k\), where \(r_k=y-V_k^*w_k\), \(y=(3,4,-5)^\top\), \(a=2/3\), and \(\eta=ah\) for physical step \(h\). All features below come from this original trajectory. The same calculation applies on each width-first population mesh. Write \(M=\sqrt3\), which bounds every \(\|V_k\|_{\rm op}\) since the features have RMS at most one.

For any trial residuals \(\rho_k\) put \(p_k=r_k-\rho_k\) and \(d_k=y-\rho_k-\eta\sum_{j<k}V_k^*V_j\rho_j\). Let \(S_k=\eta\sum_{j<k}V_jp_j\). Then \(p_k+V_k^*S_k=d_k\) and
\[
 \|S_N\|^2\le
 2\eta\sum_{k<N}\langle p_k,d_k\rangle
 -(2-\eta M^2)\eta\sum_{k<N}\|p_k\|^2 .
\]
Indeed, expand \(\|S_k+\eta V_kp_k\|^2-\|S_k\|^2\) and sum. For \(\eta M^2<2\) and \(\|v\|_{\eta,N}^2=\eta\sum_{k<N}\|v_k\|^2\), this gives \(\|p\|_{\eta,N}\le\|d\|_{\eta,N}/(1-\eta M^2/2)\). Completing the square also gives \(\|p_N\|\le\|d_N\|+\|V_N\|_{\rm op}\|d\|_{\eta,N}/\sqrt{2-\eta M^2}\).

## A finite list of feature moments suffices for a second-order readout bound

Interpolate \(V(t)=V_k\) as a piecewise constant function from node zero to a checkpoint \(T=Nh\), with \(V_N\) used for the terminal prediction. Let \(w(t)\) solve the linear equation
\[
 \dot w(t)=aV(t)\{y-V(t)^*w(t)\},\qquad w(0)=0 .
\]
Its homogeneous evolution from \(s\) to \(t\), denoted \(S(t,s)\), is contractive since the generator \(-aV(t)V(t)^*\) is negative semidefinite. The difference between this exact readout and the original Euler readout at \(T\) is at most
\[
 \epsilon_h=\frac{N\eta^2}{2}M^3\|y\|
      \left(1+M\sqrt{\frac{aT}{2-\eta M^2}}\right).
\]
On a single step from \(w_k\) the exact residual is \(\exp(-asV_k^*V_k)r_k\) after elapsed time \(s\). Integrating its difference from the initial residual bounds the local readout error by \(\eta^2 M^3\|r_k\|/2\). Summing uses only contraction. The expansion of the original update gives
\[
 \|w_{k+1}\|^2-\|w_k\|^2
 \le\eta[2\langle y,r_k\rangle-(2-\eta M^2)\|r_k\|^2]
 \le\eta\|y\|^2/(2-\eta M^2),
\]
which supplies the stated residual bound. Thus \(\epsilon_h=O_T(h)\) uniformly on the original programs.

Divide \([0,T]\) into coarse intervals \(I_j=[t_j,t_{j+1}]\) of lengths \(\tau_j>0\), and store their mean operators and scalar variances
\[
 U_j=\tau_j^{-1}\int_{I_j}V(s)\,ds,\qquad
 \sigma_j^2=\tau_j^{-1}\int_{I_j}\|V(s)\|_{\rm HS}^2ds-\|U_j\|_{\rm HS}^2 .
\]
For the piecewise constant data these are finite sums. Start \(\hat w=0\) and solve \(\dot{\hat w}=aU_j(y-U_j^*\hat w)\) on interval \(j\). Write \(R_j=\|y-U_j^*\hat w(t_j)\|\) and \(W_j=\|\hat w(t_j)\|\). Define
\[
 b_j=a^2 M^2\tau_j^2\sigma_j(3R_j+MW_j)
           +a\tau_j\sigma_j^2(W_j+aM\tau_j R_j).
\]
Then the original checkpoint residual obeys
\[
 \boxed{\quad
 \|r_N\|\le \|y-V_N^*\hat w(T)\|
                +\|V_N\|_{\rm op}\big(\epsilon_h+\sum_j b_j\big).
 \quad}                                                            \tag{1}
\]
All surrogate quantities are determined by the \(3\times3\) Gram blocks \(U_i^*U_j,V_N^*U_j,V_N^*V_N\) and the one integrated trace per cell in \(\sigma_j^2\). In fact the surrogate update adds \(U_j\int_0^{\tau_j}a\exp(-asU_j^*U_j)ds\,(y-U_j^*\hat w(t_j))\). This formula is defined for singular Gram matrices as well. One may replace \(\sigma_j\) by any certified upper bound when the integrated trace is unavailable.

To prove (1), put \(E=V-U_j\) on one interval and \(\hat r=y-U_j^*\hat w\). The difference \(w-\hat w\) evolves with the homogeneous generator \(-aVV^*\) and the forcing
\[
 a(E\hat r-U_jE^*\hat w-EE^*\hat w).
\]
The forcing \(a(E\hat r(t_j)-U_jE^*\hat w(t_j))\) integrates to zero on this interval. In the formula for the endpoint difference it can therefore be paired with \(S(T,s)-S(T,t_j)\), whose norm is at most \(aM^2\tau_j\) by integration of the bounded generator and contraction. Its integrated contribution is bounded by \(a^2M^2\tau_j^2\sigma_j(R_j+MW_j)\), since \(\int_{I_j}\|E\|_{\rm op}\le\tau_j\sigma_j\). The surrogate residual contracts within each interval, giving \(\|\hat w(s)-\hat w(t_j)\|\le aM\tau_jR_j\) and \(\|\hat r(s)-\hat r(t_j)\|\le aM^2\tau_jR_j\). The changes in the two linear forcing terms therefore cost at most \(2a^2M^2\tau_j^2\sigma_jR_j\). The quadratic term costs at most \(a\tau_j\sigma_j^2(W_j+aM\tau_jR_j)\). Sum over intervals and include \(\epsilon_h\). No expansion of the hidden-layer flow occurs.

For an RMS Lipschitz feature interpolation of Hilbert–Schmidt speed at most \(L\), the pairwise variance identity gives \(\sigma_j^2\le L^2\tau_j^2/12\). For the stepwise \(V\) with \(\|V_k-V_l\|_{\rm HS}\le Lh|k-l|\), use \(\|V(s)-V(t)\|_{\rm HS}\le L(|s-t|+h)\) in that same identity. Thus the limiting sum of the \(b_j\) on a fixed horizon is \(O_T((\max_j\tau_j)^2)\), uniformly after \(h\downarrow0\). The finite-horizon Lipschitz estimates hold on the original triplet. [Original feature bounds and limit order](triplet_window.md)

## An order-one residual enclosure at time 4

One application of (1) only requires its limiting upper bound at time 4 to be at most \(3\). If the limiting lower bound on the integrated smallest eigenvalue of the **true readout-plus-middle tangent** from 4 to 18 is at least \(9\), the discrete loss inequality of the window theorem gives
\[
 \limsup_{h\downarrow0}\|r_{\lceil18/h\rceil}\|
 \le 3\exp(-2\cdot 9/3)<.00744 .
\]
Combined with a limiting terminal readout Gram minimum eigenvalue of at least \(.20\), this implies the strict entrance inequality and hence fitting. Indeed a terminal residual below \(.008\) allows the middle norm bound \(18.586\) from the original energy balance, giving a residual entrance threshold greater than \(.00759\) in the limit. The same implication holds for certified smaller Gram lower bounds at the actual nodes provided their integrated and terminal thresholds above hold. The ingredients can be checked independently. The only new finite-time target involving predictions is the order-one residual bound at time 4. The two gain conditions and the coarse mean-feature moments still require population enclosures. [Discrete loss and entrance theorem](triplet_window.md) · [Sharper terminal norm bound](overlap_limit.md)

## What point samples alone give

The quadratic order in (1) uses interval means. It does not follow just from projecting onto the span of physical-time point samples. To see the distinction, consider a scalar readout with label one on a fixed horizon \(T\), initialized at zero. Take a uniform point-sampling grid of spacing \(\tau=T/n\), and feature paths \(V_1(t)=v\) and \(V_2(t)=v+L\,{\rm dist}(t,\{j\tau:0\le j\le n\})\). Choose \(L>0\) fixed and \(v>0\) small with \(2(1-e^{-av^2T})<1\). Both paths have the same node values, lie in the same one-dimensional anchor span, and have Lipschitz constant at most \(L\). For sufficiently small \(\tau\) their values are bounded by one.

The first readout is \(w_1=(1-e^{-av^2t})/v\). Subtracting the two readout equations gives
\[
 (w_2-w_1)'=-aV_2^2(w_2-w_1)+a(V_2-v)[1-(V_2+v)w_1].
\]
The square bracket has a strictly positive lower bound for all sufficiently small \(\tau\) by the choice of \(v\). The homogeneous factor is bounded below by \(e^{-aT}\), and \(\int_0^T(V_2-v)=LT\tau/4\). Since \(V_2(T)=v\), their endpoint predictions differ by at least \(c\tau\) for a fixed \(c>0\). Here the complementary projected kernel vanishes identically. This example concerns inference from point samples and the uniform speed bound alone. It makes no assertion about possible original triplet trajectories. The interval means in (1) distinguish the two paths.
