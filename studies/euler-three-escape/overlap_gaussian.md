# Validated population overlaps at the first hidden update

For the scale-one target \(d=(3,4,-5)^\top\), at physical step \(h=0.03\), the population readout Gram has smallest eigenvalue in \([0.01171662,0.01171665]\) at node 1 and \([0.01176178,0.01176802]\) at node 2. Thus the first hidden update strictly improves the weakest readout direction. The raw target-direction Gram increases from \([0.58681184,0.58681252]\) to \([0.58909199,0.58936815]\). These are deterministic enclosures for the actual fixed-node Gaussian laws.

The verifier encloses all 27 entries of the three cross moments \(\mathbb E[H_{1,i}H_{2,a}]\), \(\mathbb E[V_{1,i}V_{2,a}]\), \(\mathbb E[b_{1,i}b_{2,a}]\), where \(H,V\) denote the lower and upper tanh activations and \(b_{k,i}=w_k(1-V_{k,i}^2)\). The inverse-free readout-plus-middle lower bound using node 1 as snapshot has least eigenvalue in \([0.01176644,0.01178664]\) at node 2. This already exceeds the true node-1 readout-plus-middle minimum, which is below \(0.01172125\). The fitting test uses a snapshot near time 2.4 and overlaps through time 18. The table here covers the physical times 0.03 and 0.06. [Full interval table](../../data/generated/euler-three-escape/overlap-gaussian/cross.csv)

## Reducing integration to initialized Gaussian coordinates

Write \(x_1=(1,0)^\top,x_2=(0,1)^\top,x_3=(3/5,4/5)^\top\) and \(G_{ab}=x_a^\top x_b\). Put \(\phi=\tanh\), \(g=\phi'\), \(\eta=2h/3\), and \(t=\eta^2\). For a lower row, \(z_i=x_i^\top\alpha\), \(\alpha\sim N(0,I_2)\), \(H_i=\phi(z_i)\), and \(Q=\mathbb E[HH^\top]\). At an upper row, \(Y\sim N(0,Q)\), \(V=\phi(Y)\), \(K=\mathbb E[VV^\top]\), \(A=d^\top V\), \(U_i=A g(Y_i)\), and \(R=\mathbb E[UU^\top]\). Node 1 has \(H_1=H,V_1=V,w_1=\eta A\), with residual \(r=d-\eta Kd\).

In the exact first transpose law \(P=m+\Gamma\), where \(m=B^\top H\), \(\Gamma\sim N(0,R)\) independently of \(\alpha\), and \(QB=\mathbb E[YU^\top]\). Gaussian integration by parts evaluates \(B\) without solving a linear system,

\[
B_{jb}=d_j\mathbb E[g(Y_j)g(Y_b)]+\mathbf1_{j=b}\mathbb E[A g'(Y_b)] .
\]

The trained lower feature is \(H_{2,a}=\phi(z_a+tD_a)\) with \(D_a=\sum_b r_bG_{ab}g(z_b)P_b\). Write \(c_b=r_bG_{ab}g(z_b)\) for fixed \(a\). Then

\[
 D_{2,a}:=\mathbb E[D_a^2]=\mathbb E[(c^\top m)^2+c^\top Rc].
\]

All the expressions on the right are integrals over \(\alpha\). Write \(\delta C_{aj}=\mathbb E[(H_{2,a}-H_a)H_j]\). Since \(|\phi''|\le1\), \(|H_j|\le1\),

\[
 \left|\delta C_{aj}-t\mathbb E[g(z_a)H_j\,c^\top m]\right|\le\tfrac12t^2D_{2,a}.
\]

In the exact next forward law, \(Y_{2,a}-Y_a=Z_a+\sum_b L_{ab}U_b\), where the centered Gaussian vector \((Z,Y)\) has \(\mathbb E[Z_aY_j]=\delta C_{aj}\) and \(\mathbb E[Z_a^2]=\mathbb E[(H_{2,a}-H_a)^2]\). The coefficient of the previous transpose input is

\[
 L_{ab}=t r_b\left(Q_{ab}+\delta C_{ab}+G_{ab}\mathbb E[g(z_a+tD_a)g(z_b)]\right).
\]

Replacing the last expectation by \(\mathbb E[g(z_a)g(z_b)]\) costs at most \(t\sqrt{D_{2,a}}\), since \(|g'|\le1\). If \(L_a\) denotes the column of entries in row \(a\) of \(L\), the \(L^2\) triangle inequality gives

\[
 \|Y_{2,a}-Y_a\|_2\le u_a:=t\sqrt{D_{2,a}}+\sqrt{L_a^\top R L_a}.
\]

Define \(F_{ia}=\mathbb E[V_i(V_{2,a}-V_a)]\). Taylor's inequality and Gaussian integration by parts applied to \((Z_a,Y)\) give

\[
\begin{aligned}
 \left|F_{ia}-\left(
 \delta C_{ai}\mathbb E[g(Y_i)g(Y_a)]
 +\delta C_{aa}\mathbb E[V_i g'(Y_a)]
 +\sum_b L_{ab}\mathbb E[V_i g(Y_a)U_b]\right)\right|
 \le \tfrac12 u_a^2 .
\end{aligned}
\]

For the backward moment use \(w_2=\eta(d+r)^\top V\). With \(g_i=g(Y_i)\),

\[
\left|\eta^{-2}\mathbb E[b_{1,i}b_{2,a}]
-\left(2R_{ia}-\eta\sum_j(Kd)_j\mathbb E[V_jg_a U_i]\right)\right|
\le \|d+r\|_1\sqrt{R_{ii}}\,u_a .
\]

Indeed, replacing \(g(Y_{2,a})\) by \(g_a\) costs at most \(|Y_{2,a}-Y_a|\), and \(|(d+r)^\top V|\le\|d+r\|_1\). This completes the three cross-moment enclosures from integrals over the original two- and three-dimensional Gaussian roots. The [exact node-two law](triplet_two_steps.md) justifies the Gaussian covariances before these inequalities are applied.

The inverse-free readout bound is \(L_V=K+F+F^\top\). Its residual in the actual Gram is the Gram of \(V_2-V\), with operator norm at most \(\sum_a u_a^2\). For the target-direction Gram this residual has quadratic form at most \((\sum_a |d_a|u_a)^2\). In the middle block the cross Gram is the entrywise product of the lower and backward cross tables. The initial snapshot block is \(tQ\odot R\). Adding its two oriented cross Grams and subtracting the initial block yields the inverse-free middle bound. The code encloses least eigenvalues by checking positive leading principal minors of the shifted matrix and bounding above by a Rayleigh quotient.

## The initialized quadratic coefficient

Define \(c_b^0=d_bG_{ab}g(z_b)\) for each \(a\). Set

\[
 N_{aj}=\mathbb E[g(z_a)H_j(c^0)^\top m],\qquad
 L^0_{ab}=d_b\big(Q_{ab}+G_{ab}\mathbb E[g(z_a)g(z_b)]\big).
\]

As \(h\downarrow0\), \(\delta C/t\to N\), \(L/t\to L^0\), and \(u_a=O(t)\). Thus \(J=\lim_{h\downarrow0}F/t\) is given entrywise by

\[
 J_{ia}=N_{ai}\mathbb E[g(Y_i)g(Y_a)]+N_{aa}\mathbb E[V_i g'(Y_a)]
       +\sum_b L^0_{ab}\mathbb E[V_i g(Y_a)U_b].
\]

The equal diagonals of \(K\) follow from the unit input lengths. The first two initial fields are independent and centered, so \(K_{12}=0\). Put \(a=K_{13},b=K_{23},c=\sqrt{a^2+b^2}\). The three eigenvalues are \(K_{11}-c,K_{11},K_{11}+c\), with \(c>0.224\) from the enclosed initial integrals. The least eigendirection is \(e=(a,b,-c)^\top\). Therefore the first variation under the symmetric perturbation \(J+J^\top\) satisfies

\[
  0.119769207025\ \le\ \frac{2e^\top Je}{e^\top e}\ \le\ 0.119775414619 .
\]

The eigengap \(c\) lies in \([0.224733775408,0.224733783045]\). The displayed first variation multiplies \(k(k-1)\eta^2/2\) whenever a uniform short-time expansion of the physical trajectory establishes this factor for its Gram change. The corresponding coefficient of the middle block in the same unit eigendirection is \(e^\top(Q\odot R)e/(e^\top e)\in[0.011495305464,0.011495815075]\). Its time factor is \((k\eta)^2\) when \(b_k=k\eta U+O((k\eta)^2)\) in mean square norm and \(H_k=H+O((k\eta)^2)\) there.

The raw target-direction mixed coefficient \(d^\top Jd\) can alternatively be evaluated in a positive form,

\[
d^\top (Q\odot R)d+
\sum_{a,b}d_a d_b G_{ab}
  \mathbb E\!\left[g(z_a)g(z_b)(m_a m_b+R_{ab})\right].
\]

The three terms arise from the middle update, the transpose mean, and the transpose noise, respectively. The code integrates each separately, obtaining \([0.57480232,0.57482728]\), \([1.08210463,1.08219097]\), and \([1.32343811,1.32346683]\). Their sum lies in \([2.98034507,2.98048508]\).

## Deterministic Gaussian quadrature

Each real initialized integrand used by the code extends analytically when one standard Gaussian coordinate is shifted by an imaginary part of absolute value at most \(3/4\), with the others real. The coefficients of each linear form inside an activation have absolute value at most one. For the upper forms the verifier checks this from the enclosed Cholesky factors. In this strip \(|\tanh z|\le1\) because \(3/4<\pi/4\), hence \(|g(z)|\le2\), \(|g'(z)|\le4\). For example \(|U_a|\le24\), \(|B_{ja}|<4\) by the initialized integral, \(|m_a|\le12\), and \(\|r\|_1<13\). The analytic extension of the integrand of \(D_{2,a}\) is then bounded by \((26\cdot12)^2+26^2<98100\), using \(\max |R_{ab}|<1\). The program applies the corresponding bounds to every integral.

For a single-coordinate integrand bounded by \(M\) on this strip, multiply it by the standard Gaussian density. Shifting the line of integration in its Fourier transform at frequency \(\xi\) gives a bound \(M\exp((3/4)^2/2-3|\xi|/4)\). Poisson summation then bounds the error of the infinite equally spaced Gaussian-weighted sum, at spacing \(\Delta=3/16\), by

\[
 \frac{2M\exp((3/4)^2/2)}{\exp(2\pi(3/4)/\Delta)-1}<3.3\times10^{-11}M.
\]

The code keeps grid indices \(-54,\ldots,54\). Comparing the omitted positive Gaussian weights with the Gaussian tail beyond \(54\Delta>10\) adds less than \(2\times10^{-23}M\). The retained weights are normalized by their sum. Applying the same estimate to the constant function bounds the one-coordinate error after normalization by \(7\times10^{-11}M\). Tensorization by telescoping through positive probability averages in at most three coordinates yields error less than \(4\times10^{-10}M\). The verifier inflates by \(5\times10^{-10}M\). It uses the study's x86 extended-precision midpoint-radius arithmetic and directed MPFR evaluations of tanh and exp. Every occurrence of an input moment, including the upper Gaussian coefficients, carries its interval through the sum.

From the repository root, regenerate the table with

```sh
g++ -std=c++17 -O3 -ffp-contract=off studies/euler-three-escape/overlap_gaussian.cpp -o /tmp/euler-three-overlap-gaussian -l:libmpfr.so.6 -llapack -lblas
/tmp/euler-three-overlap-gaussian > data/generated/euler-three-escape/overlap-gaussian/cross.csv
```
