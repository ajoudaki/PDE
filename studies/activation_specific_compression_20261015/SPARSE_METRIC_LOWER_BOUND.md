# Polynomial lower bounds for the concrete selected source metric

Status: complete algebraic derivation, locally audited by its author; not
independently checked or promoted. The original barrier algorithm already
gives a polynomial metric lower bound for every admissible choice. A simple
diagonal floor gives the stronger bound \(M\succeq(5n)^{-1}I\), on exactly
the same selected coordinates, while preserving exact source geometry.

The scientific input was the complete sparse-coordinate lemma and its proof
at the start of paper/compact_selected.tex. This note uses no additional
scientific input, other study, or experiment. Required mathematical and shared
process instructions were applied.

## Statement and normalization

Let \(E\subseteq\mathbb R^n\) contain \(\mathbf1_n\), and let
\(r=\dim E\), so \(1\le r\le n\). Choose
\(U\in\mathbb R^{n\times r}\) with range \(E\) and
\(U^\top U/n=I_r\). Define the frame vectors
\[
v_i=U_{i,:}^\top/\sqrt n,\qquad
\sum_{i=1}^n v_iv_i^\top=I_r.
\tag{1}
\]

Run the paper's \(9r\)-step barrier algorithm, exactly as specified below.
Let \(I\subseteq\{1,\ldots,n\}\) be the support of its accumulated positive
weights, after division by \(6r\). Write these weights as \(s_i\), and put
\[
P=U_I,\qquad D_0=\operatorname{diag}_{i\in I}(s_i/n),
\qquad G_0=P^\top D_0P.
\tag{2}
\]
Then \(|I|\le\min(n,9r)\), \(I_r\preceq G_0\preceq4I_r\), and every
possible sequence of admissible algorithmic choices satisfies
\[
(D_0)_{ii}\ge\frac1{486nr^2}.
\tag{3}
\]
The paper's exact metric \(M_0\) consequently obeys
\[
M_0\succeq\frac{D_0}{4}
\succeq\frac1{1944nr^2}I_{|I|}
\succeq\frac1{1944n^3}I_{|I|}.
\tag{4}
\]

There is also a stronger optional construction. On the same support define
\[
D=D_0+\frac1n I_{|I|},\qquad
G=P^\top DP,\qquad Z=D^{1/2}P,
\]
\[
M=D^{1/2}
 \{ZG^{-2}Z^\top+I_{|I|}-ZG^{-1}Z^\top\}D^{1/2}.
\tag{5}
\]
Then
\[
\begin{gathered}
I_r\preceq G\preceq5I_r,\qquad
\frac D5\preceq M\preceq D,\qquad
P^\top MP=I_r,\\
M\succeq\frac1{5n}I_{|I|},\qquad
\mathbf1^\top M\mathbf1=1,\qquad
\mathbf1^\top D\mathbf1\le5.
\end{gathered}
\tag{6}
\]
In particular, for all \(u,v\in E\),
\[
u_I^\top Mv_I=\frac{u^\top v}{n}.
\tag{7}
\]
Coordinate multiplication has norm at most
\(\sqrt5\) times its coordinate maximum in the metric \(M\).
The support and the order of all retained storage counts are unchanged.

## The exact barrier algorithm is well defined

At step \(j\), before its rank-one update, let
\[
l_j=-3r+j,\qquad u_j=6r+2j,\qquad A_0=0.
\]
The maintained invariants are
\[
l_jI_r\prec A_j\prec u_jI_r,\qquad
\Phi_{l_j}(A_j):=\operatorname{tr}(A_j-l_jI_r)^{-1}\le\frac13,
\]
\[
\Phi^{u_j}(A_j):=\operatorname{tr}(u_jI_r-A_j)^{-1}\le\frac16.
\tag{8}
\]
They hold initially, with equality in the two potential bounds.
If \(a_1,\ldots,a_r\) are the eigenvalues of a current \(A=A_j\),
then each summand of the lower potential is at most \(1/3\). Hence
\[
a_k-l_j\ge3.
\tag{9}
\]
This includes the initial step; equality is allowed in (9), and still
leaves a gap of at least two after shifting the lower barrier by one.

Suppress \(j\) temporarily and set \(l'=l+1\), \(u'=u+2\). Define
\[
\Delta_l=\Phi_{l'}(A)-\Phi_l(A)>0,\qquad
\Delta_u=\Phi^u(A)-\Phi^{u'}(A)>0,
\]
\[
\begin{aligned}
L(v)&=\frac{v^\top(A-l'I_r)^{-2}v}{\Delta_l}
       -v^\top(A-l'I_r)^{-1}v,\\
U(v)&=\frac{v^\top(u'I_r-A)^{-2}v}{\Delta_u}
       +v^\top(u'I_r-A)^{-1}v.
\end{aligned}
\tag{10}
\]
All inverses and denominators here exist by (8)--(9).
The update selects a nonzero frame vector \(v_i\), chooses \(t>0\) with
\[
U(v_i)\le t^{-1}\le L(v_i),
\tag{11}
\]
and puts \(A_{j+1}=A_j+t v_iv_i^\top\).

For completeness, such a vector exists at every step. Since
\[
(u-a_k)^{-1}-(u+2-a_k)^{-1}
\ge2(u+2-a_k)^{-2},
\]
the frame identity (1) gives
\[
\sum_iU(v_i)
=\frac{\operatorname{tr}(u'I_r-A)^{-2}}{\Delta_u}
 +\Phi^{u'}(A)
\le\frac12+\frac16=\frac23.
\tag{12}
\]
For the lower sum put
\[
\alpha_k=(a_k-l-1)^{-1},\qquad
b_k=(a_k-l)^{-1}=\frac{\alpha_k}{1+\alpha_k}.
\]
Thus \(\alpha_k-b_k=\alpha_kb_k\),
\(\Delta_l=\sum_k\alpha_kb_k\), and
\(\sum_kb_k=\Phi_l(A)\le1/3\). Weighted Cauchy--Schwarz yields
\[
\Delta_l^2
\le\left(\sum_k\alpha_k^2b_k\right)\left(\sum_kb_k\right)
\le\sum_k\alpha_k^2b_k
=\sum_k\alpha_k^2-\Delta_l.
\]
Using (1) once more,
\[
\sum_iL(v_i)
=\frac{\sum_k\alpha_k^2}{\Delta_l}-\sum_k\alpha_k
\ge1+\Delta_l-\sum_k\alpha_k
=1-\sum_kb_k\ge\frac23.
\tag{13}
\]
A zero frame vector has \(L(0)=U(0)=0\). If every nonzero frame vector
had \(L(v_i)<U(v_i)\), summing would contradict (12)--(13).
There is therefore a nonzero \(v_i\) with \(L(v_i)\ge U(v_i)>0\).
The interval in (11) is nonempty and consists of positive finite numbers.

Every choice in that interval preserves (8) at the shifted barriers.
To check this explicitly, set
\[
N_l=v_i^\top(A-l'I_r)^{-2}v_i,\qquad
b_l=v_i^\top(A-l'I_r)^{-1}v_i.
\]
The rank-one inverse identity gives
\[
\Phi_{l'}(A+t v_iv_i^\top)
=\Phi_{l'}(A)-\frac{N_l}{t^{-1}+b_l}
\le\Phi_{l'}(A)-\Delta_l=\Phi_l(A),
\tag{14}
\]
where the inequality is exactly \(t^{-1}\le L(v_i)\).
The new matrix remains strictly above \(l'I_r\), since
\(A-l'I_r\succeq2I_r\).

For the upper barrier put
\[
N_u=v_i^\top(u'I_r-A)^{-2}v_i,\qquad
b_u=v_i^\top(u'I_r-A)^{-1}v_i.
\]
Condition (11) implies \(t^{-1}\ge b_u+N_u/\Delta_u>b_u\).
Consequently \(u'I_r-A-t v_iv_i^\top\) is positive definite:
conjugating by \((u'I_r-A)^{-1/2}\) reduces it to
\(I_r-tqq^\top\), with \(t\|q\|_2^2=t b_u<1\). The upper inverse identity
therefore applies and gives
\[
\Phi^{u'}(A+t v_iv_i^\top)
=\Phi^{u'}(A)+\frac{N_u}{t^{-1}-b_u}
\le\Phi^{u'}(A)+\Delta_u=\Phi^u(A).
\tag{15}
\]
This proves the complete induction, including strict spectral barriers.

## Every positive weight has the claimed lower bound

The frame identity implies \(\|v_i\|_2^2\le1\): indeed,
\(I_r-v_iv_i^\top\) is the sum of the other positive semidefinite
frame terms.

Before any of the \(9r\) updates, \(0\le j\le9r-1\), and
\[
u_j-l_j=9r+j<18r.
\]
For \(d_k=a_k-l_j\), the maintained invariants thus give
\[
3\le d_k<18r,\qquad
\Delta_l=\sum_{k=1}^r\frac1{(d_k-1)d_k}
\ge\frac1{324r}.
\tag{16}
\]
The non-strict lower bound displayed in (16) is a convenient relaxation
of the strict bound from \(d_k<18r\). At the same time (9) gives
\[
v_i^\top(A-l'I_r)^{-2}v_i
\le\frac{\|v_i\|_2^2}{4}\le\frac14.
\tag{17}
\]
The subtracted term in \(L(v_i)\) is nonnegative. Therefore
\[
L(v_i)\le81r,\qquad
t^{-1}\le L(v_i)\le81r,\qquad
t\ge\frac1{81r}.
\tag{18}
\]
There is no additional choice restriction in this argument: (18) holds
for every frame index and every reciprocal allowed by (11).

After the last update, the barriers are
\[
l_{9r}=6r,\qquad u_{9r}=24r,
\]
so \(6rI_r\prec A_{9r}\prec24rI_r\).
If \(T_i\) is the sum of all \(t\)'s assigned to coordinate \(i\), the
positive support is \(I=\{i:T_i>0\}\) and
\[
s_i=T_i/(6r),\qquad
I_r\preceq\sum_{i\in I}s_iv_iv_i^\top\preceq4I_r.
\tag{19}
\]
Repeated selections only increase \(T_i\). Every index in \(I\) received
at least one weight from (18), so
\[
s_i\ge\frac1{486r^2},\qquad
(D_0)_{ii}=\frac{s_i}{n}\ge\frac1{486nr^2}.
\]
This proves (3), including the last-step normalization. No estimate at a
nonexistent step \(j=9r\) was used to choose a weight.

## Exact source metrics and the diagonal-floor improvement

We first verify the metric formula for any positive diagonal \(D\) for
which \(G=P^\top DP\) is positive definite. Put \(Z=D^{1/2}P\) and
\(Q=ZG^{-1/2}\). Then \(Q^\top Q=I_r\), and the middle matrix in (5) equals
\[
H=QG^{-1}Q^\top+I_{|I|}-QQ^\top.
\tag{20}
\]
On \(\operatorname{ran}Q\) its eigenvalues are those of \(G^{-1}\);
on the orthogonal complement it is the identity. If
\(I_r\preceq G\preceq cI_r\), with \(c\ge1\), then
\[
I_{|I|}/c\preceq H\preceq I_{|I|},\qquad
D/c\preceq M=D^{1/2}HD^{1/2}\preceq D.
\tag{21}
\]
Moreover \(HZ=ZG^{-1}\), so
\[
P^\top MP=Z^\top HZ=G G^{-1}=I_r.
\tag{22}
\]
This is the exact source-isometry identity, not an approximate one.

Taking \(D=D_0\) and \(c=4\) proves (4) from (3). It also recovers all
metric properties used in the original paper.

For the stronger version, add the floor \(1/n\) only on the existing
support, as in (5). Since \(P\) contains a subset of the rows of \(U\),
\[
0\preceq\frac{P^\top P}{n}
\preceq\frac{U^\top U}{n}=I_r.
\]
Consequently
\[
G=G_0+\frac{P^\top P}{n},\qquad
I_r\preceq G\preceq5I_r.
\tag{23}
\]
Equations (21)--(22) with \(c=5\), together with \(D\succeq I_{|I|}/n\),
give the matrix assertions in (6).

Because \(\mathbf1_n\in E\), there is a vector \(a\in\mathbb R^r\) with
\(Ua=\mathbf1_n\). Its squared norm is
\(\|a\|_2^2=\|\mathbf1_n\|_2^2/n=1\), and \(Pa=\mathbf1_{|I|}\).
Equation (22) therefore gives
\[
\mathbf1^\top M\mathbf1=1.
\]
Using \(M\succeq D/5\) gives \(\mathbf1^\top D\mathbf1\le5\).
Equivalently, the original mass bound is at most four, and the added
diagonal mass is \(|I|/n\le1\). This also shows
\[
\lambda_{\max}(M)\le5,\qquad
\frac{\lambda_{\max}(M)}{\lambda_{\min}(M)}\le25n.
\tag{24}
\]
Thus the improved metric is quantitatively well conditioned in ordinary
Euclidean coordinates, even if the initial source basis or some original
positive sparsification weights were badly conditioned.

For \(u=Ua\) and \(v=Ub\), (22) yields
\(u_I^\top Mv_I=a^\top b=u^\top v/n\), proving (7).
The added diagonal therefore does not sacrifice exact initialized-source
geometry; the metric formula corrects it exactly.

## Consequences for coordinate errors and quadratic remainders

For any diagonal multiplication \(B_{\rm diag}\), (21) with \(c=5\)
gives
\[
\|B_{\rm diag}x\|_M
\le\|B_{\rm diag}x\|_D
\le\max_i|(B_{\rm diag})_{ii}|\,\|x\|_D
\le\sqrt5\max_i|(B_{\rm diag})_{ii}|\,\|x\|_M.
\tag{25}
\]
The new constants are width independent. In particular scalar activation
divided differences give the same Lipschitz argument as in the paper,
with \(\sqrt5\) replacing \(2\).

The lower bound in (6) also gives the concrete coordinate conversion
\[
\|x\|_\infty\le\|x\|_2\le\sqrt{5n}\,\|x\|_M,
\tag{26}
\]
and (25)--(26) imply
\[
\|x\odot y\|_M\le5\sqrt n\,\|x\|_M\|y\|_M.
\tag{27}
\]
For a real scalar activation \(\phi\) with \(\sup_{\mathbb R}|\phi''|\le L\),
Taylor's formula at any real coordinate vector \(z\) gives
\[
\|\phi(z+h)-\phi(z)-\phi'(z)\odot h\|_M
\le\frac{5L}{2}\sqrt n\,\|h\|_M^2.
\tag{28}
\]
Indeed, each scalar remainder has magnitude at most \(L|h_i|^2/2\);
write it as a diagonal multiplier of \(h\), with multiplier zero when
\(h_i=0\), and apply (25)--(26).
This verifies a polynomial quadratic remainder without any minimum-weight
assumption beyond the explicit construction.

For comparison, the unmodified metric already gives
\[
\|x\|_\infty\le\sqrt{1944nr^2}\,\|x\|_{M_0},
\]
which is polynomial but weaker than (26).

Finally, a source approximation with coordinate error at most \(\eta\)
has \(M\)-norm error at most \(\sqrt5\,\eta\), because \(M\preceq D\) and
the diagonal mass is at most five. Exact source pairings and initialized
image reproduction therefore continue to use the same algebra, with
changed numerical constants. The metric, its inverse or factorization,
and the initialized selected mixer still occupy \(O(|I|^2)\) real
coordinates. The diagonal floor introduces no new selected neuron and no
dense mixer. This note establishes the metric bounds and (28); any stronger
nonlinear trajectory comparison using them requires its own dynamical proof.
