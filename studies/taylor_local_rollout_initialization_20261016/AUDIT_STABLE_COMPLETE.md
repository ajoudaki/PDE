# Independent audit of the stable initialization-only Taylor compiler

Verdict: **PASS for the stated setup theorem, with the computational qualifications below.** I found no unresolved mathematical blocker in the four-note construction. It supplies an initialization-only, finite-precision compilation procedure, on the original finite-panel source event, whose retained exact-real autonomous predictor has the original all-time and endpoint error and retained-coordinate bound. It does not supply a finite-precision all-time integration theorem.

This was an isolated review. I read the complete four candidate notes, the five assigned current paper files, and the notation contract. I did not read study history, the README, other study notes, prior verdicts, other reviews, or other studies. I applied the rigorous-mathematics and canonical-notation skills, including the neural-network reference. No numerical experiment is used as proof. Only this report was written.

## 1. Frozen inputs and accepted statement

The candidate hashes matched the assignment at the initial read and again before writing this report:

| Input | SHA-256 |
| --- | --- |
| STABLE_RESULT.md | 36d70d22d9e00dbe09956bcf62cb106a22eb41b42cc0806abd5b094c2b0ee777 |
| CLOCK_CONSTRUCTION.md | d2aa711e7d3d6ff15f24d65f2a1770e8a943b16279dd59011271a94651829e52 |
| ROUNDING_CLOCK_JETS.md | b48f5bcd2c3d2118d7477a14356216f7701cbcad37e7d2bb589f3ea913a50def |
| STABLE_ASSEMBLY.md | b5d166df68ecbf54a11e3959796213694c93b593e0905f17638324aaeec789fd |

The assigned paper snapshots were:

| Input | SHA-256 |
| --- | --- |
| paper/main.tex | a282c58b415f3d8af6d7420416bf10b89d19305bb7a3165192c89da28abe7ea6 |
| paper/compact_foundations.tex | 44c201bda34d1eac488c9cc3347a4d2cf608128a3f774df65210584606feaf6a |
| paper/compact_width.tex | e28d2e777447c2f49ca5b97554ff5a3d2b50f8b867dd0284af96b51eaab49dfe |
| paper/compact_selected.tex | cce32506923384c8124e0a5f965591ad3ae67a51b62377098563eda9b4ff54fd |
| paper/compact_initialization.tex | f50b3d6f45d7aebdb37cfe6486b0f55637be5c7fc27386e52094112ca76f091a |
| docs/notation.qmd | 78e11eb3dafc5321a8a3923742993c0bad78df53b0e80b6319f16e48f0131023 |

There are \(m\) training inputs and \(p\) passive inputs on the sphere of radius \(\sqrt d\); put \(M=m+p\), \(Y=\|y\|_2/\sqrt m>0\), \(\lambda=\gamma/m\), and \(\ell=\log(en)\). The dense network, zero initial readout, Gaussian matrices, squared loss, mobilities, analytic-strip activation assumptions, positive population feature-Gram gap, and condition \(Y/\lambda\le\beta^{-30L}\) are those of the current paper. In particular \(0<\lambda\le1\). Passive labels are not inputs.

The computational contract supplies the realized initialization and data to requested absolute accuracy, together with deterministic activation and source-domain certificates. Scalar activation values can also be requested to specified accuracy. Evaluation work, descriptions, and scratch of these supplied-data and activation procedures must be charged separately. No ability to compute an arbitrary analytic function, sample an exact Gaussian real in finitely many bits, or compute the population gap from nothing is inferred.

Under this contract the conclusion is

\[
\sup_{t\in[0,\infty]}\max_{x\in\mathcal X}
 |f_C(t,x)-f_n(t,x)|\le Y/n,
\]

with the endpoint interpreted as the fitted limit, and retained-coordinate count

\[
CM^2\left[(Y/\lambda)^4\ell^3+
 \lambda^{-2}\ell^2\log(e+\ell)^2\right]+CMd.
\]

Here the storage constant \(C\) depends only on activations and depth. Separately fixed problem parameters may enter the constants in the setup bounds: zero dense training steps, \(n^{2+o(1)}\) bit work and peak setup bits, \(O(\ell^3)\) maximum working precision, and \(O(\ell)\) bits per newly compiled fixed coefficient. Evolving coordinates, original data primitives, and nonprimitive evaluator resources retain the paper's separate conventions.

## 2. Clock geometry and the whole-domain tube

The full domain, rather than just the real interval or covering disks, is available. The claim cp:src-panel-working in compact_foundations.tex proves holomorphy on

\[
D=\{x+iy:-h(0)\le x\le T+h(T)+r,\ 
 |y|\le h(\max(x,0))\},\qquad T=32\ell/\lambda.
\]

The proof of cp:poly:source in compact_width.tex explicitly uses that same domain with the capped radius. It verifies the propagator gate, contour activity, operator caps, training carrier maxima, and strict preactivation-strip margins there. It does not merely assert diskwise source values. Consequently using this domain for a new clock does not require a new probability event.

For the capped \(r\), write \(\nu=\lambda/4\) and

\[
h(t)=\frac{\log(1+2\mathcal K r e^{\nu t})}{2\mathcal K}.
\]

The supplied inequalities \(\lambda\le\mathcal K\), \(2\mathcal K r\le1\) give \(r/2\le h(0)\le r\), \(h'\le1/8\), and \(h''>0\). With

\[
a=r/16,\quad \alpha=\frac{\nu r}{16(1+2\mathcal K r)},\quad
A(s)=\alpha^{-1}\log(1+s/a),\quad
\kappa=\tanh(A(T+a)/2),
\]

the clock is

\[
\psi(\xi)=a\left[\left(\frac{1+\kappa\xi}{1-\kappa\xi}\right)^\alpha-1\right].
\]

The Möbius quotient has positive real part when \(|\kappa\xi|<1\), so its principal logarithm is holomorphic. For \(|\xi|\le1\), setting \(x+iy=\psi(\xi)\) gives

\[
x>-a,\quad x\le T+a,\quad
|y|\le\tan(\pi\alpha/2)(x+a)\le\tfrac14h'(0)(x+a).
\]

Convexity gives \(h(x)\ge h(0)+h'(0)x\) for \(x\ge0\), and \(h'(0)a\le h(0)\). The vertical height is therefore at most one quarter of the allowed height, and both horizontal edges have strict slack. The same proof at

\[
R_\psi=\frac{\tanh(A(T+2a)/2)}{\tanh(A(T+a)/2)}>1
\]

works with right edge \(T+2a\). Even a physical-time \(r/8\) neighborhood of this enlarged image remains in \(D\): the minimum vertical slack is at least \(3r/8-9r/64>0\). This verifies the required complex neighborhood, not only pointwise containment.

The inverse is \(\xi(t)=\tanh(A(t)/2)/\kappa\). For \(\delta=1-\xi(T)\), \(A_0=A(T)\), and \(\Delta=A(T+a)-A(T)\), direct algebra gives

\[
\delta=\frac{2e^{-A_0}(1-e^{-\Delta})}
 {(1+e^{-A_0})(1-e^{-A(T+a)})}
\ge e^{-A_0}\frac{\Delta}{1+\Delta}.
\]

Using \(\Delta\ge a/[\alpha(T+2a)]\) proves the stated bound on \(\log(1/\delta)\). Since \(r^{-1}=O_{\rm fixed}(\sqrt\ell)\), it is \(O_{\rm fixed}(\sqrt\ell\log(e+\ell))=o(\ell)\).

The positive-coefficient recurrence is correct. If \(\psi+a=\sum u_j\xi^j\), then

\[
u_0=a,\quad u_1=2a\alpha\kappa,\quad
u_{j+1}=\frac{2\alpha\kappa}{j+1}u_j
 +\frac{\kappa^2(j-1)}{j+1}u_{j-1}.
\]

Its nonnegative weights sum to at most one. The physical image of every unit-disk radial segment has length at most \(\psi(1)=T+a\). Approximating these coefficients has linear, rather than exponentially iterated, recurrence-error growth. The positive expression for \(\delta\) avoids cancellation between independently rounded numbers near one. Scalar precision, including inverse values, is covered by the displayed logarithmic gap bounds.

The uniform parameter tube in ROUNDING_CLOCK_JETS.md follows from this whole-domain event. Its complex base states have operator caps ten, residual RMS at most \(2Y\), training carrier maximum at most \(S\beta^{21L}\sqrt\ell\), and declared preactivation imaginary parts below \(3a_{\rm strip}/8\), where \(S=16Y/\lambda\). The real passive-preactivation envelope follows by integrating the exact response velocity against the finite residual activity; the short complex displacements supply the remaining margin. Thus its real-part envelope is \(O_{\rm fixed}(\sqrt\ell)\).

Applying the explicit forward/backward subtraction recurrences in cp:init:eq:complex-constants at every complex base state gives a parameter-ball radius \(b_n\) with inverse \(O_{\rm fixed}(\sqrt{n\ell})\), and a pairwise field Lipschitz constant \(L_n=O_{\rm fixed}(\sqrt\ell)\). Preactivations in those balls remain below \(7a_{\rm strip}/16\) in imaginary part. This uses algebraic transposes and complex norm inequalities, not positivity of a complex Gram matrix. All field/source replacement constants are polynomial in \(n\). The tube is therefore verified on the entire clock image.

## 3. Stable coefficient generation and its precision

In mobility coordinates

\[
\theta=(W^{(1)}/\sqrt n,W^{(2)},\ldots,W^{(L)},w/\sqrt n),
\qquad \dot\theta=F(\theta),
\]

the compiler computes coefficients of \(\Theta'=\psi'F(\Theta)\) at \(\Theta(0)=\theta(0)\). It obtains neither a positive-time trained state nor finite-difference estimates of high derivatives.

The paper's real-value Chebyshev approximation applies to the verified rectangle with its strict strip margin. To offset the complex Gronwall factor, scalar approximation accuracy has negative logarithm \(O_{\rm fixed}(\ell^{3/2})\). The ellipse-gap inverse is \(O_{\rm fixed}(\sqrt\ell)\), so degree \(D=O_{\rm fixed}(\ell^2)\) suffices for the polynomial field \(F^p\) and polynomial sources \(G^p\). Original activation derivatives need not be queried.

The forced-prefix argument resolves the main potential circularity. For a rounded prefix define its exact defects

\[
e_j=(j+1)\widehat\Theta_{j+1}
 -[\xi^j]\left\{\psi'(\xi)F^p\left(
 \sum_{i=0}^{j}\widehat\Theta_i\xi^i\right)\right\}.
\]

The analytic equation

\[
U'=\psi'F^p(U)+\sum_{j=0}^{k}e_j\xi^j,\qquad
U(0)=\widehat\Theta_0
\]

has exactly those coefficients through degree \(k+1\), by triangular coefficient comparison. For the prefixes actually used, \(0\le k<P\). Until a first tube exit, radial integration gives

\[
\|U-\theta\circ\psi\|
\le e^{L_n(T+a)}
 \left(\varepsilon_0+(T+a)\zeta_F+P\varepsilon_r\right).
\]

The allocated bounds make this less than \(3\varepsilon_\theta/8\), well within the tube. No exit occurs. The parameter-dependent radial Picard construction establishes one holomorphic solution on the disk, rather than unrelated raywise solutions. There is no division by \(\psi'\) in the forcing integral.

Take \(\rho=1-\delta/2\). Choosing

\[
P\asymp\delta^{-1}
 [\log((B_G+1)/\varepsilon_s)+\log(1/\delta)+1]
\]

controls the source tail at \(\xi(T)\), and gives \(P=n^{o(1)}\) and \(\rho^{-P}\le n^{C_{\rm fixed}}\). This is a deliberately selected order, not a claim for every larger order satisfying a one-sided tail inequality. Cauchy bounds for each forced-prefix solution then give polynomial bounds on every completed exact network intermediate in the truncated series ring. They do not assert that the standalone truncated parameter polynomial stays inside the tube.

Horner intermediates for a degree-\(D\) activation may be much larger. If completed series have coefficient one-norm at most \(R_0=n^{C_{\rm fixed}}(P+1)\rho^{-P}\), their logarithmic magnitude and error amplification are \(O(D\log(R_0+2))=O_{\rm fixed}(\ell^3)\). Applying this estimate layer by layer multiplies a fixed number of such factors. Treating the deep network as one polynomial of degree \(D^L\) would lose the claimed precision exponent; the submitted proof does not do that.

Taking primitive absolute errors below the recurrence-defect budget divided by this circuit amplification closes induction over all prefixes. Input rounding, clock coefficients, polynomial coefficients, dimension conversion, and final division by \(j+1\) are included. Both integer range and fractional accuracy fit \(O_{\rm fixed}(\ell^3)\) bits. Source output, polynomial evaluation, and inverse-node errors have smaller budgets. Thus polynomially small Euclidean source-node error is established at that working precision.

## 4. The node-to-assembly interface

The supplier's degree \(P\) is temporary; it is not the number of retained source generators. The retained source family consists of values at the original \(K+1\) real Chebyshev nodes on each adaptive panel. Write \(N_s=J(K+1)\). The original interpolation operator satisfies

\[
\|I_K\|\le2K+1
\]

in coordinate or Euclidean norm. This is the polynomial coefficient-mass condition allowed by Section 1 of STABLE_ASSEMBLY.md, despite its opening illustration using monomials with mass at most two. No monomial conversion or factor exponential in \(K\) is required.

For an explicit interface allocation, let \(e=\eta_0/[128(K+1)]\). Allocate supplier and dyadic-rounding error so final base-node errors are at most \(e/2\); choose initialized-map error so its contribution to each image is at most \(4e\). Operator cap eight gives paired image-node error at most \(8(e/2)+4e=8e\). The interpolated image perturbation is at most

\[
(2K+1)8e\le\eta_0/8.
\]

The prescribed \(K\) makes the analytic interpolation tail at most \(\eta_0/16\), leaving a strict source-error margin. The base family has a smaller bound. Exact pairing is with the rational contracted initialized map; its error from the original map is subsequently included in the transfer estimate. Approximate initialized training features, their paired images, the constant, and the initial first-layer panel vectors add only the stated generators.

Thus the per-layer rank allowance is

\[
R=2m+M+1+2(2m+p)N_s,
\]

and the supplier/assembly interface does not assume that computed nodes preserve the rank of the original source matrix.

## 5. Rational selection and finite retained coefficients

After quantization, each layer's generator matrix has a common denominator and integer numerators with \(O_{\rm fixed}(\ell)\) bits. Only a fixed number of initialized-map denominators enter a layer. Determine the rank of this rational matrix, not of the unrounded sources. Clearing denominators reduces the small-Gram calculations to integer matrices whose minors have \(O(R[b+\log(R+1)])\) bits when entries have \(b\) bits. Fraction-free elimination and determinant-based inverse formulas justify the arithmetic bound without a singular-value lower bound.

For the conceptual isotropic rows \(v_i=H^{-1/2}A_{i,:}^{\top}/\sqrt n\), the slackened selector is valid. Its potential bounds \(1/4\) and \(1/8\), with lower/upper shifts one and two, yield

\[
\sum_i L(v_i)\ge3/4,\qquad \sum_i U(v_i)\le5/8.
\]

Some row therefore has \(L-U\ge1/(8n)\). During the \(16r\) steps, barrier width is at most \(28r\). Potential decrements are at least \(1/(420r)\) and \(1/(784r)\); shifted spectral gaps are at least ten and three. These give the asserted \(U,L\le100r\), the selected-row norm lower bound, and interval length

\[
1/U-1/L\ge1/(80000nr^2).
\]

A fixed dyadic weight mesh half that size suffices. Each weight lies between \(1/(100r)\) and \(21120nr^2\). Rational substitutions for the potentials use \(uH-S\) and \(S-lH\), so the conceptual square root is never computed. The fixed dyadic mesh prevents denominator multiplication across updates. Temporary rational precision is \(O(R\ell)\).

After division of weights by \(12r\), the selected Gram lies between \(H\) and \((10/3)H\). The submitted formulas for \(M\) and \(M^{-1}\) multiply to the identity and give \(P^{\top}MP=H\). They also imply

\[
\tfrac3{10}D\preceq M\preceq D,\qquad
\lambda_{\min}(M)\ge\frac1{4000nr^2},\qquad
\lambda_{\max}(M)\le10/3.
\]

The last upper bound uses the included constant source and total diagonal mass. Thus the final metric is polynomially conditioned even when \(H\) is poorly conditioned. Compression of the contracted initialized maps has metric operator norm at most eight and reproduces the rational paired images.

Rounding a contraction of \(M\) gives

\[
(1-\sigma)M\preceq\widehat M\preceq M,\qquad
D/4\preceq\widehat M\preceq D.
\]

The coordinate-gate norm remains at most twice the coordinate supremum. Rounding a contracted mixer preserves cap eight and gives forward-action error at most \(40\sigma\). Assembly equation (22) proves the reverse-action bound \(100\sigma\), including the changed metric adjoint; reusing an ordinary transpose would not suffice.

Metric conditioning converts these operator tolerances to entrywise tolerances with polynomial inverse size. Final metric, mixer, and table entries also have polynomial magnitude. With \(\sigma\) the prescribed activation/depth multiple of \(\eta\), every newly compiled fixed entry needs \(O_{\rm fixed}(\ell)\) bits. A retained metric's inverse is defined by an exact mathematical linear solve at runtime. Its exact rational inverse need not itself have \(O(\ell)\)-bit entries, and an indefinitely reused floating-point inverse cache is not certified.

## 6. The finite-panel first layer and all-time transfer

The first-layer table does not require initial columns to preserve exact linear relations among inputs. For normalized input \(v_i=x_i/\sqrt d\), it evolves by

\[
\dot Z_{C,:,i}^{(1)}=\frac2m\sum_a
c_{C,a}\delta_{C,a}^{(1)}v_a^{\top}v_i.
\]

Define only for proof an increment \(U_C^{(1)}(0)=0\) with derivative \((2/m)\sum_a c_{C,a}\delta_{C,a}^{(1)}v_a^{\top}\). Then

\[
Z_{C,:,i}^{(1)}(t)=Z_{C,:,i}^{(1)}(0)+U_C^{(1)}(t)v_i.
\]

The norm \(\operatorname{tr}(U^{\top}\widehat M_1U)\) gives exactly the first-layer kernel term, including all cross-sample input pairings. It preserves the selected energy identity. Unit input norms bound every column displacement by this parameter-increment norm. The \(q_1d\) proof matrix need not be retained; no input-rank decision or singular gap is introduced. Initial/current tables cost \(O(RM)\le O(R^2)\).

The perturbations fit the original strict transfer margins. Source restrictions obey the original norm and pair-defect bounds after replacing their error by \(\eta_0\) and adding the explicit metric perturbation. Assembly equations (23)--(26) put these terms inside the original \(P_h\eta\), \(SP_\delta\eta\), and \(18\eta\) action allowances. The initial first-table error is separately made at most \(\eta/100\).

The normalized initial training feature map satisfies

\[
\sigma_{\min}(V_C(0))
\ge\sqrt{1-\sigma}\sqrt{\lambda/2}-(F+3)\eta.
\]

Since \(\eta\le Y\), \(F\le\beta^{6L}\), and \(Y/\lambda\le\beta^{-30L}\), the initial loss is at most \(\sqrt\lambda/16\). Feature movement is below \(\sqrt\lambda/8\), and \(1/\sqrt2-1/16-1/8>1/2\). The original Gram stop \(Q_C\succeq\lambda I/4\) remains strict. The energy identity gives global fitting, finite parameter path length, and fitted limits, with the same residual decay and tails.

The reference first-layer increment starts at zero over the final rounded initial table; reference hidden mixers start at the final rounded mixers. Reference feature/response symbols continue to mean restrictions of the original dense fields. This places the fixed first-table discrepancy in the already allowed inhomogeneous forward error, while all comparison error variables start at zero. No uncontrolled initial parameter error is inserted into a generic final Gronwall bound.

The cancellation is unchanged. For \(T_C=V_CQ_C^{-1}\), \(e=(c_C-c_n)/\sqrt m\), \(p=T_Ce\), and \(\zeta=w_C-w_R+p\), the \(2V_Ce\) term cancels because \(T_CQ_C=V_C\). The dissipative contribution to the derivative of \(\|p\|^2/2\) remains \(-2\|e\|^2\). The original source-energy upper bound survives because \(\widehat M\preceq M\). All other finite-horizon proof inputs are the verified gate, operator, Gram, and source-action bounds. The same integrable comparison coefficient and its label factor therefore apply, giving finite-time error at most \(\mathcal A_n\eta\). The fitting tail adds \(\mathcal D e^{-\lambda T/4}\). The original tolerance and tail gate allocate \(Y/(2n)\) to each term.

This proves the all-time comparison, including the endpoint, against the original dense realization and original labels. It is not an invocation of the exact-initialization transfer statement with changed hypotheses left unchecked.

## 7. Count, width/confidence, and total resources

The original capped-domain panel bound and real-node degree give

\[
J\le1+\beta^{400L}[(Y/\lambda)^2\sqrt\ell+
\lambda^{-1}\log(e+\ell)],\qquad K+1=O_{\beta,L}(\ell)
\]

on the original Taylor accuracy/count gates. Tightening \(\eta\) by an activation/depth factor adds only an activation/depth term to \(K\); it can be absorbed into the retained constant without changing a parameter power or adding a statistical width condition. Squaring \(R\), retaining the \((Y/\lambda)^2\) factor before squaring, gives the accepted retained bound in Section 1. Enlarging selector support from nine to sixteen changes only numerical constants. Data storage remains \(O(Md)\).

Compilation is deterministic on the original source event. Tolerances may be made smaller at every permitted width. There is neither an extra failure event nor an accuracy-driven statistical width gate. The existing independent-dense discrepancy conclusion is inherited on the paper's original source/lower-bound events. No new timewise ratio, endpoint lower bound, or undeclared-input guarantee follows.

Recomputing each degree-\(k\) circuit with schoolbook convolutions justifies source work

\[
O\!\left(L(n^2+nd)(2m+p)(P+1)^3+
Ln(2m+p)D(P+1)^3\right),
\]

plus the separately displayed polynomial preparation, node evaluation, and initialized-image terms. Storing parameter coefficients costs \(O(N_\theta(P+1))\) words, where \(N_\theta=(L-1)n^2+n(d+1)\); the remaining source and Horner scratch is covered by STABLE_RESULT equation (13). The proof does not quietly claim \(O(n^2)\) peak memory.

Assembly adds \(O(L[n^2R+nR^3+R^4]+ndM+dM^2)\) arithmetic operations. Dense generators and initialized-image products can stay at \(O(\ell)\) bits per entry; the \(O(R\ell)\)-bit quantities are small rational matrices and streamed selector row computations. No array of \(nR\) high-bit inverse products has to be retained. This verifies the claimed assembly scratch allowance.

At fixed problem parameters,

\[
N_s,R=O(\ell^{3/2}),\qquad D=O(\ell^2),\qquad
P=\exp(O(\sqrt\ell\log(e+\ell)))=n^{o(1)}.
\]

Source words require \(O(\ell^3)\) bits, assembly temporaries \(O(R\ell)=O(\ell^{5/2})\) bits, and elementary integer arithmetic adds only polynomial factors in \(\ell\). Scalar logarithms, exponentials, and bounded trigonometric preparation can be evaluated by convergent series and range reduction within polynomial work in their guarded precision; no uncharged exact scalar-function oracle is needed. Hence combined bit work and peak setup scratch are \(n^{2+o(1)}\), apart from separately charged input/evaluator resources. They are eventually below \(n^3\); finitely many remaining permitted widths can be absorbed into a fixed-parameter constant. This is not a polynomial-in-all-problem-parameters cost assertion.

After compilation, dense matrices, coefficient histories, nodes, rational source Grams, generators, and selector scratch are discarded. Final finite-bit arrays, original data primitives, and autonomous real-valued runtime state suffice.

## 8. Presentation qualifications and verdict scope

No requested mathematical repair blocks this verdict. The following distinctions should remain explicit in a publication version:

- Real-node interpolation, with coefficient mass \(2K+1\), is the bridge to assembly. The mass-two monomial illustration must not be silently applied to node generators.
- The forced-prefix lemma is used for \(0\le k<P\), and \(P\) is chosen at the displayed sufficient order. An arbitrarily oversized \(P\) is not covered by the same polynomial coefficient bound.
- The headline peak-storage bound, as well as the work bound, excludes separately charged supplied-data and nonprimitive evaluator descriptions and scratch. Component notes and the paper convention already provide this distinction; placing it beside both resource rows would prevent an overbroad reading.

Original inputs and labels remain supplied primitives. Their exact pairings can be evaluated from those primitives; an arbitrary real input Gram is not thereby a newly compiled \(O(\ell)\)-bit table. Exact inverse solves and original activation evaluations during the autonomous flow belong to its real-coordinate convention. The accepted result concerns stable finite-bit preparation of that mathematical flow, not indefinitely many rounded runtime steps, float64 feasibility, or practical setup cost at moderate widths.

Subject to these conventions, the combined theorem follows from the audited construction and the assigned original source/fitting results. No input/source singular-value assumption, positive-time dense training step, new confidence loss, or change to all-time finite-panel accuracy or the retained logarithmic power is required.

## 9. Delta check of the standalone clarifications

After recording the original verdict above, I checked the following revised snapshots:

| Input | SHA-256 |
| --- | --- |
| STABLE_RESULT.md | e77d00ff44c308feeb847e816379ec7359f0640dd92a89ce1e3207e93cfd8572 |
| CLOCK_CONSTRUCTION.md | d2aa711e7d3d6ff15f24d65f2a1770e8a943b16279dd59011271a94651829e52 |
| ROUNDING_CLOCK_JETS.md | b91bf9dcca8b6370a98e0325ec5398c514eb52484f03b012efc38490a9fe5f99 |
| STABLE_ASSEMBLY.md | 657bbb3c4319ab6792cd9dce9e400f9e332b53dfb63bbffe411dd4e890fc96cd |

The verdict remains PASS. Separately charging evaluator time and peak scratch makes the computational contract explicit. Restricting the prefix index to \(0\le k<P\) states the range used in the proof. The added finite-bit scalar preparation is justified by range reduction and convergent scalar series. The assembly paragraph supplies exactly the checked real-node bridge: generation and rounding each use one quarter of the base budget, their propagated error consumes four image budgets, and map approximation consumes the remaining four; multiplication by \(2K+1\) stays within \(\eta_0/8\).

The final revision chooses a sufficient degree of the displayed upper order and explicitly rounds a rational upper enclosure of the conservative formula. An enclosure of width below one changes the degree by at most two, preserving both the tail bound and \(P\log(1/\rho)=O_{\rm fixed}(\ell)\). Its required absolute accuracy introduces only an additional \(O(\log(P+1))\) accuracy allowance, already covered by the working precision. No equality decision for arbitrary accuracy-oracle real numbers is needed. I checked this final refinement and its hashes above; it removes the remaining presentation suggestion without changing the mechanism, scope, or PASS verdict.
