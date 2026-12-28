# Three simultaneously trained examples

The three-output tangent kernel obeys an explicit inequality at every finite-width state, including states with very large second-layer preactivations. It gives a conditional decay result after the predictions acquire three distinct nonzero magnitudes. The first-layer Gram and the entrance into this range remain uncontrolled over long Euler trajectories.

## A scale-independent initial loss decrease in gradient flow

The following comparison holds for all three residual components moving simultaneously in continuous time. Let \(f\in\mathbb R^3\) be the vector of predictions, \(r=y-f\), \(Y=\|y\|_2\), \(R=\|r\|_2\), and use the loss \(L=R^2/6\). At width \(n\), let \(E\) denote the average over readout neurons, \(v\in[-1,1]^3\) the vector of activations of a representative final hidden neuron across the three examples, and \(w\) its readout weight, so \(f=E[wv]\). Let \(G_0=E[v_0v_0^\top]\) and let \(\kappa=\sqrt{(y/Y)^\top G_0(y/Y)}\). With \(w_0=0\), suppose \(\kappa>0\). Then, for every \(s>0\), the joint gradient flow with the assigned mobilities satisfies

\[
 R(1)\le (1-\kappa^2/16)Y.
\]

This estimate also holds in any width limit of these continuous-time predictions, with the limiting initial gain. At initialization that gain is strictly positive. Indeed the first-layer Gaussian has positive mass near distant portions of the three sign directions exhibited below, giving a full-rank first-layer population Gram. Conditional on the first-layer activation matrix, the rows of the Gaussian second-layer initialization then give centered Gaussian preactivations with covariance equal to that empirical Gram. The empirical Gram converges to its population value by the law of large numbers, and bounded continuous test functions of the second-layer rows converge in probability to their expectations at the limiting covariance. In particular the initial second-layer population Gram is positive definite, since the limiting preactivation law has full support.

Here is a direct proof at fixed width. Define \(p=Y-R\), \(a=r/R\), \(b=\sqrt{E[w^2]}\), and \(F=a^\top f\). Until \(R=0\), use the increasing time coordinate \(d\tau=R\,dt/3\), with primes denoting \(\tau\)-derivatives. The full tangent kernel \(K\) is the sum of the three positive semidefinite layer contributions. Gradient flow gives \(f'=Ka\), \(w'=a^\top v\), and consequently

\[
 p'=a^\top K a\ \ge\ E[(a^\top v)^2]\ \ge\ F^2/b^2,
 \qquad (b^2)'=2F .
\]

The division is used only for \(b>0\). Since \(y=r+f\) and \(\|f\|_2^2\le3b^2\), one also has

\[
 F=p+\frac{p^2-\|f\|_2^2}{2R}\ \ge\ p-\frac{3b^2}{2R}.
\]

At launch the hidden gradients vanish because \(w_0=0\). Hence \(p=\kappa^2\tau+o(\tau)\), \(b=\kappa\tau+o(\tau)\), and \(F=\kappa^2\tau+o(\tau)\). While \(F>0\), \(b'=F/b>0\), so \(dp/db\ge F/b\). It follows that

\[
 \frac{d}{db}(p/b)\ge -\frac{3}{2R}.
\]

As long as \(R\ge Y/2\) and \(b\le \kappa Y/12\), integration gives \(p/b\ge\kappa-3b/Y\ge3\kappa/4\). Substitution in the lower bound for \(F\) gives \(F/b\ge\kappa/2\). Continuity therefore prevents the condition \(F>0\) from breaking before one of these two bounds is reached. Since \(b'\ge\kappa/2\), one bound is reached by \(\tau\le Y/6\), or \(t\le1\) using \(R\ge Y/2\). At this time \(p\ge\min(Y/2,\kappa^2 Y/16)=\kappa^2Y/16\), since \(\kappa^2\le3\). The loss is nonincreasing afterwards.

The proof exploits zero initial readout and the nonzero directional Gram at launch. A trained restart has \(b>0\); the initial value \(p/b=\kappa\) in this comparison cannot be reinitialized by translating the prediction, since the features supporting the old readout keep moving. The comparison establishes a first fractional decrease for arbitrary target scale in continuous time. Identifying it with width-first Euler requires a compact-time approximation or direct discrete comparison with bounds uniform in the width.

## An inequality for the trained state

Let the inputs be $x_1=e_1$, $x_2=e_2$ and $x_3=(3e_1+4e_2)/5$ and let $y=s(3,4,-5)$, $s>0$. At width $n$, write $u^\alpha=\tanh(Ax_\alpha)$, $z^\alpha=Wu^\alpha$, $v^\alpha=\tanh(z^\alpha)$ and $f_\alpha=w^\top v^\alpha/n$. Both hidden layers have width $n$. Write $E$ for the uniform average over a neuron index. Inside an average over second-layer neurons, $v=(v^1_i,v^2_i,v^3_i)$, $w=w_i$, and $D=\operatorname{diag}(1-v_1^2,1-v_2^2,1-v_3^2)$, with the subscripts on the generic row $v$ indicating examples. Define

\[
 Q_{\alpha\beta}=(u^\alpha)^\top u^\beta/n,\qquad
 G=E[vv^\top],\qquad M=E[w^2 D Q D],\qquad m=E[w^2].
\]

With mobilities $n,1,n$ for $A,W,w$, respectively, the readout and middle-weight contributions to the output tangent kernel are $G$ and $M$. In particular, the middle-weight derivative on example $\alpha$ is $w_i(1-(v_i^\alpha)^2)u_j^\alpha/n$, whose matrix inner products give $M$. The first-layer contribution is positive semidefinite. Put

\[
 \Delta(f)=\min\left\{\min_i |f_i|,\ \min_{i<j}\big||f_i|-|f_j|\big|\right\}.
\]

For $q=\lambda_{\min}(Q)>0$,

\[
 \boxed{\displaystyle
 \lambda_{\min}(G+M)\ \ge \frac{\Delta(f)^2}{241}\min\{(1+m)^{-1},q\}.}
\]

To prove it, fix a unit vector $a\in\mathbb R^3$ and permute the example indices so that $|a_1|\ge|a_2|\ge|a_3|$. Set $U=\sqrt{m E[(a^\top v)^2]}$, $H=\sqrt{E[w^2\|Da\|_2^2]}$, and let $\sigma_i=\operatorname{sign}(v_i)$, choosing either sign at zero. Since $|v_i-\sigma_i|\le1-v_i^2$, Cauchy–Schwarz gives

\[
 E[|w|\,|a^\top\sigma|]\le U+\sqrt3 H.
\]

If $|a_2|<1/(4\sqrt3)$, every sign vector satisfies $|a^\top\sigma|\ge |a_1|-2|a_2|\ge1/(2\sqrt3)$. Thus $|f_1|\le E|w|\le2\sqrt3(U+\sqrt3 H)$.

Otherwise give the first two signs the orientations $\operatorname{sign}(a_i)\sigma_i$. Whenever the orientations agree,
$|a^\top\sigma|\ge|a_1|+|a_2|-|a_3|\ge1/\sqrt3$.
Consequently the $|w|$-weighted mass of agreeing rows is at most $\sqrt3(U+\sqrt3H)$. The oriented sum of the first two signs vanishes on every other row. Replacing these signs with $v_1,v_2$ costs at most $(1/|a_1|+1/|a_2|)H\le5\sqrt3H$ in weighted mean. Therefore

\[
 \big||f_1|-|f_2|\big|
 \le\big|\operatorname{sign}(a_1)f_1+\operatorname{sign}(a_2)f_2\big|
 \le2\sqrt3(U+\sqrt3H)+5\sqrt3H.
\]

In either case $\Delta(f)\le4U+15H$. Squaring and using $4^2+15^2=241$, $U^2=m a^\top G a$ and $qH^2\le a^\top M a$ proves the claim. The argument uses only expectations and thus also holds for limiting row laws whenever the displayed moments define the tangent blocks.

For $r=y-f$, the reverse triangle inequality gives $\Delta(f)\ge s-\sqrt2\|r\|_2$. In particular, any ball $\|r\|_2\le d<s/\sqrt2$ supplies a uniform positive separation. For $L=\|r\|_2^2/6$, simultaneous Euler updates satisfy the exact identity

\[
 m_{k+1}-m_k=\frac{2h}{3}r_k^\top f_k
 +\frac{h^2}{9}E[(r_k^\top v_k)^2].
\]

On any fixed loss sublevel, for $h\le h_0$ this gives $m_k\le m_0+Ckh$ as long as the sublevel holds. Suppose the trajectory enters the above ball by a uniformly bounded time, stays there, satisfies $q_k\ge b/(1+kh)$, and satisfies a uniform Euler descent estimate $L_{k+1}\le L_k-c h\,r_k^\top(G_k+M_k)r_k$, with $b,c>0$ independent of the step size and horizon. Then $L_{k+1}\le (1-c' h/(1+kh))L_k$ for a constant $c'>0$. Summing the logarithm, or comparing the harmonic sum with its integral, gives decay to zero uniformly in sufficiently small step sizes. The inequality itself provides none of the entrance, lower-Gram, or discrete descent hypotheses.

## Excluding individual trained predictions outside the fitting basin

For a line or plane \(S\subset\mathbb R^3\), write \(P_S y\) for the orthogonal projection of the fixed target onto \(S\). Form the finite set consisting of the origin, \(y\), all \(P_{\mathbb R\sigma}y\) with \(\sigma\in\{\pm1\}^3\), and the projections of \(y\) onto the six planes \(f_i=\pm f_j\), \(i<j\). On every compact prediction set disjoint from this finite set, there is a constant \(c>0\) such that, for \(a=(y-f)/\|y-f\|_2\),

\[
 a^\top(G+M)a\ \ge\ c\,\min\{(1+m)^{-1},q\}.
\]

This extends the previous result across individual zeros and equalities of prediction magnitudes by using the actual residual direction. To prove it, suppose the claimed lower bound fails along a sequence, omitting the case \(q=0\) where it is automatic. Pass to a subsequence with \(f\to f_*\ne y\) and \(a\to a_*=(y-f_*)/\|y-f_*\|_2\). The failure forces \((1+m)a^\top G a+q^{-1}a^\top M a\to0\). Thus \(U,H\to0\) for the quantities in the preceding proof. In particular \(E[|w||a^\top\sigma|]\to0\). For each fixed sign vector \(\tau\) with \(a_*^\top\tau\ne0\), the mass \(E[|w|\mathbf1_{\sigma=\tau}]\) tends to zero. For each coordinate \(i\) with \((a_*)_i\ne0\),
\(E[|w||v_i-\sigma_i|]\le H/|a_i|\to0\).

If no sign vector is orthogonal to \(a_*\), the total \(|w|\)-mass tends to zero and \(f_*=0\). This also covers \(a_*\) with only one nonzero coordinate. If \(a_*\) has two nonzero coordinates and admits an orthogonal sign, these two coordinates have equal magnitudes. The surviving signs enforce \(a_*^\top f_*=0\) because both active coordinates can be replaced by their signs in the weighted mean and all other sign sectors have vanishing weighted mass. Therefore \(f_*\) is the projection of \(y\) onto the plane \(a_*^\perp\), which is one of the six planes above.

Finally suppose all three coordinates of \(a_*\) are nonzero. In three dimensions the cross product of any two independent cube signs has a zero coordinate. Indeed, two signs agree or disagree in at least two positions, so the ratios in those positions coincide. Hence at most one cube-sign line lies in \(a_*^\perp\). If it is \(\mathbb R\tau\), replacing all three feature coordinates by signs shows that the distance from \(f\) to this line tends to zero. Since \(y-f_*\) is orthogonal to \(\tau\), this gives \(f_*=P_{\mathbb R\tau}y\). All cases contradict the choice of compact set.

One consequence is a conditional classification of positive limiting loss values. Suppose a fixed Euler trajectory has bounded loss and satisfies the uniform descent and \(q_k\ge b/(1+kh)\) hypotheses from the preceding section. Descent makes the loss converge. If its limit is positive, summing the descent inequality gives an unbounded sequence of indices with \((1+kh)a_k^\top(G_k+M_k)a_k\to0\), since \(\sum_k h/(1+kh)=\infty\). Take a further subsequence with convergent \(f_k\). The proved exclusion and \(m_k\le C(1+kh)\) force its limit to be one of the listed projections or the origin. Consequently the possible positive limits of \(\|y-f_k\|_2^2/s^2\) belong to

\[
 \{50\}
 \ \cup\ \{50-j^2/3:j\in\{2,4,6,12\}\}
 \ \cup\ \{j^2/2:j\in\{1,2,7,8,9\}\}.
\]

Here the line values use the four distinct magnitudes \(|\sigma^\top y|/s\), and the plane values use \(|y_i\pm y_j|/s\). The classification leaves open whether an orbit approaches any of these values and whether either long-time hypothesis holds. Its smallest positive value is \(1/2\), which explains the residual radius \(s/\sqrt2\) above.

## What a finite history of Gaussian queries can protect

For one Euler step let $b_k=h\|r_k\|_1/3$ and $S_K=\sum_{k<K} b_k$. Since $w_0=0$, the updates imply $\|w_k\|_\infty\le S_k$. Each update to $W$ is a sum of three outer products with right vector $u^\alpha_k$ and left vector $w_k\odot(1-(v^\alpha_k)^2)$. Thus $\|W_K-W_0\|_{\rm op}\le\sum_{k<K}b_k S_k\le S_K^2/2$. These bounds allow arbitrary coupled residual directions.

A stronger finite-history support conclusion follows **if** the width-first Gaussian conditioning representation holds for the forward and transpose queries at the chosen finite horizon. Its content here is as follows. Index all queries of $W_0$ by the first-layer vector $u^j$ supplied to the matrix. At a representative second-layer row the raw query has the form $G^j+\sum_l c_{jl}d^l$, where the sum uses past transpose-query vectors $d^l=w\,(1-v_\alpha^2)$, the coefficients are finite deterministic numbers, and the jointly Gaussian $G^j$ have covariance $E[u^j u^{j'}]$. In the opposite direction the raw $W_0^\top d^l$ queries have the form $H^l+\sum_j e_{lj}u^j$, with finitely many deterministic coefficients and a Gaussian vector $H$ independent of the initial first-layer row $A_0\sim N(0,I_2)$. Here $u^j$ or $d^l$ inside a row formula means its coordinate at the row under consideration. This representation requires justification for adaptive, potentially dependent queries. It is an explicit premise of the support argument.

The $W-W_0$ contributions to the raw queries are bounded at fixed $S_K$, by expanding each outer product and using the coordinate bounds $|u|\le1$, $|d|\le S_K$. On an event $\max_l|H^l|\le R$ of positive probability, all first-layer feedback values and hence the displacement of the first-layer row $A_K-A_0$ are bounded by a deterministic finite number independent of $A_0$. Three angular sectors of $A_0$ give the sign triples $(+,+,+),(+,-,+),(+,-,-)$ on the three samples. For example choose the respective rays $(1,1),(2,-1),(1,-2)$. In sufficiently distant neighborhoods along each ray, all coordinates $A_K\cdot x_\alpha$ have the designated signs and arbitrarily large magnitudes. The neighborhoods have positive probability jointly with the event for $H$, by independence. The three sign vectors are linearly independent, so the support of the terminal first-layer row implies $Q_K\succ0$.

The three Gaussian forward components at time $K$ now have the positive definite covariance $Q_K$. Their corrections in the raw queries are bounded because $|d^l|\le S_K$ and only finitely many coefficients occur. Adding the bounded trained-weight corrections preserves access to arbitrarily distant neighborhoods of all three sign octants used above in the following sense. The Gaussian triple can lie so deeply in each octant that the corrected triple stays in that octant with all coordinates arbitrarily large in magnitude. Therefore the terminal second-layer row approaches three independent sign vectors on events of positive probability and $G_K\succ0$.

This argument gives no positive lower bound uniform in $K$ or $h$. Even a putative bound $G_K\succeq k(S_K)I$ with $k(B)>0$ for every finite $B$ permits a finite integrated gain $\int_0^\infty k(B)\,dB$. For example in a scalar comparison $\dot R=-k(S)R$, $\dot S=R>0$, one has $R(S)=R(0)-\int_0^S k(B)\,dB$. If the integral over the half-line is less than $R(0)$, the residual has a positive limit.

## Obstruction to a moment-only proof for the first layer

Let $Z\sim N(0,I_2)$ and consider one externally driven first-layer update $Z'=Z-\sum_{\alpha=1}^3 b_\alpha(Z)\operatorname{sech}^2(Z\cdot x_\alpha)x_\alpha$. Choose $b_3=1$ and

\[
 b_j(Z)=\cosh^2 Z_j\,[Z_j-(x_3)_j\operatorname{sech}^2(Z\cdot x_3)],
 \qquad j=1,2.
\]

Every $b_j$ has finite second moment by the exponential moments of the Gaussian. Direct substitution gives $Z'=0$ on every realization. Thus a generic finite bound on the mean-square backward fields does not protect distant Gaussian angular sectors, even with all three controls active. The true $W^\top d^\alpha$ obey additional training and dependence constraints. The construction shows precisely why a moment bound alone discards essential information and leaves the intended nonperturbative result open.

## Finite-dimensional formulation of a static obstruction

For a fixed test covector \(a\in\mathbb R^3\), every finite-width state can be represented on two probability spaces of bounded cardinality while preserving its prediction and its three squared gradient contributions in direction \(a\). The new width is represented by atom probabilities. This observation concerns one state and supplies no time evolution. It keeps the middle operator norm within a factor of two.

To see this, treat first- and second-layer row vectors as functions on separate empirical probability spaces, each giving mass \(1/n\) to a row. Write \(H\) for the operator from \(\mathbb R^3\) into the first function space with columns \(u^1,u^2,u^3\), and \(Z=WH\) for the corresponding top preactivation operator. Define \(V\) on the top space by \(V_{i,\alpha}=w_i a_\alpha (1-(v_i^\alpha)^2)\), and \(B=W^*V\) on the lower space. A star denotes the adjoint for the probability-weighted inner products. In the original equal-width spaces the adjoint of \(W\) is its usual transpose. Write \(x\) for the \(2\times3\) matrix of input columns. Preserve the following row moments when replacing the two empirical laws by atomic laws:

- On the lower space preserve \(H^*H,H^*B,B^*B\) and \(E\|x[(1-h^2)\odot B_{\rm row}]\|_2^2\), with \(h\) the row of \(H\) and entrywise products in brackets.
- On the top space preserve \(Z^*Z,Z^*V,V^*V,E[wv],E[w^2]\), and \(E[(a^\top v)^2]\).

The gradients in the readout and lower space appear explicitly in these lists. The squared gradient in the middle space is \(\operatorname{tr}[(H^*H)(V^*V)]\). The lists have at most \(22\) and \(26\) scalar entries, respectively, counting independent entries of symmetric matrices. Each original list is a convex combination of row values, so Carathéodory's theorem gives at most \(23\) and \(27\) atoms. Choosing atoms from the original finite supports preserves all rowwise activation and derivative identities.

In the smaller weighted spaces the moments still satisfy \(Z^*V=H^*B\), \(Z^*Z\preceq\|W\|_{\rm op}^2 H^*H\), and \(B^*B\preceq\|W\|_{\rm op}^2 V^*V\). Let \(P_H=HH^+\) be orthogonal projection onto the range of \(H\), with \(H^+\) the Moore–Penrose pseudoinverse for the chosen inner products. Set

\[
 \widetilde W= ZH^+ +(V^+)^*B^*(I-P_H).
\]

The inequalities imply \(\ker H\subseteq\ker Z\) and \(\ker V\subseteq\ker B\). Consequently \(\widetilde W H=Z\) and \(\widetilde W^*V=(H^+)^*H^*B+(I-P_H)B=P_H B+(I-P_H)B=B\). They also give \(\|ZH^+\|_{\rm op}\le\|W\|_{\rm op}\) and \(\|BV^+\|_{\rm op}\le\|W\|_{\rm op}\), proving the norm bound. This reduction localizes a possible failure of a quantitative static gradient bound to a fixed number of row types with potentially degenerating probabilities, diverging amplitudes, or both.
