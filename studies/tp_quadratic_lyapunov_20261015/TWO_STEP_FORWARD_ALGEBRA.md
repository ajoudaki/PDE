# Exact two-step bottom-forward Gram from the supplied polynomial law

This is a scoped algebra calculation. It takes the Gaussian representation
below as its input and does not independently establish that representation
from the full network update. All formulas below are exact consequences of
that input, for either label sign, including singular input correlations.

## Input law and conditional Gaussian form

Let the label sign be \(s\in\{-1,1\}\), the input correlation be
\(\rho\in[-1,1]\), the Euler step size be \(h\), and the label amplitude be
\(Y\). Define

\[
c=1+2\rho^2,\qquad
\lambda=27+s(9+2c^2),\qquad
t=4h^2Y^2(1-h\lambda).
\]

The supplied bottom preactivations are \(U=(U_1,U_2)\), with centered Gaussian
law and covariance
\[
\mathbb E[UU^\top]=\begin{pmatrix}1&\rho\\\rho&1\end{pmatrix}.
\]
Independently, let \(\xi=(\xi_1,\xi_2)\) be centered Gaussian with covariance
\[
T=\begin{pmatrix}d&o\\o&d\end{pmatrix},\qquad
d=405+(1+2s)(81+36c^2),\qquad
o=(270+162s)c+12sc^3.
\]
The update supplied in the assignment is
\[
\begin{aligned}
R_1&=\xi_1+(9+3s)U_1^2+2scU_2^2,\\
R_2&=\xi_2+2cU_1^2+(3+9s)U_2^2,\\
V_1&=U_1+t(U_1R_1+s\rho U_2R_2),\\
V_2&=U_2+t(\rho U_1R_1+sU_2R_2).
\end{aligned}
\]
The bottom activations after the first and second Euler steps are, respectively,
\(H_{1,a}=U_a^2\) and \(H_{2,a}=V_a^2\), for samples \(a=1,2\).

For the formulas it is useful to retain the short coefficient definitions
\[
A=9+3s,\qquad B=2sc,\qquad e=so.
\]
For dummy real variables \(x,y\), define the deterministic cubic polynomials
\[
\begin{aligned}
F_1(x,y)&=A(x^3+\rho y^3)+B(xy^2+\rho x^2y),\\
F_2(x,y)&=F_1(y,x),
\end{aligned}
\]
and the quadratic covariance polynomials
\[
\begin{aligned}
Q_{11}(x,y)&=d(x^2+\rho^2y^2)+2\rho e\,xy,\\
Q_{22}(x,y)&=d(\rho^2x^2+y^2)+2\rho e\,xy,\\
Q_{12}(x,y)&=\rho d(x^2+y^2)+(1+\rho^2)e\,xy.
\end{aligned}
\]
Indeed, \(s^2=1\) gives
\[
V=U+tF(U)+tN,\qquad
N_1=U_1\xi_1+s\rho U_2\xi_2,\qquad
N_2=\rho U_1\xi_1+sU_2\xi_2.
\]
Conditional on \(U\), \(N\) is centered Gaussian with covariance \(Q(U)\).
Thus the conditional mean of \(V\) is \(U+tF(U)\) and its conditional
covariance is \(t^2Q(U)\).

The given covariance is positive semidefinite throughout the stated domain.
For \(s=-1\),
\[
d\pm o=12(9-c^2)(3\pm c)\geq0.
\]
For \(s=1\), \(d+o>0\) and
\[
d-o=12(3-c)((c-3)^2+9)\geq0,
\]
using \(1\leq c\leq3\). No covariance inverse is needed below.

## Explicit finite Gaussian moment map

For a polynomial \(P(x,y)=\sum_{p,q}P_{pq}x^py^q\), whose coefficients may
depend on \(\rho,A,B,d,e\), define the finite sum
\[
\begin{aligned}
\mathcal W_\rho[P]
&=\sum_{p,q}P_{pq}\,m_{pq}(\rho),\\
m_{pq}(\rho)
&=\sum_{\substack{0\leq k\leq\min(p,q)\\p-k,\ q-k\text{ even}}}
\binom pk\binom qk k!
(p-k-1)!!(q-k-1)!!\,\rho^k,
\end{aligned}
\]
with \((-1)!!=1\). Hence \(\mathcal W_\rho[P]=\mathbb E[P(U_1,U_2)]\),
but its displayed definition is an explicit finite polynomial sum with no
unevaluated probabilistic expectation. To derive it, expand the moment
generating function

\[
\mathbb E[e^{uU_1+vU_2}]
=e^{u^2/2}e^{\rho uv}e^{v^2/2}
\]

and extract the coefficient of \(u^pv^q\), multiplied by \(p!q!\).
All uses below have total degree at most twelve. This representation avoids
expanding 55 and 65 monomials, respectively, in the quartic coefficients of
the final-time diagonal and off-diagonal entries.

## The six scalar Gram entries

Order the four activations as

\[
\mathcal H=(H_{1,1},H_{1,2},H_{2,1},H_{2,2})^\top
=(U_1^2,U_2^2,V_1^2,V_2^2)^\top.
\]

Their uncentered Gram matrix \(G=\mathbb E[\mathcal H\mathcal H^\top]\) is

\[
G=
\begin{pmatrix}
3&c&D&O\\
c&3&O&D\\
D&O&E&K\\
O&D&K&E
\end{pmatrix}.
\]

Define the following four explicit scalar polynomials:

\[
\begin{aligned}
L_D={}&A(15+9\rho^2+6\rho^4)+B(3+27\rho^2),\\
L_O={}&A(3+27\rho^2)+B(3+21\rho^2+6\rho^4),\\[2pt]
S_D={}&A^2(105+105\rho^2+210\rho^4)\\
&+2AB(15+249\rho^2+132\rho^4+24\rho^6)\\
&+B^2(9+177\rho^2+234\rho^4)
+d(3+\rho^2+2\rho^4)+6e\rho^2,\\[2pt]
S_O={}&A^2(15+285\rho^2+120\rho^4)\\
&+2AB(9+237\rho^2+174\rho^4)\\
&+B^2(15+189\rho^2+192\rho^4+24\rho^6)
+d(1+5\rho^2)+6e\rho^2.
\end{aligned}
\]

The mixed-time entries are

\[
D=3+2tL_D+t^2S_D,\qquad
O=c+2tL_O+t^2S_O.
\]

The final-time entries, written as explicit finite sums through the map above,
are

\[
\begin{aligned}
E={}&3+4tL_D+6t^2S_D\\
&+4t^3\mathcal W_\rho[xF_1^3+3xF_1Q_{11}]\\
&+t^4\mathcal W_\rho[F_1^4+6F_1^2Q_{11}+3Q_{11}^2],\\[4pt]
K={}&c+4tL_O
+t^2\left(2S_O+4\mathcal W_\rho[xy(F_1F_2+Q_{12})]\right)\\
&+4t^3\mathcal W_\rho[xF_1(F_2^2+Q_{22})+2xF_2Q_{12}]\\
&+t^4\mathcal W_\rho[F_1^2F_2^2+2F_1^2Q_{22}
+4F_1F_2Q_{12}+Q_{11}Q_{22}+2Q_{12}^2].
\end{aligned}
\]

Here every \(F_a,Q_{ab}\) inside \(\mathcal W_\rho\) is the explicitly
defined polynomial in \(x,y\). These formulas specify all six independent
scalar entries \(3,c,D,O,E,K\) without covariance factorization or numerical
integration.

To verify the reduction, put \(M_a=U_a+tF_a(U)\). Conditional Gaussian
integration gives

\[
\begin{aligned}
\mathbb E[V_a^2\mid U]&=M_a^2+t^2Q_{aa}(U),\\
\mathbb E[V_1^4\mid U]&=M_1^4+6t^2M_1^2Q_{11}(U)+3t^4Q_{11}(U)^2,\\
\mathbb E[V_1^2V_2^2\mid U]
&=M_1^2M_2^2
+t^2\left(M_1^2Q_{22}(U)+M_2^2Q_{11}(U)
+4M_1M_2Q_{12}(U)\right)\\
&\quad+t^4\left(Q_{11}(U)Q_{22}(U)+2Q_{12}(U)^2\right).
\end{aligned}
\]

Expansion in \(t\) and application of \(\mathcal W_\rho\) give the displayed
entries. Sample exchange identifies the paired terms: the joint input law is
invariant under

\[
(U_1,U_2,\xi_1,\xi_2)
\longmapsto(U_2,U_1,s\xi_2,s\xi_1),
\]

which sends \((R_1,R_2)\) to \((sR_2,sR_1)\) and
\((V_1,V_2)\) to \((V_2,V_1)\). This proves the stated six-entry form for
both signs of the labels.

## Gaussian derivative coefficients

Let the first index of \(J_{ba}\) identify the Gaussian coordinate
\(\xi_b\) differentiated and its second index the evaluated sample:

\[
J_{ba}=\mathbb E[\partial_{\xi_b}V_a^2],\qquad a,b\in\{1,2\}.
\]

Define

\[
P=3A(1+\rho^2)+B(1+5\rho^2),\qquad
Q=6A+B(4+2\rho^2).
\]

Then, with rows indexed by \(b\) and columns by \(a\),

\[
J=2t
\begin{pmatrix}
1+tP&\rho^2(1+tQ)\\
s\rho^2(1+tQ)&s(1+tP)
\end{pmatrix}.
\]

For example,

\[
\partial_{\xi_1}V_1^2=2tU_1V_1,\qquad
\partial_{\xi_2}V_1^2=2ts\rho U_2V_1.
\]

The centering and independence of \(\xi\) give

\[
\mathbb E[U_1V_1]=1+tP,\qquad
\mathbb E[U_2V_1]=\rho(1+tQ),
\]

where \(P=\mathcal W_\rho[xF_1]\) and
\(\rho Q=\mathcal W_\rho[yF_1]\). The other two entries follow directly
by differentiating \(V_2\). These derivatives are polynomial derivatives in
the ambient Gaussian coordinates; they remain well defined even when \(T\)
is singular. If the desired quantity instead is the Gaussian pairing,
\(\mathbb E[\xi_bV_a^2]=\sum_j T_{bj}J_{ja}\), the covariance factor is
necessary and is not included in \(J\).

## Exact arithmetic verification

The accompanying `two_step_forward_algebra.py` uses integer polynomial
arithmetic to check the four mixed-time coefficient identities, both
derivative moment identities, and sample exchange. It also verifies both
final-time quartics against a separate one-variable Gaussian moment calculation
at \(\rho=1\), for both \(s=1\) and \(s=-1\). No Monte Carlo is used.

An additional independent exact check used the rational-polynomial and Gaussian
pairing routines in two_step_grams_exact.py. At \(\rho=1/2\), for each
\(s\in\{-1,1\}\), both final-time quartics agreed coefficient by coefficient
with direct integration of the original four-variable polynomial law. The
full helper evaluation at \(h=1/100\), \(Y=1\) also agreed with these quartics
and passed its closed-form checks of the mixed-time matrix \(M\) and the
derivative matrix \(J\). The helper's \(M\) is the matrix with diagonal \(D\)
and off-diagonal \(O\) here; its \(N\) has diagonal \(E\) and off-diagonal
\(K\). Its derivative indices match the row-\(b\), column-\(a\) convention
above.

At \(t=0\), the two time slices coincide. At \(s=-1\) and
\(|\rho|=1\), \(A+B=0\), \(T=0\), and \(F(U)=0\), so \(V=U\) and
all entries of \(G\) equal \(3\). The finite-sum formulas need no exceptional
branch at these parameter values.
