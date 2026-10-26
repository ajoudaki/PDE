# Correlated inputs: the exact Taylor route and its remaining bounds

Status: scoped analysis, not a completed unconditional compression theorem.
The exact kernel and conditional compilation arguments below are derived
here. The backward-carrier bound needed to make their total state subquadratic
remains open. The final corollary incorporates the separately verified
correlated row-confinement theorem. This does not alter the frozen orthogonal
result.

Scientific inputs were this study's Taylor/dense arguments and the current
paper's source-selection/compiler interface. A narrow check of maintained
`docs/03-local-population.qmd`, `docs/04-continuing-flows.qmd` and
`docs/07-observable-closure.qmd` was also made to distinguish fixed-horizon
population statements from the missing quantitative finite-width maximum
estimate. No other study or archived book was read. Those population results
are not used as an unverified global moment theorem below.

## Model and the exact obstruction to the scalar transformation

Let \(v_a=x_a/\sqrt d\), \(1\le a\le m\), be normalized training inputs,
with Gram matrix \(G_{ab}=v_a^\top v_b\). The data and labels are fixed.
Keep the original activations

\[
 g(a)=\phi_1'(a)=c e^{-e^{a^4}},\qquad
 \phi_1(a)=c\int_0^a e^{-e^{u^4}}\,du,\qquad
 \phi_2(z)=z(1+z^2)^{-1/4}.
\]

For the canonical network write
\(A_a=W^{(1)}v_a\), \(U_a=\phi_1(A_a)\),
\(Z_a=WU_a\), \(H_a=\phi_2(Z_a)\), \(f_a=w^\top H_a/n\),
\(r_a=f_a-y_a\), \(\rho=\|r\|_2/\sqrt m\),
\(\delta_a=\phi_2'(Z_a)\odot w\), and \(k_a=W^\top\delta_a\).
The loss is \(m^{-1}\sum_a r_a^2\), with canonical mobilities \((n,1,n)\).
The exact first-preactivation equations are

\[
 \dot A_a=-\frac2m\sum_bG_{ab}r_b g(A_b)\odot k_b.
 \tag{1}
\]

Let \(\mathcal F'=1/g\), as in the orthogonal construction, and define
\(p_a=\mathcal F(A_a)-\mathcal F(A_a(0))\) coordinatewise. Then

\[
 \dot p_a=-\frac2m\sum_bG_{ab}r_b
           \frac{g(A_b)}{g(A_a)}\odot k_b.
 \tag{2}
\]

Every denominator is strictly positive, so (2) is exact. For a distinct
nonparallel pair with \(G_{ab}\ne0\), its ratios are unbounded: there are
weight rows with \(A_b=0\) and \(|A_a|\) arbitrarily large, making
\(g(A_b)/g(A_a)\) arbitrarily large. The diagonal ratio and the ratio for an
antipodal pair instead equal one, since \(g\) is even. Thus the bounded-strip
property of \(\phi_1\circ\mathcal F^{-1}\) does not make this transformed
vector field uniformly bounded or uniformly Lipschitz.

There is also a structural obstruction to simultaneously flattening all
sample directions by a single rowwise coordinate change. For a first-layer
weight row \(b\in\mathbb R^k\), in the training input span, define

\[
 X_a(b)=g(v_a^\top b)v_a.
\]

For the convention \([X_a,X_b]=DX_bX_a-DX_aX_b\), direct differentiation gives

\[
 [X_a,X_b]
 =G_{ab}\{g(v_a^\top b)g'(v_b^\top b)v_b
          -g(v_b^\top b)g'(v_a^\top b)v_a\}.
 \tag{3}
\]

If \(v_a,v_b\) are linearly independent and \(G_{ab}\ne0\), choose a row
with \(v_a^\top b=0\), \(v_b^\top b=t\ne0\). Since \(g'(0)=0\) and
\(g'(t)\ne0\), (3) is nonzero there. A \(C^2\) diffeomorphism preserves Lie
brackets: applying the chain rule to the two composed
directional derivatives makes its second-derivative terms cancel. Constant
vector fields commute. Hence no such coordinate change can turn all these
sample directions into constant vector fields. This rules out that particular
generalization of the orthogonal cancellation; it does not prove that every
useful nonlinear coordinate system is impossible.

## Dense hypotheses and elementary bounds that do survive

For the compression analysis assume a separately established dense event
with global flow and width-independent constants such that

\[
 \|W(t)\|_{\rm op}\le C,\qquad
 \rho(t)\le Ce^{-\lambda t},\qquad
 K_n(t)\succeq\kappa I_m\quad(t\ge0),
 \tag{4}
\]

where \(K_n\) is the actual full canonical tangent kernel. Finite parameter
length and width-normalized parameter/feature bounds may equivalently be
included in this hypothesis; under the canonical energy identity and the
gap they follow by the usual residual-integral estimate. The argument below
does not supply a correlated-input proof of (4).

Bounded \(\phi_1\), bounded real \(\phi_2'\),
\(\phi_2(z)^2\le|z|\), and \(\phi_2(z)^4\le z^2\) imply

\[
 \sup_{t,a}\frac{\|U_a\|_2+\|Z_a\|_2+\|H_a\|_2
                         +\|w\|_2+\|\delta_a\|_2+\|k_a\|_2}{\sqrt n}
 \le C,
\]

and

\[
 \sup_t\left(\frac1n\sum_i|w_i(t)|^4\right)^{1/4}\le C,
 \qquad \sup_t\|w(t)\|_\infty\le Cn^{1/4}.
 \tag{5}
\]

For the fourth-moment bound, use
\(n^{-1}\sum_i|H_{a,i}|^4\le\|Z_a\|_2^2/n\le C\) and integrate
\(\dot w=-(2/m)\sum_a r_aH_a\) with Minkowski's inequality.
These arguments require no input orthogonality.

There is a useful stronger coordinate bound for the learned middle-matrix
increment. For each column \(j\), the canonical rank-one update and
\(|U_{a,j}|\le C\) give

\[
 \begin{aligned}
 \|(W(t)-W(0))_{:j}\|_2
 &\le\frac2{nm}\int_0^t\sum_a|r_a(u)|
                   \|\delta_a(u)\|_2 |U_{a,j}(u)|\,du\\
 &\le\frac C{\sqrt n}\int_0^t\rho(u)\,du
 \le\frac C{\sqrt n}.
 \end{aligned}
 \tag{6}
\]

Consequently

\[
 \max_{t,a,j}|[(W(t)-W(0))^\top\delta_a(t)]_j|\le C.
 \tag{7}
\]

The missing first-carrier maximum is therefore entirely a question about
the reused initialized Gaussian action \(W(0)^\top\delta_a(t)\). It cannot
be resolved by treating that action as independent of its adaptive query.
Operator and RMS bounds alone give only \(\|k_a\|_\infty\le C\sqrt n\).
Even a bounded normalized fourth moment for \(\delta_a\) does not improve
this implication: a query proportional to \(\sqrt n\) times one Gaussian
matrix column has bounded normalized fixed moments and produces a transpose
answer of order \(\sqrt n\) in that column. This is a norm-based obstruction,
not a claim that canonical training actually produces that query.

## A direct-coordinate conditional Taylor theorem

Fix the declared training/passive panel before initialization and take
\(T=D\log(en)/\lambda\), with fixed \(D\). Suppose, additionally to (4),
that deterministic bounds on the dense event satisfy

\[
 \max_{t\le T,b,i}|A_{b,i}(t)|\le R_n,\qquad
 \max_{t\le T,a,i}|k_{a,i}(t)|\le M_n,
 \qquad R_n,M_n\ge1.
 \tag{8}
\]

Here the forward maximum includes every declared panel input, and the
carrier maximum includes training inputs only. Then the direct-coordinate
Taylor compiler and augmented-source raw runtime have a source-rank bound

\[
 Q_n\le C\sqrt n(1+R_n)^3\log(en)
                  \{\log(en)+n^{1/4}+M_n\},
 \tag{9}
\]

up to the fixed panel/sample factors. Total retained storage is
\(O(Q_n^2+(m+p)d)\), capped by a full-dimensional construction if (9)
exceeds the ambient width. Its prediction error can be any fixed inverse
power of \(n\), uniformly through the fitted endpoint, provided the
right side represents a useful rank. This is a conditional statement, not
an assertion that the norm caps establish (8) with suitable orders.

Here is the derivation. Use the ordinary first matrix on the input span as
the first moving block, with the source-metric norm corresponding to its
dense RMS Frobenius norm. The first selected update is

\[
 \dot W_C^{(1)}=-\frac2m\sum_a r_{C,a}
          \{g(A_{C,a})\odot k_{C,a}\}\widehat v_a^\top.
 \tag{10}
\]

The selected second matrix and readout have the same metric outer-product
updates as before. Include the first-layer backward vectors
\(g(A_a)\odot k_a\), the initialized first-matrix columns, and all ordinary
paired sources. Source action estimates remain valid for arbitrary input
Gram matrices because they only use normalized pairings and bounded data.

Real forward subtraction costs \(C(e+\eta)\). The second backward gate
costs \(C(1+n^{1/4})(e+\eta)\), using (5), and the first backward gate is
split as

\[
 g(A_C)\odot(k_C-k_R)+\{g(A_C)-g(A_R)\}\odot k_R.
\]

Bounded real \(g,g'\) and the dense anchor maximum \(M_n\) bound the second
term by \(CM_n(e+\eta)\), without using a selected-coordinate error bound.
Thus, with \(\mu_n=1+n^{1/4}+M_n\), the comparison satisfies

\[
 D^+e\le C(1+\mu_n\rho)(e+\eta).
 \tag{11}
\]

Since \(\int\rho\le C\), inverse-polynomial error requires only
\(\log(1/\eta)\le C\{\log(en)+\mu_n\}\).

For complex sources, the original first derivative is bounded on disks of
radius \(c(1+|A_{b,i}|)^{-3}\) about real preactivations, as proved in the
orthogonal Taylor note. A complex mobility-norm parameter ball of radius
\(c/[\sqrt n(1+R_n)^3]\) keeps all forward first preactivations in these
disks and all second preactivations in the fixed \(\phi_2\) strip. The
complex vector field has a width-independent mobility-norm bound there.
Picard contraction therefore gives source time disks of radius

\[
 r_n\ge\frac c{\sqrt n(1+R_n)^3}.
 \tag{12}
\]

All required sources have complex coordinate bound \(C\sqrt n\). There
are at most \(C\sqrt n(1+R_n)^3\log(en)\) half-radius panels, and a
Taylor degree \(C\{\log(en)+\mu_n\}\) suffices. The finite-origin-jet
compiler retains exact initialized-image pairing. This proves (9).

In particular, a sufficient condition for a genuinely subquadratic total
state is

\[
 (1+R_n)^3\log(en)\{\log(en)+n^{1/4}+M_n\}=o(\sqrt n).
 \tag{13}
\]

For example, \(R_n=O(\sqrt{\log n})\) and
\(M_n=O(n^\alpha)\), with fixed \(1/4\le\alpha<1/2\), give
\(O(n^{1+2\alpha}[\log(en)]^5)\) total state. A merely qualitative
\(M_n=o(\sqrt n)\) does not verify (13), because the stated logarithmic
factors and first-preactivation factor still have to be paid.

## The raw kernel and fitted-tail argument do extend

For correlated inputs define additional dense sources

\[
 q_{ba}=g(A_b)\odot g(A_a)\odot k_a,
 \qquad u_{ba}=\phi_2'(Z_b)\odot\delta_a,
 \qquad t_{ba}=\phi_2'(Z_b)\odot Wq_{ba}.
 \tag{14}
\]

Include \(q_{ba}\) in the first source space, its paired initialized image
\(W(0)q_{ba}\) in the second, and \(u_{ba},t_{ba}\) in the second. These
are finitely many \(O(m^2)\) families and have the same holomorphy and RMS
bounds on (12). Define selected versions by their exact current-state
formulas. Differentiating the actual raw selected observation gives

\[
 \begin{aligned}
 \dot r_C&=-\frac2m K_C^{\rm raw}r_C,\\
 K_{C,ba}^{\rm raw}
 &=\langle H_{C,a},H_{C,b}\rangle_{M_2}
  +\langle w_C,u_{C,ba}\rangle_{M_2}
       \langle U_{C,a},U_{C,b}\rangle_{M_1}
  +G_{ba}\langle w_C,t_{C,ba}\rangle_{M_2}.
 \end{aligned}
 \tag{15}
\]

In the dense Euclidean metric the last pairing equals
\(\langle g(A_b)\odot k_b,g(A_a)\odot k_a\rangle/n\), so (15) reduces to
the full canonical tangent kernel. The correlated selected kernel need not
be symmetric; its first-block terms need not be symmetric in \(a,b\) when
the gates fail to commute with the metric.

Anchor all gate differences to the dense reference, just as in
`RAW_TAYLOR_FITTING.md`. For example the product of first gates is split as

\[
 \begin{aligned}
 q_{C,ba}-(q_{ba})_I
 ={}&g(A_{C,b})\odot g(A_{C,a})\odot\{k_{C,a}-(k_a)_I\}\\
 &+\{g(A_{C,b})\odot g(A_{C,a})
                 -(g(A_b)\odot g(A_a))_I\}\odot(k_a)_I.
 \end{aligned}
\]

The selected gates are bounded, and the second line uses the crude dense
bound \(\|k_a\|_\infty\le C\sqrt n\). The new paired action estimate
controls \(B_R(q_{ba})_I-(Wq_{ba})_I\). The final gate in \(t_{ba}\)
uses the dense coordinate bound \(\|Wq_{ba}\|_\infty\le C\sqrt n\).
Pairing the sourced vectors then proves

\[
 \|K_C^{\rm raw}(\Theta)-K_n(T)\|_{\rm op}
 \le C\sqrt n\,(e+\eta)
 \tag{16}
\]

in a ball about the fixed dense reference at \(T\). There is no conversion
of an \(M_j\)-norm error to a coordinate error and no lower bound for the
smallest selected metric weight is used.

Consequently, if the finite-horizon compiler supplies \(e(T)\le n^{-D}\)
and \(\rho_C(T)\le Cn^{-D}\), then a radius \(c/\sqrt n\) ball inherits
\(\operatorname{sym}K_C^{\rm raw}\succeq(\kappa/2)I\). The exact residual
equation gives exponential decay, while
\(\|\dot\Theta_C\|\le C\rho_C\) gives remaining travel \(O(n^{-D})\).
For \(D>1/2\), this closes the ball and proves raw fitting, convergence and
all-time passive accuracy. Thus the fitted-tail bootstrap itself does not
require orthogonality. The unresolved issue is obtaining the subquadratic
finite-horizon source rank in (13).

## A useful all-time tail fact, and why it is insufficient by itself

The dense gap and energy identity give exponentially small mobility-norm
travel after any time \(T\). Let \(\varepsilon_T=Ce^{-\lambda T}\). Uniformly
for \(t\ge T\), forward subtraction therefore gives
\(\|Z_a(t)-Z_a(T)\|_2/\sqrt n\le\varepsilon_T\), and the readout and
operator differences have the same bound. Splitting the second response,
using the normalized fourth-moment bound (5), and using boundedness plus
Lipschitzness of \(\phi_2'\), gives

\[
 \begin{aligned}
 \frac{\|\delta_a(t)-\delta_a(T)\|_2}{\sqrt n}
 &\le C\varepsilon_T
 +\left(\frac1n\sum_i|w_i(T)|^4\right)^{1/4}
    \left(\frac1n\sum_i|\phi_2'(Z_{a,i}(t))
                           -\phi_2'(Z_{a,i}(T))|^4\right)^{1/4}\\
 &\le C\varepsilon_T^{1/2}.
 \end{aligned}
\]

The final step uses \(|\Delta\phi_2'|^4\le C|\Delta Z_a|^2\). It follows that

\[
 \sup_{t\ge T}\frac{\|k_a(t)-k_a(T)\|_2}{\sqrt n}
 \le C e^{-\lambda T/2}.
 \tag{17}
\]

Thus a separately proved fixed-horizon statement
\(\max_{t\le T,a,i}|k_{a,i}(t)|/\sqrt n\to0\) in probability would extend
to all time by first fixing a large \(T\), then taking width to infinity,
and finally sending \(T\) to infinity. But this only gives an unspecified
little-o rate. It does not supply the logarithmic savings in (13), and a
local or orthogonal population theorem must not be substituted for the
missing general correlated fixed-horizon premise.

## Corollary after the correlated row-confinement theorem

The separately verified `CORRELATED_ROW_GEOMETRY.md` proves, on the dense
fitting event combined with a Gaussian row-maximum event,

\[
 \sup_{t\ge0}\max_{j\le n}\|W^{(1)}_{j:}(t)\|_2
 \le C\sqrt{\log(en)}.
 \tag{18}
\]

For each fixed \(q>0\), this event has probability at least
\(1-Ce^{-cn}-n^{-q}\); its constants depend on the fixed data and \(q\).
The proof controls whole trained rows, so (18) simultaneously implies
\(R_n\le C\sqrt{\log(en)}\) for every fixed unit-input panel. No
independent-coordinate assumption is needed.

Suppose, in addition, that for some fixed moment order \(s>2\), and on an
event intersected with the preceding dense/row event,

\[
 \sup_{0\le t\le T_n}\max_{a\le m}
   \left(\frac1n\sum_{j=1}^n|k_{a,j}(t)|^s\right)^{1/s}
 \le C_s,
 \qquad T_n=D\log(en)/\lambda,
 \tag{19}
\]

with \(C_s\) independent of width. The fixed \(D\) is chosen for the desired
inverse-polynomial final accuracy. Then
\(M_n\le C_s n^{1/s}\). Set
\(\alpha=\max\{1/4,1/s\}<1/2\). Substituting (18)--(19) into (9) gives

\[
 Q_n\le C n^{1/2+\alpha}[\log(en)]^{5/2},
 \qquad
 \text{total retained state}
 \le C n^{1+2\alpha}[\log(en)]^5+C(m+p)d.
 \tag{20}
\]

Here \(p\) is the number of declared passive queries, as above, and all
training/panel factors are absorbed in \(C\) because the data are fixed.
Since \(1+2\alpha<2\), this is a strictly subquadratic total-state bound.
The runtime is the actual raw selected optimizer, with no clock switch or
output correction, and its exact fitted tail follows from (14)--(16).
For \(s\ge4\) the exponent in (20) is \(3/2\); any \(s>2\) already gives
a strict power saving over \(n^2\).

Condition (19) is the remaining assumption, not a result of the dense
fitting theorem. The unconditional dense estimates currently give

\[
 \sup_{t,a}\left(\frac1n\sum_j|k_{a,j}(t)|^2\right)^{1/2}\le C,
 \qquad
 \sup_{t,a}\left(\frac1n\sum_i|\delta_{a,i}(t)|^4\right)^{1/4}\le C.
 \tag{21}
\]

The second bound follows from \(|\phi_2'|\le1\) and (5). It is a bound on
the second-layer response, not the first backward carrier. It does not imply
(19), for the adaptive Gaussian-action reason following (7). A bound only
at each fixed physical time also does not by itself establish the supremum
through the width-dependent horizon \(T_n\). An expected moment estimate
likewise needs a specified probability and temporal-uniformity argument
before it can replace the eventwise hypothesis (19).

## Current conclusion

The scalar transformation and the orthogonal source count cannot simply be
reused after introducing correlations. Nevertheless, a direct-coordinate
Taylor runtime, its exact cross-sample tangent sources, and its all-time
fitting bootstrap are available under the explicit quantitative target
(13). The correlated row-confinement theorem supplies the required
first-preactivation maximum. The additional scientific work needed is a
useful finite-width bound for the adaptive initialized transpose action in
(7); the uniform \(s>2\) carrier estimate (19) is one precise sufficient
target. Gaussian independence is not available for free.

No impossibility of correlated compression is proved here. No unconditional
subquadratic total-state result for general correlated inputs has yet been
derived in this note.
