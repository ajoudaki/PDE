# A finite fitting certificate for the trained triplet

Take the unit inputs \(e_1,e_2,(3e_1+4e_2)/5\), labels \(y=s(3,4,-5)\), and network \(f_i=w^\top\tanh(W\tanh(Ax_i))/n\) with width \(n\) in both layers. Measure parameter displacements in the norm
\[
 \|(\Delta A,\Delta W,\Delta w)\|^2
 =\|\Delta A\|_F^2/n+\|\Delta W\|_F^2+\|\Delta w\|_2^2/n.
\]
Write \(J\) for the derivative of the three predictions in this metric and \(J^*\) for its adjoint. An exact simultaneous step on the unhalved mean squared loss is \(\theta^+=\theta+\eta J^*(y-f)\), with \(\eta=2h/3\). The same parameter update trains all three blocks.

## Data at the proposed entry

Everything in the test is measured at a single parameter state \(\theta_0\), which may already be trained. It need not be the initialization. Write \(r_0=y-f(\theta_0)\). For example \(i\), let
\[
 a_i=A_0x_i,\quad H_i=\tanh a_i,\quad z_i=W_0H_i,\quad
 U_i=\tanh z_i,\quad b_i=w_0\odot(1-U_i^2),\quad c_i=W_0^\top b_i.
\]
Here subscripts 0 indicate entry values. Denote normalized column norms by \(\|v\|_{p,n}=(n^{-1}\sum_j|v_j|^p)^{1/p}\). For the three-by-three matrix \(K=JJ^*\) at entry, let \(\sigma^2=\lambda_{\min}(K)>0\), \(t^2=\lambda_{\max}(K)\). One may substitute a positive lower bound for \(\sigma\) and an upper bound for \(t\). The matrix entries are
\[
 K_{ij}=\langle U_i,U_j\rangle_n+
 \langle b_i,b_j\rangle_n\langle H_i,H_j\rangle_n+
 (x_i^\top x_j)\langle c_i\odot(1-H_i^2),c_j\odot(1-H_j^2)\rangle_n ,
\]
with \(\langle u,v\rangle_n=u^\top v/n\).

Take bounds \(B\ge\|W_0\|_{\rm op}\) and \(P\ge\|w_0\|_\infty\). For a proposed parameter radius \(R>0\), set
\[
 d_z=(1+B)R,\qquad d_b=R+P d_z,\qquad
 d_c=R(\|w_0\|_{2,n}+R)+B d_b .
\]
An upper bound for the change in the derivative throughout the ball is
\[
 D^2=\sum_{i=1}^3
 \left[d_z^2+(d_b+\|b_i\|_{2,n}R)^2+
 (d_c+\|c_i\|_{16,n}R^{7/8})^2\right].
\]
The exponent 16 is a choice for this test. Any fixed \(p>2\) gives exponent \(1-2/p\).

## All later steps

Choose a maximum effective step \(\bar\eta>0\). If
\[
 m=\sigma-D>0,\qquad
 c=2-\frac{4D}{m}-\bar\eta(t+D)^2>0,\qquad
 2\|r_0\|_2<R c m ,
\]
then every exact simultaneous trajectory started at this state, at any fixed \(0<\eta\le\bar\eta\), fits. Its residual satisfies
\[
 \|r_j\|_2^2\le(1-\eta c m^2)^j\|r_0\|_2^2.
\]
All future parameters stay in the specified ball.

To verify the derivative estimate, a parameter displacement of length \(R\) changes each first preactivation and activation by at most \(R\) in normalized Euclidean norm. Hence the upper preactivation changes by at most \(d_z\), using \(\|H_i^{\rm new}\|_{2,n}\le1\). The functions \(\tanh\) and \(1-\tanh^2\) are 1-Lipschitz. Expanding \(w^{\rm new}(1-(U_i^{\rm new})^2)-w_0(1-U_i^2)\) gives the \(d_b\) bound. Expanding \((W^{\rm new})^\top b_i^{\rm new}-W_0^\top b_i\) gives \(d_c\). For the first-layer derivative, the remaining factor is the old \(c_i\) multiplied by the change in its first-layer gate. That gate change has absolute value at most one and normalized Euclidean norm at most \(R\). Hölder's inequality bounds its product with \(c_i\) in normalized Euclidean norm by \(\|c_i\|_{16,n}R^{7/8}\). The middle derivative is represented by \(b_iH_i^\top/n\), so its change in Frobenius norm is at most \(d_b+\|b_i\|_{2,n}R\). Combining with the readout derivative and summing the three squared row bounds gives \(\|J(\theta)-J(\theta_0)\|_{\rm op}\le D\).

Write \(v=J(\theta)^*r\) at an arbitrary in-ball iterate, so \(\|v\|\ge m\|r\|_2\). Along any part of its step of length in time \(u\le\eta\) lying in the ball, the integral formula for the output change gives
\[
 \|\Delta f-uJ(\theta)v\|_2\le2uD\|v\|,
 \qquad\|\Delta f\|_2\le u(t+D)\|v\|.
\]
Expand \(\|r-\Delta f\|_2^2\), and use \(r^\top J(\theta)v=\|v\|^2\). The squared residual decreases by at least \(uc\|v\|^2\). Consequently the parameter length of this portion of the step, \(u\|v\|\), is at most \(2(\|r\|_2-\|r-\Delta f\|_2)/(cm)\). If a step first reached the boundary, summation through that first contact, including the partial step, would bound its total parameter path length by \(2\|r_0\|_2/(cm)<R\). This contradicts reaching the boundary. The full-step descent estimate now proves the geometric bound.

## Width-first use

This test can be formulated using only finite-program observables and a high-probability initialization event. From the Gaussian initialization one may use \(B=8+\|W_0-W_{\rm init}\|_F\). For the matrix with iid \(N(0,1/n)\) entries the bound 8 holds with probability tending to one. For instance, cover each unit sphere by a \(1/4\)-net of size at most \(9^n\), bound the norm by twice the largest tested bilinear form, and use the Gaussian tail \(2e^{-8n}\) at threshold 4. The trained displacement is a finite sum of outer products at each fixed number of steps. Its squared Frobenius norm is therefore a sum of products of normalized inner products of historical columns. From zero readout one may use \(P=\eta\sum_{\ell<k}\|r_\ell\|_1\) at entry node \(k\). The other norms, including sixteenth moments, and \(K\) are normalized finite-program observables. The [fixed-program width limit](population.md) applies.

Thus, for an individual \(h\), strict population bounds verified at its finite entry node, with slack, imply the same all-later decay in the width-first sense, with slightly relaxed constants if necessary. To conclude the stated conjecture for a given scale, entry time and subsequent decay must be controlled across all sufficiently small \(h\). Bounds for one initialized prefix followed by smaller steps describe a restart. The conjecture starts each step size at Gaussian initialization.
