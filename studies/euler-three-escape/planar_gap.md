# A planar three-sample fitting neighborhood at every scalar amplitude

Let \(a_i=Ax_i,\ q_i=\phi(a_i),\ z_i=Wq_i,\ v_i=\phi(z_i),\ f_i=\langle w,v_i\rangle_n\), where \(\phi=\tanh,\ \langle d,e\rangle_n=d^\top e/n\). Set \(g=\phi'=1-\phi^2,\ b_i=w g(z_i),\ c_i=W^\top b_i\), with coordinatewise operations. Use the canonical Gaussian \(A_0,W_0\), \(w_0=0\), and mobilities \(n,1,n\). Write \(\|d\|_n^2=\langle d,d\rangle_n\), and use the loss \(\frac12\sum_{i=1}^3(f_i-y_i)^2\). A common loss multiplier rescales the time step. Work in the plane. For each fixed \(s>0\) the reference data are
\[
u_1=e_1,\qquad u_2=e_2,\qquad u_3=(e_1+e_2)/\sqrt2,\qquad y^*=(s,-s,0).
\]

**Theorem.** There are positive constants \(\delta_s,h_s,T_s,\kappa_s\) such that every unit planar triple and labels with \(\max_i|x_i-u_i|+|y-y^*|<\delta_s\) fit with probability tending to one as width goes to infinity under full simultaneous Euler descent. This holds for every deterministic choice of steps \(0<h=h_n\le h_s\). At \(k=\lceil T_s/h\rceil\) the residual satisfies \(\|f_{k+j}-y\|_2\le e^{-\kappa_shj}\|f_k-y\|_2\) for every \(j\ge0\), and all blocks converge at each width on the event.

For example fix \(x_1=e_1\), \(x_2=(\sin\theta_s,\cos\theta_s)\), \(x_3=(x_1+x_2)/|x_1+x_2|\) and \(y=(s,-s,\epsilon_s)\), with sufficiently small positive \(\theta_s,\epsilon_s\). All three pairwise correlations are positive, every label is nonzero, and all three samples enter the loss with equal weight. For every linear predictor \(\ell\), the exact identity \(\ell(x_3)=[\ell(x_1)+\ell(x_2)]/|x_1+x_2|\) shows it cannot fit these data. Finite-dimensional least squares gives the positive Euclidean residual floor \(\epsilon_s/\sqrt{1+2/|x_1+x_2|^2}\) for linear predictors. The parameters specifying the neighborhood may depend on \(s\).

## The scalar reference

Run ascent for \(F=(f_1-f_2)/2\), using only coordinates \(u_1,u_2\), with \(u\) its ascent time. Put \(P(t)=\int_0^t\cosh^2 z\,dz\). Then \(Y_i=P(a_i)\) has \(Y_1'=c_1/2,\ Y_2'=-c_2/2\). The other equations are \(W'=(b_1q_1^\top-b_2q_2^\top)/(2n)\), \(w'=(v_1-v_2)/2\). At the third probe always use the raw linear relation \(a_3=(a_1+a_2)/\sqrt2\). The maps taking \(Y_1,Y_2\) to \(q_1,q_2,q_3\) are globally Lipschitz in normalized Euclidean norm because \(P^{-1}\) and \(\phi\) are 1-Lipschitz. Superscripts \(*\) below indicate the scalar reference.

The scalar identities proved in [the three-input continuation](continuation.md) apply to \(F=\langle w,(v_1-v_2)/2\rangle_n\). In particular \(\|(v_1-v_2)/2\|_n^2\) stays above its initial value \(C_0\). This value converges to \(c/2>0\), where \(c=\mathbb E\tanh^2(\sqrt{\mathbb E\tanh^2(G)}\,G)\) for standard normal \(G\), by the Gaussian row law. On \(C_0\ge c/4,\ \|W_0\|_{\rm op}\le L\), take \(S=4s/c\). Physical time is \(du/dt=2(s-F)\), so \(s-F(t)\le s e^{-2C_0t}\) and \(u\le S\). Over \([0,S]\), \(\|w\|_\infty\le S,\ \|W\|_{\rm op}\le L+S^2/2,\ \|c_a\|_n\le C_s\) also for the untrained probe. The operator norm event has probability tending to one for fixed large \(L\).

## Independent lower sign patterns

Let \(\Gamma_{ab}=\langle q_a,q_b\rangle_n\) for all three probes. The two-axis scalar flow admits the column deletion argument of [the orthogonal finite-horizon comparison](stability.md). Specifically delete lower coordinate \(j\), evolving the remaining two transformed axes and evaluating the third through \(P^{-1}\). Its upper \(b_i^{(-j)}(u)\), for *each* \(i=1,2,3\), is independent of the Gaussian initial column \(W_{0,:j}\) and the lower row \(A_{0,j:}\). Extending the deleted features by zero, the estimated differences \(\|b_i-b_i^{(-j)}\|_n=O_s(n^{-1/2})\) follow from the transformed two-axis Grönwall comparison. For \(i=3\) the required difference of \(q_3\) on retained coordinates is bounded by the sum of the two transformed differences, since \(q_3=\phi((P^{-1}(Y_1)+P^{-1}(Y_2))/\sqrt2)\). The missing coordinate is bounded by one. Also the trained increment in the \(j\)th column has Euclidean norm \(O_s(n^{-1/2})\) by its rank-one updates. Thus on the good matrix event, uniformly in \(u\le S\),
\[
|c_{i,j}(u)-W_{0,:j}^\top b_i^{(-j)}(u)|\le C_s.
\]
Conditionally on the entire deleted trajectory and the lower row, \(W_{0,:j}^\top b_i^{(-j)}(u)\) is centered Gaussian at each deterministic \(u\) and its variance is at most \(S^2\). The fixed-time bound requires zero temporal independence. In particular Jensen applied to the exponential of a squared time average yields, for sufficiently small \(\alpha_s>0\),
\[
\mathbb E\!\left[\exp\left(\alpha_s
    \Big[\int_0^S |W_{0,:j}^\top b_i^{(-j)}(u)|\,du\Big]^2\right)
       \,\middle|\, A_{0,j:}\right]\le C_s .
\]
Indeed the exponential of the square is convex on \([0,\infty)\), and each integrand at the resulting single time is dominated in conditional exponential moment by \(\exp(\alpha_s S^4G^2)\). The matrix norm event is independent of the lower row. Consequently for some fixed \(B_s\), and all large widths, the probability conditional on any lower row that both active coordinates obey \(\int_0^S |c_{i,j}|\,du\le B_s\) and the matrix norm event holds is at least \(1/2\).

Choose row rectangles of fixed positive Gaussian probability centered at \(R(1,1), R(2,-1), R(1,-2)\), each of side at most one. On the conditional event just established,
\[
|a_{i,j}(u)-a_{i,j}(0)|
\le |Y_{i,j}(u)-Y_{i,j}(0)|\le B_s/2\quad(i=1,2).
\]
Thus the two axes and their normalized sum preserve the signs, with magnitudes diverging as \(R\to\infty\), uniformly over the ascent interval. The three resulting sign vectors are \(\sigma^1=(1,1,1),\ \sigma^2=(1,-1,1),\ \sigma^3=(1,-1,-1)\). Their span is \(\mathbb R^3\), so \(d_0=\min_{|v|=1}\max_k|v\cdot\sigma^k|>0\). Taking \(R\) so that each row feature differs from its prescribed sign vector by less than \(d_0/2\), and letting \(p>0\) be half the smallest rectangle probability, gives \(\mathbb E\Gamma(u)\succeq p(d_0/2)^2 I_3\) at each time, uniformly in large widths and in \(u\le S\).

The concentration argument in [the finite-horizon comparison](stability.md) applies to all entries of \(\Gamma\) and all three predictions. In the transformed variables \(q_3\), hence \(v_3,b_3,c_3\), is Lipschitz with the same width-independent type of estimates as the two active probes. Clipping the two initial Gaussian lower coordinates and projecting \(W_0\) onto a spectral norm ball gives \(O_{s,R}(n^{-1/2})\) Lipschitz constants in the standard Gaussian arrays. Removing the clips uses \(\mathbb E P(G)^2<\infty\). A temporal mesh is valid since the probes have bounded normalized speeds on the good event. Hence \(\inf_{u\le S}\lambda_{\min}(\Gamma(u))\ge\gamma_s>0\) with probability tending to one. Swapping the two input axes and negating the readout is an isometry preserving the initial law, \(F\), and its ascent equation. It sends \((f_1,f_2,f_3)\) to \((-f_2,-f_1,-f_3)\). The expectation identities and uniform concentration imply
\[
\xi_n:=\sup_{u\le S}(|f_1-F|+|f_2+F|+|f_3|)=o_{\mathbb P}(1).
\]
This justifies treating the third gradient coefficient as zero on the scalar reference, to this precision.

For every \(i=1,2,3\), when \(F\ge s/2\), \(\|w\|_n\ge s/2\). Deleting rows \(|z_i|>R'\) costs at most \(S^2\|W\|_{\rm op}^2/(R')^2\) in squared readout norm. Therefore \(\|b_i\|_n\ge\beta_s>0\) for a deterministic large \(R'\). The middle tangent Gram \(K^{W}_{ab}=\Gamma_{ab}\langle b_a,b_b\rangle_n\) then satisfies \(K^W\succeq\gamma_s\beta_s^2 I_3\). In fact each upper-row term is the congruence of \(\Gamma\) by the diagonal matrix of that row's \(b_i\), averaged over rows. This produces the full three-direction gradient bound while the third reference target vanishes.

## Tail estimates used in finite-time stability

At fixed \(M\) and large width, with probability tending to one, the two-axis scalar reference obeys
\[
\begin{aligned}
\frac1n\#\{j:\max_{i=1,2}\int_0^S |c_{i,j}(u)|\,du>M\}
 &\le C_s e^{-d_s M^2},\\
\sup_{u\le S}\max_{i=1,2,3}
 \|(|c_i(u)|-M)_+\|_n &\le C_s e^{-d_s M^2}.
\end{aligned}
\]
Here and below the statement for \(M\) concerns all sufficiently large fixed \(M\), and constants may be enlarged or decreased. For the first line, use a soft indicator equal to zero at integrals \(\le M-1\) and one at integrals \(\ge M\), with a Lipschitz interpolation between. The column deletion and the exponential moment bound control its expectation by \(C_s e^{-d_sM^2}+o_n(1)\). Its centered value tends to zero in probability as in the preceding concentration proof because taking an integrated absolute value is Lipschitz in the time integral of the normalized norms of the backward-field differences. For the second line apply the same argument to the squared positive part of a fixed-time field, using Gaussian tails of \(W_{0,:j}^\top b_i^{(-j)}\). The complement of the good matrix event contributes \(o_n(1)\) by the fourth-moment bound on the Gaussian operator norm, since \(\|c_i\|_n\le S(\|W_0\|_{\rm op}+S^2/2)\). A finite temporal mesh and the bounded normalized speeds of \(c_i\) give the stated uniform result. One can choose the mesh after fixing \(M\), using an error smaller than the displayed exponential. The constants need no uniformity as \(s\to\infty\).

## Planar transfer through a fixed time

Couple initial matrices. Put \(\delta=\max_i |x_i-u_i|+|y-y^*|\). For a small such perturbation \(x_1,x_2\) are a basis and \(x_3=l_1x_1+l_2x_2\), where \(\max_i|l_i-1/\sqrt2|=O(\delta)\) by inversion of a two-dimensional matrix in a fixed neighborhood of the identity. Write \(p_{i,k}=y_i-f_{i,k}\) for the Euler coefficients and \(G_{ij}=x_i^\top x_j\). The physical scalar reference coefficients are \(p_1^*=s-F,\ p_2^*=-(s-F),\ p_3^*=0\). In particular \(y_i^*-f_i^*\) differs from \(p_i^*\) by at most \(\xi_n\). For each active reference axis define \(Q_i^*(t)=p_i^*(t)c_i^*(t)\). Its coordinatewise integrated absolute value in physical time is at most \(\frac12\int_0^S|c_i^*(u)|\,du\). For any fixed \(T\), all constants independent of width and step below may depend on \(T,s\).

Linearly interpolate the updated parameters. Through time \(T+1\), bounded activations give \(\|w\|_\infty\le C_{s,T}\) directly from the readout Euler recursion \(|p_{i,k}|\le |y_i|+\|w_k\|_\infty\). Then the rank-one middle update bounds \(\|W\|_{\rm op}\), and \(\|c_i\|_n\le C_{s,T}\). Every within-step displacement of \(w,W,a_i,q_i,v_i,b_i,c_i,f_i\) has size \(O(h)\) in the respective normalized Euclidean, operator, or scalar norm.

For \(M\) fixed and large, let \(I\) be the set of lower rows where both \(\int_0^{T+1}|Q_i^*(t)|\,dt\le M\). The tail estimate just proved controls the square root of the complement fraction by \(\tau_M=C_s e^{-d_sM^2}\) with probability tending to one. Write \(P_I\) for projection onto those rows. At time \(t\), set
\[
D(t)=\|w(t)-w^*(t)\|_n+\|W(t)-W^*(t)\|_{\rm op}
       +\sum_{i=1,2}\|P_I(a_i(t)-a_i^*(t))\|_n .
\]
The normalized differences of all \(q_i\) are at most \(C(D+\tau_M+\delta)\). On the good rows this follows for \(i=3\) from its expression in the actual and reference bases, the bound on \(\|a_{1,2}^*\|_n\), and Lipschitz continuity of \(\phi\). On the other rows the feature differences are bounded by two. Expanding the definitions transfers this to \(z_i,v_i,b_i,c_i,f_i\) in their respective norms, with adjusted constants. In particular at \(t\in[kh,(k+1)h)\),
\[
|p_{i,k}-p_i^*(t)|\le C(D(t)+\tau_M+\delta+h+\xi_n).
\]

For \(i=1,2\) the actual interpolated axis solves
\[
\dot a_i=g(a_i)Q_i^*+E_i,\qquad
E_i=\sum_j G_{ij}p_{j,k}g(a_{j,k})c_{j,k}-g(a_i)Q_i^* .
\]
The other active axis contributes \(O(\delta)\) in normalized Euclidean norm because the two actual axes are nearly orthogonal. The third contribution is bounded by \(C|p_{3,k}|\), which is \(O(D+\tau_M+\delta+h+\xi_n)\) since \(p_3^*=0\). In the diagonal term separate \(g(a_{i,k})(p_{i,k}c_{i,k}-Q_i^*)\) from \([g(a_{i,k})-g(a_i)]Q_i^*\). For the latter use the \(O(h)\) normalized within-step gate difference on \(|Q_i^*|\le M\) and the pointwise bound two outside; enlarge constants in \(\tau_M\) to absorb \(\||Q_i^*|\mathbf1_{|Q_i^*|>M}\|_n\) by the instantaneous tail estimate at \(M/(2\max(1,s))\). This proves
\[
\|E_i(t)\|_n\le C\,[D(t)+\delta+\xi_n+\tau_M+(1+M)h].
\]

For each row and active \(i\), the reference-forced equation \(\dot a=g(a)Q_i^*\) has propagator \(P^{-1}(P(a)+\int_v^tQ_i^*)\). As proved in [the continuation argument](continuation.md), its initial-value derivative is at most \(1+2\int_v^t|Q_i^*|\); the identity \((P'\circ P^{-1})'=2\tanh\circ P^{-1}\) gives the bound. On the retained rows, variation of constants yields
\[
\|P_I(a_i(t)-a_i^*(t))\|_n
\le(1+2M)\left[\|a_i(0)-a_i^*(0)\|_n+\int_0^t\|E_i(v)\|_n\,dv\right].
\]
The initial difference is \(O(\delta)\) on the event \(\|A_0\|_{\rm op}/\sqrt n\le L\), which holds with probability tending to one. The readout and matrix velocity differences in their norms are bounded by \(C(D+\tau_M+\delta+h+\xi_n)\) by the same expansions, with \(p_3^*=0\). Upon integration, Grönwall's inequality proves for \(t\le T+1\),
\[
D(t)\le C_{s,T}(1+M)^2 e^{C_{s,T}(1+M)}
   [\delta+h+\xi_n+\tau_M].
\]
The constants in the exponent are independent of \(M\). Since \(\tau_M\) has Gaussian decay, the term multiplying it tends to zero as \(M\to\infty\). Fix \(M\) first for any requested tolerance; then decrease \(\delta,h\), and let \(n\) increase. All stated forward observables and backward \(c_i\) therefore stay arbitrarily close to their physical references through \(T+1\) with high probability. In particular the readout supremum of the actual path is bounded at entrance by a constant depending only on \(s\), even when \(T\) is chosen later. Indeed
\[
\|w_k\|_\infty\le\int_0^{kh}\sum_i |p_{i,\lfloor t/h\rfloor}|\,dt
\le \int_0^{kh}2(s-F^*)\,dt+
     C_{s,T}(T+1)\sup_{t\le T+1}(D+\tau_M+\delta+h+\xi_n).
\]
The first term is at most \(S\), and the second can be made less than one by the same order of choices. The actual matrix norm at entrance is likewise bounded by the reference bound plus one.

## A local Euler fitting neighborhood for general planar angles

At a scalar reference state with \(F\ge s/2\), let \(\lambda=\gamma_s\beta_s^2/8>0\). The previous bounds hold uniformly over these reference states. The local distance used here is \(\|w-w^*\|_n+\|W-W^*\|_{\rm op}+\sum_i\|q_i-q_i^*\|_n\); compare all states to the same reference state throughout the following bootstrap. On a radius \(\rho_0\) neighborhood, with bounded readout supremum and matrix norm, the normalized differences \(c_i-c_i^*\) and the middle Gram differences are at most \(C_s\rho_0\). In particular \(K^W\succeq4\lambda I_3\) at sufficiently small radius.

Write \(r_i=f_i-y_i\). If \(\|r\|_2\le1\), a full Euler step obeys \(\Delta a_i=-h\sum_jG_{ij}r_jg(a_j)c_j\); its normalized size is at most \(C_s h\|r\|_2\), and the corresponding estimates hold for the displacements of \(w,W,q_i,z_i,v_i\), also in supremum norm for \(\Delta w\). Put \(S_i\in[0,1]^n\) for the secant slope with \(\Delta q_i=S_i\Delta a_i\). The output expansion using the middle and readout gradients and the exact lower feature increment, proved in [the continuation argument](continuation.md), gives
\[
r\cdot\Delta f=-hr^\top (K^W+K^w)r
  -h\sum_{ij} r_ir_j G_{ij}
       \langle c_i c_j, S_i g(a_j)\rangle_n+O_s(h^2\|r\|_2^3),
\]
where \(K^w_{ij}=\langle v_i,v_j\rangle_n\). Replacing \(S_i\) by \(g(a_i)\) gives a nonnegative lower-layer quadratic form inside the sum, since it is a sum over lower rows of congruences of the input Gram.

The replacement error is small uniformly on the neighborhood. Given a small \(\eta>0\), choose \(B\) so that the reference squared tails give \(\|(|c_i^*|-B)_+\|_n\le\eta\) for every \(i\). The reference estimate ensures this with probability tending to one. For \(J=\{j:\max_i |c_{i,j}|\le R\}\), Chebyshev's inequality gives \(\sqrt{|J^c|/n}\le C_s/R\) and
\[
\|\mathbf1_{J^c}c_i\|_n\le C_s\rho_0+\eta+B C_s/R .
\]
On \(J^c\) Cauchy–Schwarz bounds each replacement pairing by the square of this last bound, since \(|S_i-g(a_i)|\le1\). On \(J\), the scalar Lipschitz derivative bound gives \(|S_i-g(a_i)|\le C_s R h\|r\|_2\), and \(\|c_i\|_n,\|c_j\|_n\le C_s\). Choose \(\eta,\rho_0\) small, then \(R\) large, then \(h\) small to keep the sum of replacement errors below \(\lambda\|r\|_2^2\). These choices depend only on \(s\). The output increment is \(O_s(h\|r\|_2)\); hence for smaller \(h\), the squared residual contracts by a factor at most \(1-\lambda h\).

For every good prefix beginning at residual norm \(\rho\), this entails \(\sum h\|r_k\|_2\le2\rho/\lambda\). The total movements of \(q_i,w,W\) in the local distance, and of \(w\) in the supremum norm, are thus \(O_s(\rho/\lambda)\) including the last update. Choose \(\rho\) small enough to keep a path starting within radius \(\rho_0/2\) inside the permitted neighborhood and to preserve a fixed unit margin on the readout and matrix bounds. The first-exit argument proves exponential residual decay and finite total parameter movement, also for \(A\) by its full raw update. This is an invariant fitting neighborhood at every such reference state.

Choose the entrance time \(T_s\) after fixing these uniform local bounds, so that the scalar residuals \(s-F^*\) are below \(\rho/10\) and \(F^*\ge s/2\) from \(T_s\) onward. The scalar exponential bound permits one deterministic choice. The transfer on \([0,T_s+1]\), the concentration of reference residuals, and sufficiently small \(\delta,h\) put the first node after \(T_s\) inside the invariant neighborhood with probability tending to one. This completes the theorem.

The middle block also moves under this raw three-sample training. At initialization the lower Gram is positive definite with high probability, by the row sign rectangles (the same three patterns persist for nearby directions). The initial upper Gram is positive definite with high probability as well. Conditional on the initial lower features, its rows are \(\phi(Z)\) for a centered Gaussian vector \(Z\) with covariance the empirical lower Gram, independent across upper rows. Positive definite limiting covariance gives positive density on every open box in \(\mathbb R^3\); consequently \(\mathbb E\phi(Z)\phi(Z)^\top\) is positive definite, and the empirical upper Gram converges to it. The first Euler step thus gives \(w_1=h\sum_i y_i v_{i,0}\ne0\). It leaves the hidden blocks at initialization because \(w_0=0\). The residual on sample 1 after this step is nonzero for sufficiently small \(h\), since its initial magnitude is \(s\) and its change is bounded by \(h\sum_i|y_i|\). The second trained increment has
\[
\|\Delta W_1\|_F^2\ge h^2\lambda_{\min}(\Gamma_0)
     \sum_i r_{i,1}^2\|w_1 g(z_{i,0})\|_n^2>0
\]
on the same event, using strict positivity of every tanh gate. This verifies actual hidden training separately from the obstruction to homogeneous linear prediction.

In fact this middle displacement persists as \(h\downarrow0\) on a fixed early physical horizon. Let \(d=\sum_i y_i v_{i,0}\) and \(M=\sum_i y_i(d\,g(z_{i,0}))q_{i,0}^\top/n\). With probability tending to one the two initial Gram bounds above give \(\|d\|_n\ge c_y>0\), while \(\|d\|_\infty\le\sum_i|y_i|\). Since \(\|z_{i,0}\|_n\le L\), truncating to \(|z_{i,0}|\le R\) for fixed sufficiently large \(R\) retains a fixed positive part of \(\|d\|_n^2\). The lower Gram bound then gives \(\|M\|_F\ge c'_y>0\). For early mesh times \(t=kh\le1\), the bounded updates in the finite-time transfer give \(\|w_k\|_\infty=O_y(t)\), \(\|q_{i,k}-q_{i,0}\|_n+\|z_{i,k}-z_{i,0}\|_n+|f_{i,k}|=O_y(t)\). Summing the readout equation gives \(\|w_k-td\|_n=O_y(t^2)\). Hence \(\|b_{i,k}-t d\,g(z_{i,0})\|_n=O_y(t^2)\), using \(\|d\|_\infty<\infty\). The finite sum of rank-one updates gives \(\|\Delta W_k/h-tM\|_F=O_y(t^2)\), with width-independent constants. Summing once more yields
\[
\|W_k-W_0-t(t-h)M/2\|_F\le C_y t^3 .
\]
Choose a fixed sufficiently small \(t_0>0\) and take \(k=\lfloor t_0/h\rfloor\) for all \(h\le t_0/4\). The middle Frobenius displacement is bounded below by a positive constant depending on these data with probability tending to one. This statement concerns the full trained matrix block in its mobility metric.
