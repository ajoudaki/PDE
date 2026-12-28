# A positive physical interval of trained-feature gain on the original triple

Use the unit inputs \(x_1=e_1,x_2=e_2,x_3=(3e_1+4e_2)/5\) and the target \(y=(3,4,-5)^\top\). At width \(n\), let \(X=[x_1,x_2,x_3]\), \(H=\tanh(AX)\), \(Z=WH\), \(V=\tanh Z\), \(f=V^\top w/n\) and \(G=V^\top V/n\). Start with independent Gaussian entries of variance one in \(A_0\), variance \(1/n\) in \(W_0\), and \(w_0=0\). With training norm squared \(\|A\|_F^2/n+\|W\|_F^2+\|w\|_2^2/n\), simultaneous gradient descent on \(E=\|y-f\|^2/3\) takes steps \(\eta J^*(y-f)\), where \(J=Df\), \(h\) is physical step size and \(\eta=2h/3\). At node \(k\), put \(\tau=k\eta\). Superscript \({\rm fr}\) denotes the trajectory which trains the readout with the same update and keeps the hidden weights at initialization.

**Proposition.** There are positive numbers \(C,\tau_0\) and finite, uniform constants in the following remainders. At every separately fixed population node with \(0\le k\eta\le\tau_0\),
\[
\begin{aligned}
 y^\top(G_k-G_0)y
 &=\eta^2k(k-1)C+O(\tau^3),\\
 y^\top(f_k-f_k^{\rm fr})
 &=\eta^3\left[\binom{k}{3}+k\binom{k}{2}\right]C+O(\tau^4).
\end{aligned}
\]
Here the population node is the width limit taken at its own fixed \(h,k\). As the mesh tends to zero at a fixed sufficiently small positive physical time \(t\), the target-direction Gram gain is bounded below by a positive multiple of \(t^2\), and the loss advantage \(E_k^{\rm fr}-E_k\) by a positive multiple of \(t^3\). The same errors cover all the steps to \(t\), without requiring convergence of the trajectories as the mesh tends to zero.

The weakest readout direction also improves. For both the true readout Gram and the signed readout bound obtained by taking the initialization as the snapshot, the small-physical-time coefficient of the least eigenvalue increase lies in \([0.02661537933,0.02661675881]\). The statement uses width first at fixed node, then the small-step lower or upper limit at fixed physical time, and finally physical time tending to zero. The proof below combines the uniform expansion with the [initialized Gaussian coefficient enclosure](overlap_gaussian.md).

**The coefficient.** Write \(g=\tanh'\), set \(u_0=V_0y\) and let \(\langle u,v\rangle_n=u^\top v/n\) for two row fields. For each input \(i\) define \(p_i=W_0^\top(u_0\odot g(Z_{0,i}))\), where \(Z_{0,i}\) is a column. The initial hidden gradient \(\xi=(\xi_A,\xi_W)\) for output pairing \(y^\top f\) evaluated with auxiliary readout \(u_0\) is
\[
 \xi_A=\sum_i y_i [g(A_0x_i)\odot p_i]x_i^\top,
 \qquad
 \xi_W=\frac1n\sum_i y_i [u_0\odot g(Z_{0,i})]H_{0,i}^\top .
\]
Holding \(u_0\) fixed during differentiation gives
\[
 C_n=\|\xi_A\|_F^2/n+\|\xi_W\|_F^2
 =\langle u_0,DV_0[\xi]y\rangle_n .
\]
The [initial Gaussian conditioning calculation](triplet_two_steps.md) gives \(C_n\to C=C_W+C_{\rm mean}+C_{\rm noise}\), the sum of the initial middle square and the two terms in the initial bottom square. In particular \(C>0\). Indeed the initial lower Gram is positive definite, \(u_0\) has positive limiting second moment and every top gate is positive, so the middle square has positive limit. The same Gaussian calculation gives bounded empirical fourth moments for the three \(p_i\) on events of probability tending to one. Their limiting row variables are sums of bounded conditional means and Gaussians of fixed variance. We work on these events intersected with \(\|W_0\|_{\rm op}\le4\).

**Uniform small-time expansion.** For a row matrix \(F\) let \(\|F\|_{p,n}=(n^{-1}\sum_j\|F_{j,:}\|_2^p)^{1/p}\). The fixed number of columns is absorbed in constants. All estimates in this proof are uniform in width and in the number of nodes on the stated events. At node \(j\) put \(v=j\eta\). The readout update and bounded \(V\) give \(\|w_j\|_\infty=O(v)\) and \(\|f_j\|=O(v)\) for bounded small \(v\), by discrete Grönwall. The middle update therefore has Frobenius norm \(O(\eta v)\). This bounds \(\|W_j\|_{\rm op}\) and then also bounds the bottom update in \(\|\cdot\|_{2,n}\) by \(O(\eta v)\) through the transpose formula. Summing proves \(O(v^2)\) displacement for both hidden blocks in their training norm and for \(H,Z,V\) in normalized RMS. Summing the readout updates now yields \(w_j=v u_0+O_{2,n}(v^2)\), where the subscript gives the norm of the remainder.

The hidden update divided by \(\eta\) equals \(v\xi+O(v^2)\) in the hidden training norm. For the middle block this follows by the product expansion using bounded activations, the RMS estimate on \(w_j-vu_0\), and \(y-f_j=y+O(v)\). For the bottom block, the evolving transpose field \(W_j^\top[w_j\odot g(Z_{j,i})]\) differs from \(v p_i\) by \(O_{2,n}(v^2)\). Multiplication by the evolving bottom gate costs at most this same error. For the leading \(v p_i\), the bounded gate difference \(g(A_jx_i)-g(A_0x_i)\) has RMS \(O(v^2)\) and hence fourth norm \(O(v)\). Hölder's inequality with the initial fourth norm of \(p_i\) bounds the gate replacement error by \(O_{2,n}(v^2)\).

Put \(a_j=\binom j2\eta^2\). Summing gives \((A_j,W_j)=(A_0,W_0)+a_j\xi+O(v^3)\) in the hidden norm. The rows of \(\xi_A\) have bounded fourth norm. Lipschitz continuity first removes the \(O_{2,n}(v^3)\) perturbation in the lower preactivation, and the Taylor remainder of the leading displacement costs \(O_{2,n}(a_j^2)\). It follows that \(H_j=H_0+a_j g(A_0X)\odot(\xi_AX)+O_{2,n}(v^3)\). Multiplication by \(W_j\) yields the corresponding expansion of \(Z_j\) in RMS. The upper tanh Taylor remainder has normalized first absolute moment \(O(v^4)\) by the RMS upper preactivation displacement. Consequently
\[
 V_j-V_0=a_j DV_0[\xi]+O_{1,n}(v^3),\qquad \|V_j-V_0\|_{2,n}=O(v^2).
\]
Pairing with bounded \(u_0\) gives \(\langle u_0,(V_j-V_0)y\rangle_n=a_j C_n+O(v^3)\). The extra quadratic term in the Gram difference is \(O(v^4)\). This proves the first expansion at finite width.

To compare predictions, subtract the true and frozen readout updates. Since \(\|V_j-V_0\|_{2,n}=O(v^2)\), each difference update has RMS at most \(C'\eta(v^2+\|f_j-f_j^{\rm fr}\|)\), for a uniform constant \(C'\). The current prediction difference is bounded by \(C'(\|w_j-w_j^{\rm fr}\|_{2,n}+v^3)\) by the same feature estimate and \(\|w_j\|_{2,n}=O(v)\). Summation and discrete Grönwall give \(\|w_j-w_j^{\rm fr}\|_{2,n}+\|f_j-f_j^{\rm fr}\|=O(v^3)\). Therefore in the pairing of the readout difference with \(u_0\), retaining just \(\eta(V_j-V_0)y\) at each update costs \(O(\eta v^3)\). The sum is \(\eta^3\binom{k}{3} C_n+O(\tau^4)\). The feature difference at the last node contributes \(\langle w_k,(V_k-V_0)y\rangle_n=\tau a_k C_n+O(\tau^4)\). These two terms prove the second expansion.

Fixed-program convergence passes the uniform estimates to each population node. Since \(f_k^{\rm fr}=O(\tau)\) and \(f_k-f_k^{\rm fr}=O(\tau^3)\), the loss advantage is \(2y^\top(f_k-f_k^{\rm fr})/3+O(\tau^4)\). With \(k\eta\to2t/3\) the leading small-time term is \(4 C(2t/3)^3/9\). The expansions prove reinforcement after canonical initialization. Their remainder bounds leave the trained overlap at the time-2.4 snapshot and its subsequent persistence open.

**All entries and the least direction.** Choose the original zero-readout node as the snapshot. Let \(C_{0,k}=V_0^\top V_k/n\) be the cross Gram and \(L_{0,k}=C_{0,k}+C_{0,k}^\top-G_0\) its signed symmetric lower bound. Define \(B\) as the fixed Gaussian population limit of \(V_0^\top DV_0[\xi]/n\). In particular its bilinear form on example vectors \(p,q\in\mathbb R^3\) is the limit of \(\langle V_0p,DV_0[\xi]q\rangle_n\). The direction \(\xi\) always uses the actual target \(y\), even when \(p,q\) differ from \(y\). Write \(S=B+B^\top\). The normalized first-moment feature expansion, paired with each bounded column of \(V_0\), proves the matrix expansions on the actual initialized population trajectory
\[
 C_{0,k}=G_0+a_k B+O(\tau^3),\qquad
 L_{0,k}=G_0+a_k S+O(\tau^3),\qquad
 G_k=G_0+a_k S+O(\tau^3).
\]
All errors hold in operator norm uniformly for \(k\eta\le\tau_0\), since there are nine entries. Indeed \(G_k-L_{0,k}=(V_k-V_0)^\top(V_k-V_0)/n\succeq0\) has norm \(O(\tau^4)\). The Gaussian population limit defining \(B\) exists by the finite derivative program at initialization. For \(p=q=y\), \(y^\top B y=C\).

Suppose the least eigenvalue \(\lambda_0\) of \(G_0\) is simple and let \(e\) be its unit eigenvector. Both \(M_k=L_{0,k}\) and \(M_k=G_k\) satisfy
\[
 \lambda_{\min}(M_k)=\lambda_0+\eta^2k(k-1)\,e^\top B e+O(\tau^3).
\]
Indeed the spectral gap \(\gamma>0\) gives a penalty at least \(\gamma\|u\|^2\) in the Rayleigh quotient of \(G_0\) for a unit vector decomposed as \(\alpha e+u\), \(u\perp e\). Its \(S\) quotient differs from \(e^\top S e\) by at most \(4\|S\|\|u\|\). Completing the square bounds the error in the smallest eigenvalue of \(G_0+a_k S\) by \(4a_k^2\|S\|^2/\gamma\) below the value at \(e\). The \(O(\tau^3)\) matrix error then gives the assertion. With \(k=\lceil t/h\rceil\), the width-first population quantities obey
\[
 \lim_{t\downarrow0}\liminf_{h\downarrow0}
 \frac{\lambda_{\min}(M_k)-\lambda_0}{t^2}
 =
 \lim_{t\downarrow0}\limsup_{h\downarrow0}
 \frac{\lambda_{\min}(M_k)-\lambda_0}{t^2}
 =\frac49 e^\top B e.
\]
The [Gaussian calculation](overlap_gaussian.md) computes this same matrix \(B\) as \(J\) there. Indeed setting \(k=2\) in the cross expansion gives \(B=\lim_{\eta\downarrow0}(C_{0,2}-G_0)/\eta^2\), which is the definition of \(J\) there. The initial eigengap exceeds \(0.224\), and \(e^\top S e\in[0.119769207025,0.119775414619]\) for unit \(e\). Multiplying by \(2/9\) gives the stated physical-time coefficient. Thus the signed and true least eigenvalues grow on a positive physical-time interval under refining Euler meshes. The computation also bounds \(C\) between \(2.98034507\) and \(2.98048508\). [Verified interval table](../../data/generated/euler-three-escape/overlap-gaussian/cross.csv)

For the true readout-plus-middle tangent \(U_k=G_k+(H_k^\top H_k/n)\odot(b_k^\top b_k/n)\), the proof gives \(b_{k,i}=\tau u_0g(Z_{0,i})+O_{2,n}(\tau^2)\) and \(H_k=H_0+O_{2,n}(\tau^2)\). If \(Q\) is the initial population lower Gram and \(R_{ij}=\mathbb E[u_0^2g(Z_{0,i})g(Z_{0,j})]\), the middle block therefore adds \(\tau^2(Q\odot R)+O(\tau^3)\). The same eigengap argument adds \((4/9)e^\top(Q\odot R)e\) to the physical-time least-eigenvalue coefficient. The last quadratic form is in \([0.011495305464,0.011495815075]\) by the same verified table.

**A capacity bound for the initialization snapshot.** The time-zero signed witness can never meet the integrated target \(10.5\) over \([4,18]\) in the [finite-window condition](triplet_window.md). Its middle-gradient columns vanish since \(w_0=0\). Along an initial least unit eigenvector \(e\), Cauchy–Schwarz and \(\|V_k e\|_{2,n}\le\sqrt3\) give
\[
 \lambda_{\min}(L_{0,k})\le e^\top L_{0,k}e
 \le 2\sqrt{3\lambda_0}-\lambda_0 .
\]
This upper bound holds without any assumption about subsequent training.

The certified initial Gaussian Gram has \(\lambda_0\le0.011716646330\), so the pointwise upper bound is below \(.364\). The small-mesh integrated upper limit over \([4,18]\) is at most \(14(.364)=5.096\). Even trading the integral \(a\) against the endpoint least eigenvalue \(v\) cannot pass the joint sufficient inequality in the finite-window test. If \(v>0\), then \(v e^{2a/3}\le .364\exp(2\cdot5.096/3)<11\), whereas the right side for any entry bound \(B_{\mathrm{entry}}\ge0\) is \(\sqrt{50}\sqrt{3+2B_{\mathrm{entry}}^2}\ge\sqrt{150}>12\). Thus the signed witness from initialization has insufficient magnitude for that particular joint test even when the entry norm bound is optimized. [Initial eigenvalue enclosure](../../data/generated/euler-three-escape/overlap-gaussian/cross.csv)

The strict deficit persists for all sufficiently early snapshots. At snapshot time \(t_*\), the change of the three readout columns from initialization is \(O(t_*^2)\) in normalized RMS. Each of the three middle-gradient columns \(b_{*,i}\otimes H_{*,i}\) has tensor norm \(O(t_*)\) since \(\|w_*\|_\infty=O(t_*)\). The corresponding current columns in either block have bounded norms uniformly up through time \(18+h\), by the finite-horizon readout bound. In the signed witness each cross Gram is bilinear in the snapshot and current columns, and each snapshot Gram is quadratic. Their total operator-norm change relative to the zero snapshot is therefore \(O_{18}(t_*)\), uniformly in the current node and fine mesh. The endpoint readout bound satisfies the same comparison. This proves the existence of a positive physical time before which every signed snapshot fails the joint sufficient inequality. The estimates leave its largest such time unspecified.

Here is an analytic bound on \(\lambda_0\). Let \(N\sim N(0,1)\), \(a=\mathbb E g(N)\), \(q=1-a=\mathbb E\tanh^2(N)\), and \(b=\mathbb E g(\sqrt q\,N)\). Write \(k(t)\) for the initial readout covariance as a function of input inner product \(t\). Each Gaussian covariance of two identical activations expands in squared Hermite coefficients times powers of their correlation. The lower covariance has linear coefficient \(a^2\), by Gaussian integration by parts. The upper covariance as a function of the lower correlation has linear coefficient \(q b^2\). Substituting the lower covariance divided by \(q\) shows that \(k(t)\) has linear coefficient \(a^2 b^2\) and nonnegative remaining coefficients. Its value at one is \(1-b\). Thus \(k(t)\ge a^2b^2 t\) on \(0\le t\le1\). The structure of \(X,y\) gives
\[
 \lambda_0\le y^\top G_0y/50
 = k(1)-\tfrac35 k(3/5)-\tfrac45 k(4/5)
 \le 1-b-a^2 b^2 .
\]

For a direct bound on the two scalar expectations, for \(x\ge0\) one has \(\tanh x\le x-x^3/3+2x^5/15\). Indeed the derivative of the right side minus \(\tanh x\) is \(\tanh^2x-x^2+2x^4/3\). It is nonnegative for \(x\ge\sqrt{3/2}\), and on \([0,\sqrt{3/2}]\) use \(\tanh x\ge x-x^3/3\ge0\), which follows by integrating \(\tanh'(x)=1-\tanh^2x\ge1-x^2\). Integration of the upper polynomial bound and \(e^v\ge1+v\) give
\[
 g(x)\ge e^{-x^2}\left(1+x^4/6-2x^6/45\right).
\]
For variance \(s>0\), put \(v=s/(1+2s)\). Evaluating the three tilted Gaussian moments gives
\[
 \mathbb E g(\sqrt{s}N)
 \ \ge\ (1+2s)^{-1/2}\left(1+\tfrac12 v^2-\tfrac23 v^3\right).
\]
At \(s=1\) this gives \(a\ge167/(162\sqrt3)>.595\), so \(q<.405\). The expectation decreases as \(s\) increases. Applying the inequality at \(s=.405\) therefore yields \(b>.755\). Hence \(\lambda_0<.245-(.595\cdot.755)^2<.044\). The upper bound on the signed witness is increasing for \(0\le\lambda_0\le3\), and gives a pointwise bound below \(.683\). Its small-mesh integrated upper limit over \([4,18]\) is at most \(14(.683)<9.57\). A later snapshot is required to reach the stated integrated threshold using this particular signed witness.

**Why the positive initial coefficient alone cannot guarantee passage.** Keep the triple, scale, update and zero readout, and replace Gaussian initialization by identical rows \((a,0)\) in \(A_0\) and entries \(1/n\) in \(W_0\). The actual simultaneous updates commute with independent permutations of lower and upper rows, so these symmetries persist. At every node the predictions have the form
\[
 f_i=w\,\tanh\!\big(\omega\tanh(\alpha^\top x_i)\big)
\]
for a common \(\alpha\in\mathbb R^2\) and real \(w,\omega\). Their signs on nonzero entries come from a single linear functional up to a common reversal. As \(Xy=0\), at least one fitted coordinate has incorrect sign or vanishes and \(\|r\|_2\ge3\) for all time.

Nevertheless \(C_n>0\) at every sufficiently small \(a>0\). In these rows \(u_0\) is the scalar
\[
 m(a)=3\tanh(\tanh a)-5\tanh(\tanh(3a/5))
      =-\tfrac{32}{25}a^3+O(a^5).
\]
Varying \(a\) equally in every lower row while holding the auxiliary readout fixed at \(m(a)\) gives directional derivative \(m(a)m'(a)\ne0\). The hidden gradient has positive norm. All deterministic estimates in the proposition apply to this uniform family, so it has both a positive quadratic Gram gain and a positive cubic loss advantage over its frozen readout. An argument that propagates these early signs to fitting must use further information about the Gaussian initialized trajectory.

The study's [finite-history Gaussian support argument](population_transfer.md) proves positive definiteness of both feature Grams at every separately fixed initialized population node. Its lower bound may decrease with the length of the history. The expansion above measures the change in the least readout eigenvalue on the physical time scale.
