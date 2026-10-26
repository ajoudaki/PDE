# An exact negative initial-comparator pairing

Status: exact algebraic counterexample to the proposed initial-comparator sign condition, derived within the canonical finite-program model. This is not a counterexample to constant-step finite-iteration half-loss reachability. The calculation includes both trained hidden matrices. It awaits the supervisor's independent audit.

Allowed inputs were the self-contained model assignment, the supervisor's supplied initial-comparator and first-transpose source formulas, and required process/presentation instructions. No other route or study was read. No stochastic simulation, neural-training experiment, external scientific retrieval, or Git write was performed. The separate `STEP_SELECTION_ROUTE.md` remains unchanged.

## Precise quantity and canonical inputs

Use three unit inputs in \(\mathbb R^3\), activation \(\phi(t)=t^2/\sqrt3\), network

\[
f_a=\frac1n w^\top\phi(W\phi(Ax_a)),
\]

initial independent entries \(A_{ij}\sim N(0,1)\), \(W_{ij}\sim N(0,1/n)\), and \(w_0=0\). The loss is \(\mathcal L=\|f-y\|_2^2/3\). Simultaneous Euler uses step \(h\) and mobilities \((n,1,n)\) for \((A,W,w)\).

Write \(C_{ab}=x_a^\top x_b\),

\[
S_{ab}=\frac{1+2C_{ab}^2}{3},\qquad
Q_{ab}=\frac{1+2S_{ab}^2}{3}.
\]

These squares are entrywise. At initialization the first-layer preactivation vector is \(X\sim N(0,C)\), and the top-layer preactivation vector is \(Z\sim N(0,S)\). The initial top feature is \(H_{a,0}=Z_a^2/\sqrt3\), so \(Q_{ab}=\mathbb E[H_{a,0}H_{b,0}]\). For a coefficient vector \(c\in\mathbb R^3\), define

\[
q_c(Z)=\sum_a c_aH_{a,0}=\frac1{\sqrt3}\sum_a c_aZ_a^2.
\]

Let \(v=Q^{-1}y\) and \(g_0=q_v(Z)\). Then \(\mathbb E[g_0H_{a,0}]=y_a\). This comparator is held fixed at its initial value; it is not recomputed at the moving hidden features.

The first Euler step leaves \(A,W\) fixed and gives \(w_1=h\bar w\), where \(\bar w=(2/3)q_y(Z)\). At the second step, write the top features as

\[
H_{a,2}(h)=H_{a,0}+h^2D_a+O(h^3).
\]

Here \(D_a\) is the coefficient of \(h^2\) in the exact two-step polynomial program, followed by its fixed-program population law. Equivalently, the scalar tested below is the population limit of the coefficient of \(h^2\) in
\(n^{-1}\sum_i g_{0,i}\sum_a y_a(H_{i,a,2}-H_{i,a,0})\). This coefficient interpretation avoids assuming a flow or interchanging an unbounded number of steps with width.

The proposed sign is

\[
J:=y^\top\mathbb E[g_0D]\ge0.
\]

We calculate \(J=J_W+J_A\) exactly for

\[
x_1=(1,0,0),\qquad
x_2=\left(\frac{99}{101},\frac{20}{101},0\right),\qquad
x_3=\left(\frac{12}{13},\frac5{13},0\right).
\]

Their norms are one, and all distinct pairwise correlations have absolute value strictly below one. Linear dependence of these three inputs is permitted by the stated problem. Their matrices are

\[
C=\begin{pmatrix}
1&99/101&12/13\\
99/101&1&1288/1313\\
12/13&1288/1313&1
\end{pmatrix},\qquad
S=\begin{pmatrix}
1&29803/30603&457/507\\
29803/30603&1&1680619/1723969\\
457/507&1680619/1723969&1
\end{pmatrix},
\]

\[
Q=\begin{pmatrix}
1&2712981227/2809630827&674747/771147\\
2712981227/2809630827&1&2873676519761/2972069112961\\
674747/771147&2873676519761/2972069112961&1
\end{pmatrix}.
\]

Both \(S\) and \(Q\) are positive definite; the exact check verifies all three leading principal minors of each.

## The complete hidden drift, with factors

All unlabelled hidden quantities in this section are at initialization. The leading second-step parameter changes are

\[
\begin{aligned}
W_2-W_0
 &=\frac{4h^2}{9n}\sum_b y_b
      \bigl(q_y(Z)\phi'(Z_b)\bigr)\phi(X_b)^\top+O(h^3),\\
A_2-A_0
 &=\frac{4h^2}{9}\sum_b y_b
      \bigl[b_b(q_y)\odot\phi'(X_b)\bigr]x_b^\top+O(h^3),
\end{aligned}
\]

where at finite width
\(b_b(q)=W_0^\top(q(Z)\odot\phi'(Z_b))\). The displayed vector notation means the corresponding value over all neurons. The factor \(4/9\) is the product of \(2/3\) from the Euler gradient with \(2/3\) from the first readout slope. The residual is \(-y+O(h)\), so its correction contributes only at order \(h^3\).

For concise exact moments, define

\[
M_{ab}=\mathbb E_Z\left[
Z_aZ_b\left(\sum_i y_iZ_i^2\right)
             \left(\sum_j v_jZ_j^2\right)\right].
\]

Changing \(W\) while keeping \(A\) fixed gives

\[
D_a^W=\frac49\phi'(Z_a)q_y(Z)
      \sum_b y_b\phi'(Z_b)S_{ab},
\qquad
J_W=\frac{16}{81}\sum_{a,b}y_ay_bS_{ab}M_{ab}.
\]

To include \(A\), the first-transpose source law is needed. Define

\[
p_a(q_c)=q_c(Z)\phi'(Z_a),\qquad
\alpha_{aj}(c)=\mathbb E\,\partial_{Z_j}p_a(q_c)
=\frac23\left[2c_jS_{aj}+\mathbf1_{a=j}\sum_i c_i\right].
\]

The source is

\[
b_a(q_c)=N_a(c)+\sum_j\frac{X_j^2}{\sqrt3}\alpha_{aj}(c),
\]

where the jointly Gaussian centered sources \(N(c)\) are independent of \(X\), with cross covariance

\[
\mathbb E[N_a(v)N_b(y)]
=\mathbb E[p_a(q_v)p_b(q_y)]=\frac49M_{ab}.
\]

This source formula has no covariance subtraction. One way to check this point is to condition the Gaussian matrix \(W_0\) on its first forward products. If \(U\in\mathbb R^{n\times3}\) has columns \(\phi(X_a)\) and \(S_n=U^\top U/n\), Gaussian conditioning decomposes

\[
W_0=\frac1n ZS_n^{-1}U^\top+\widetilde W P_{U^\perp}.
\]

Thus \(W_0^\top p=US_n^{-1}(Z^\top p/n)+P_{U^\perp}\widetilde W^\top p\). The first term tends to \(U\mathbb E\nabla p\) by the Gaussian identity \(\mathbb E[Zp]=S\mathbb E\nabla p\). The residual source covariance tends to \(\mathbb E[p p']\): the fixed-coordinate diagonal of the finite-rank projection tends to one. The covariance subtraction is in the spatial projection, not in \(\mathbb E[p p']\). The stipulated finite-program law supplies the corresponding empirical limit.

Differentiating \(H_{i,a}=\phi(\sum_jW_{ij}\phi(X_{j,a}))\), inserting the displayed \(A\) update, multiplying by \(g_{0,i}\), and summing over \(i\), converts \(\sum_i g_{0,i}W_{ij}\phi'(Z_{i,a})\) into \(b_{j,a}(q_v)\). Therefore

\[
J_A=\frac49\sum_{a,b}y_ay_bC_{ab}
\mathbb E\left[\phi'(X_a)\phi'(X_b)b_a(q_v)b_b(q_y)\right].
\]

Using the covariance and mean-response terms of the source separately gives the complete formula

\[
\begin{aligned}
J_{A,\mathrm{cov}}
 &=\frac{64}{243}\sum_{a,b}y_ay_bC_{ab}^2M_{ab},\\
J_{A,\mathrm{resp}}
 &=\frac{16}{81}\sum_{a,b,j,\ell}
 y_ay_bC_{ab}\alpha_{aj}(v)\alpha_{b\ell}(y)
 \mathbb E_X[X_aX_bX_j^2X_\ell^2],\\
J&=J_W+J_{A,\mathrm{cov}}+J_{A,\mathrm{resp}}.
\end{aligned}
\]

In particular, a negative \(J_W\) alone would not suffice. The following values use the full sum.

## Exact moment evaluation and results

The accompanying program uses rational arithmetic only. Its first evaluation of every Gaussian moment uses the pairing recursion

\[
\mathbb E[T_{i_1}\cdots T_{i_{2r}}]
=\sum_{j=2}^{2r}\operatorname{Cov}(T_{i_1},T_{i_j})
\mathbb E\!\left[\prod_{k\ne1,j}T_{i_k}\right].
\]

This follows recursively from Gaussian integration by parts; it remains valid for singular covariance by writing \(T\) as a linear transform of independent standard Gaussians. Thus the planar input covariance causes no difficulty.

As an independent recomputation, set \(D_y=\operatorname{diag}(y)\), \(D_v=\operatorname{diag}(v)\), and \(T=D_ySD_y\). The raw moment in \((81/16)J_W\) is also calculated from

\[
\begin{aligned}
&\mathbb E[(Z^\top D_yZ)(Z^\top D_vZ)(Z^\top TZ)]\\
&=\operatorname{tr}(SD_y)\operatorname{tr}(SD_v)\operatorname{tr}(ST)\\
&\quad+2\bigl[\operatorname{tr}(SD_ySD_v)\operatorname{tr}(ST)
+\operatorname{tr}(SD_yST)\operatorname{tr}(SD_v)
+\operatorname{tr}(SD_vST)\operatorname{tr}(SD_y)\bigr]
+8\operatorname{tr}(SD_ySD_vST).
\end{aligned}
\]

The fifteen pairings split into one disconnected product, six pairings connecting two forms, and eight pairings connecting all three, giving exactly this expression. The program independently checks each \(M_{ab}\) by two applications of Gaussian integration by parts. It also verifies all 81 instances of

\[
\begin{aligned}
\mathbb E[X_aX_bX_j^2X_\ell^2]
&=C_{ab}(C_{jj}C_{\ell\ell}+2C_{j\ell}^2)
+2C_{aj}C_{bj}C_{\ell\ell}
+2C_{a\ell}C_{b\ell}C_{jj}\\
&\quad+4C_{j\ell}(C_{aj}C_{b\ell}+C_{a\ell}C_{bj})
\end{aligned}
\]

against recursive pairings, and checks invariance of the response sum when the two source coefficient vectors are exchanged.

For the positive labels \(y=(5,2,5)\), the interpolation coefficients are

\[
v=\left(
\frac{179752034526494297825457}{456393368841236960000},
-\frac{5949298159346628714491481}{7758687270301028320000},
\frac{389668790596191459775539}{969835908787628540000}
\right)^\top.
\]

The three contributions are

\[
\begin{aligned}
J_W&=-\frac{301087645498075973358615308255488}{38928232506502929379167328275}
\approx-7734.4289,\\
J_{A,\mathrm{cov}}&=-\frac{3385522602703626640246374634559744}{336614716379760624631623368025}
\approx-10057.5597,\\
J_{A,\mathrm{resp}}&=\frac{308676423402458720292442270189248588202496}{29595980135107476758563310413685252475}
\approx10429.6740.
\end{aligned}
\]

Thus

\[
J=-\frac{217894916707077663123211439053321382113792}{29595980135107476758563310413685252475}<0.
\]

For this positive-label example, the optimal first-step relative loss is about \(0.12048\), so it does not challenge a proof that first removes easy one-step cases. A second exact label choice on the same geometry closes that particular loophole. With \(y=(1,-1,1)\),

\[
J=-\frac{82090283624401412844075123916527987409600}
{625\cdot10654552848638691633082791748926690891}<0,
\]

whereas the best first-step relative loss is

\[
1-\frac{(y^\top Qy)^2}{\|y\|_2^2\,y^\top Q^2y}
=\frac{14553735940378864854581240024}{16234875893624841953371905227}
>\frac12.
\]

Its value is approximately \(0.89645\). Therefore even the proposed case split “one-step half-loss success, or nonnegative initial-comparator pairing” fails. For these labels \(\mathcal L_0=1\), so one-step failure of relative half-loss is also failure of the absolute \(1/2\) target. Nothing here excludes success at a later finite iteration.

## Reproduction, bounds, and scope

Run from `/home/amir/Codes/PDE`:

```sh
python studies/three_input_refined_euler_20261016/comparator_drift_check.py
```

The script depends only on the Python standard library. It evaluates the two fixed rational label vectors on the one fixed input geometry; all sign checks are exact. Per vector it checks nine weighted Gaussian moments, one triple-quadratic trace identity, 81 mixed sixth moments, and the exchanged-source identity. Decimal values are display conveniences and do not determine any sign.

The discovered positive-label example came from a bounded exact arithmetic check of at most 20 rational geometries and 1,330 nonzero integer label vectors per geometry; execution stopped at the twelfth geometry after 14,664 label checks. This was polynomial sign arithmetic, not a training simulation. The later case-split check evaluated exactly 12 preselected rational label vectors on this fixed geometry; \((5,-5,5)\) gave both signs, then homogeneity reduced it to \((1,-1,1)\). No absence claim is inferred from the other checked cases. The final two-witness script is the reproduction required for the mathematical result.

The observed execution completed with exit code zero and all exact assertions passing. Its output is retained at `data/generated/three_input_refined_euler_20261016/comparator_drift_exact_20261016/stdout.txt`. The scope of the conclusion is solely failure of this fixed initial-comparator sign condition, including its one-step-success alternative. A different comparator, a time-dependent comparator, or another proof of constant-step reachability is not addressed.
