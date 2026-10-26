# Exact response geometry through two Euler updates

This note addresses only finite-step geometry. It makes no fitting or
loss-decay assertion. Every formula below is exact in the population limit
of the stated finite program, not a small-step expansion.

## 1. Setup and the explicit arithmetic rule

There are three unit inputs x_a in R^3 and fixed labels y_a. Write
C_ab=x_a^T x_b, so C is positive semidefinite with diagonal one; no distinct
pair has |C_ab|=1. Planar triples and singular C are allowed. The finite
network is

\[
z_a^{(1)}=Ax_a,\quad h_a^{(1)}=(z_a^{(1)})^2/\sqrt3,\quad
z_a^{(2)}=Wh_a^{(1)},\quad h_a^{(2)}=(z_a^{(2)})^2/\sqrt3,\quad
f_a=w^Th_a^{(2)}/n.
\]

Squares and products of vector coordinates are componentwise. A has iid
N(0,1) entries, W has iid N(0,1/n) entries, the matrices are independent,
and w_0=0 exactly. Unit inputs replace the book's norm-sqrt(d) convention;
this is the same forward scaling after rescaling the supplied inputs.
The loss is L=||f-y||^2/3. Define tau=2h/3 for physical Euler step h.
Parameter mobilities (n,1,n) give the simultaneous updates

\[
\begin{aligned}
w_{t+1}&=w_t-\tau\sum_a r_{a,t}h_a^{(2),t},\\
W_{t+1}&=W_t-\frac\tau n\sum_a r_{a,t}
 \delta_a^{(2),t}h_a^{(1),tT},\\
A_{t+1}&=A_t-\tau\sum_a r_{a,t}\delta_a^{(1),t}x_a^T,
\end{aligned}
\]

where r=f-y, delta_a^(2)=2w z_a^(2)/sqrt(3),
b_a=W^T delta_a^(2), and delta_a^(1)=2z_a^(1)b_a/sqrt(3).
Capital Z,H,Delta,B denote the population coordinates of z,h,delta,b.
The population readout is w. Each finite h and step count is fixed before
the width tends to infinity.

There will be no unevaluated Gaussian expectations in coefficient definitions.
For a centered Gaussian covariance Sigma, define the following finite
arithmetic operation on monomials and extend it linearly to polynomials:

\[
\operatorname{Wick}_{\Sigma}[g_{i_1}\cdots g_{i_k}]
=\begin{cases}
1,&k=0,\\
0,&k\text{ odd},\\
\displaystyle\sum_{\pi\in\mathcal P_2(k)}
 \prod_{\{u,v\}\in\pi}\Sigma_{i_ui_v},&k\text{ even}.
\end{cases}                                                    \tag{1}
\]

Here P_2(k) is the finite set of partitions into unordered pairs.
For example Wick[Ga^2 Gb^2]=Sigma_aa Sigma_bb+2Sigma_ab^2.
Gaussian integration by parts proves (1), also for singular covariance:
write g as a linear image of independent standard Gaussians and apply
the one-variable identity E[gP]=E[P'] repeatedly. Thus (1) is an explicit
finite sum of products, not an instruction to estimate an expectation.

If P_i(g)=sum_alpha p_i,alpha g^alpha, the full geometry is

\[
\mathcal G_{ij}
=\sum_{\alpha,\beta}p_{i,\alpha}p_{j,\beta}
 \operatorname{Wick}_{\Sigma}[g^{\alpha+\beta}].                 \tag{2}
\]

All pairings, including means by pairing with 1, are entries of (2).
The limiting RMS norm is sqrt(G_ii); the angle cosine is
G_ij/sqrt(G_ii G_jj) when both norms are nonzero. Zero vectors have
well-defined pairings but no defined angle. The state retained for induction
is the list of polynomials, their named Gaussian sources and covariance,
and scalar residual/update coefficients. Pairwise Grams alone are not
asserted to be sufficient: multiplying nonlinear fields requires higher
joint moments, which (1) determines from this richer state.

## 2. Step zero

Set

\[
S_{ab}=\frac{1+2C_{ab}^2}{3},\qquad
Q_{ab}=\frac{1+2S_{ab}^2}{3}
      =\frac{11+8C_{ab}^2+8C_{ab}^4}{27}.
\]

Use independent neuron-population spaces. On the lower one, X is centered
Gaussian with covariance C. On the upper one, G is centered Gaussian with
covariance S. The complete initial fields are

\[
\begin{array}{c|ccccc}
&Z_a^{(1),0}&H_a^{(1),0}&B_{a,0}&\Delta_a^{(1),0}\\ \hline
&X_a&X_a^2/\sqrt3&0&0
\end{array}
\qquad
\begin{array}{c|cccc}
&Z_a^{(2),0}&H_a^{(2),0}&\Delta_a^{(2),0}&w_0\\ \hline
&G_a&G_a^2/\sqrt3&0&0.
\end{array}
\]

Also f_0=0 and r_0=-y. The nonzero within-layer Gram blocks are
Z1-Z1=C, H1-H1=S, Z2-Z2=S, H2-H2=Q. Z-H pairings are zero by oddness.
Each H has mean 1/sqrt(3). These statements and every zero block follow
directly from (1), including cross-sample entries.

## 3. Step one: all backward fields included

Since w_0=0, both hidden matrices stay exactly unchanged at the first
update. Thus Z and H at step one equal their step-zero versions. The new
upper fields and scalar outputs are

\[
\begin{aligned}
w_1&=\frac\tau{\sqrt3}\sum_c y_cG_c^2,\\
\Delta_a^{(2),1}
 &=\frac{2\tau}{3}G_a\sum_c y_cG_c^2,\\
f_{a,1}&=\tau\sum_b Q_{ab}y_b,\qquad r_{a,1}=f_{a,1}-y_a.
\end{aligned}                                                   \tag{3}
\]

Introduce the lower centered Gaussian vector T_1, independent of X, with
fully specified covariance

\[
\operatorname{Cov}(T_{a,1},T_{b,1})
=\frac{4\tau^2}{9}\sum_{c,d}y_cy_d
 \operatorname{Wick}_{S}[G_aG_bG_c^2G_d^2].                     \tag{4}
\]

Put

\[
\alpha_{ac}=\frac{2\tau}{3}
 \left(\mathbf1_{a=c}\sum_b y_b+2y_cS_{ac}\right).
\]

Then the complete lower backward fields are

\[
B_{a,1}=T_{a,1}+\frac1{\sqrt3}\sum_c\alpha_{ac}X_c^2,
\qquad
\Delta_a^{(1),1}=\frac2{\sqrt3}X_aB_{a,1}.                    \tag{5}
\]

The second term in B is the Gaussian-conditioning response; it is not
optional. For an initialized W used forward on H1 and then backward on p,
the source rule returns T+sum_c H1_c E[partial_{G_c}p]. Differentiating
the displayed cubic Delta2 in (3) and applying (1) gives alpha exactly.
The transpose source covariance is the uncentered second moment (4),
not its centered version and not a covariance with the response subtracted.

For illustration, several nontrivial Gram blocks, in addition to the
unchanged forward blocks, are

\[
\begin{aligned}
\mathbb E_2[H_a^{(2),0}w_1]&=\tau(Qy)_a,&
\mathbb E_2[w_1^2]&=\tau^2 y^TQy,\\
\mathbb E_2[G_a\Delta_b^{(2),1}]
 &=\frac{2\tau}{3}\left(S_{ab}\sum_c y_c
             +2\sum_c y_cS_{ac}S_{bc}\right),\\
\mathbb E_1[H_a^{(1),0}B_{b,1}]&=\sum_c\alpha_{bc}S_{ac},\\
\mathbb E_1[B_{a,1}B_{b,1}]
 &=\operatorname{Cov}(T_{a,1},T_{b,1})
     +\sum_{c,d}\alpha_{ac}\alpha_{bd}S_{cd},\\
\mathbb E_1[\Delta_a^{(1),1}\Delta_b^{(1),1}]
 &=\frac43 C_{ab}\operatorname{Cov}(T_{a,1},T_{b,1})
  +\frac49\sum_{c,d}\alpha_{ac}\alpha_{bd}
       \operatorname{Wick}_{C}[X_aX_bX_c^2X_d^2].
\end{aligned}                                                   \tag{6}
\]

Every other step-zero/one block is (2) applied to (3)–(5).
In particular H2-Delta2 and w1-Delta2 vanish by upper-source parity;
H1-Delta1 vanishes by lower-root parity. Equations (1)–(5), not merely
the illustrative blocks (6), specify the whole historical Gram.

## 4. Step two: exact forward and backward polynomials

Write Sigma_lower,1 for the block diagonal covariance of (X,T_1), given
by C and (4). Define the following explicit lower polynomial:

\[
P_a=X_a-\frac{2\tau}{\sqrt3}\sum_b C_{ab}r_{b,1}X_b
 \left(T_{b,1}+\frac1{\sqrt3}\sum_c\alpha_{bc}X_c^2\right).
                                                                    \tag{7}
\]

Thus Z_a^(1),2=P_a and H_a^(1),2=P_a^2/sqrt(3). Introduce a new upper
Gaussian triple G_2 jointly with G, with its entire covariance specified by

\[
\begin{aligned}
\operatorname{Cov}(G_a,G_b)&=S_{ab},\\
\operatorname{Cov}(G_a,G_{b,2})
 &=\tfrac13\operatorname{Wick}_{\Sigma_{\rm lower,1}}[X_a^2P_b^2],\\
\operatorname{Cov}(G_{a,2},G_{b,2})
 &=\tfrac13\operatorname{Wick}_{\Sigma_{\rm lower,1}}[P_a^2P_b^2].
\end{aligned}                                                       \tag{8}
\]

Denote this six-by-six covariance by Sigma_upper,2. It is an actual Gram
extension, hence positive semidefinite, even in degenerate cases. It does
not say that G_2 is independent of G.

The complete coefficient of the old backward field in the new forward
response is

\[
\Gamma_{ab}=-\tau r_{b,1}\left(
 \frac43 C_{ab}\operatorname{Wick}_{\Sigma_{\rm lower,1}}[X_bP_a]
 +\frac13\operatorname{Wick}_{\Sigma_{\rm lower,1}}[X_b^2P_a^2]
 \right).                                                         \tag{9}
\]

The two terms are respectively the Gaussian-reuse correction and the
trained rank-one matrix action. For a further expanded check of the first,

\[
\operatorname{Wick}_{\Sigma_{\rm lower,1}}[X_bP_a]
=C_{ab}-\frac{2\tau}{3}\sum_{c,d}C_{ac}r_{c,1}\alpha_{cd}
 (C_{bc}+2C_{bd}C_{cd}).                                          \tag{10}
\]

Indeed partial_{T_b,1}(P_a^2/sqrt(3))
=-(4tau/3)C_ab r_b,1 X_bP_a, proving the first term of (9).
The remaining term comes from W_2=W_0-tau sum_b
r_b,1 delta_b^(2),1 h_b^(1),0T/n, since the time-zero matrix update is zero.

All upper step-two fields are now explicit polynomials in (G,G_2):

\[
\begin{aligned}
Z_a^{(2),2}&=G_{a,2}+\sum_b\Gamma_{ab}\Delta_b^{(2),1},\\
H_a^{(2),2}&=(Z_a^{(2),2})^2/\sqrt3,\\
w_2&=\frac\tau{\sqrt3}\sum_c(y_c-r_{c,1})G_c^2,\\
\Delta_a^{(2),2}&=\frac2{\sqrt3}w_2Z_a^{(2),2},\\
f_{a,2}&=\operatorname{Wick}_{\Sigma_{\rm upper,2}}
           [w_2H_a^{(2),2}],\qquad r_{a,2}=f_{a,2}-y_a.
\end{aligned}                                                       \tag{11}
\]

It remains to give the backward fields at step two, not merely those used
to reach it. Introduce T_2 jointly with T_1, independent of X, by

\[
\operatorname{Cov}(T_{a,s},T_{b,t})
=\operatorname{Wick}_{\Sigma_{\rm upper,2}}
 [\Delta_a^{(2),s}\Delta_b^{(2),t}],\qquad s,t\in\{1,2\}.       \tag{12}
\]

The s=t=1 block agrees with (4). The covariance of (X,T_1,T_2), with
zero root/source cross blocks, is denoted Sigma_lower,2. To avoid even an
implicit source differentiation in this two-step formula, set

\[
\begin{aligned}
\beta_{ac}
={}&\operatorname{Wick}_{\Sigma_{\rm upper,2}}\left[
 \frac{4\tau}{3}(y_c-r_{c,1})G_c Z_a^{(2),2}\right.\\
&\left.\qquad+\frac{4\tau}{3\sqrt3}w_2
  \left(\Gamma_{ac}\sum_jy_jG_j^2
       +2y_cG_c\sum_b\Gamma_{ab}G_b\right)\right]\\
&-\tau r_{c,1}\operatorname{Wick}_{\Sigma_{\rm upper,2}}
    [\Delta_c^{(2),1}\Delta_a^{(2),2}].
\end{aligned}                                                       \tag{13}
\]

Then

\[
\begin{aligned}
B_{a,2}
 &=T_{a,2}+\sum_c\beta_{ac}\frac{X_c^2}{\sqrt3}
   +\frac{2\tau}{3}\left(\sum_c(y_c-r_{c,1})\right)
         \frac{P_a^2}{\sqrt3},\\
\Delta_a^{(1),2}&=\frac2{\sqrt3}P_aB_{a,2}.
\end{aligned}                                                       \tag{14}
\]

For verification, the first two terms inside Wick in (13) are exactly
partial_{G_c}Delta_a^(2),2. The last term is the learned-matrix transpose
action. The new-forward-source derivative is
partial_{G_c,2}Delta_a^(2),2=(2/sqrt(3))w_2 1_{a=c}; its Wick value is
(2tau/3)sum_j(y_j-r_j,1)1_{a=c}, giving the last term of B in (14).
All partials hold deterministic previously computed coefficients fixed.

No new forward query was required at step one: its feature vector was
exactly identical to step zero already at finite width. Equations (3)–(14)
cache that identical initialized-matrix call. This is an exact reduction
of the finite program, not differentiation after arbitrarily identifying
singular formal source variables. Retaining both calls instead gives
G_1=G_0 on their Gaussian support and the sum of their two response
coefficients; it gives exactly (13)–(14).

## 5. The entire historical Gram, without omitted blocks

Form the lower polynomial list

\[
\mathcal F_1=\bigl(1,
 \{Z_a^{(1),s},H_a^{(1),s},B_{a,s},\Delta_a^{(1),s}}
 _{a=1,2,3;\ s=0,1,2}\bigr)
\]

on (X,T_1,T_2), and the upper polynomial list

\[
\mathcal F_2=\bigl(1,w_0,w_1,w_2,
 \{Z_a^{(2),s},H_a^{(2),s},\Delta_a^{(2),s}}
 _{a=1,2,3;\ s=0,1,2}\bigr)
\]

on (G,G_2). Every entry of both historical Grams is the explicit formula

\[
(\mathcal G_\ell)_{ij}
=\operatorname{Wick}_{\Sigma_{\rm layer,2}}
    [ (\mathcal F_\ell)_i(\mathcal F_\ell)_j],\qquad\ell=1,2,    \tag{15}
\]

where Sigma_layer,2 is Sigma_lower,2 for ell=1 and Sigma_upper,2 for ell=2.
Formula (1) expands (15) into a finite sum in tau,C,y alone. Thus (15)
specifies all sample/sample, time/time, forward/backward pairings, not only
selected blocks or a covariance kernel of the forward activations.

For step two the top polynomials have degree at most six in six Gaussian
variables, and the lower polynomials degree at most nine in nine Gaussian
variables. Consequently the two Gram formulas use Wick moments of orders
at most twelve and eighteen, respectively. These are bounds in the named
sources; coefficient degrees in tau,C,y are a separate issue. Nothing is
discarded from a Taylor series or moment hierarchy.

Different neuron layers are different vector types; a direct coordinatewise
pairing between them requires a fixed index identification chosen independently
of the observed network. For such an identification, its limit is the product of the means, hence
also explicit by (1). To prove it, the full network law is invariant under
independent permutations of the two neuron layers. Randomly permute one
layer before pairing, without changing its distribution. Conditional on
the two lists, the pairing has mean the product of the empirical means
and variance at most the product of their empirical second moments divided
by n-1. The fixed-program uniform moments make that variance vanish.
Means converge by the same program theorem. This does not replace a
matrix-mediated forward/backward pairing by a product of means.

The meaningful geometry of middle-layer rank-one additions is

\[
\lim_{n\to\infty}\left\langle
 \frac{\delta_a^{(2),s}h_a^{(1),sT}}n,
 \frac{\delta_b^{(2),t}h_b^{(1),tT}}n\right\rangle_F
=\mathbb E_2[\Delta_a^{(2),s}\Delta_b^{(2),t}]
 \mathbb E_1[H_a^{(1),s}H_b^{(1),t}].                           \tag{16}
\]

Both factors are entries of (15). Multiply by tau^2 r_a,s r_b,t and sum
to obtain any learned-middle-matrix increment inner product. Readout
increment geometry uses the upper H-H blocks. Read-in increment geometry,
with the Frobenius product divided by n, uses
C_ab E_1[Delta_a^(1),s Delta_b^(1),t]. Thus all accumulated trained
rank-one coefficients and their relevant overlaps are explicit as well.

## 6. Closed induction at every finite step

For the general recursion keep a separate formal source G_a,s for every
forward call. At steps after zero retain T_a,s for every reverse call;
the initial zero reverse call is omitted exactly. Repeated nonzero calls
may be retained, so source covariances may be singular. Formal source
derivatives are taken before restricting to their Gaussian support.

At a completed step t the state consists of:

- all response polynomials through t, including w and both Delta fields;
- lower sources (X,T_1,...,T_t) and their covariance, with X independent
  of all T sources;
- upper sources (G_0,...,G_t) and their covariance;
- residuals and deterministic scalar coefficients through t.

The invariant is that every recorded coefficient and source covariance is
an explicitly evaluated element of the polynomial algebra generated by
C,y,tau over Q(sqrt(3)). In particular every recorded historical pairing
is given by (1)–(2). Here the polynomials describe actual source responses,
not arbitrary polynomials with the same marginal moments.

Given this state, perform the following operations in the displayed order.

First update the readout and lower forward responses:

\[
\begin{aligned}
w_{t+1}&=w_t-\tau\sum_b r_{b,t}H_b^{(2),t},\\
Z_a^{(1),t+1}&=Z_a^{(1),t}-\tau\sum_b C_{ab}r_{b,t}
                                            \Delta_b^{(1),t},\\
H_a^{(1),t+1}&=(Z_a^{(1),t+1})^2/\sqrt3.
\end{aligned}                                                       \tag{17}
\]

Extend the upper source covariance by

\[
\operatorname{Cov}(G_{a,t+1},G_{b,s})
=\operatorname{Wick}_{\Sigma_{\rm lower,t}}
 [H_a^{(1),t+1}H_b^{(1),s}],\qquad 0\le s\le t+1.              \tag{18}
\]

The same formula specifies the new-new block. The new lower features
only depend on the old lower sources, so (18) is already computable.
Then compute the full upper forward response by

\[
\begin{aligned}
Z_a^{(2),t+1}=G_{a,t+1}
 +\sum_{s=1}^{t}\sum_b\Delta_b^{(2),s}
 \left\{\operatorname{Wick}_{\Sigma_{\rm lower,t}}
       [\partial_{T_{b,s}}H_a^{(1),t+1}]
       -\tau r_{b,s}\operatorname{Wick}_{\Sigma_{\rm lower,t}}
          [H_b^{(1),s}H_a^{(1),t+1}]\right\}.
\end{aligned}                                                       \tag{19}
\]

Set H_a^(2),t+1=(Z_a^(2),t+1)^2/sqrt(3),
Delta_a^(2),t+1=2w_t+1 Z_a^(2),t+1/sqrt(3), and compute

\[
f_{a,t+1}=\operatorname{Wick}_{\Sigma_{\rm upper,t+1}}
 [w_{t+1}H_a^{(2),t+1}],\qquad r_{a,t+1}=f_{a,t+1}-y_a.       \tag{20}
\]

Extend the lower source covariance, independently of X, by

\[
\operatorname{Cov}(T_{a,t+1},T_{b,s})
=\operatorname{Wick}_{\Sigma_{\rm upper,t+1}}
 [\Delta_a^{(2),t+1}\Delta_b^{(2),s}],\qquad 1\le s\le t+1.    \tag{21}
\]

Finally calculate the reverse action and lower backward responses:

\[
\begin{aligned}
B_{a,t+1}=T_{a,t+1}
 &+\sum_{s=0}^{t+1}\sum_b H_b^{(1),s}
    \operatorname{Wick}_{\Sigma_{\rm upper,t+1}}
      [\partial_{G_{b,s}}\Delta_a^{(2),t+1}]\\
 &-\tau\sum_{s=1}^{t}\sum_b r_{b,s}H_b^{(1),s}
    \operatorname{Wick}_{\Sigma_{\rm upper,t+1}}
      [\Delta_b^{(2),s}\Delta_a^{(2),t+1}],\\
\Delta_a^{(1),t+1}&=\frac2{\sqrt3}Z_a^{(1),t+1}B_{a,t+1}.
\end{aligned}                                                       \tag{22}
\]

Apply (2) to the enlarged field lists to get every new-old and new-new
Gram block. Source partials in (19),(22) are explicitly coefficientwise:
partial_j sum_alpha p_alpha g^alpha
=sum_alpha alpha_j p_alpha g^(alpha-e_j). Coefficients, residuals and
covariance entries are held fixed in these formal source partials.
Ordinary multiplication of polynomial coefficients is finite convolution.
Thus (17)–(22) and (1) are a fully specified algebraic induction, not an
implicit distributional or moment equation.

## 7. Why the induction identifies the actual network

At finite width the trained matrix identity is exact:

\[
W_t=W_0-\frac\tau n\sum_{s<t,b}r_{b,s}
                  \delta_b^{(2),s}h_b^{(1),sT}.
\]

Substitution gives the trained-memory terms in (19) and (22) with exactly
the displayed negative signs and history ranges. For the remaining W_0
actions, the Gaussian conditioning/source-response theorem returns a
centered Gaussian source plus sums over previously queried opposite
orientations, with coefficients equal to the expected formal source
partials. Applying its polynomial specialization and (1) gives the other
terms. The forward call precedes the same-step reverse call: this explains
s<=t in (19) but s<=t+1 in the response sum of (22).

Both source extensions (18),(21) are Grams of already defined polynomial
fields and hence are positive semidefinite. A centered Gaussian with that
covariance exists even at exact rank deficiency. Sums, products, finite
source derivatives and Wick evaluation preserve the specified polynomial
coefficient algebra. This proves the state invariant and closure by
induction, starting from step zero.

The maintained finite Gaussian-program theorem applies to each fixed
unrolling: distinct neuron types, one independent named Gaussian matrix,
Gaussian first-layer roots, polynomial coordinate maps, normalized scalar
contractions and a fixed number of low-rank updates. Consequently all
scalar pairings just computed are the limits of their actual normalized
finite-network pairings, jointly in every finite L^p. This is neither
independent matrix reinitialization nor a continuous-time limit.

The scientific dependency is the conditioning identity and the finite
source-response theorem in docs/02-gaussian-reuse.qmd, including its
polynomial-growth, scalar-feedback and singular-source provisions.
No result from another study is used. These formulas characterize
geometry; they do not assert that any resulting loss sequence decreases.

The independent audit in AUDIT.md passed the complete derivation at SHA256
088fb38c7bb9d3534274b774a1be5614671fb156cae9c0d79332ce02d8c5829b.
The only subsequent mathematical wording clarification restricts direct
cross-layer index identification to one chosen independently of the network,
as the audit explicitly proved. No algebraic formula changed. STEP_TWO.md
contains an independently derived distinct-call expansion before combining
the duplicate initial forward calls. INDUCTION.md gives a separate derivation
of the coefficient-level recursion and additional matrix-mediated pairings.
