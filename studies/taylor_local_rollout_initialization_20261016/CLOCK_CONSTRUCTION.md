# An explicit clock inside the Taylor source domain

Status: constructive proof, self-checked algebraically on 2026-10-16;
independent complete review is pending. This resolves the **clock geometry
and scalar clock arithmetic** obligation in `STABLE_PRECISION_ROUTE.md`.
It does not prove stability of the nonlinear coefficient recurrence or of
the final selected geometry, and does not assert practical float64 costs.

This scoped assignment used the current paper's network setup, complete
flaring-domain claim and proof, quantitative capped-domain replacement,
complex-restart bounds, initialized-jet proposition and Taylor source-node
construction; `RESULT.md`, `STABLE_PRECISION_ROUTE.md`, and the maintained
notation contract. No other study, history or audit was an input. The
rigorous-mathematics and canonical-notation skills, including the neural
reference, were applied. Only this assigned file is written.

The construction uses a narrow sector with vertex just left of zero,
maps a disk into that sector by an elementary fractional power, and
dilates the disk to bound the largest real time. Its positive Taylor
coefficients give both a stable scalar recurrence and short complex paths.

## 1. Exact source-domain inputs and notation

The network, Gaussian initialization, zero readout, squared loss,
mobilities, admissible activations, declared finite input panel and
small-label regime are exactly `cp:network`, `cp:backward`, `cp:flow`,
`cp:data` and `cp:labels` in `paper/main.tex`. This note concerns the
complex physical-time geometry of its certified Taylor sources; it does
not change any network equation or probability event. Put

\[
\lambda=\gamma/m,\qquad \ell=\log(en),\qquad
\nu=\lambda/4,\qquad T=32\ell/\lambda.
\tag{1}
\]

Write \(r=r_{\rm cap}\) for the deterministic radius in
`cp:init:eq:capped-panels`, and retain that formula's coefficient
\(\mathcal K\). Explicitly, with \(a_{\rm strip}>0\) the activation
strip width, \(S=16Y/\lambda\), and the paper's deterministic coefficients
\(U_{\rm fin},\eta_*>0\), these inputs are

\[
\begin{split}
b_{\rm cap}&=\log(e+\ell),\qquad
B_{\rm cap}=1+(S^2/\eta_*)b_{\rm cap},\\
r&=\min\left\{
\frac{\min(a_{\rm strip},1)}{64YSU_{\rm fin}\sqrt\ell},
\frac1{\beta^{300L}(1+\lambda B_{\rm cap})\sqrt{b_{\rm cap}}}
\right\},\\
h(t)&=\frac{\log(1+2\mathcal K r e^{\nu t})}{2\mathcal K},
\qquad T_+=T+h(T)+r.
\end{split}
\tag{2}
\]

The source event `cp:poly:source`, using the explicit domain replacement
in `compact_width.tex` and `cp:src-panel-working`, certifies holomorphy
on a neighborhood of

\[
D=\{x+iy:-h(0)\le x\le T_+,\quad
                  |y|\le h(\max(x,0))\}.
\tag{3}
\]

It certifies the stated source envelopes throughout this domain, not
only on the real interval or on the panel disks. In particular, a whole
base source vector \(g(t)\in\mathbb C^n\) obeys
\(\|g(t)\|_2\le B\), with the safe choice
\(B=\beta^{6L}n\). The same coordinate envelope applies to initialized
images. The paper gives

\[
0<\lambda\le\mathcal K,\qquad 2\mathcal K r\le1,
\qquad r^{-1}=O_{\rm fixed}(\sqrt\ell).
\tag{4}
\]

Here and below fixed-parameter constants may depend on all separately
fixed admissible problem parameters. The activation strip width in the
paper is denoted \(a\); it is written \(a_{\rm strip}\) only in (2)
to distinguish it from the new time offset below. No new width gate is
used for the finite formulas. Asymptotic simplifications use (4).

The derivatives and bounds needed from (2) can be checked directly:

\[
\begin{gathered}
\frac r2\le h(0)\le r,\qquad
v:=h'(0)=\frac{\nu r}{1+2\mathcal K r},\qquad
0<h'(t)\le\frac\nu{2\mathcal K}\le\frac18,\\
h''(t)=\frac{\nu^2r e^{\nu t}}
                  {(1+2\mathcal K r e^{\nu t})^2}>0,\qquad
h(x)\ge h(0)+vx\quad(x\ge0).
\end{gathered}
\tag{5}
\]

The last inequality follows by integrating \(h'(t)\ge h'(0)\).
The initial lower bound uses \(\log(1+u)\ge u/2\) on \([0,1]\).

## 2. Elementary map and containment

Define the positive time offset and fractional exponent

\[
a=\frac r{16},\qquad
\alpha=\frac v{16}=\frac{\nu r}{16(1+2\mathcal K r)}.
\tag{6}
\]

Thus \(0<\alpha\le1/128\), and

\[
\frac{a}{\alpha}=\frac{1+2\mathcal K r}{\nu}
\in[\nu^{-1},2\nu^{-1}].
\tag{7}
\]

For real \(s\ge0\), set

\[
A(s)=\frac1\alpha\log(1+s/a),\qquad
k(s)=\tanh(A(s)/2),\qquad \kappa=k(T+a).
\tag{8}
\]

The clock is the explicit holomorphic function

\[
\psi(\xi)=a\left[
 \left(\frac{1+\kappa\xi}{1-\kappa\xi}\right)^\alpha-1
\right],\qquad |\xi|<\kappa^{-1}.
\tag{9}
\]

The power uses the principal logarithm. Indeed, for
\(|\kappa\xi|<1\), the fraction has positive real part:

\[
\operatorname{Re}\frac{1+\kappa\xi}{1-\kappa\xi}
=\frac{1-|\kappa\xi|^2}{|1-\kappa\xi|^2}>0.
\tag{10}
\]

This proves the claimed logarithm branch and holomorphy. The Möbius
map is injective. Its logarithm takes imaginary parts in
\((-\pi/2,\pi/2)\); multiplying by \(\alpha<1\) and exponentiating
remains injective, since two such values cannot differ by a nonzero
multiple of \(2\pi i\). Hence \(\psi\) is injective. Also

\[
\psi(0)=0,\qquad \psi(1)=T+a,\qquad
\psi'(\xi)=\frac{2\alpha\kappa(\psi(\xi)+a)}
                         {1-\kappa^2\xi^2}\ne0.
\tag{11}
\]

For containment, put \(t=\psi(\xi)=x+iy\). On the closed unit disk,
(10) and the modulus bound for the Möbius map give

\[
\begin{gathered}
x>-a,\qquad
|y|\le q(x+a),\qquad
q=\tan(\pi\alpha/2)\le4\alpha=v/4,\\
|t+a|\le
a\left(\frac{1+\kappa}{1-\kappa}\right)^\alpha
=T+2a,\qquad x\le T+a.
\end{gathered}
\tag{12}
\]

To check the elementary tangent bound, on \([0,\pi/4]\) convexity
places \(\tan u\) below the chord \(4u/\pi\); this gives the even
stronger bound \(\tan(\pi\alpha/2)\le2\alpha\).
The weaker factor four in (12) leaves extra margin.

Since \(va\le h(0)\), (5) implies

\[
|y|\le\begin{cases}
(vx+va)/4\le h(x)/4,&x\ge0,\\
va/4\le h(0)/4,&-a<x<0.
\end{cases}
\tag{13}
\]

The left edge is inside (3), because \(a=r/16<h(0)\).
The right edge is inside because
\(T+a<T+h(T)+r\). Equations (12)--(13) therefore prove that
\(\psi(\overline{\mathbb D})\) lies strictly inside \(D\).

There is also an explicit neighborhood in the clock variable. Define

\[
R=\frac{k(T+2a)}{k(T+a)}>1.
\tag{14}
\]

Then \(\kappa R=k(T+2a)<1\), and exactly the same proof gives

\[
\psi(\{|\xi|\le R\})\subset
\{x+iy:-a<x\le T+2a,\quad |y|\le h(\max(x,0))/4\}
\subset \operatorname{int}D.
\tag{15}
\]

In fact the entire time neighborhood of radius \(r/8\) of this image
is still inside \(D\). To verify this, a perturbation of modulus
\(r/8\) has real part above \(-a-r/8=-3r/16>-h(0)\)
and at most \(T+2a+r/8=T+r/4<T_+\). The function
\(x\mapsto h(\max(x,0))\) is \(1/8\)-Lipschitz by (5),
so its vertical slack after perturbation is at least

\[
\frac34 h(0)-(1+1/8)r/8
\ge\frac{3r}{8}-\frac{9r}{64}>0.
\tag{16}
\]

Thus the required composed sources are holomorphic on a neighborhood
of a closed disk strictly larger than the unit disk. This is an explicit
containment argument, with no conformal-mapping oracle.

## 3. Endpoint gap and sufficient Taylor degree

The inverse on the entire real interval is explicit:

\[
\xi(t)=\frac{k(t)}{\kappa}\quad(0\le t\le T),\qquad
\xi_T=\xi(T)\in(0,1),\qquad \psi(\xi(t))=t.
\tag{17}
\]

Write \(A_0=A(T)\), \(A_1=A(T+a)\), and
\(\Delta=A_1-A_0>0\). With \(d=1-\xi_T\), the identity
\(\tanh(A/2)=(1-e^{-A})/(1+e^{-A})\) gives

\[
d=\frac{2e^{-A_0}(1-e^{-\Delta})}
              {(1+e^{-A_0})(1-e^{-A_1})}
\ge e^{-A_0}(1-e^{-\Delta}).
\tag{18}
\]

Also

\[
\Delta=\frac1\alpha\log\left(1+\frac a{T+a}\right)
\ge\frac{a}{\alpha(T+2a)},\qquad
1-e^{-\Delta}\ge\frac{\Delta}{1+\Delta}.
\tag{19}
\]

The logarithm inequality follows by integrating
\((1+s)^{-1}\ge(1+u)^{-1}\) from zero to \(u\), and the
exponential inequality follows from \(e^\Delta\ge1+\Delta\).
Consequently

\[
\log\frac1d
\le A_0+\log\left(1+\frac{\alpha(T+2a)}a\right)
\le\frac{128}{\lambda r}\log\left(1+\frac{16T}r\right)
       +\log(1+\nu(T+2a)).
\tag{20}
\]

The second bound uses \(\alpha^{-1}\le32/(\nu r)\),
\(a=r/16\), and \(\alpha/a\le\nu\). At fixed parameters,

\[
\log\frac1{1-\xi_T}
=O_{\rm fixed}(\sqrt\ell\log(e+\ell))=o(\ell).
\tag{21}
\]

The same calculation with \(T,T+a\) replaced by \(T+a,T+2a\)
shows

\[
\log\frac1{R-1}
\le A(T+a)+\log\left(1+\frac{\alpha(T+3a)}a\right)
=O_{\rm fixed}(\sqrt\ell\log(e+\ell)).
\tag{22}
\]

For the degree claim, take any holomorphic vector source bounded by
\(B\) on \(D\), and write
\(H(\xi)=g(\psi(\xi))=\sum_{j\ge0}H_j\xi^j\).
Vector-valued Cauchy coefficient integration on circles with radii
increasing to one gives \(\|H_j\|_2\le B\): bound the norm of
the integral by the integral of the norm. Hence, uniformly on
\(0\le\xi\le\xi_T\),

\[
\left\|H(\xi)-\sum_{j=0}^P H_j\xi^j\right\|_2
\le\frac{B\xi_T^{P+1}}d.
\tag{23}
\]

For \(0<\varepsilon\le B\), a sufficient choice is

\[
P=\left\lceil d^{-1}\log\frac{2B}{\varepsilon d}\right\rceil,
\qquad
\|\widehat H_j-H_j\|_2\le\varepsilon d/2.
\tag{24}
\]

Indeed \(\log(1-d)\le-d\) bounds (23) by
\(\varepsilon/2\), and the sum of the coefficient errors is at
most \((\varepsilon d/2)\sum_{j\ge0}\xi_T^j=\varepsilon/2\).
If \(\log(B/\varepsilon)=O_{\rm fixed}(\ell)\), as for the
source tolerances under consideration, then

\[
\log(P+1)=O_{\rm fixed}(\sqrt\ell\log(e+\ell)),\qquad
P=n^{o(1)},\qquad
\log\frac{2}{\varepsilon d}=O_{\rm fixed}(\ell).
\tag{25}
\]

The coefficient condition in (24) remains a condition on the composed
neural-source coefficients; this section does not supply those coefficients.
The extra factor \(\log(e+\ell)\) in (21) means this explicit clock
does not claim the sharper \(O(J_s)\) estimate proposed in the route
note. It still supplies the required subpolynomial degree.

## 4. Short complex paths and the clock-defect cancellation

Write

\[
\psi(\xi)+a=\sum_{j\ge0}u_j\xi^j.
\]

Coefficient comparison in (11), after multiplying by
\(1-\kappa^2\xi^2\), gives

\[
u_0=a,\quad u_1=2a\alpha\kappa,\qquad
u_{j+1}=\frac{2\alpha\kappa}{j+1}u_j
        +\frac{\kappa^2(j-1)}{j+1}u_{j-1}\quad(j\ge1).
\tag{26}
\]

All coefficients are nonnegative. Since the radius of convergence
exceeds \(R\), absolute convergence and differentiation imply
\(|\psi'(s\xi)|\le\psi'(s|\xi|)\) for \(0\le s\le1\)
and \(|\xi|\le R\). The physical curve
\(\Gamma_\xi(s)=\psi(s\xi)\) consequently obeys

\[
\operatorname{length}(\Gamma_\xi)
\le\int_0^1|\xi|\psi'(s|\xi|)\,ds
=\psi(|\xi|)
\le\begin{cases}T+a,&|\xi|\le1,\\T+2a,&|\xi|\le R.
\end{cases}
\tag{27}
\]

The entire curve remains in the same certified domain by (15).
Its preimage is a straight radial segment of length \(|\xi|\).
In particular there is no need to bound its length by a supremum of
\(|\psi'|\).

Here is the precise consequence for a possible subsequent rounding
proof. In the paper's mobility coordinates
\(\theta=(W^{(1)}/\sqrt n,W^{(2)},\ldots,W^{(L)},w/\sqrt n)\),
let the true trajectory obey \(\dot\theta=F(\theta)\), and let
\(\Theta(\xi)=\theta(\psi(\xi))\). Suppose an analytic approximate
state \(U(\xi)\) remains in the certified parameter tube along
\(s\xi\), and put

\[
e(\xi)=U'(\xi)-\psi'(\xi)F(U(\xi)).
\tag{28}
\]

If \(L_n\) is the proved pairwise Lipschitz constant for \(F\)
on that tube, then differentiation along the radial segment and the
integral Gronwall inequality give

\[
\|U(\xi)-\Theta(\xi)\|
\le e^{L_n\operatorname{length}(\Gamma_\xi)}
\left(\|U(0)-\Theta(0)\|
 +\int_{[0,\xi]}\|e(\zeta)\|\,|d\zeta|\right).
\tag{29}
\]

For completeness, along \(\zeta=s\xi\) the difference has derivative
\(\xi\psi'(s\xi)[F(U)-F(\Theta)]+\xi e(s\xi)\).
Taking norms yields the scalar integral inequality with nonnegative
coefficient \(L_n|\xi\psi'(s\xi)|\); multiplying by its integrating
factor proves (29), with a regularized norm at a zero difference.

Equivalently, division by \(\psi'\) gives the physical-time defect
\(e/\psi'\), but the contour measure cancels it exactly:

\[
\int_{\Gamma_\xi}\|e/\psi'\|\,|dt|
=\int_{[0,\xi]}\|e(\zeta)\|\,|d\zeta|.
\tag{30}
\]

Thus on the unit disk a uniform defect bound \(\|e\|\le\zeta\)
contributes at most \(\zeta\) before Gronwall, and the amplification
is at most \(e^{L_n(T+a)}\). The source-restart bounds give
\(L_n=O_{\rm fixed}(\sqrt\ell)\) and a tube radius whose inverse
is \(O_{\rm fixed}(\sqrt{n\ell})\); consequently this geometric
part of a defect proof costs \(O_{\rm fixed}(\ell^{3/2})\)
accuracy bits. Ensuring the right side remains below the tube radius
closes the usual first-exit argument, if a numerical construction actually
supplies such a defect. No such construction is presumed here.

## 5. Clock coefficients and inverse values at finite precision

Equation (26) is already an algorithm requiring \(O(P)\) scalar
arithmetic operations and \(O(P)\) stored clock coefficients through
degree \(P\). It does not transform noisy physical-time jets. Its
recurrence weights have the crucial bound

\[
0\le\frac{2\alpha\kappa}{j+1}
  +\frac{\kappa^2(j-1)}{j+1}
\le\frac{2\alpha+j-1}{j+1}\le1.
\tag{31}
\]

Moreover \(\sum_{j\ge0}u_j=T+2a\). Suppose each evaluated
recurrence weight has absolute error at most \(\delta_w\), and
each update has an additional absolute arithmetic error at most
\(\delta_r\). If \(E_j\) is the largest coefficient error
through index \(j\), expanding the computed update about the exact
one gives

\[
E_{j+1}\le(1+2\delta_w)E_j
                  +2(T+2a)\delta_w+\delta_r.
\tag{32}
\]

For \(2P\delta_w\le1\), iteration gives the explicit sufficient bound

\[
E_P\le e\{E_1+P[2(T+2a)\delta_w+\delta_r]\}.
\tag{33}
\]

Therefore coefficient accuracy \(\varepsilon_\psi\le1\) is
achieved by taking initial errors, weight errors, and arithmetic errors
at most a fixed small multiple of
\(\varepsilon_\psi/[(P+1)(1+T+2a)]\). Recurrence weights can be
evaluated as \(2\alpha\kappa/(j+1)\) and
\(\kappa^2(1-2/(j+1))\), keeping intermediate real magnitudes bounded
apart from the integer index. The number of fractional accuracy bits is

\[
O\left(\log(P+1)+\log(1+T+2a)+\log(1/\varepsilon_\psi)\right)
\tag{34}
\]

after supplying \(a,\alpha,\kappa\) to a comparable accuracy.
The coefficient of degree zero in \(\psi\) is set to zero, rather
than formed by numerically subtracting two rounded copies of \(a\).

We now account for supplying those scalar parameters, including their
small endpoint gaps. The deterministic source parameters in (2) are
regarded as supplied numerical data to requested accuracy, as in the
paper's deterministic numerical geometry. This is not a claim to compute
arbitrary activation envelopes or their suprema from no data. Formulas
(6)--(8) require arithmetic, logarithm and exponential only. Evaluate

\[
\kappa=1-\frac{2e^{-A_1}}{1+e^{-A_1}},
\qquad
\xi(t)=\frac1\kappa\left[1-
  \frac{2e^{-A(t)}}{1+e^{-A(t)}}\right],
\tag{35}
\]

or use the equivalent small-argument expression for \(k(t)\) when
\(A(t)\) is small. The gap \(d\) is evaluated by the positive
formula (18), using the direct logarithm formula for \(\Delta\) in
(19) and \(-\operatorname{expm1}(-\Delta)\), rather than subtracting
separately rounded near-unit values. This expression also computes a
certified positive lower approximation to \(d\), within a factor two;
substituting that lower approximation in (24) preserves the error and
degree bounds.

No elementary-function oracle of unquantified cost is needed. For a
positive logarithm argument, reduce it to \(2^qv\), \(1\le v<2\),
and use

\[
\log v=2\sum_{j\ge0}\frac{y^{2j+1}}{2j+1},
\qquad y=(v-1)/(v+1)\in[0,1/3].
\tag{36}
\]

The tail after \(N\) terms is bounded by a fixed multiple of
\(3^{-2N}\). The same series at \(y=1/3\) computes \(\log2\).
For \(e^{-A}\), choose an integer \(q\) so that
\(A-q\log2\) lies in a fixed bounded interval, use the exponential
Taylor series there, and multiply by \(2^{-q}\). An approximate
range reduction whose integer differs by at most one is sufficient;
no unstable exact floor decision is required. The factorial remainder
gives the requested accuracy with a number of terms polynomial in the
bit allowance. For \(1-e^{-\Delta}\) near zero, factor out
\(\Delta\) from its alternating Taylor series. These formulas give
polynomial bit cost and do not subtract two inaccurate nearly equal
values to compute the endpoint gap.

The input sensitivity introduces only polynomial factors in \(\ell\)
at fixed parameters. For example,

\[
|\partial_\alpha A(s)|=A(s)/\alpha,
\quad |\partial_a A(s)|\le1/(\alpha a),
\quad |\partial_s A(s)|\le1/(\alpha a).
\tag{37}
\]

Here \(a^{-1},\alpha^{-1}=O_{\rm fixed}(\sqrt\ell)\) and
\(A(T+2a)=O_{\rm fixed}(\sqrt\ell\log(e+\ell))\).
The derivative of \(\tanh(A/2)\) is at most \(1/2\).
Also \(\kappa>1/2\): (4) gives \(a\le1/(32\lambda)\),
so \(T/a\ge1024\), and \(A(T+a)\ge128\log1026>\log3\).
Thus the division in (35) is uniformly away from zero.

Combining these observations, for absolute scalar output tolerance
\(0<\tau\le1\) a sufficient complete clock bit allowance is

\[
O_{\rm fixed}\left(
A(T+2a)+\log(P+1)+\log(1/\tau)+\log(e+\ell)\right).
\tag{38}
\]

The first term includes an exponent range and enough fractional bits
to distinguish \(\kappa\), \(\xi_T\) and \(R\) from one when
needed. Parameter input accuracy is tightened by the explicit polynomial
condition factors in (37). Computing all coefficients costs
\(O(P)\) such arithmetic operations plus polynomial scalar setup work;
with elementary integer arithmetic this is
\(P\operatorname{poly}(b)\) bit work and \(O(Pb)\) stored bits,
where \(b\) is the allowance in (38). The inverse (17) at each original
deterministic real source node costs \(\operatorname{poly}(b)\).

Two simple error budgets make the intended application concrete. If
\(H_j\) are bounded by \(B\), changing a real inverse value by
\(\tau\le d/2\) changes its Taylor polynomial by at most
\(4B\tau/d^2\), because
\(\sum_{j\ge1}j(1-d/2)^{j-1}=4/d^2\). Thus inverse tolerance
\(\tau\le\varepsilon d^2/(8B)\) costs
\(O_{\rm fixed}(\ell)\) bits when \(\log(B/\varepsilon)=O(\ell)\).
Likewise coefficient errors bounded by \(\varepsilon_\psi\) change
the degree-\(P\) clock polynomial and its derivative on the unit disk
by at most \(P\varepsilon_\psi\) and
\(P(P+1)\varepsilon_\psi/2\), respectively. These losses add only
\(O(\log(P+1))\) bits. They do not prove a defect estimate for a
nonlinear ODE coefficient circuit.

The clock therefore has a subpolynomial temporary degree and modest
polylogarithmic scalar accuracy requirements. Its large fixed constants,
and the subpolynomial degree itself, are not being described as practical.
Stability of the nonlinear coefficient generator, its activation
implementation, and the subsequent source-selection/assembly operations
remain separate obligations.

## Source snapshot

Supplementary deterministic scalar spot checks used Python's built-in
`decimal` arithmetic at 1000 and 1600 decimal digits for
\((\mathcal K,\nu,r,T)=(1,1/4,1/2,32)\) and
\((1,1/4,1/4,64)\), respectively. They verified the endpoint and
expanded-radius identities to absolute error below \(10^{-60}\),
both gap inequalities, positivity and contractivity of the first 81
coefficients, and their positive-series remainder bound at \(\xi=1/2\).
Their values of \(\log(1/d)\) were approximately 1775.523493080 and
3195.836781074. Checks of 32 equally spaced points on \(|\xi|=0.9\)
also satisfied (12)--(13). All checks passed. These two scalar geometries
test the explicit geometric lemma; they are not claims that those
particular constants arise from an admissible neural initialization, and
they do not replace the proof or an independent complete review.

Git HEAD was `99f81da53ffd64ad8d27ce89a45e3232b4eceb90`; the index was
empty before this file was created. Other working-tree changes were
preserved. Relevant input SHA-256 hashes were:

| Input | SHA-256 |
| --- | --- |
| `paper/main.tex` | `a282c58b415f3d8af6d7420416bf10b89d19305bb7a3165192c89da28abe7ea6` |
| `paper/compact_foundations.tex` | `44c201bda34d1eac488c9cc3347a4d2cf608128a3f774df65210584606feaf6a` |
| `paper/compact_width.tex` | `e28d2e777447c2f49ca5b97554ff5a3d2b50f8b867dd0284af96b51eaab49dfe` |
| `paper/compact_initialization.tex` | `f50b3d6f45d7aebdb37cfe6486b0f55637be5c7fc27386e52094112ca76f091a` |
| `paper/compact_selected.tex` | `cce32506923384c8124e0a5f965591ad3ae67a51b62377098563eda9b4ff54fd` |
| `docs/notation.qmd` | `78e11eb3dafc5321a8a3923742993c0bad78df53b0e80b6319f16e48f0131023` |
| `RESULT.md` | `0c25939f0352f1e8c45d2024b05008654f59c9ed404311adb9061a91c70d010e` |
| `STABLE_PRECISION_ROUTE.md` | `073f5d2194db1f1de1e83dc11c4a6f89b8841dad3c1e87f5a0c79d87c3d847b2` |
