# Verification of a bounded inner activation and a linearly growing outer activation

This is a scoped, prompt-only check. It establishes the activation assumptions, almost-sure initial feature movement, and finite-width realizability for the fixed pair

\[
\phi_1(z)=\int_0^z e^{-u^4}\,du,
\qquad
\phi_2(z)=z+\frac12\tanh z.
\tag{1}
\]

The integral in (1) denotes the entire primitive vanishing at zero. No fitting theorem is claimed here.

## Activation assumptions

Both functions are nonlinear. Their derivatives on the real line are

\[
\phi_1'(s)=e^{-s^4},\qquad
\phi_2'(s)=1+\frac12\operatorname{sech}^2s.
\tag{2}
\]

These derivatives are nonconstant and satisfy

\[
0<\phi_1'(s)\le1,
\qquad
1<\phi_2'(s)\le\frac32
\quad(s\in\mathbb R).
\tag{3}
\]

Thus both real functions are smooth, strictly increasing, and globally Lipschitz; valid Lipschitz constants are $1$ and $3/2$, respectively. The first activation has no positive global lower bound on its derivative.

Let

\[
c=\int_0^\infty e^{-u^4}\,du\in(0,\infty).
\]

The first activation is an odd bijection from $\mathbb R$ to $(-c,c)$. The second is an odd bijection from $\mathbb R$ to $\mathbb R$, because it is strictly increasing and differs from the identity by a bounded function. In particular, $\phi_2^{-1}$ exists on all of $\mathbb R$.

Fix any $\delta\in(0,\pi/2)$. The first activation is entire. For $z=x+it$ with $|t|<\delta$,

\[
|\phi_1'(z)|
=\exp(-x^4+6x^2t^2-t^4)
=\exp\bigl(-(x^2-3t^2)^2+8t^4\bigr)
\le e^{8\delta^4}.
\tag{4}
\]

The function $\tanh z$ has no poles in this strip. Moreover,

\[
|\cosh(x+it)|^2=\sinh^2x+\cos^2t\ge\cos^2\delta,
\]

so

\[
|\phi_2'(z)|
\le1+\tfrac12|\operatorname{sech}^2z|
\le1+\tfrac12\sec^2\delta.
\tag{5}
\]

Consequently the pair is holomorphic on a common nonzero horizontal strip and both first derivatives are bounded there. The outer activation itself is unbounded, which does not conflict with a bounded-derivative assumption.

## Network and physical-time flow

The calculation works for any number $m\ge1$ of linearly independent inputs; the requested three-input setting is $m=3$. Let $X=[x_1,\ldots,x_m]\in\mathbb R^{d\times m}$ have full column rank, let $n\ge m$, and let $y\in\mathbb R^m\setminus\{0\}$. The parameters and forward pass are

\[
A\in\mathbb R^{n\times d},\quad
W\in\mathbb R^{n\times n},\quad w\in\mathbb R^n,
\qquad
V=AX,\quad U=\phi_1(V),\quad Z=WU,\quad H=\phi_2(Z),
\]
\[
f=H^\top w/n,\qquad r=f-y,\qquad L=\|r\|^2/m.
\]

Let $D_1=\phi_1'(V)$, $D_2=\phi_2'(Z)$, and $S=(wr^\top)\odot D_2$, where $\odot$ denotes entrywise multiplication. Mobilities $(n,1,n)$ give

\[
\dot w=-\frac2mHr,\qquad
\dot W=-\frac{2}{mn}SU^\top,\qquad
\dot A=-\frac2m\bigl[(W^\top S)\odot D_1\bigr]X^\top.
\tag{6}
\]

Dots throughout denote derivatives with respect to physical training time.

## Both hidden feature arrays move at second order

Assume $w(0)=0$, $U(0)$ and $H(0)$ have full column rank, and $W(0)$ is invertible. In this subsection, all undotted quantities on right-hand sides are evaluated at time zero. Set

\[
G=X^\top X\succ0,
\qquad
B=\bigl((Hy)y^\top\bigr)\odot D_2\in\mathbb R^{n\times m},
\qquad
C=(W^\top B)\odot D_1\in\mathbb R^{n\times m}.
\tag{7}
\]

At initialization, $r=-y$, $\dot w=(2/m)Hy$, and

\[
\dot A=\dot W=\dot U=\dot Z=\dot H=0.
\]

Differentiating $S$ first gives $\dot S=-(2/m)B$. Differentiating (6), and using the vanishing initial hidden velocities, then gives

\[
\ddot W=\frac{4}{m^2n}BU^\top,
\qquad
\ddot A=\frac4{m^2}CX^\top,
\qquad
\ddot U=\frac4{m^2}D_1\odot(CG),
\tag{8}
\]

and

\[
\ddot Z=\frac4{m^2}
\left[\frac1nBU^\top U
+W\bigl(D_1\odot(CG)\bigr)\right],
\qquad
\ddot H=D_2\odot\ddot Z.
\tag{9}
\]

Since $H$ has full column rank and $y\ne0$, $Hy\ne0$. Because every entry of $D_2$ is strictly positive, this implies $B\ne0$. Invertibility of $W$ and strict positivity of $D_1$ imply $C\ne0$. Since $G$ is invertible, $CG\ne0$, and another use of strict positivity of $D_1$ in (8) proves

\[
\ddot U(0)\ne0.
\tag{10}
\]

The two terms in $\ddot Z$ cannot cancel. With Frobenius inner product $\langle P,Q\rangle_F=\operatorname{tr}(P^\top Q)$, equations (7)–(9) give

\[
\begin{aligned}
\langle B,\ddot Z\rangle_F
&=\frac4{m^2}
\left[\frac1n\|BU^\top\|_F^2
+\langle W^\top B,D_1\odot(CG)\rangle_F\right]\\
&=\frac4{m^2}
\left[\frac1n\|BU^\top\|_F^2
+\langle C,CG\rangle_F\right]\\
&=\frac4{m^2}
\left[\frac1n\|BU^\top\|_F^2
+\|CX^\top\|_F^2\right]>0.
\end{aligned}
\tag{11}
\]

The first term is already positive because $B\ne0$ and $U$ has full column rank. Thus $\ddot Z(0)\ne0$, and strict positivity of $D_2$ gives

\[
\ddot H(0)\ne0.
\tag{12}
\]

Taylor expansion now yields

\[
U(t)=U(0)+\tfrac12t^2\ddot U(0)+o(t^2),\qquad
H(t)=H(0)+\tfrac12t^2\ddot H(0)+o(t^2).
\]

Therefore each feature array differs from its initial value for every sufficiently small positive time. Both hidden feature arrays are nonconstant, even though their first physical-time derivatives vanish at initialization. The same calculation also gives $\ddot W(0)\ne0$ and $\ddot A(0)\ne0$.

## The nondegeneracy hypotheses hold almost surely

Take independent entries $A_{ij}(0)\sim\mathcal N(0,1)$ and $W_{ij}(0)\sim\mathcal N(0,1/n)$, with the two matrices independent.

Each row of $A(0)X$ has nonsingular Gaussian covariance $G=X^\top X$. Coordinatewise application of the smooth bijection $\phi_1:\mathbb R\to(-c,c)$, whose derivative never vanishes, gives each row of $U(0)$ a density on $(-c,c)^m$. The first $m$ rows have a joint density, and the determinant vanishes only on a Lebesgue-null polynomial zero set. Hence $\operatorname{rank}U(0)=m$ almost surely.

Conditional on any such $U(0)$, the rows of $W(0)U(0)$ are independent Gaussian vectors with covariance $U(0)^\top U(0)/n\succ0$. Since $\phi_2$ is a smooth bijection of $\mathbb R$ with nonvanishing derivative, the rows of $H(0)$ have a density on $\mathbb R^m$. The same determinant argument proves $\operatorname{rank}H(0)=m$ almost surely, and thus $Q_2(0)=H(0)^\top H(0)/n\succ0$ almost surely.

Finally, a square matrix of independent nondegenerate Gaussian entries is invertible almost surely: its determinant is a nonzero polynomial, whose zero set has Lebesgue measure zero. Intersecting these three probability-one events verifies every hypothesis used in (10)–(12). Both hidden feature arrays therefore move almost surely for every fixed $n\ge m$ and every fixed nonzero label vector.

## Finite-width realizability for every label vector

Fix any $n\ge m$. Choose $U_*\in(-c,c)^{n\times m}$ with full column rank, for example

\[
U_*=\varepsilon
\begin{bmatrix}I_m\\0\end{bmatrix},\qquad 0<\varepsilon<c.
\]

Define $V_*=\phi_1^{-1}(U_*)$ entrywise and

\[
A_*=V_*(X^\top X)^{-1}X^\top.
\]

Then $A_*X=V_*$ and $\phi_1(A_*X)=U_*$. For **every** prescribed $Z_*\in\mathbb R^{n\times m}$, the matrix

\[
W_*=Z_*U_*^+,
\qquad
U_*^+=(U_*^\top U_*)^{-1}U_*^\top,
\]

satisfies $W_*U_*=Z_*$. Since $\phi_2$ is onto $\mathbb R$, every prescribed feature array $H_*\in\mathbb R^{n\times m}$ is attainable by taking $Z_*=\phi_2^{-1}(H_*)$ entrywise.

In particular, take

\[
H_*=\begin{bmatrix}I_m\\0\end{bmatrix},
\qquad
w_*=n\begin{bmatrix}y\\0\end{bmatrix}.
\]

Then $H_*^\top w_*/n=y$. All parameters in this construction are finite. Thus every real label vector is exactly realizable at every width $n\ge m$, with the same fixed nonlinear activation pair (1).
