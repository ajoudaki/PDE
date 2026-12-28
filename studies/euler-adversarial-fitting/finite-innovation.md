# Positive readout Gram matrices at every fixed finite Euler step

Let \(x_1,\ldots,x_m\) be unit inputs, \(P_{ib}=x_i^\top x_b\), and
\(y\in\mathbb R^m\) fixed labels. Suppose that in **each column** of \(P\)
the \(m\) entries have distinct, nonzero absolute values. No linear
independence of the inputs is needed. Write \(\phi=\tanh\) and
\(\phi'=1-\phi^2\). At width \(n\), each sample has preactivations and
features

\[
a_{j,i}=A_jx_i,\quad q_{j,i}=\phi(a_{j,i}),\quad
z_{j,i}=W_j q_{j,i},\quad v_{j,i}=\phi(z_{j,i}),\quad
f_{j,i}=w_j^\top v_{j,i}/n .
\]

Here \(j\) counts simultaneous Euler updates with physical step \(h\),
mobilities \(n,1,n\) for \(A,W,w\), and loss
\(\sum_i(y_i-f_{j,i})^2/m\). The independent initial entries of \(A_0,W_0\)
are centered Gaussians of variance \(1,1/n\), respectively, and \(w_0=0\).
Let \(V_j\) be the \(n\)-by-\(m\) matrix with columns \(v_{j,i}\).

**Theorem.** For each fixed \(0<h\le1/2\) and finite \(J\), the matrices
\(V_j^\top V_j/n\), \(0\le j\le J\), converge in probability to
deterministic positive-definite matrices \(K_j\). In particular, if the
population residual \(r_j=y-f_j\) is nonzero, the squared readout increment
divided by \(n\) converges to
\((2h/m)^2 r_j^\top K_jr_j>0\).
The proof fixes the data, step and iteration. It gives no lower bound
uniform over growing \(j\), including horizons on which \(h\) decreases
and \(j\) grows.

A weaker condition suffices. Suppose the inputs are distinct up to sign.
At each nonfitted population step \(j\ge1\), write
\(S=\{b:r_{j,b}\ne0\}\). It suffices that the \(m\) restricted rows
\((P_{ib})_{b\in S}\) be nonzero and pairwise distinct up to sign.
One separating active column suffices for this test. When every residual
component is active, the test holds for any projectively distinct inputs,
since the diagonal entry of each row is one and all off-diagonal entries
have absolute value less than one. In particular a triple of planar unit
vectors at \(0,27,71\) degrees satisfies the unconditional column hypothesis
even though \(P\) has rank two.

## Exact queries and their width limits

Use \(Q_j\) for the matrix with columns \(q_{j,i}\). Write
\(B_{j,i}=w_j\odot\phi'(z_{j,i})\), and let \(B_j\) collect these
columns. Put \(\alpha=2h/m\). At finite width the residual in the
following equations is computed from the actual same-step predictions:

\[
\begin{aligned}
w_{j+1}&=w_j+\alpha V_jr_j,\\
W_{j+1}&=W_j+(\alpha/n) B_j\operatorname{diag}(r_j)Q_j^\top,\\
a_{j+1,i}&=a_{j,i}+\alpha\sum_b P_{ib} r_{j,b}
      \phi'(a_{j,b})\odot (W_j^\top B_{j,b}).
\end{aligned} \tag{1}
\]

Only two kinds of calls to \(W_0\) are needed. A forward call yields
\(W_0Q_j\) and a reverse call yields \(W_0^\top B_j\). In both cases the
contribution from \(W_j-W_0\) is supplied by the finite sum of outer
products in (1). The forward call precedes the reverse call at each step.
\(B_0=0\) can be omitted, and \(Q_1=Q_0,\ W_1=W_0\) permit exact reuse
of the initial forward answer. All reverse columns may be queried even
when some entries of \(r_j\) vanish, because (1) discards their contributions
by its residual factors.

Here is the conditioning and convergence argument used at every
nonredundant call. Let \(Q,B\) collect **all** preceding retained forward
and reverse query columns, and put \(Z=W_0 Q,\ T=W_0^\top B\).
Let \(\Pi_Q,\Pi_B\) be the Euclidean projections onto the two column spaces.
On the event of full column rank the conditional mean of \(W_0\) is

\[
D=Z(Q^\top Q)^{-1}Q^\top+
      B(B^\top B)^{-1}T^\top(I-\Pi_Q).
\tag{2}
\]

Terms for empty histories vanish. For dependent queries the inverse on the
column space is the Moore–Penrose inverse. Given the history, the residual
matrix has the law of \((I-\Pi_B)\widetilde W(I-\Pi_Q)\), where
\(\widetilde W\) is a new independent matrix with the \(W_0\) law.
For deterministic queries this follows by Frobenius orthogonal projection
of a Gaussian matrix. Formula (2) satisfies both observation constraints,
using \(B^\top Z=T^\top Q\); the unknown subspace consists precisely of
matrices \(M\) with \(M=(I-\Pi_B)M(I-\Pi_Q)\), orthogonal to (2).
The same posterior holds after adaptive calls. Fix the independent initial
first-layer variables. Given the preceding answers, the next query is
measurable and fixed, including its empirical residual dependence. Project
the current Gaussian posterior onto the additional linear observation
constraint. This yields the Gaussian on the intersection of the old and
new constraints with the projected covariance and least-norm mean just
described. Induction gives (2) for the actual adaptive transcript.

For a new forward block \(q\), define
\(\Sigma=q^\top(I-\Pi_Q)q/n\). The fresh part of its answer has the
conditional law of
\((I-\Pi_B)G\Sigma^{1/2}\), where \(G\) is \(n\)-by-\(m\) with new
independent standard Gaussian entries. The conditional expected squared
Frobenius norm divided by \(n\) of the removed piece
\(\Pi_B G\Sigma^{1/2}\) equals
\(\operatorname{rank}(B)\operatorname{tr}(\Sigma)/n\).
The reverse formula exchanges the two sides and replaces \(\Sigma\) by
\(b^\top(I-\Pi_B)b/n\) for the new reverse block \(b\).
There are finitely many columns, all query norms divided by \(\sqrt n\)
are bounded for fixed data and horizon, and both removed pieces vanish in
normalized root-mean-square error. In fact (1), bounded features, and
\(\max_i|f_{j,i}|\le\|w_j\|_\infty\) bound \(\|w_j\|_\infty\)
deterministically over any fixed finite horizon.

For clarity, the population interpretation and the finite-width error can
be built together. On each side introduce independent row prototypes,
starting with iid lower Gaussian row vectors of covariance \(P\).
Each call supplies a new iid Gaussian \(m\)-vector to every row of the
receiving side. In (2) the forward mean \(Dq\) is a linear combination of
the columns of \(Z,B\). Its coefficients are finite functions of normalized
empirical inner products and inverses of the normalized history Grams.
The reverse mean \(D^\top b\) is likewise a combination of \(T,Q\),
using the transposed form of (2) with the two sides exchanged. Learned
matrix terms in (1) have this same structure by their explicit outer-product
form. In the prototype evaluation replace each normalized inner product
by the corresponding same-side row expectation. Evaluate each scalar
residual using these expectations as well. In particular, the prototype
forward innovation covariance is the Gram of the residuals of the new
row variables after their \(L^2\) linear projection on the previous
forward row variables. The analogous statement holds for a reverse call.

To justify these replacements, inductively couple the actual transcript
to the row prototypes using the same iid Gaussian arrays \(G\) at each call.
If the preceding normalized column errors are \(o_p(1)\), Cauchy–Schwarz
and the iid law of large numbers give convergence of every required
normalized inner product, since every prototype column has finite second
moment. The proof below provides positive-definite population history
Grams for all retained columns. Thus the empirical inverse matrices
exist with probability tending to one and converge after normalization;
no estimate is required on the exceptional event. The conditional covariance
and its positive semidefinite square root converge as well. The finite-rank
projection estimate, bounded-in-probability normalized Gaussian norms, and
convergence of the mean coefficients now give \(o_p(1)\) normalized error
for the response. Both \(\phi,\phi'\) are bounded and Lipschitz. For
the potentially unbounded product \(\phi'(a)\odot T_{\cdot b}\) in (1),
first replace the response by its prototype in normalized norm, then
truncate that prototype at magnitude \(R\). Its discarded normalized
squared mass converges to its second-moment tail, which tends to zero
as \(R\to\infty\). On the retained portion ordinary Lipschitz continuity
applies. This closes the norm induction. The prototype second moments
required here persist because the means and responses are finite linear
combinations of square-integrable histories and new Gaussians, readouts
are bounded over a fixed horizon, and the activations and gates are bounded.
This construction uses independent Gaussian arrays for successive
conditional kernels, preserving the joint law of the original responses.

## The innovation cannot vanish at a finite nonfitted step

For a random vector \(Y\) at one row, suppose that for every fixed
\(c\ne0\) its scalar \(c^\top Y\) has positive conditional variance on a
set of positive probability given that row's past. Then no such scalar
lies in the linear span in \(L^2\) of earlier query columns. Indeed the
mean square error of any past-measurable predictor is at least the
expected conditional variance. The residual Gram after projection on
the old queries is therefore positive definite. Appending the new block
preserves positive definiteness of the full history Gram, by decomposing
any linear combination into its old-span and orthogonal components.

We use an elementary independence property of shifted \(\tanh\) functions.
If \(s_1,\ldots,s_m\) have distinct, nonzero absolute values and \(d_i\)
are arbitrary finite shifts, then
\(\sum_i c_i\tanh(d_i+s_it)\) can be constant on \(\mathbb R\) only when
all \(c_i=0\). Subtract its limit as \(t\to+\infty\): a nonzero term with
smallest \(|s_i|\) has nonzero leading coefficient at
\(e^{-2|s_i|t}\), while every other retained term decays faster.
Indeed this coefficient for the unweighted term equals
\(-2\operatorname{sign}(s_i)e^{-2\operatorname{sign}(s_i)d_i}\).

At initialization, choose a vector \(u\) for which the scalars \(u^\top x_i\)
have nonzero distinct absolute values. Such a choice avoids finitely many
proper hyperplanes for projectively distinct nonzero inputs. A linear
combination of \(\phi(A_0x_i)\) vanishing almost surely at a lower row
would vanish for every row weight by continuity and Gaussian full support,
hence on the line of row weights \(tu\). The shifted-\(\tanh\) property
forces all coefficients to vanish. The initial forward covariance is
therefore positive definite, even for singular \(P\). The prototype
\(z_0\) is a full-support Gaussian vector. Separate variation of each
coordinate implies \(\mathbb E[v_0v_0^\top]=K_0>0\), and \(K_1=K_0\).

If \(y=0\), every state is frozen at initialization. Otherwise
\(w_1=\alpha y^\top v_0\) at a prototype row is nonzero almost surely.
Conditioning on all but one Gaussian coordinate with nonzero coefficient
gives a strictly monotone function of a scalar with a density. Now
\(r_1=(I-\alpha K_0)y\) is nonzero since
\(\alpha\|K_0\|_{\rm op}\le\alpha\operatorname{tr}K_0<2h\le1\).
For the same reason \(w_2=\alpha[(2I-\alpha K_0)y]^\top v_0\)
is nonzero almost surely. The first nonzero reverse query \(B_1\) has
positive-definite Gram. For \(c\ne0\), the function
\(\sum_i c_i\phi'(z_i)\) does not vanish everywhere, by independent
variation of a coordinate with \(c_i\ne0\); the full-support Gaussian
gives positive probability to a neighborhood where it is nonzero.
Multiplication by \(w_1\ne0\) almost surely preserves positive second
moment. There are no earlier retained reverse queries.

Suppose at step \(j\ge1\) the current reverse block \(B_j\) has positive
innovation after projection on all its predecessors, and \(r_j\ne0\).
Given the past of a lower row, the reverse answer including the learned
part is a known vector plus a fresh Gaussian \(\xi\) of positive-definite
covariance. By (1) the new feature row has coordinates

\[
q_{j+1,i}=\tanh\!\left(d_i+
       \alpha\sum_{b\in S} P_{ib}\,r_{j,b}\phi'(a_{j,b})\,\xi_b\right)
\tag{3}
\]

for finite past-measurable \(d_i\). Each diagonal factor
\(\alpha r_{j,b}\phi'(a_{j,b})\), \(b\in S\), is nonzero. Under the
restricted-row condition the slope vectors in (3) are nonzero and pairwise
different up to sign. For each fixed history, a line in \(\xi\)-space
outside finitely many hyperplanes makes their slopes have nonzero distinct
absolute values. By the shifted-\(\tanh\) argument, for each \(c\ne0\)
the continuous function \(c^\top q_{j+1}\) is nonconstant on that line.
The Gaussian has full support, so the conditional variance is positive.
The new forward block thus has positive innovation relative to all
earlier forward queries.

Consequently \(z_{j+1}\), including its learned-matrix term, has a
full-support conditional Gaussian distribution given the past of an
upper row. Separate coordinate variation now proves
\(K_{j+1}=\mathbb E[v_{j+1}v_{j+1}^\top]>0\).
The readout \(w_{j+1}\) was computed from step \(j\), so it is measurable
before this fresh upper innovation. For \(j=1\), the preceding base case
gives \(w_2\ne0\) almost surely. For every later step \(k\ge2\) with
\(r_k\ne0\), the update \(w_{k+1}=w_k+\alpha r_k^\top\tanh(z_k)\)
is nonzero almost surely, by conditioning first on the pre-innovation
upper history and then on the other fresh coordinates in a nonzero
residual direction. Population residuals are deterministic here by the
row limit already justified. For any \(c\ne0\),
\(w_{j+1}\sum_i c_i\phi'(z_{j+1,i})\) is a nonconstant function of the
fresh full-support Gaussian on every past with \(w_{j+1}\ne0\), by varying
one coordinate. This proves positive innovation for \(B_{j+1}\) relative
to its entire reverse-query history and closes the induction.

If \(r_j=0\) at a population step, stop adding queries. At finite width
the residual is then \(o_p(1)\). Formula (1) gives \(o_p(1)\) parameter
increments in normalized Frobenius norm for \(A\), ordinary Frobenius norm
for \(W\), and normalized Euclidean norm for \(w\), since the finite-step
readout is bounded and \(\|W_j\|_{\rm op}=O_p(1)\). The latter estimate
follows from the initial Gaussian operator bound and the finite sum of
bounded-norm outer products divided by \(n\) in (1). Lipschitz continuity
of \(\tanh\) then gives \(o_p(1)\) changes in all normalized feature
columns and outputs. Inducting over the remaining fixed steps leaves the
same positive-definite population Gram. This also handles empirical
residual components tending to zero at only some sample positions: before
a fit, (1) uses all queried columns and their actual converging coefficients.

Thus these geometries exclude exact positive-error stationary arrival at
any finite step of the width-first evolution. Conditional innovation
covariances, projected Gram eigenvalues and increments can still tend to
zero along an unbounded sequence of steps on one fixed data set.
