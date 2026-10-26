# Exact polynomial induction for all fixed-step historical geometry

This construction evaluates the infinite-width limit of every fixed finite
Euler history of the specified network. “Exact” refers to this fixed-step
limit and to the finite-width identities from which it is derived. It is not
an exact finite-width Gaussian representation, a continuous-time limit, or a
claim uniform in a growing number of updates. The result is internally derived
in this study; it has not been promoted into the maintained book.

The scientific inputs are the model in the assignment and the finite-program
theorem, source rule, Wick recurrence, and proofs in
`docs/02-gaussian-reuse.qmd`, together with `docs/notation.qmd`. No other study
is used.

## 1. Network and exact finite-width updates

There are three fixed unit inputs $x_a\in\mathbb R^3$, labels $y_a\in\mathbb R$,
and input Gram entries

\[
C_{ab}=x_a^\top x_b,\qquad a,b\in\{1,2,3\}.
\]

Thus $C\succeq0$ and $C_{aa}=1$, without an invertibility assumption.
At discrete step $t\in\mathbb N_0$, let

\[
\begin{aligned}
z^{(1)}_{a,t}&=A_t x_a,&
h^{(1)}_{a,t}&=\phi(z^{(1)}_{a,t}),\\
z^{(2)}_{a,t}&=W_t h^{(1)}_{a,t},&
h^{(2)}_{a,t}&=\phi(z^{(2)}_{a,t}),\\
f_{n,a,t}&=\frac{w_t^\top h^{(2)}_{a,t}}n,&
r_{n,a,t}&=f_{n,a,t}-y_a,
\end{aligned}
\qquad \phi(z)=\frac{z^2}{\sqrt3}.
\]

Here $A_t\in\mathbb R^{n\times3}$, $W_t\in\mathbb R^{n\times n}$, and
$w_t\in\mathbb R^n$. Initially the entries of $A_0$ are iid $N(0,1)$, the
entries of $W_0$ are iid $N(0,1/n)$, these matrices are independent, and
$w_0=0$ exactly. The notation here deliberately preserves the assignment's
first-layer normalization $A_tx_a$, rather than inserting the maintained
book's separate $1/\sqrt d$ convention. The resulting first-layer root
covariance is $C$.

Define the backward vectors, which do not contain the loss residual, by

\[
\delta^{(2)}_{a,t}
 =\frac2{\sqrt3}w_t\odot z^{(2)}_{a,t},\qquad
q^{(1)}_{a,t}=W_t^\top\delta^{(2)}_{a,t},\qquad
\delta^{(1)}_{a,t}
 =\frac2{\sqrt3}z^{(1)}_{a,t}\odot q^{(1)}_{a,t}.
\]

For loss $\mathcal L_n=\frac13\sum_a r_{n,a,t}^2$, Euler step $h$, and block
mobilities $(n,1,n)$, put $\tau=2h/3$. Direct differentiation gives

\[
\begin{aligned}
A_{t+1}&=A_t-\tau\sum_b r_{n,b,t}\delta^{(1)}_{b,t}x_b^\top,\\
W_{t+1}&=W_t-\frac\tau n\sum_b
 r_{n,b,t}\delta^{(2)}_{b,t}h^{(1)\top}_{b,t},\\
w_{t+1}&=w_t-\tau\sum_b r_{n,b,t}h^{(2)}_{b,t}.
\end{aligned}                                                    \tag{1}
\]

In particular, the first preactivation update and middle-layer memory are
the exact finite-width identities

\[
\begin{aligned}
z^{(1)}_{a,t+1}
 &=z^{(1)}_{a,t}-\tau\sum_b C_{ab}r_{n,b,t}\delta^{(1)}_{b,t},\\
W_t&=W_0+M_{n,t},\qquad
M_{n,t}=-\frac\tau n\sum_{s<t}\sum_b
 r_{n,b,s}\delta^{(2)}_{b,s}h^{(1)\top}_{b,s}.
\end{aligned}                                                    \tag{2}
\]

Every matrix action can therefore be expanded into one call to the named
initial matrix $W_0$, or its actual transpose, and finitely many normalized
same-layer pairings. Equation (2), not a changed parametrization of the
Euler update, is the starting point of the induction.

## 2. A finite Wick functional and its coefficient rules

For a finite symmetric positive semidefinite matrix $K\in\mathbb R^{N\times N}$,
define the linear Wick functional $\mathfrak W_K$ on polynomials in the
formal variables $g=(g_1,\ldots,g_N)$. Write $g^\alpha=\prod_jg_j^{\alpha_j}$,
where $\alpha\in\mathbb N_0^N$, and let $M_K(\alpha)=\mathfrak W_K[g^\alpha]$.
Set

\[
M_K(0)=1,\qquad M_K(\alpha)=0\quad\text{if }|\alpha|\text{ is odd}.
\]

For positive even total degree, choose any $i$ with $\alpha_i>0$ and use

\[
M_K(\alpha)=\sum_{j:\,\alpha_j-\mathbf1_{j=i}>0}
 (\alpha_j-\mathbf1_{j=i})K_{ij}
 M_K(\alpha-e_i-e_j).                                      \tag{3}
\]

Every term has total degree two less. Hence (3) is a terminating, explicit
finite arithmetic rule, including when $K$ is singular. Gaussian
integration by parts proves that it equals the Gaussian moment for covariance
$K$; equivalently it is the sum over all pairings of the indicated factors.
The pairing formula also proves that its value does not depend on the choice
of $i$. No probability integral is left to be evaluated.

If $P(g)=\sum_\alpha p_\alpha g^\alpha$ and
$Q(g)=\sum_\alpha q_\alpha g^\alpha$, their coefficient arrays obey

\[
\begin{aligned}
[P+Q]_\alpha&=p_\alpha+q_\alpha,&
[PQ]_\alpha&=\sum_{\beta+\gamma=\alpha}p_\beta q_\gamma,\\
[\partial_{g_j}P]_\alpha&=(\alpha_j+1)p_{\alpha+e_j},&
\mathfrak W_K[P]&=\sum_\alpha p_\alpha M_K(\alpha),\\
\mathfrak W_K[PQ]&=\sum_{\alpha,\beta}p_\alpha q_\beta
 M_K(\alpha+\beta),&
\mathfrak W_K[\partial_{g_j}P]
 &=\sum_{\alpha:\alpha_j>0}\alpha_jp_\alpha M_K(\alpha-e_j).
\end{aligned}                                                    \tag{4}
\]

All sums in (4) are over finite supports. Adjoining a source extends each
old multi-index by a zero entry. Formal differentiation in (4) holds all
coefficients, covariance entries, and previously computed scalar Wick values
fixed. In particular, it is not a derivative of a Gaussian sampling law.

## 3. Stored state and source names

The two hidden layers have different coordinate populations. The lower
population has root variables $G_1,G_2,G_3$, with

\[
\operatorname{Cov}(G_a,G_b)=C_{ab}.
\]

For each sample $a$ and step $s$, retain a distinct lower-population
Gaussian source $\zeta_{a,s}$ for a reverse call to $W_0^\top$, and a
distinct upper-population Gaussian source $\xi_{a,s}$ for a forward call
to $W_0$. All these Gaussian variables are centered. The source groups $G$, $\zeta$, and $\xi$ are independent;
sources within a group have the covariances constructed below. Independence
of these Gaussian groups does not remove the response terms from matrix
outputs.

At the beginning of step $t$, the state consists of the following finite
data:

- The source covariance on $(G_a,\zeta_{a,s}:s<t)$ and that on
  $(\xi_{a,s}:s<t)$.
- Polynomial maps for all earlier layer fields, the current lower
  preactivations $Z^{(1)}_{a,t}$, and the current upper readout $w_t$.
- The earlier predictions and residuals, all stored scalar overlaps, and
  all response coefficients already computed.

Here capitals denote the population representatives of the finite vectors;
the stored readout keeps the assignment's symbol $w_t$, now an upper-layer
polynomial. The lower fields are polynomials in $G,\zeta$, and the upper
fields are polynomials in $\xi$. All coefficients are deterministic.

Write $\mathfrak W_1$ and $\mathfrak W_2$ for the Wick functionals of the
currently available lower and upper covariance matrices. A later covariance
extension leaves the evaluation of every old polynomial unchanged. The
initial state is

\[
Z^{(1)}_{a,0}=G_a,\qquad w_0=0,
\]

with no matrix sources and no historical sums. The following construction
specifies the full transition to step $t+1$.

## 4. Causal step $t\longmapsto t+1$

First form the lower activations

\[
H^{(1)}_{a,t}=\frac{(Z^{(1)}_{a,t})^2}{\sqrt3}.
\]

Compute all required lower historical overlaps by (4), in particular

\[
G^{(1)}_{bs,at}
 :=\mathfrak W_1[H^{(1)}_{b,s}H^{(1)}_{a,t}],\qquad s\le t.
                                                               \tag{5}
\]

The superscript distinguishes this activation Gram from the input Gram $C$.
Append the three forward sources $\xi_{a,t}$, prescribing every new entry
of their covariance by

\[
\operatorname{Cov}(\xi_{a,t},\xi_{b,s})
  =G^{(1)}_{bs,at},\qquad 0\le s\le t.                           \tag{6}
\]

The full covariance in (6) is the Gram matrix of the lower input
polynomials $H^{(1)}_{a,s}$ under $\mathfrak W_1$, so it is positive
semidefinite. All inputs of this batch are already known, and no reverse
call is inserted between its forward calls.

For each earlier reverse call define the forward response coefficient

\[
\alpha_{at,bs}
 :=\mathfrak W_1[\partial_{\zeta_{b,s}}H^{(1)}_{a,t}],\qquad s<t.
                                                               \tag{7}
\]

Then the actual upper preactivation, including both reuse of $W_0$ and
the learned part of $W_t$, is the explicit polynomial

\[
Z^{(2)}_{a,t}
 =\xi_{a,t}
  +\sum_{s<t}\sum_b
    \bigl(\alpha_{at,bs}-\tau r_{b,s}G^{(1)}_{bs,at}\bigr)
    \Delta^{(2)}_{b,s}.                                      \tag{8}
\]

The first part of the coefficient in parentheses is the source response of
the forward call $W_0H^{(1)}_{a,t}$. The second is precisely the action of
the finite-rank memory in (2). All terms in (8) are in the upper population.
Now set

\[
\begin{aligned}
H^{(2)}_{a,t}&=\frac{(Z^{(2)}_{a,t})^2}{\sqrt3},\\
f_{a,t}&=\mathfrak W_2[w_tH^{(2)}_{a,t}],\qquad
r_{a,t}=f_{a,t}-y_a,\\
\Delta^{(2)}_{a,t}&=\frac2{\sqrt3}w_t Z^{(2)}_{a,t}.
\end{aligned}                                                    \tag{9}
\]

Next compute the upper backward Gram entries

\[
D^{(2)}_{bs,at}
 :=\mathfrak W_2[\Delta^{(2)}_{b,s}\Delta^{(2)}_{a,t}],\qquad s\le t,
                                                               \tag{10}
\]

and append the three reverse sources $\zeta_{a,t}$ by

\[
\operatorname{Cov}(\zeta_{a,t},\zeta_{b,s})
 =D^{(2)}_{bs,at},\qquad 0\le s\le t,\qquad
\operatorname{Cov}(G_c,\zeta_{a,t})=0.                           \tag{11}
\]

Again this is a positive semidefinite Gram extension. Each reverse query
input in the batch has already been constructed in (9). For all forward
calls up to and including the current step, set

\[
\beta_{at,bs}
 :=\mathfrak W_2[\partial_{\xi_{b,s}}\Delta^{(2)}_{a,t}],
 \qquad 0\le s\le t.                                          \tag{12}
\]

The lower backward action and derivative are

\[
\begin{aligned}
Q^{(1)}_{a,t}
 &=\zeta_{a,t}
   +\sum_{s\le t}\sum_b\beta_{at,bs}H^{(1)}_{b,s}
   -\tau\sum_{s<t}\sum_b r_{b,s}D^{(2)}_{bs,at}H^{(1)}_{b,s},\\
\Delta^{(1)}_{a,t}
 &=\frac2{\sqrt3}Z^{(1)}_{a,t}Q^{(1)}_{a,t}.
\end{aligned}                                                    \tag{13}
\]

The different time ranges in (8) and (13) are essential: at step $t$,
the forward calls precede all reverse calls, whereas the learned weight
contains updates only from $s<t$. Finally update the stored polynomial maps

\[
\begin{aligned}
Z^{(1)}_{a,t+1}
 &=Z^{(1)}_{a,t}-\tau\sum_b C_{ab}r_{b,t}\Delta^{(1)}_{b,t},\\
w_{t+1}
 &=w_t-\tau\sum_b r_{b,t}H^{(2)}_{b,t}.
\end{aligned}                                                    \tag{14}
\]

Equations (3)--(14) use only known polynomials, source-covariance entries,
finite sums, finite products, and formal partials. In particular, they
contain no unspecified expectation and no implicit equation.

For complete coefficient-level specificity, let $p[P]$ be the finite
coefficient array of $P$, let $p*q$ denote the convolution in (4), and
let $e[\xi_{a,t}]$ and $e[\zeta_{a,t}]$ be the arrays containing the
single coefficient one for those linear monomials. Besides the scalar rules
(3)--(7) and (10)--(12), the field update is exactly

\[
\begin{aligned}
p[H^{(1)}_{a,t}]&=3^{-1/2}p[Z^{(1)}_{a,t}]*p[Z^{(1)}_{a,t}],\\
p[Z^{(2)}_{a,t}]&=e[\xi_{a,t}]
 +\sum_{s<t,b}(\alpha_{at,bs}-\tau r_{b,s}G^{(1)}_{bs,at})
 p[\Delta^{(2)}_{b,s}],\\
p[H^{(2)}_{a,t}]&=3^{-1/2}p[Z^{(2)}_{a,t}]*p[Z^{(2)}_{a,t}],\\
p[\Delta^{(2)}_{a,t}]&=2\,3^{-1/2}p[w_t]*p[Z^{(2)}_{a,t}],\\
p[Q^{(1)}_{a,t}]&=e[\zeta_{a,t}]
 +\sum_{s\le t,b}\beta_{at,bs}p[H^{(1)}_{b,s}]
 -\tau\sum_{s<t,b}r_{b,s}D^{(2)}_{bs,at}p[H^{(1)}_{b,s}],\\
p[\Delta^{(1)}_{a,t}]&=2\,3^{-1/2}p[Z^{(1)}_{a,t}]*p[Q^{(1)}_{a,t}],\\
p[Z^{(1)}_{a,t+1}]&=p[Z^{(1)}_{a,t}]
 -\tau\sum_b C_{ab}r_{b,t}p[\Delta^{(1)}_{b,t}],\\
p[w_{t+1}]&=p[w_t]-\tau\sum_b r_{b,t}p[H^{(2)}_{b,t}].
\end{aligned}                                                    \tag{15}
\]

Old arrays are first extended by zero in newly appended source coordinates.
Thus (15) specifies an ordinary finite coefficient computation, with no
polynomial interpolation or fitting step.

## 5. All historical norms, mixed pairings, and response derivatives

For any two stored lower-layer polynomial fields $P_{a,s}$ and $Q_{b,u}$,
including fields of different roles and different times, their limiting
normalized pairing is

\[
\lim_{n\to\infty}\frac{p_{n,a,s}^\top q_{n,b,u}}n
 =\mathfrak W_1[P_{a,s}Q_{b,u}].                                \tag{16}
\]

The same formula with $\mathfrak W_2$ holds in the upper layer. Examples
include $Z^{(1)}H^{(1)}$, $H^{(1)}\Delta^{(1)}$, $Q^{(1)}\Delta^{(1)}$,
$Z^{(2)}\Delta^{(2)}$, $H^{(2)}\Delta^{(2)}$, and $w_sH^{(2)}_{a,u}$.
No symmetry is imposed on two different roles: exchanging both arguments
preserves the pairing, but exchanging only their sample or time indices need
not. Squared RMS norms are $\mathfrak W_\ell[P^2]$; RMS norms are their
nonnegative square roots. Inner products of polynomial responses are obtained
by replacing either field with any of its finite formal source partials and
using (4). Thus all derivative-response Gram matrices are also determined.

The same-time and historical mobility-weighted prediction derivative Gram
has the explicit form

\[
\begin{aligned}
K_{as,bu}
 &=C_{ab}\mathfrak W_1[\Delta^{(1)}_{a,s}\Delta^{(1)}_{b,u}]\\
 &\quad+\mathfrak W_2[\Delta^{(2)}_{a,s}\Delta^{(2)}_{b,u}]
           \mathfrak W_1[H^{(1)}_{a,s}H^{(1)}_{b,u}]\\
 &\quad+\mathfrak W_2[H^{(2)}_{a,s}H^{(2)}_{b,u}].
\end{aligned}                                                    \tag{17}
\]

Indeed the three finite derivative blocks are
$\delta^{(1)}_{a,s}x_a^\top/n$,
$\delta^{(2)}_{a,s}h^{(1)\top}_{a,s}/n$, and
$h^{(2)}_{a,s}/n$; taking their parameter-space inner products with
mobilities $(n,1,n)$ gives exactly (17) after the limit. This is a
historical gradient pairing, not an assertion that finite Euler prediction
increments equal a first-order kernel update.

The learned middle-layer memory is represented by the finite sum of typed
rank-one operators

\[
M_t=-\tau\sum_{s<t,b}r_{b,s}
       \Delta^{(2)}_{b,s}\otimes H^{(1)}_{b,s},\qquad
(U\otimes V)P=U\mathfrak W_1[VP].                              \tag{18}
\]

For any two memories, their Hilbert--Schmidt pairing is the explicit product
of two historical Gram entries:

\[
\langle M_t,M_u\rangle_{\rm HS}
 =\tau^2\sum_{s<t,b}\sum_{v<u,c}
  r_{b,s}r_{c,v}\,
  \mathfrak W_2[\Delta^{(2)}_{b,s}\Delta^{(2)}_{c,v}]
  \mathfrak W_1[H^{(1)}_{b,s}H^{(1)}_{c,v}].                    \tag{19}
\]

In finite width this is the limit of the ordinary Frobenius pairing
$\langle M_{n,t},M_{n,u}\rangle_F$, without an additional $1/n$.
For individual sample writes, retain their two residual factors and the
factor $\tau^2$ in (19). The formula also defines their overlap when a
residual is zero; no division by residuals occurs.

## 6. Meaningful pairings across layers

The raw expression $n^{-1}\sum_i v_i u_i$, with $v$ from layer one and
$u$ from layer two, uses a chosen identification of two independently
indexed populations. It is not a same-type contraction in the source
theorem. A relabeling of only one population changes that expression while
preserving the network after the corresponding row or column permutations.
Consequently (16) makes no assertion about such aligned-index pairings, and
independently realizing the two source spaces is not a proof of a limit for
them.

The matrix-mediated pairing is intrinsic. Let $V$ be any stored lower
polynomial and $U$ any stored upper polynomial after a finite transcript
with forward index set $\mathcal F$ and reverse index set $\mathcal R$.
An appended query $W_0V$ introduces one source $\xi_V$, with

\[
\operatorname{Cov}(\xi_V,\xi_{b,s})
 =\mathfrak W_1[VH^{(1)}_{b,s}],\quad (b,s)\in\mathcal F,\qquad
\operatorname{Var}(\xi_V)=\mathfrak W_1[V^2],
\]

and returns

\[
\xi_V+\sum_{(b,s)\in\mathcal R}
 \Delta^{(2)}_{b,s}\mathfrak W_1[\partial_{\zeta_{b,s}}V].
\]

Gaussian integration by parts evaluates its pairing with the already stored
$U$ without even retaining the appended source:

\[
\begin{aligned}
\mathcal B_0(U,V)
 &:={\lim_{n\to\infty}}\frac{u_n^\top W_0v_n}{n}\\
 &=\sum_{(b,s)\in\mathcal F}
      \mathfrak W_1[VH^{(1)}_{b,s}]
      \mathfrak W_2[\partial_{\xi_{b,s}}U]\\
 &\quad+\sum_{(b,s)\in\mathcal R}
      \mathfrak W_1[\partial_{\zeta_{b,s}}V]
      \mathfrak W_2[U\Delta^{(2)}_{b,s}].
\end{aligned}                                                    \tag{20}
\]

The derivative with respect to the new $\xi_V$ is zero because $U$
predates the appended query. This proves (20) directly from the source rule.
Appending the reverse query $W_0^\top U$ gives the same two sums and hence
the same value, as required by the finite transpose identity. For a trained
matrix at any stored step $t$, the canonical pairing is

\[
\mathcal B_t(U,V)=\mathcal B_0(U,V)
 -\tau\sum_{s<t,b}r_{b,s}
   \mathfrak W_2[U\Delta^{(2)}_{b,s}]
   \mathfrak W_1[H^{(1)}_{b,s}V].                               \tag{21}
\]

This allows $U,V$ to be fields from different historical times, including
times later than $t$, provided the transcript contains those fields.
Norms and joint geometry of additional matrix images can instead be obtained
by actually appending their finite list of queries and applying (3)--(4).
No claim about a global operator norm follows from a finite list of field
moments.

## 7. Closure, singularity, and fixed-step justification

For each fixed finite horizon $T$, every stored polynomial coefficient,
source-covariance entry, response coefficient, prediction, residual, and
polynomial historical moment belongs to

\[
\mathbb Q(\sqrt3)[\{C_{ab}\}_{a,b=1}^3,y_1,y_2,y_3,\tau].       \tag{22}
\]

To prove this, the initial field coefficients are zero or one, the initial
covariance is $C$, and $3^{-1/2}=\sqrt3/3\in\mathbb Q(\sqrt3)$.
Assume the assertion through the beginning of step $t$. Convolution,
formal differentiation, and the terminating recurrence (3) preserve the
ring in (22). Consequently (5)--(7) give polynomial covariance and response
entries; (8)--(9) give polynomial field coefficients, predictions, and
residuals; (10)--(12) give polynomial reverse-covariance and response
entries; and (13)--(15) give the next polynomial fields. This closes the
induction. Equations (16)--(21), when they are polynomial moments or
pairings, preserve the same ring. An RMS is a square root of such a
polynomial and is not claimed to be polynomial itself; normalized angles
would additionally require nonzero denominators.

The ring statement concerns coefficients of polynomials in *named correlated
Gaussian sources*. It does not assert polynomial coefficients for a chosen
Cholesky representation in independent standard Gaussians. No such
factorization, covariance inverse, or Gram pseudoinverse is part of the
evaluation algorithm.

At every source extension, positive semidefiniteness follows from its input
Gram form. Sources can therefore repeat in law or have zero variance. Their
formal names remain distinct: derivatives are taken before restricting a
polynomial to the support of the Gaussian law. For example,
$\Delta^{(2)}_{a,0}=0$ and the sources $\zeta_{a,0}$ have zero covariance,
but the formal returned reverse expression is $\zeta_{a,0}$. It represents
zero on the Gaussian support while retaining its source name for later
formal partials. One must not quotient polynomial expressions by identities
that hold only on that support. The response rule, with the zero input
factor retained where appropriate, handles this degeneracy without any
division. The same rule handles repeated inputs and singular $C$.

Finally, the fixed finite Gaussian-program theorem in
`docs/02-gaussian-reuse.qmd#thm-mfp-finite-derivative-program` applies as
follows. The lower root tuple $(A_0x_1,A_0x_2,A_0x_3)$ has iid Gaussian
coordinate tuples with covariance $C$, including singular $C$; the upper
initial readout is a deterministic zero root. The sole initialized matrix
$W_0$ has iid $N(0,1/n)$ entries, is independent of those roots, and maps
between distinct types. Equations (1)--(2) expand a fixed number of updates
into a finite acyclic list of coordinate polynomial maps, scalar sums and
products, normalized averages, and calls to that matrix and its transpose.
The activation and all its derivatives have polynomial growth. Every
theorem hypothesis is therefore met. Its source rule is exactly (6)--(13).

It follows that for every fixed $T$, every scalar output specified above
converges to its Wick value in every finite $L^p$, and the joint empirical
law of any fixed same-layer history converges in probability in
Wasserstein distance $\mathcal W_2$ to the constructed polynomial Gaussian
law. The theorem's uniform moments justify polynomial observable limits;
the source-response proof handles singular query Grams. No stability bound
as $T\to\infty$, loss fitting statement, or width-versus-time rate is used
or concluded.
