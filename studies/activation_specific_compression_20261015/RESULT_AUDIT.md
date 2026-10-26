# Assembly and scope audit of the unconditional result

Verdict: **PASS for assembly, normalization, probability, storage and scope**.
No correction to RESULT.md is required by this audit.

This is a bounded synthesis check, not a replacement for the separately
assigned fresh mathematical review of the raw fitting extension. The auditor
authored INDEPENDENT_RUN_COMPARISON.md and the conditional Legendre note, and
previously audited the dense fitting proof. This exposure is disclosed; the
present check is not an isolated promotion review.

## Frozen inputs and read coverage

I read the complete current [RESULT.md](RESULT.md), SHA256

f50d7750466250796d506c6b3434e7cb5a50a72352ff95254b31ee21033b8c37

and the complete [RAW_TAYLOR_FITTING.md](RAW_TAYLOR_FITTING.md), SHA256

8fa46467346af4dada1109b5a539a84a5fc9be2c30eaf9ddef123a1690534b7b.

Previously read same-study dependencies used in this check are:

* SUPERFLAT_DYNAMICS.md:
  759321f00c195dadd883a0d4144ba3c8e9d4865d48b9e843f4d4accd2ba083ad.
* TRANSFORMED_COORDINATES.md:
  1ca7d99c7af8682ad399b267113fdecef9ab1f4baa83a0e5472c66d10ae3c0d6.
* TAYLOR_EXTENSION.md:
  1d430b0eec5587a672f0206bfb25bffde3af4e3785884f3a6a1d840e1728b5e4.
* INDEPENDENT_RUN_COMPARISON.md:
  576539294f2b56e887ad8a340ed0f0ec9e20e928b47596d1c0412899c2053ad2.

The original paper model setup and maintained notation contract were already
read. The rigorous-proof and canonical-notation skills, neural-network
reference and shared research workflow remain in force. No other study,
experiment, archived material, or external scientific claim was used.

## The dense model and input normalization agree

RESULT.md writes unit inputs $x$. The paper writes inputs $x_{\rm paper}$
of norm $\sqrt d$ and uses $v=x_{\rm paper}/\sqrt d$ in the first
preactivation. The exact correspondence is

\[
 x_{\rm paper}=\sqrt d\,x,\qquad v=x.
\]

Thus both first preactivations are the same matrix applied to the same unit
vector. The first matrix still has independent $N(0,1)$ entries, the middle
matrix independent $N(0,1/n)$ entries, and the stored readout is exactly zero.
The loss is the same mean squared loss and the block mobilities are
$(n,1,n)$. No factor of $d$, $n$, two, or $m$ changes under this renaming.

For an orthonormal training list, the active first coordinates are
$a_a=A x_a$. Their independent Gaussian initialization follows from
rotational invariance. Their exact velocity is
$\dot a_a=-(2/m)r_a\delta_a^{(1)}$; the orthogonal complement stays fixed.
This matches both the dense fitting proof and the transformed-coordinate
calculation.

The normalized constant in RESULT.md's first activation is exactly the one
used by SUPERFLAT_DYNAMICS.md. The second activation is also identical.
Neither activation, either dense hidden block, nor the dense physical
training clock changes in the combined theorem.

## The dense hypotheses are discharged without circularity

The dense proof supplies, on one event of probability $1-Ce^{-cn}$:
global existence, operator and readout-RMS caps, finite residual activity,
exponential fitting, finite parameter travel, and a uniform positive
**full** training-kernel gap. Its proof precedes and does not invoke the
compression construction.

These are precisely the hypotheses used by the finite-horizon transformed
comparison and the new raw tail argument. In particular the raw fitting
argument uses the full kernel gap proved by the dense theorem; it does not
infer that gap merely from residual decay, and it does not substitute an
unproved all-time top-feature Gram gap.

The first-activation transformation is exact on the training inputs:
$p_a=F(a_a)-F(a_a(0))$ and $F'=1/\phi_1'$ give
$\dot p_a=-(2/m)r_aW^\top\delta_a$. Recovering
$a_a=F^{-1}(F(a_a(0))+p_a)$ recovers the original dense equation.
The transformed holomorphy replaces a failed hypothesis of the original
paper; RESULT.md correctly does not claim that the original first activation
has a bounded derivative on a fixed strip.

## The raw reduced architecture and optimizer are represented accurately

The input-span formula in RAW_TAYLOR_FITTING.md has a reconstructed first
matrix

\[
 C_0+\sum_a
 (A_{C,a}^{\rm train}-C_0\widehat v_a)\widehat v_a^\top.
\]

It acts linearly on the input before applying the original $\phi_1$.
The next operation is a middle matrix followed by the original $\phi_2$.
The metric readout $\langle w_C,H_C\rangle_{M_2}$ is an ordinary linear
readout with coefficient vector $M_2w_C$. Thus the raw observation has the
claimed two-hidden-layer activation form. The input-span basis and its
initial selected matrix are included in storage.

The raw residual in every parameter equation is this network's own output
minus its label. Its three parameter equations are unchanged for every
physical time. There is no auxiliary prediction state, stopping clock,
freezing switch, label relaxation, or additional linear skip in this
construction. The earlier terminal-output constructions are not silently
used in the final theorem.

The reduced optimizer is a prescribed selected-metric optimizer. RESULT.md
explicitly declines to identify it with canonical gradient flow at the
smaller widths. This is the correct distinction: the dense reference remains
canonical, while autonomy and approximation are the claims for the reduced
system.

The raw kernel identity uses the actual output derivative. In the
orthogonal two-hidden-layer setting its mixer term is symmetric because
the two coordinate diagonal gates commute, and its first-coordinate
contribution is diagonal. Positivity does not follow from this symmetry or
from positive source metrics. RESULT.md correctly invokes the added tangent
sources and the estimate
$\|K_C-K_n\|_{\rm op}\le C\sqrt n(e+\eta)$ to obtain positivity.

The tail argument compares future selected states to the single proof
reference at time $T$. That reference does not become a time-dependent
runtime input. Its $c n^{-1/2}$ neighborhood, exponential residual decay,
and integrated speed bound close a continuation argument for the same
autonomous ODE.

## Source counts and arbitrary inverse polynomial accuracy

The added fields include $m^2$ two-sample gate products and $O(m)$ further
tangent fields and paired initialized images. Their bounded complex RMS
norms give coordinate bounds $C\sqrt n$ on the already established source
time disks. Enlarging the source family therefore changes the source
cardinality, not the powers of width in the radius or degree.

The resulting source ranks are

\[
 R=O((m^2+m)n^{3/4}\log(en))
\]

for training observations, and

\[
 R=O((m^2+m+p)n^{3/4}[\log(en)]^{5/2})
\]

with passive observations. Metrics, their factorizations, mixers and retained
initial copies cost $O(R^2)$. Training/query states and work arrays cost
$O((m+p)R)$, and the input basis/data cost $O((m+p)d)$.
The new tangent curves are setup/proof objects, not retained moving states.

For $m\ge1$, $(m^2+m)^2\le4m^4$. Thus RESULT.md's
$C m^4n^{3/2}\log^2(en)$ training count is a valid enlargement of the
raw note's displayed count. Its passive count matches that note.
The earlier fallback's smaller explicit $m^2$ factor is not imported.
For a fixed problem these are both $o(n^2)$, counting fixed and moving
coordinates together.

For a requested fixed accuracy exponent $b$, take the finite-horizon error
and residual at $T$ to be $n^{-D}$ with fixed $D>\max\{b+1,1/2\}$,
increasing constants if needed. The selected tail remains within its
$n^{-1/2}$ neighborhood and costs $Cn^{-D}$. The dense tail costs the
same order. Eventual absorption of fixed constants then gives $n^{-b}$.
The required source precision still obeys

\[
 \log(1/\eta)=O(n^{1/4}+\log(en)),
\]

so this accuracy change does not alter the displayed source or storage
powers. All constants may depend on the fixed accuracy exponent and labels,
as stated. For fixed positive $Y$, the choice $b=8$ eventually gives
$n^{-8}\le Y/n$.

## Probability and independent-run comparison

The dense fitting, parameter caps and full kernel gap all hold on the same
exponentially probable event. Transformed analyticity, finite source
compilation, source enlargement, metric selection and the raw tail proof
are deterministic on that event. They introduce no additional failure
probability or order-dependent probability union.

For passive inputs, the initial maximum threshold
$\sqrt{6\log(en)}$ over $(m+p)n$ scalar Gaussian preactivations has failure
at most

\[
 2(m+p)n\,e^{-3\log(en)}=O(n^{-2}).
\]

Independence between different passive inputs is unnecessary. Hence
RESULT.md's probabilities $1-Ce^{-cn}$ and
$1-Ce^{-cn}-Cn^{-2}$ are consistent with the component proofs.

INDEPENDENT_RUN_COMPARISON.md separates two dense runs, independently of
which approximation supplies the numerator. For fixed $y\ne0$, its initial
projected slope is

\[
 y^\top\dot f_n(0)=\frac2{mn}\sum_i
       (y^\top\phi_2(Z_i(0)))^2 .
\]

The conditional density and two-row convolution argument gives a slope
difference greater than $n^{-2}$ except with probability $O(n^{-1})$.
The normalized scalar output, rather than individual source coordinates,
is uniformly bounded on its $c/\sqrt n$ complex disk. Thus the second
derivative is $O(n)$ and the deterministic time $n^{-4}$ yields

\[
 \|f_n-\widetilde f_n\|_{\mathcal X}
 \ge \frac{n^{-6}}{2\|y\|_1}.
\]

The small-ball proof conditions on first-layer initialization and the
independent run, not on the later fitting event; fitting failures are added
afterward. Replacing the former fallback numerator by the raw model's
$n^{-8}$ error is therefore valid and gives a ratio at most
$2\|y\|_1n^{-2}$ with probability $1-O(n^{-1})$.
The source enlargement's larger sample-count factor changes none of this
denominator argument.

RESULT.md correctly states only probability tending to one for the relative
criterion; it does not incorrectly attach the numerator's exponential
probability to the independent-run lower bound. It also excludes $y=0$
from the ratio. At $y=0$ both initialized raw and dense predictors are
stationary zero, so the absolute claim is exact.

## Boundaries retained in the synthesis

The final statement is limited to fixed orthogonal training inputs, arbitrary
fixed labels, and a fixed declared panel. Passive inputs may have arbitrary
angles. Fitted limits are taken at each finite width before the width
asymptotics. No whole-sphere accuracy, correlated-training-data extension,
original cubic-logarithmic storage, efficient initialization, finite-bit
complexity, or independent macroscopic feature-motion certificate is claimed.

The compiler's inputs remain initialization and fixed problem data; source
curves used in the proof are not supplied as future observations. The
retained storage explicitly excludes discarded setup arrays and includes
the initialized reduced arrays and metric data. These qualifications are
consistent across the combined theorem.

No assembly-level correctness issue remains at the recorded hashes.
The separate fresh raw-proof review remains the authority for that
component's mathematical audit, and this note does not constitute promotion
approval or a fresh review of every imported paper dependency.
