# Delayed fitting of three conflicting pairs at arbitrary label scale

Put \(u(t)=(\cos t,\sin t)\). For \(j=0,1,2\) and \(b=\pm1\) take
\[
 x_{jb}=u(2\pi j/3+b\alpha),\qquad y_{jb}=bs,
 \qquad 0<\alpha<\pi/6,\quad s>0.
\]
Use two trained tanh layers, first weights \(A\) with independent \(N(0,1)\) entries, an independent middle matrix \(W\) with independent \(N(0,1/n)\) entries, zero readout \(w\), output \(f(x)=w^\top\tanh(W\tanh(Ax))/n\), mobilities \((n,1,n)\), and the **unhalved** mean squared loss. Denote the deterministic width limit of that loss at fixed step \(h\) and finite node \(k\) by \(\ell_k\). Use \(\|v\|_n=\|v\|_2/\sqrt n\).

**Results.** Every fixed pair \(s,\alpha\) admits a width-independent \(h_*>0\). For every accuracy \(e>0\) there is a finite \(T\) such that \(\ell_k\le e\) for every \(0<h\le h_*\) and every finite \(kh\ge T\). This includes, for example, \(s=10,\alpha=0.04\) radians. Every affine predictor has mean squared loss at least \(s^2\). For fixed \(s\) and small \(\alpha\), the first time to half the initial population loss lies between \(c_s/\alpha\) and \(C_s/\alpha^2\) for all sufficiently small steps. The allowable step may depend on the angle. At each fixed angle and scale, there are \(D,\gamma>0\) such that for all sufficiently small steps the trained loss divided by the loss with both hidden layers frozen is at most \(D e^{-\gamma kh}\). The rate improvement is strict. The trained population also reaches half loss strictly earlier for all sufficiently small steps. The proof gives no numerical speed factor.

### The signed population observable

Both signed triangles separately sum to zero. Their labels sum to zero together, and \(\sum_{jb} y_{jb}x_{jb}=0\). Expanding the residual square proves the affine lower bound. Oddness allows an input and its label to be reversed together without changing the parameter update. The six sign-corrected inputs \(b x_{jb}\) form a single orbit under rotations by \(2\pi/3\) and the reflection of polar angle \(t\mapsto\pi-t\). For every fixed finite Gaussian program, invariance under these isometries gives a common population signed prediction \(F=b f(x_{jb})\). In particular, although there are six distinct inputs and every label has full magnitude, the population training residual has one independent component.

For the width comparison use the auxiliary scalar observable \(F=\langle w,d\rangle_n\), where \(d=\sum_{jb} b V_{jb}/6\) and \(V_i=\tanh(WH_i),\ H_i=\tanh(Ax_i)\). Train \(F\) toward \(s\) by steps of its mobility gradient, of length \(\delta=2h(s-F)\). This is the factor for unhalved MSE. The actual network and auxiliary programs have identical predictions and fields in their joint population law by induction on each fixed node. The input permutation makes all six signed limiting predictions equal at that node, so all coefficients of the next actual update agree with the auxiliary coefficients. The initialized matrix and transpose reuse are exactly those in the finite Gaussian program. The proof for a finite transitive orbit is in the [scalar ascent theorem](scale_global.md) and the [width identification](population.md). Finite-width simulation need not possess the population symmetry.

### Size of the learning signal at initialization

Write \(c_\alpha=\lim_{n\to\infty}\|d_0\|_n^2\) in probability. Conditional Gaussian averaging gives the initial angular covariance \(\kappa(\cos t)\) of a pair of upper features. Specifically, for standard normal \(G,G'\) of correlation \(r\), write \(q_v(r)=\mathbb E[\tanh(\sqrt v G)\tanh(\sqrt v G')]\), and \(v=q_1(1)\). Then \(\kappa(r)=q_v(q_1(r)/v)\). Gaussian Hermite expansion gives \(q_v(r)=\sum_{k\text{ odd}} a_k^2 r^k\), where \(a_k\) are the orthonormal Hermite coefficients of tanh at variance \(v\). The identity for a pair of Hermite polynomials follows by taking coefficients in the joint Gaussian exponential generating function. Square summability extends the identity to tanh and gives absolute convergence at the endpoints. The linear term is positive at either variance. The cubic coefficient for variance one is nonzero since
\[
\mathbb E[(G^3-3G)\tanh G]=\mathbb E[(G^2-1)\operatorname{sech}^2G]<0 .
\]
The equality is Gaussian integration by parts, and the strict inequality is the covariance of strictly oppositely ordered functions of \(|G|\). Thus \(\kappa\) has nonnegative odd-power coefficients and a strictly positive cubic coefficient. Each cosine power has nonnegative cosine Fourier coefficients. Consequently \(\kappa(\cos t)=\sum_l a_l'\cos(lt)\) with \(a_l'\ge0, a_3'>0\). Averaging the signed complex exponential over the six inputs gives \(i\sin(l\alpha)\mathbf1_{3\mid l}\). Hence
\[
 a_3'\sin^2(3\alpha)\le c_\alpha
 =\sum_{3\mid l} a_l'\sin^2(l\alpha)\le\sin^2\alpha .
\]
For the upper bound, each paired upper-feature difference has limiting RMS at most \(2\sin\alpha\). Tanh is 1-Lipschitz, the conditional Gaussian upper difference has variance equal to the lower squared difference, and the initial lower preactivation difference has RMS \(2\sin\alpha\). Apply the triangle inequality to the three differences divided by six. In particular \(c_\alpha\asymp\alpha^2\) at zero. The finite-orbit scalar theorem with initial variance floor \(c_\alpha/2\) gives the all-later-node fitting conclusion. Its uniform time to residual \(s/\sqrt2\) is \(O_s(1/c_\alpha)\) after translating from half-sum to mean-loss time.

### Why a full-loss plateau can be arbitrarily long

Let \(u=\sum\delta\) denote ascent time in the auxiliary program. Work on the initialization event \(\|A_0\|_F/\sqrt n,\|W_0\|_{\rm op}\le D_0\) for a fixed sufficiently large \(D_0\), which has probability tending to one. Fix an ascent horizon \(S\). Denote the three gradient blocks of the signed mean \(F\) in the training metric by \(g_w,g_W,g_A\), and write \(d_{\max}\) for the maximal ascent step. There is one projection \(P\) onto retained lower rows throughout this horizon with the following prefix estimates:
\[
 \begin{split}
 \sqrt{\#\{\text{discarded rows}\}/n}&\le L_S/R,\\
 E_q:=\sum_{j<q}\delta_j\big(\|g_{w,j}\|_n^2+\|g_{W,j}\|_F^2
             +\|P g_{A,j}\|_F^2/n\big)
 &\le F_q+L_S[(1+S)/R+S R d_{\max}].
 \end{split} \tag{1}
\]
Here \(R\ge1\), and constants are independent of width, mesh and angle. To see the second estimate, retain all three squared gradients in the proof of the projected ascent inequality (1) of the [scalar theorem](scale_global.md). The upper two linear terms are precisely the full readout and middle squares up to \(O_S(\delta/R)\). The retained linear lower term is exactly \(\delta\|Pg_A\|_F^2/n\). The retained Taylor error is \(O_S(R\delta^2)\) and replacing the projected signed mean by the actual mean costs \(O_S(1/R)\) at either endpoint. Selecting the good rows for the entire horizon makes these estimates valid for every prefix. The initial mean is zero. This uses no assumption on the actual maximum backward coordinate.

Stop at the first \(|F|\ge\alpha\) or the first crossing of \(u=c/\alpha\), whichever occurs first. Work within \(S=c/\alpha+1\). On this fixed horizon the a priori ascent bounds give \(|\Delta F|\le L_S\delta\). Choose \(R\) so the discarded square-root fraction is at most \(\alpha\) and the first error in (1) is below \(\alpha/8\). Then choose steps so the remaining error and the one-step output jump are each at most \(\alpha/8\), and the ascent-time overshoot is at most \(c/\alpha\) and at most one. These choices are uniform in width. They apply throughout the stopped segment since the departing physical steps have \(\delta=2h(s-F)\le2h(s+\alpha)\). For small \(\alpha<s/2\) the steps there are positive. At any candidate exit node \(F_q\ge-\alpha/4\) and \(E_q\le2\alpha\). By Cauchy–Schwarz each of
\[
 \|w_q\|_n,\qquad\|W_q-W_0\|_F,\qquad
 \|P(A_q-A_0)\|_F/\sqrt n
\]
is at most \(\sqrt{u_q E_q}\le2\sqrt c\). For the signed mean feature norm, apply contraction of the two activations to each pair on the retained rows and bound each omitted lower-feature difference pointwise by two. This gives
\[
 |F_q|\le 2\sqrt c\,(D_0+2\sqrt c)
          [\sin\alpha\,(D_0+2\sqrt c)+\alpha].
\]
A fixed positive \(c\) sufficiently small in terms of \(D_0\) makes this less than \(\alpha/2\). Thus a threshold exit cannot occur before \(u=c/\alpha\), including a simultaneous exit. Physical ascent speed up to this time is at most \(2(s+\alpha)\). After passage to the fixed-node population limit this proves the stated lower bound, since halving the initial squared loss requires \(F\ge s(1-1/\sqrt2)\). In fact the signed prediction stays within \(\alpha\) of zero throughout the certified time window.

### A strict rate improvement from training the hidden layers

In the population with frozen hidden features, the signed prediction is common on the orbit and the readout updates along \(d_0\). Its loss is exactly \(s^2(1-2h c_\alpha)^{2k}\). For the actual trained network we obtain a strictly larger asymptotic exponent at each fixed angle and scale.

Write \(B=\|w\|_n^2, C=\|d\|_n^2, M=g_W\). On any bounded ascent interval, piecewise linear interpolants of \(F,B,C,\|M\|_F\) are uniformly bounded and Lipschitz. The last assertion follows by expanding
\[
 M=\frac{1}{6n}\sum_i b_i^{\rm sign}
       [w(1-V_i^2)]H_i^\top ,
\]
where \(b_i^{\rm sign}=y_i/s\). The bounded readout supremum and bounded middle operator norm on that interval give the required increment estimate. Along a subsequence as maximal ascent step tends to zero these four scalars converge uniformly. In the limit \(B'=2F, F^2\le BC\), and \(F'\ge C+\|M\|_F^2\) almost everywhere (the last symbol denotes the scalar limit). For the last inequality apply the retained-square estimate on any subinterval, first pass to the small-mesh limit at fixed \(R\), then send \(R\to\infty\). The ascent expansions at zero give \(F(u)=c_\alpha u+O(u^2)\), \(B(u)=c_\alpha u^2+O(u^3)\) in limits from typical initializations. As in the scalar theorem \(F>0,B>0\) for \(u>0\).

There is a fixed \(m_\alpha>0\) and a small \(v>0\) on which every such limit satisfies \(\|M(u)\|_F\ge m_\alpha u\). Indeed \(w=u d_0+O(u^2)\) in normalized norm, and \(M=u M_1+O(u^2)\) in Frobenius norm where \(M_1\) is the displayed matrix evaluated with initial features and with \(w=d_0\). All remainders follow from bounded ascent increments, with \(\|d_0\|_\infty\le1\). The initialized lower Gram has a positive deterministic spectral floor in the width limit. The six unoriented input lines are distinct. When a generic planar direction crosses the normal line to an input, its chamber sign vector changes in that coordinate alone. These sign vectors span six dimensions, and taking large multiples within each chamber approximates them by tanh rows. Full support of the planar Gaussian gives the floor. Let \(\lambda>0\) be half that limiting smallest eigenvalue. On the corresponding high-probability event the Frobenius square of \(M_1\) is at least
\[
 \frac{\lambda}{36}\sum_i\|d_0(1-V_{i,0}^2)\|_n^2 .
\]
This follows by writing the matrix as the product of the signed backward and lower-feature arrays. The lower bound stays positive with probability tending to one. In fact \(\|d_0\|_n^2\to c_\alpha>0\), \(\|d_0\|_\infty\le1\), and \(\|W_0 H_{i,0}\|_n\le D_0\). Removing the coordinates with \(|(W_0H_{i,0})_r|>R\) loses at most \(D_0^2/R^2\) of the squared mass of \(d_0\). The gate is at least \(\operatorname{sech}^2 R\) elsewhere. This proves the claimed uniform positive slope.

Set \(Q=F^2/B\) at positive ascent time. Then
\[
 Q'=\frac{2F}{B}(F'-Q)\ \ge\ \frac{2F}{B}\|M\|_F^2,\qquad
 C\ge Q,\qquad Q(0+)=c_\alpha .
\]
Choose \(v\) smaller if necessary so \(F<s/2\) up through \(2v\) for all sufficiently fine meshes. Every physical trajectory reaches \(v\) in bounded time since its deficit is at least \(s/2\) there. The strict slope estimate integrated on \([v/2,v]\) now gives \(Q(v)\ge c_\alpha+2\xi\) for some fixed \(\xi>0\), uniform across limiting curves: \(F\ge c_\alpha u, B\le u^2\). As \(Q\) is nondecreasing, \(C\ge c_\alpha+2\xi\) on the remaining ascent interval. The scalar theorem supplies a single finite ascent horizon containing the entire physical trajectory for sufficiently small steps. Compactness on this horizon yields \(C_j\ge b:=c_\alpha+\xi\) at every mesh node with \(u_j\ge v\), for sufficiently small mesh on typical initializations. More explicitly, failure for arbitrarily fine meshes on sequences with convergent initial \(C_0\to c_\alpha\), the indicated lower Gram bound and norm bounds would give a contrary limiting curve. This also proves a common positive step bound and sufficient initialization tolerance by contradiction. The fixed-program comparison passes the ensuing deterministic inequalities to population.

To check the exponent for discrete training, choose \(c_\alpha<b_1<b\). Let \(a\) bound the positive deficit \(s-F_p\) at a node after \(v\). All deficits have a common upper bound from the ascent horizon. On a prefix whose departing deficits are at most \((1+2\nu)a\), the projected scalar increment estimate with \(R=A/a\) yields
\[
 s-F_q\le s-F_p-b_1\sum_{j=p}^{q-1}\delta_j+\nu a .
\]
Here \(A\) is chosen large and then \(h\) small, uniformly over all such \(a\): the coefficient error is at most \(L[a/A+2(1+2\nu) A h]\) and the endpoint error is at most \(La/A\). The estimate excludes a first upward exit. Until the first deficit below or equal to \(\theta a\), where \(0<\theta<1\), one has \(\delta_j>2h\theta a\). The duration of this stage is therefore bounded by \((1-\theta+\nu)/(2b_1\theta)+h\), including its last step. Choose any \(2c_\alpha<\lambda_*<2b_1\), then choose \(\theta\) sufficiently close to one, \(\nu>0\) sufficiently small, and finally \(h_*\) sufficiently small that the stage duration is at most \(\log(1/\theta)/\lambda_*\). Iteration gives a uniform residual bound \(D_1 e^{-\lambda_*kh}\). Since \(-\log(1-2hc_\alpha)/h\to2c_\alpha\), shrinking \(h_*\) gives the claimed exponential bound on the ratio of squared losses.

For completeness the same argument yields a strict time advantage at half loss, where an asymptotic rate alone would not suffice. In each fine-mesh subsequential limit the physical clock satisfies \(du/dt=2(s-F)\). This follows by summing the exact Euler clock increments on compact intervals; the interpolated scalar curves and clocks are uniformly Lipschitz there. Up to half loss, \(s-F\ge s/\sqrt2\) and \(F\) is nondecreasing. In particular
\[
 \frac{d}{dt}\log\frac{s}{s-F}=2F'(u)\ge 2c_\alpha .
\]
Choose \(v\) above small enough to keep \(F<s(1-1/\sqrt2)/2\) through \(2v\), uniformly. On the ascent interval \([v,2v]\), \(F'(u)\ge c_\alpha+2\xi\). Its physical duration is at least \(v/(2s)\). Every limiting curve therefore has a fixed positive excess in the integrated logarithmic gain before reaching half loss. Its crossing is uniformly earlier than the frozen limiting time \(\log 2/(4c_\alpha)\). The baseline positive derivative gives a strict margin below half loss at an intermediate physical time common to the limiting curves. Compactness transfers this margin to all sufficiently small Euler steps, whereas the first frozen Euler crossing time tends to the frozen limit. This proves the strict crossing order.

### An obstruction when the two magnitudes split

For the same six directions, increase one triangle's absolute label to \(s+\tau\) and decrease the other's to \(s-\tau\), with \(0<\tau<s\). There are bounded states with strictly positive loss at which **all three** gradient blocks vanish. Such states can even retain the initialized Gaussian middle matrix up to bounded-rank correction. This gives a concrete failure of an argument based solely on available width, a retained Gaussian bulk, and bounded weights.

Work in sign-corrected coordinates, so the two label values are positive. After a rotation and permutation, the two triangles have angles \(2\pi j/3\pm\beta\) with \(\beta=\pi/6-\alpha\). At widths divisible by six choose the lower weight rows equally often in the three directions \(u(2\pi j/3)\), with any common fixed positive length \(a\). Reflection about each lower weight's axis exchanges the two triangles, so the sums of its three activations on either triangle are equal. Every sample also has the same average lower activation \(m\ne0\). Indeed the three preactivations sum to zero, none vanishes at \(0<\beta<\pi/6\), and the sum of their tanhs equals minus the product of their tanhs by the addition formula for sinh.

Choose an upper vector \(z\) with half its entries equal to 1 and the others to 2. Put \(W_*=z\mathbf1^\top/(nm)\). Then \(W_*H_i=z\) for every input. A readout taking two corresponding values can satisfy simultaneously
\[
 \langle w,\tanh z\rangle_n=s,\qquad
 \langle w,z\operatorname{sech}^2 z\rangle_n=0.
\]
The equations are independent since \(\tanh t/(t\operatorname{sech}^2 t)=\sinh(2t)/(2t)\) differs at 1 and 2. Set \(b=w\operatorname{sech}^2z\). Let \(P_H\) and \(P_b\) be orthogonal projections onto the span of the six lower feature columns and the span of \(b\), respectively. For any initialized Gaussian middle matrix \(W_0\) use the state
\[
 W=W_*+(I-P_b)W_0(I-P_H).
\]
It preserves \(WH_i=z,\ W^\top b=0\), and \(W-W_0=W_*-P_bW_0-(I-P_b)W_0P_H\) has rank at most eight with bounded operator norm on the usual high-probability event. The predictions are all \(s\). The two triangle residuals are \(+\tau\) and \(-\tau\). Their readout gradients cancel because all upper features agree. The middle gradients cancel because the lower sums agree and the upper backward vectors all equal \(b\). Every lower gradient already vanishes because \(W^\top b=0\). Thus the MSE is exactly \(\tau^2\) at every such width and all subsequent nodes from this constructed state. The construction changes the first weights and the readout as well as the middle matrix. Whether canonical Gaussian initialization and zero readout can approach any such state under the prescribed training is a separate question.

### Numerical test

The [direct simulation](paired_orbits.py) tests whether the close conflicting pairs also slow the matched frozen network and whether enabling both hidden layers accelerates the actual fit. All six residuals are evaluated separately at finite width. The time unit is unhalved mean squared loss. The grid uses \(s=10\), half-angles \(0.16,0.08,0.04\) radians, and width/seed/step combinations \((96,2718,0.012),(192,2718,0.012),(96,1618,0.012),(96,2718,0.006)\). The frozen crossing is obtained from the exact six-dimensional initialized Gram recurrence up to floating-point arithmetic. At \(0.04\) the four trained half-loss crossings ranged from 6.474 to 8.004 and frozen crossings from 1651.86 to 2674.698. These are finite-width observations. The population rate comparison above is analytic. Its constant and its asymptotic advantage as the angle closes have no measured numerical lower bound. [All crossing records](../../data/generated/euler-three-escape/paired-orbits/)

For example, run `OPENBLAS_NUM_THREADS=1 python studies/euler-three-escape/paired_orbits.py 192 2718 0.012` from the checkout root.
