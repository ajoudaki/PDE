# Full tangent rank from the three predictions

Let the columns of \(X\) be \((1,0),(0,1),(3/5,4/5)\), and write \(y=s(3,4,-5)^\top\), \(s>0\). Use the trained network
\[
Q=\tanh(AX),\qquad H=WQ,\qquad V=\tanh H,\qquad F=V^\top w/n .
\]
At width \(n\) the two hidden layers have \(n\) neurons. Take derivatives with respect to the **scaled** parameter vector \(\theta=(A/\sqrt n,W,w/\sqrt n)\), equipped with ordinary product Frobenius and Euclidean norms. Let \(J\) be the three-row derivative of \(F\) in those coordinates, and let \(\sigma(J)=\min_{\|u\|=1}\|J^\top u\|\). The block mobilities in the problem give precisely this tangent metric. For a neuron column or a matrix of finitely many such columns let \(\|\cdot\|_n=\|\cdot\|_F/\sqrt n\).

**Theorem.** Suppose \(F_1,F_2>0,\ F_3<0\), and the three numbers \(|F_1|,|F_2|,|F_3|\) are pairwise distinct. At every finite parameter state, \(J\) has rank three. Moreover, fix a compact set of predictions in this open region and any finite \(M\). Over every width and all states with predictions in that set and
\[
\|A\|_n,\quad \|W\|_{\rm op},\quad \|w\|_n\ \le M ,
\]
\(\sigma(J)\) has a strictly positive lower bound. The bound is qualitative. No feature Gram at either layer is assumed invertible.

For any \(c<1/100\), the closed ball \(\|F-y\|^2\le c\|y\|^2\) is such a compact set. The closest plane \(|F_i|=|F_j|\) is at distance \(s/\sqrt2\) from \(y\), and each zero-coordinate plane is farther. Thus every positive-loss state strictly below one percent of its initial loss has a nonzero training gradient, regardless of label scale or width. On the parameter-bounded part of the smaller closed ball the loss \(L=\|F-y\|^2/3\) obeys \(\|\nabla_\theta L\|^2\ge (4/3)\sigma(J)^2 L\), with the uniform lower bound just stated. The one-percent value is sharp. Explicit stationary networks attain the boundary, as proved below.

## Proof

Assume there is a sequence violating the uniform lower bound, taking a subsequence of its predictions in the compact set and unit directions \(u_n\to u\) with \(\|J^\top u_n\|\to0\). The argument also covers bounded or constant widths and therefore proves the first assertion by using a constant state. Denote the limit prediction by \(f\). In the following formulas the matrices and vectors at each sequence index have its own width \(n\). Write
\[
 D_{ia}=w_i (u_n)_a(1-V_{ia}^2),\qquad
 Q'=1-Q^2 .
\]
Differentiation says that the following three norms tend to zero:
\[
 \|Vu_n\|_n,\qquad \|DQ^\top/n\|_F,\qquad
 \|[(W^\top D)\odot Q']X^\top\|_n .
\]
Here \(\odot\) and the squares in \(Q'\) are entrywise. The identity \(F^\top u_n=\langle w,Vu_n\rangle/n\) gives \(f^\top u=0\).

Consider one uniformly sampled lower row of \(A\) and, separately, one uniformly sampled upper row of \((H,w)\). Their laws are tight by the second-moment bounds and \(\|H\|_n\le\sqrt3 M\). Pass to weakly convergent subsequences in these fixed dimensional spaces. This uses the elementary weak compactness of tight laws on Euclidean space (one may extract the distribution functions on a countable rational grid and use tightness to preserve mass). Use \(q=\tanh(aX)\) for the limiting lower row, \(z,\omega\) for the limiting upper row, and \(v=\tanh z\). Bounded continuous functions pass to the limit. Products of \(\omega\) with bounded continuous functions do also, by truncation since \(\mathbb E_n[|w|\mathbf1_{|w|>B}]\le M^2/B\). In particular \(f=\mathbb E[\omega v]\) with the row identified with a column, and \(v\cdot u=0\) almost surely.

Let \(S\) be the range of \(G=\mathbb E[q^\top q]\), the limit of \(Q^\top Q/n\). Both \(q\) and \(z\) belong to \(S\) almost surely: for \(c\perp S\), \(\|Qc\|_n\to0\) implies \(\|Hc\|_n\to0\). Write \(P_S\) for the orthogonal projector. The middle gradient gives
\[
 \operatorname{tr}[(D^\top D/n)(Q^\top Q/n)]\longrightarrow0,
 \qquad \|D P_S\|_n\longrightarrow0 .
\]
For the second conclusion replace the second Gram by \(G\) with a vanishing error, since \(\|D\|_n\le M\). Now use that \(G\) is positive definite on its range. Thus \(\omega\,u\odot(1-v^2)\) belongs to \(S^\perp\) almost surely. These statements concern limiting row laws and retain the training signs in the actual Jacobian.

**Directions supported on one or two samples.** One active coordinate forces its prediction to vanish, by \(v\cdot u=0\). For two, restrict the lower and upper sample columns to that pair. Removing the other column from the middle gradient changes it by \(o(1)\) because its coefficient tends to zero and \(\|w\|_n\) is bounded. The same range argument applies. Rank zero implies both predictions vanish, while rank two forces \(\omega=0\) since \(\operatorname{sech}^2 z_a>0\). In rank one a zero component of its spanning vector again gives a zero prediction. Otherwise write the pair of preactivations as \((t,kt)\) with \(k\ne0\). Nonzero prediction supplies a row with \(\omega\ne0\) and \(t\ne0\) satisfying both identities
\[
 u_1\tanh t+u_2\tanh(kt)=0,\qquad
 u_1\operatorname{sech}^2t+k u_2\operatorname{sech}^2(kt)=0 .
\]
Consequently \(\sinh(2kt)=k\sinh(2t)\). Strict increase of \(\sinh x/x\) on positive \(x\), immediate from its power series, forces \(|k|=1\). The two predictions then have equal magnitudes. All cases contradict the assumed outputs.

It remains to handle directions \(u\) with all three coordinates nonzero. Rank zero gives \(f=0\). Rank three gives \(\omega=0\) by the middle constraint and strict positivity of all activation derivatives.

**Rank one.** Take \(b\ne0\) spanning \(S\). Each upper preactivation row equals \(t b\). A zero component of \(b\) forces a zero prediction; components of equal magnitude force corresponding predictions of equal magnitude. Thus the three \(|b_a|\) are distinct and nonzero. Put
\[
 g(t)=\sum_{a=1}^3 u_a\tanh(b_a t).
\]
At every active row (\(\omega\ne0\)) outside a null set, \(g(t)=g'(t)=0\). The first three odd Taylor coefficients of \(g\) cannot all vanish, since the odd coefficients of tanh at orders \(1,3,5\) are nonzero and the Vandermonde matrix in the three distinct \(b_a^2\) is invertible. Multiplying \(g(t)\) by \(\prod_a\cosh(b_at)>0\) gives a nonzero odd linear combination of at most eight exponentials, with exponents \(\pm b_1\pm b_2\pm b_3\). A sum with \(N\) distinct real exponents has at most \(N-1\) real zeros with multiplicity: divide by the smallest exponential, differentiate to obtain at most \(N-1\) terms, and apply Rolle's theorem inductively, counting repeated zeros at their locations. Two distinct positive double roots would therefore be impossible: reflection and the zero at the origin would supply at least nine zeros. Hence \(f\ne0\) must be proportional to \(\tanh(t_0 b)\) at a single \(t_0>0\). Its signs agree with those of \(b\) up to an overall reversal. Some nonzero lower row \(q\) lies on the same line. For every such row, first and second coordinates of the same strict sign give the third coordinate that same sign, by the positive linear relation between the inputs and odd, increasing tanh. This excludes the signs of \(f\).

**Rank two.** Choose a unit \(c\) spanning \(S^\perp\). On active upper rows \(u_a(1-v_a^2)=t c_a\). All \(c_a\) are nonzero, since \(f\ne0\), all \(u_a\ne0\) and \(z\) is finite. Choose the global sign of \(c\) so that \(\beta_a=c_a/u_a>0\); then \(t>0\). The signs of \(c\) agree with \(u\), which, by \(u\cdot f=0\), cannot agree up to reversal with the signs of \(y\).

The first-layer gradient now enforces an additional balance. At finite width put \(\gamma=Dc,\ \eta=W^\top\gamma\). Then \(\|D-\gamma c^\top\|_n\to0\) and \(\|\eta\|_n\) is bounded. The first gradient implies
\[
 \mathbb E_n\big[|\eta_j|^2\|X\operatorname{diag}(1-Q_{j:}^2)c\|^2\big]\ \longrightarrow\ 0 .
\]
For every finite lower parameter row \(a\), the two-vector factor is nonzero because \(\ker X=\operatorname{span}(y)\) and multiplication by positive activation derivatives preserves the signs of \(c\). Its norm has a positive minimum for \(\|a\|\le R\), for each finite \(R\). Tightness of the lower rows then gives \(\eta\to0\) in probability under row sampling. Its bounded second moment gives \(\mathbb E_n|\eta|\to0\). Pairing with each bounded lower column yields
\(\langle\gamma,H_{:a}\rangle/n=\langle\eta,Q_{:a}\rangle/n\to0\).
To pass this product to the limiting law multiply by \(c_a\) and replace \(c_a\gamma\) by \(D_{:a}\); the pairing error is \(o(1)\) by the uniform second moment of \(H\). The function \(x\operatorname{sech}^2x\) is bounded, so the remaining product with \(w\) passes to its expectation by the truncation argument above. Since the limiting row of \(D\) is \(\omega t c\), this proves \(\mathbb E[\omega t z]=0\), interpreting the integrand as zero off active rows.

On each active row, the squared lengths \(l_a=u_a^2v_a^2=u_a^2(1-t\beta_a)\) satisfy
\[
 P(t)=2(l_1l_2+l_1l_3+l_2l_3)-l_1^2-l_2^2-l_3^2=0 ,
\]
since the three signed quantities \(u_a v_a\) sum to zero. If this polynomial vanishes identically, the three \(\beta_a\) must be equal. To see this, the quadratic form in \(l\) has eigenvalues \(1,-2,-2\). Vanishing along an affine line means its nonzero base and its direction are both null and mutually orthogonal for this form. In coordinates in which the form is \(t^2-\|x\|^2\), equality in Cauchy–Schwarz makes such directions proportional. Hence \((u_a^2\beta_a)_a\) is proportional to \((u_a^2)_a\). Equal \(\beta_a\) forces equal \(|v_a|\) in each row, with a single common sign pattern up to reversal whenever \(v\ne0\): of three nonzero signed lengths summing to zero, the largest equals the sum of the other two. Thus all \(|f_a|\) agree.

Otherwise the polynomial has at most two roots. Each root fixes all \(|v_a|\). The zero-sum condition again fixes \(v\) up to a global sign, including when one component vanishes and the other two cancel. The all-zero row contributes nothing. The remaining preactivation profiles are therefore \(\pm z^{(m)}\), with at most two nonzero profiles. Let \(a_m\) be the expectation of the signed readout on each profile pair, absorbing its overall row sign. The first-layer balance is
\[
 \sum_m a_m t_m z^{(m)}=0,\qquad f=\sum_m a_m\tanh z^{(m)} .
\]
A nonzero \(f\) requires two nonzero coefficients and collinear profiles, say \(z^{(2)}=k z^{(1)}\). The distinct roots imply \(|k|\ne1\). For every coordinate \(j\), \(\cosh(k z^{(1)}_j)/\cosh(z^{(1)}_j)=\sqrt{t_1/t_2}\). For \(|k|>1\) this ratio increases strictly with the nonnegative magnitude of its argument, since its logarithmic derivative is \(|k|\tanh(|k|x)-\tanh x>0\) for \(x>0\); for \(0<|k|<1\) it decreases strictly. Thus all \(|z^{(1)}_j|\) agree, which again forces all \(|f_j|\) to agree. This final contradiction proves the theorem.

## Why a bound on trained states matters

Here is a sequence of exact network states with a fixed positive loss inside the one-percent region and vanishing training gradients. It isolates the difficulty in extending the uniform result to unbounded readouts. Fix \(s>0\), set \(r=0.1s(1,-1,0)^\top\), and prescribe \(f=y-r\), whose relative squared loss is \(0.0004\). Use widths \(n\) divisible by three. Repeat three fixed first-layer rows \((b,0),(0,b),(b,b)\) equally often, with \(b\) large and finite. Their feature rows tend as \(b\to\infty\) to \((1,0,1),(0,1,1),(1,1,1)\), an invertible matrix. Hence a fixed \(b\) gives \(\sigma_{\min}(Q)\ge c\sqrt n\) for a positive constant \(c\).

Prescribe all but three upper preactivation rows to be \((1,1,-1)\), with readout zero. On the other three prescribe the rows of \((\log n)S\), where \(S\) has rows \((1,1,1),(1,-1,1),(1,1,-1)\). Realize this entire matrix \(H\) by \(W=H(Q^\top Q)^{-1}Q^\top\). Its operator norm is bounded uniformly because \(\|H\|_{\rm op}=O(\sqrt n+\log n)\). On the three exceptional neurons choose the readouts to be \(nS^{-\top}f/\tanh(\log n)\), giving **exactly** \(F=f\). Ordinary upper rows have \(v\cdot r=0\). Hence \(\|Vr\|_n=O(n^{-1/2})\). The three exceptional derivatives contribute at most \(O(\sqrt n\operatorname{sech}^2(\log n))\) to \(\|D\|_n\) for direction \(r\); the two hidden gradient norms then tend to zero by boundedness of \(W,X,\|Q\|_n\). Yet \(\|w\|_n\) grows as \(\sqrt n\). The RMS of the top feature contrast \(Vy/\|y\|\) tends to \(12\tanh(1)/\sqrt{50}>1\).

These are constructed states. The initialization and dynamics have not been shown to reach them. They prove that persistence of a large instantaneous target contrast plus bounded hidden parameters alone cannot yield a width-uniform positive descent rate. The constructed loss is attained by concentrating output on a vanishing proportion of neurons.

## Consequence on canonical finite windows

For every finite effective time \(T\), canonical Euler states with \(kd\le T\) obey width-independent bounds on the three parameter norms with probability tending to one, jointly over meshes in the same initialization. Indeed, with \(m_k=\|w_k\|_\infty\), the exact update yields \(m_{k+1}\le(1+3d)m_k+\sqrt3\,d\|y\|\), hence \(m_k\le(\|y\|/\sqrt3)(e^{3T}-1)\). Each middle increment has Frobenius norm at most \(d m_k\|y-F_k\|_1\); the corresponding first-layer increment has normalized Frobenius norm at most \(d\|W_k\|_{\rm op} m_k\|y-F_k\|_1\). Sum these bounds and use the elementary Gaussian initialization bound \(\|W_0\|_{\rm op}\le6\) with probability tending to one (the sphere-net proof appears in [capture.md](capture.md)), and \(\|A_0\|_n\le2\) with probability tending to one by the law of large numbers. The theorem then gives a common positive lower bound on the tangent singular value at any such finite-window states whose predictions belong to a specified compact subset of the stated open region. It applies at canonical states that enter the region; it supplies neither entry nor an all-time parameter bound. In statements about population, widths tend to infinity first at each fixed Euler mesh and finite step count. Strictly interior limiting predictions allow use of a slightly enlarged compact set before taking limits.

## Exactly three correctly signed non-fitting stationary predictions

For \(F_1,F_2>0>F_3\), the only possible non-fitting stationary prediction vectors are
\[
 s(7/2,7/2,-5),\qquad s(3,9/2,-9/2),\qquad s(4,4,-4).
\]
They leave respectively \(1\%,1\%,4\%\) of the initial loss. Each is attained at width four. The same list exhausts limits of vanishing-gradient sequences with the preceding parameter bounds, a strictly correctly signed limiting prediction, and nonzero limiting loss.

To prove necessity use the preceding argument with the unit direction of the nonzero residual \(r=y-f\). In rank one, even if two distinct coordinates of the spanning vector have equal magnitudes, the double-root proof still works whenever \(g\) is not identically zero. If it is identically zero, group the terms by their distinct absolute frequencies. The coefficients of \(t,t^3,t^5\) imply that the sum of signed coefficients in every group vanishes. With three nonzero coordinates of \(u\), a singleton group is impossible. Thus all three magnitudes would be equal. In rank two the full-support proof already forces all three \(|f_a|\) equal, or violates the output signs. Correctly signed equal magnitudes together with \(r\cdot f=0\) force \(f=s(4,4,-4)\), whose second residual coordinate vanishes. This excludes a full-support residual. The one-coordinate case is excluded as before. In the two-coordinate case the rank-one pair argument gives \(q_b=\sigma q_a,\ z_b=\sigma z_a,\ f_b=\sigma f_a\), where \(\sigma=\operatorname{sign}(y_a y_b)\). Since \(f_a\ne0\), \(v\cdot r=0\) implies \(r_a+\sigma r_b=0\). The third sample is fitted exactly. Solving these equations gives the three listed signed averages. In a finite stationary state the lower-feature equality is exact for every neuron, so injectivity of tanh gives \(A(x_b-\sigma x_a)=0\).

For explicit witnesses fix one of the three pairs \(a,b\) and call the remaining index \(c\). Restrict lower parameter rows to \(\alpha(x_b-\sigma x_a)=0\), writing \(\alpha x_a=t\). The corresponding three preactivations in pair-first order are \((t,\sigma t,\lambda t)\). For pairs \((1,2),(1,3),(2,3)\) the remaining coefficients are respectively \(7/5,-2,-3\). The lower feature rows at amplitudes \(1,2\) span the entire pair plane \(S=\{z:z_b=\sigma z_a\}\), since \(\tanh(2x)=2\tanh x/(1+\tanh^2 x)\) and \(|\lambda|\ne1\). Repeat them to make four rows. Prescribe four upper preactivation rows in the plane with \((z_a,z_c)=(1,0),(2,0),(0,1),(0,2)\). The choice \(W=H Q^+\), with Moore–Penrose inverse, realizes them. Choose \(w\) to solve
\[
 \sum_i w_i\tanh H_{ia}=4 f_a,\quad
 \sum_i w_i H_{ia}\operatorname{sech}^2 H_{ia}=0,\quad
 \sum_i w_i\tanh H_{ic}=4 f_c,\quad
 \sum_i w_i H_{ic}\operatorname{sech}^2 H_{ia}=0 .
\]
These are two independent two-by-two linear systems: \(\sinh(2t)/(2t)\) increases strictly, while \(\tanh(t)/t\) decreases strictly for \(t>0\) (the latter follows by differentiating and using \(\sinh(2t)>2t\)). Thus \(F=f\). If \(\gamma_i=w_i\operatorname{sech}^2 H_{ia}\), the two zero equations give \(H^\top\gamma=0\), and therefore \(W^\top\gamma=0\). Since \(Qr=Vr=0\) and \(D=\gamma r^\top\) with the unnormalized direction \(r\), all three parameter gradients vanish. Replicating each neuron \(m\) times and each middle weight as a constant \(m\times m\) block divided by \(m\) preserves these predictions, stationarity and all three stated norm bounds. These examples are exact critical points, independently of whether initialized training can approach them.

## The unstable directions and their multiplicity

Every such correctly signed non-fitting stationary state of width \(n\ge3\) is a strict saddle of \(L\). There are at least \(n-\operatorname{rank}(Q)\ge n-2\) negative eigenvalues of its Hessian in the training metric. Here is an explicit construction. With the merged pair above set \(l=x_a-\sigma x_b\), and put \(b=w\odot(1-V_{:a}^2)\ne0\). For a lower neuron vector \(z\) orthogonal to the three columns of \(Q\), use the raw perturbations
\[
 \Delta W=b z^\top/n,\qquad \Delta A=z l^\top .
\]
Moving in \(\Delta W\) alone leaves all three predictions constant since \(\Delta W Q=0\). Its pure second loss variation vanishes. The mixed loss variation in these two directions is
\[
 -\frac23\, r_a\|b\|_n^2\|l\|^2\,
              \langle z,(1-Q_{:a}^2)\odot z\rangle_n ,
 \qquad \langle u,v\rangle_n=u^\top v/n .
\]
Indeed only \(\Delta W\,\Delta Q\) survives in the mixed second prediction, and \(l^\top x_a=\|l\|^2/2,\ l^\top x_b=-\sigma\|l\|^2/2\). More generally, for independent \(z,z'\) in the two perturbations the mixed form is the corresponding polarized inner product. Up to a fixed sign this is positive definite on the whole orthogonal complement, since \(1-\tanh^2 t>0\) at finite \(t\). The Hessian on the two copies of this space thus has block form \(\left(\begin{smallmatrix}H_A&B\\B^\top&0\end{smallmatrix}\right)\) with \(B\) invertible. Completing the bilinear form via a change of the second variable removes \(H_A\). The remaining form has as many negative eigenvalues as the dimension of either copy. The invertible mobility rescaling preserves that count. This result identifies genuine downhill directions even where every ordinary gradient cancels. Deterministic gradient descent placed exactly at the critical point nevertheless stays there.

### Uniform curvature near bounded approximate stalls

The following quantitative dichotomy already holds at individual states. Suppose \(F_1,F_2>0>F_3\), \(\min_i|F_i|\ge m>0\), \(\|r\|\ge e>0\), and all three parameter norms are bounded by \(M\). Either
\[
 \|Vr\|_n\ge me/(2M)
\]
or the scaled Hessian has at least \(\lfloor n/2\rfloor-3\) eigenvalues at most \(-c\), with \(c>0\) depending only on \(m,e,M,s\). The first quantity is the norm of the readout part of the scaled loss gradient multiplied by \(3/2\).

Indeed \(|F^\top r|\le M\|Vr\|_n\). If the first inequality fails, a residual with the signs of \(y\) or their reversal on its full support would contradict \(|F^\top r|<me/2\). Consequently its nonzero signs can be realized by a unit linear function \(l\) on the inputs, with \(\operatorname{sign}(r_i)l^\top x_i\ge1/\sqrt{10}\) at every active coordinate. To verify this, the three lines \(l^\top x_i=0\) cut the circle into six sectors. They realize exactly the six strict sign patterns other than \((+,+,-)\) and its reversal, since \(x_3=0.6x_1+0.8x_2\). Every prescription of at most two signs extends to one of these sectors. The smallest sector angle is \(\arctan(3/4)\), so its half-angle sine is \(1/\sqrt{10}\). A sector midpoint gives the claimed bound.

At each finite width use \(\Delta W=w z^\top/n,\ \Delta A=z l^\top\), now without any exact merge. Again take \(z\perp\operatorname{col}(Q)\). The pure middle variation vanishes. The mixed loss form on these matched directions equals
\[
 -\frac23\sum_i r_i(l^\top x_i)\,
 \mathbb E_{\rm up}[w^2(1-V_{:i}^2)]\,
 \mathbb E_{\rm low}[z^2(1-Q_{:i}^2)],
\]
where the expectations are uniform finite row averages and \(r=y-F\) at the actual state. Each upper coefficient is bounded above by \(M^2\), and bounded away from zero: if \(|F_i|\ge m>0\), the rows with \(|H_{:i}|>T\) contribute at most \(M^2/T\) to \(|F_i|\); for \(T=2M^2/m\) the remaining rows have readout RMS at least \(m/2\). On these rows the activation derivative is at least \(\operatorname{sech}^2 T\). Restrict the support of \(z\) to lower rows with \(\|A_{j:}\|\le2M\), at least \(3n/4\) rows. There \(1-Q_{ji}^2\ge\operatorname{sech}^2(2M)\) for every input. The mixed form is at most \(-b\|z\|_n^2\) with
\[
 b=\frac{e m^2}{6\sqrt{10}}\operatorname{sech}^2(2M^2/m)\operatorname{sech}^2(2M)>0 .
\]

For completeness the pure \(A\) loss Hessian restricted to directions \(z l^\top\) has trace norm at most \(C n\) with \(C\) depending only on the fixed bounds. In the normalized inner product, its Gauss–Newton contribution is positive of rank at most three and bounded norm, using \(\|W^\top[w(1-V_{:i}^2)]\|_n\le M^2\). The second prediction derivative on example \(i\) contributes, up to \((l^\top x_i)^2\), the matrix
\[
 P_i W^\top\operatorname{diag}(w\odot\tanh''H_{:i}) W P_i+
 \operatorname{diag}\big((W^\top[w\odot(1-V_{:i}^2)])\odot\tanh''(AX)_{:i}\big),
 \qquad P_i=\operatorname{diag}(1-Q_{:i}^2).
\]
The first trace norm is bounded by \(\|W\|_{\rm op}^2\sum_j |w_j|\) using \(|\tanh''|\le1\), and the second by \(nM^2\) using Cauchy–Schwarz. In particular one may take \(C=\tfrac23[3M^4+(M^3+M^2)(\|y\|_1+3M)]\). Discarding eigenvectors with pure \(A\) curvature greater than \(4C\) costs at most \(n/4\) dimensions. Intersection with the preceding support restriction and \(\operatorname{col}(Q)^\perp\) leaves at least \(\lfloor n/2\rfloor-3\) dimensions. On their graph of perturbations \((\kappa\Delta A,\Delta W,0)\) the curvature is at most \((4C\kappa^2-2b\kappa)\|z\|_n^2\). Take \(\kappa=b/(4C)\). The squared scaled norm of the perturbation is \((\kappa^2+\|w\|_n^2)\|z\|_n^2\). The variational characterization of eigenvalues gives \(c=b^2/[4C(\kappa^2+M^2)]\).

These are geometry and second-variation statements at actual network states. They do not introduce random kicks into the Euler rule. In particular the estimates leave open the projection of the initialized trajectory onto unstable directions near a candidate saddle, the whole positive-loss regime with an incorrectly signed prediction, and escape of parameter norms on unbounded training horizons.
