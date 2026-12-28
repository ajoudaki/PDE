# Three planar inputs and cancellation of the training gradients

Take three pairwise nonparallel inputs in the plane with
$x_1+x_2+x_3=0$, for example the unit vectors $(1,0)$,
$(-1/2,\sqrt3/2)$ and $(-1/2,-\sqrt3/2)$, and pairwise
distinct positive labels $y_i$. The proof also covers unequal input norms.
Write $a_i=Ax_i, H_i=\tanh a_i, z_i=WH_i, h_i=\tanh z_i$,
$g_i=1-h_i^2, l_i=1-H_i^2, f_i=\langle w,h_i\rangle_n$, where
the functions act entrywise and the inner product is the Euclidean
one divided by the width $n$. Write $r_i=f_i-y_i$ and
$L=\sum_i r_i^2/3$. Define the following sum of three squares

$$
D^2=
\left\|\sum_i r_i h_i\right\|_n^2+
\mathbb E_{j,p}\left|\sum_i r_iw_jg_{ji}H_{pi}\right|^2+
\mathbb E_p\left|\sum_i B_{pi}l_{pi}x_i\right|^2,
\qquad B_i=W^\top(r_i w g_i).
$$

The two indices under the middle expectation are independent and uniform
on the two hidden layers. Precisely, the squared gradient norm equals
$(2/3)^2D^2$.

## A positive loss gap on bounded parameter sets

Consider any sequence of finite states of arbitrary widths for which
the predictions converge, $D\to0$, and

$$
\sup \left(\|W\|_{\rm op}+\|w\|_n+
      \max_i\|Ax_i\|_n\right)<\infty .
$$

If the limiting loss is positive, either at least one limiting prediction
is nonpositive or two limiting predictions are equal. In particular the
limiting loss is at least

$$
\delta(y)=\min\left\{\min_i y_i^2/3,
                  \min_{i<j}(y_i-y_j)^2/6\right\}.
$$

For $y=(1,2,3)$ the bound is $1/6$. For each fixed norm bound and
closed loss interval inside $(0,\delta(y))$, the infimum of $D$
over all widths is strictly positive, by applying the assertion to
a putative minimizing sequence. No reachability assumption enters.

**Passage to limiting row distributions.** Use a subsequence on which the
joint lower row law of $(a_i,B_i)_{i=1}^3$ and the joint upper row law of
$(z_i)_{i=1}^3,w$ converge weakly. Their second moments are bounded
by the hypotheses, bounded activations, and the definition of $B_i$.
Use the same letters for the limiting coordinates, and let
$\mathbb E_1,\mathbb E_2$ denote the two limiting expectations.
Functions such as $g_i$ refer to the corresponding limiting row.
The three zero-gradient equations hold almost surely in their respective
laws. For the middle block use the product of the two weakly convergent
marginals and lower semicontinuity of the nonnegative integrand. Truncation
of a single factor with bounded second moment justifies convergence of
its pairing with any bounded continuous function of the row. In particular
$f_i=\mathbb E_2[w h_i]$ and $r\cdot f=0$.

Let $G_{ik}=\mathbb E_1[H_iH_k]$. Every $c\in\ker G$ satisfies
both $H\cdot c=0$ and $z\cdot c=0$ almost surely. Indeed the finite
norm of $\sum_i c_i H_i$ tends to zero and $W$ is uniformly bounded.
Thus the rank classifications below concern actual preactivations as well
as lower features. In the rest of this proof $I=\{i:r_i\ne0\}$
uses the limiting residual vector.

**At most two active residuals.** If $I=\{i\}$, the readout equation
gives $h_i=0$, hence $f_i=0$. If $I=\{i,k\}$ and the two lower
columns are independent in $L^2$, the middle equation forces $w=0$
since $g_i,g_k>0$. If one lower column is zero its prediction vanishes.
Otherwise the two lower columns are proportional, say $H_k=tH_i$,
thus $z_k=tz_i$. On the support of $w\ne0$, readout and middle
stationarity give $P(s)=P'(s)=0$, where $s=z_i$ and
$P(s)=r_i\tanh s+r_k\tanh(ts)$.
For $s\ne0$ these two equations require
$2s/\sinh(2s)=2ts/\sinh(2ts)$, by eliminating one coefficient.
The function on the left is strictly decreasing in $|s|>0$.
Consequently $f_i=f_k=0$ or $t=\pm1$ and $f_i=\pm f_k$.

**Three active residuals, lower rank zero, one, or three.** Rank zero
gives zero prediction. Rank three forces $w=0$ by the middle equation.
At rank one write $H_i=t_i u$, hence $z_i=t_i s$. A zero $t_i$
gives zero prediction and equal absolute slopes give $f_i=\pm f_k$.
Otherwise all three $t_i$ have distinct, nonzero magnitudes and both
signs occur. Indeed every nonzero lower row has preactivations summing
to zero. The odd function $P(s)=\sum_i r_i\tanh(t_i s)$ is nonzero because
its Taylor coefficients of orders one, three and five give an invertible
Vandermonde system at the distinct squared slopes. The readout and middle
equations give $P(s)=P'(s)=0$ where $w\ne0$. Multiplying $P$
by the three positive hyperbolic cosines gives a nonzero exponential
polynomial with at most eight distinct real exponents. A sum of $m$
such exponentials has at most $m-1$ real zeros counting multiplicity. Divide by the first exponential and use Rolle's theorem and induction.
Two positive double roots would give nine real zeros including their
reflections and zero. Thus only one nonzero absolute value of $s$
can contribute to $f$, so $f$ is proportional to one signed
tanh profile. The profile has both signs, ruling out $f_i>0$ for all
three indices.

**Three active residuals, lower rank two.** Take a nonzero normal $c$
to the lower column Gram. Suppose that all $f_i>0$.
Middle stationarity yields on $w\ne0$

$$
r_i g_i=\alpha c_i\quad(1\le i\le3).
$$

Each $c_i$ is nonzero. With a common orientation, $d_i=c_i/r_i>0$
and $\alpha>0$. Hence $h_i^2=1-\alpha d_i$. A tie $d_i=d_k$
gives $|h_i|=|h_k|$ on this support. If the third magnitude differs,
the two equations

$$
\sum_i r_i h_i=0,\qquad
\sum_i r_i z_i g_i=\alpha\,z\cdot c=0
$$

force the singleton $h_i$ to vanish, by strict decrease of
$zg/\tanh z=2z/\sinh(2z)$ in $|z|$, with value one at zero.
If all magnitudes coincide, each nonzero sign pattern belongs to
$\{\epsilon\in\{\pm1\}^3:r\cdot\epsilon=0\}$.
For three nonzero coefficients this set has at most one pair
$\pm\epsilon$. A second inequivalent solution would yield a proper
nonempty zero subsum and hence a singleton zero coefficient.
The prediction therefore has all magnitudes equal.

It remains to treat distinct $d_i$. Reorder so $d_1<d_2<d_3$.
Then $|h_1|>|h_2|>|h_3|$. None is zero, since the two displayed
equations would otherwise force the other two terms to vanish.
The two equations imply that $r_1h_1,r_3h_3$ have the same sign,
opposite to $r_2h_2$. Indeed their sum and their scalar product with
the strictly ordered three weights $2z_i/\sinh(2z_i)$ both vanish.
Thus the signs of $z$ are fixed up to reversing all three.
With $v=|h_3/h_2|$, division by $|h_2|$ gives

$$
|r_2|=|r_1|\sqrt{1+C(1-v^2)}+|r_3|v,\qquad
C=\frac{d_2-d_1}{d_3-d_2}>0.
$$

The right side is strictly concave for $0<v<1$ so there are at most
two solutions. Each $v$ fixes $\alpha$ and the whole upper profile
up to sign. If two positive-orientation preactivation profiles occur,
they are linearly independent. In fact positive scaling of a profile
changes $\cosh(s|z_1|)/\cosh(s|z_2|)$ strictly with $s>0$,
while the ratio of their gates is fixed by $d_2/d_1$.

For use with the lower equation, set
$\lambda=\sum_i c_i r_i w g_i/|c|^2$ on the upper layer.
In the limiting law $r_i w g_i=c_i\lambda$.
We also need the stronger finite-sequence assertion that the three
errors in this formula tend to zero in normalized $L^2$. Indeed
the middle gradient square is $\mathbb E_j[v_j^\top G_n v_j]$,
where $v_{ji}=r_i w_jg_{ji}$ uses current residuals and $G_n$ is
the actual Gram. These vectors have bounded mean square, and
$G_n\to G$. The two positive eigenvalues of $G$ control their
orthogonal projection off $c$. Consequently $B_i-c_iB\to0$ in
normalized $L^2$ for $B=W^\top\lambda$, and $B$ can be included
in the tight lower law. The exact transposition identity gives

$$
\mathbb E_1[BH_i]=\mathbb E_2[\lambda z_i].
$$

For this limit replace the right integrand before passing to the limit
by $r_i w g_i z_i/c_i$. The replacement error tends to zero by
Cauchy–Schwarz with the bounded norm of $z_i$, and $z_i g_i$ is
bounded. This avoids any assumption on fourth moments.

For each nonzero upper profile $z^{(k)}$ choose one orientation,
let $m_k$ be the integral of $w$ with this orientation sign on
that profile pair, and denote its gate multiplier by $\alpha_k>0$.
Then

$$
f=\sum_k m_k\tanh z^{(k)},\qquad
(\mathbb E_1[BH_i])_{i=1}^3
 =\sum_k m_k\alpha_k z^{(k)} .
$$

As $f\ne0$, the independence proved above makes the latter vector
nonzero. On a positive-measure set $B\ne0$. Lower stationarity
there requires $\sum_i c_i l_i x_i=0$.
The input dependence is unique, so the $c_i l_i$ are all equal.
All lower gates are strictly positive. Therefore all $c_i$ and all
$r_i$ have the same sign. This contradicts $r\cdot f=0$ when
all $f_i>0$. This completes the classification needed for the gap.

The proof also gives a lower bound for every directional derivative
combination, including at an exact fit. Fix the three parameter norm
bounds and a compact set of prediction vectors with positive and pairwise
distinct entries. There is a constant $\eta>0$, independent of width,
such that the same sum of three gradient squares, evaluated at any
coefficient vector $q$ in place of $r$, satisfies $D(q)\ge\eta|q|$ at
every state in this set. Otherwise choose normalized coefficients
$|q|=1$, take a convergent subsequence and apply the proof verbatim
with its limit in place of the nonzero residual. The readout equation
still gives $q\cdot f=0$, and the dependence $r=f-y$ was used only
after classifying the possible limiting predictions.

## An escape estimate with a positive first-layer Gram

The following narrower result permits all parameter norms to diverge.
Suppose $D\to0, \|w\|_n D\to0, f\to f^*$ and the least
eigenvalue of $G_n$ stays bounded below by a positive constant.
Set $r^*=f^*-y$. If $r^*\ne0$, there is a zero prediction or two
predictions with equal absolute value.

Indeed the middle gradient now bounds each $\|r_i w g_i\|_n\$ by
a constant times $D$. At each upper row let $s_i\in\{\pm1\}$
be the sign of $z_i$, choosing either sign at zero.
The estimate $|s_i-h_i|\le g_i$ and the readout block give

$$
\mathbb E_j |w_j|\,|r\cdot s_j|
  \le \|w\|_n D+\sum_i \|r_i w g_i\|_n\longrightarrow0 .
$$

Every sign class with $r^*\cdot s\ne0$ consequently has vanishing
absolute readout mass. On each active index $r_i^*\ne0$, replacing
$h_i$ by $s_i$ in $f_i$ costs $o(1)$.
With one active coefficient there is no orthogonal sign class, so its
prediction vanishes. With two or three active coefficients there is at
most one orthogonal pair of signs on those active indices, up to
simultaneously reversing them. Thus either their predictions vanish or
their magnitudes coincide in the limit.

For an actual Euler trajectory satisfying a descent estimate with
summable squared metric gradients, there is a sequence $k\to\infty$
with $\sqrt{k}D_k\to0$ because the harmonic series diverges.
The readout update and Cauchy–Schwarz give $\|w_k\|=O(\sqrt{k})$.
Hence the product hypothesis in this estimate is automatic along that
subsequence. Descent, entry into the loss window, and coercivity of the
lower Gram require separate proofs for the initialized dynamics. The
positive gap alone supplies none of those three conclusions.
