# Audit of the every-width open fitting-escape basin

**Verdict:** the complete nonlinear trapping proof in
`ALL_WIDTH_FITTING_ESCAPE_ATTEMPT.md` is correct for each fixed finite
width. I found no required mathematical correction. The estimates are
uniform on the stated region after its constants are chosen in the
declared order. They prove an open basin reached from zero readout;
the result is not based only on linearized stability or exact symmetry.

The resulting Gaussian basin has positive probability at each fixed
width. Its probability need not remain bounded below as width grows.
Thus the proof disproves every finite-width all-time expected-moment
bound, including a bound restricted to sufficiently large widths. It
does not decide large-width asymptotic tightness or positive terminal
loss: all trajectories in the constructed basin fit the labels.

## Scope, provenance, and versions

The full audited candidate has SHA256
`7db36b675bb8626d6557fae3831f5cfb7ec242fc78f4731b145700e7fb12c103`.
Its complete frozen scalar dependency, `ALL_TIME_MOMENT_OBSTRUCTION.md`,
has SHA256
`e55f0ac07116a078d689bf7c671f074ae1640db663295b40ae37d8df6fab6c8d`.
Both hashes were checked after the mathematical audit and before writing
this report. The candidate was read in full without truncation. The
scalar dependency had previously been read and audited in full at the
same unchanged hash. The investigation, rigorous-proof, and
canonical-notation instructions and their applicable references had
already been read and were reused.

The scientific inputs to this check were the candidate, its frozen
scalar dependency, and the supervisor's assignment and updates about
the proposed estimates. No other study, experiment, external scientific
source, or Git operation was used. This is a same-study adversarial
check, not an isolated promotion review: the checker authored a separate
earlier escape attempt and audited the scalar dependency, and the
supervisor reported its own assessment during the check. That assessment
was not used as evidence for any mathematical step below.

The checks were analytical substitutions, differentiation, error-scale
comparisons, and boundary arguments. File operations used `test`, `cat`,
and `sha256sum`; no numerical or symbolic experiment supplied a proof
step. The following records the nontrivial calculations and the attacks
on the claimed invariant region.

## Exact flow and the finite-size correction

The candidate keeps the canonical equations for
\(f=H^\top w/n\), loss \(\|f-y\|^2/3\), orthogonal samples,
and mobilities \((n,1,n)\). Direct differentiation gives its tangent
matrix (7), including the diagonal first-layer contribution for
orthogonal inputs. Consequently its two tracking identities

\[
 \dot\alpha=-\kappa K_{11}(\alpha-Q),\qquad
 (\alpha-Q)^{\boldsymbol\cdot}
       =-\kappa K_{11}(\alpha-Q)-\dot Q
\]

are exact. The denominator is bounded below later in the proof, so no
division at a singular state is used.

The coordinates satisfy two essential exact cancellations:
\(\langle c\rangle=\langle\beta\rangle=0\). With
\(w_i=R+c_i\), \(b_i=b+\beta_i\), and
\(\delta=\max_i|\beta_i|\), they give

\[
 \langle w_i h(b_i)\rangle
   =Rh+h'\langle c\beta\rangle+O(Rh\delta^2),
\]

and

\[
 \langle w_i^2\beta_i\rangle
 =2R\langle c\beta\rangle+\langle c^2\beta\rangle
 =O(R\delta).
\]

Since \(h\asymp R^{-1}\), these errors have the candidate's
scale \(\delta/R+\delta^2\), not the larger scale \(\delta\).
These mean-zero cancellations are actually used in (15).

The common second moment
\(V=\langle w_i^2\rangle=R^2+\langle c_i^2\rangle\) is retained
in both kernel entries. At zero first-layer deviation, their principal
parts are

\[
 K_{11}=h^2(1+d^2V),\qquad
 K_{12}=K_{13}=hj(1+deV).
\]

Thus the ratio
\(T=(1+deV)/(1+d^2V)\) includes the readout block as well as the
middle block. The exact algebra is

\[
 T-1=\frac{d(e-d)V}{1+d^2V},\qquad
 e-dT=\frac{e-d}{1+d^2V}>0.
\]

This second expression is of order \(R^{-2}\). Replacing \(T\)
by its limit \(e/d\) would erase the positive middle motion.
The candidate keeps this term throughout, including in the two-sided
tracking region \(|\psi|\le\varepsilon q^2/R^2\).

## Uniformity of the Taylor estimates

All constants are allowed to depend on fixed \(n\), then fixed
\(B_\beta\). This dependence is consistent with the theorem.
The coarse condition \(Rh(b)\in[1/2,2]\), with \(b\ge6\),
forces \(b\to\infty\) uniformly as \(R\to\infty\) and gives
\(b\sim\log R\). In particular, after increasing \(R_0\), all
actual preactivations lie on a common positive ray where the normalized
derivatives of \(h\) and \(j\) are bounded. Fixed powers of \(b\)
can be absorbed into positive powers of \(R\).

The extrema of \(g\) give feature errors of order \(E^2\), rather
than \(E\). The decomposition of \(W\), with bounded entries of
\(C\), gives
\(Z_{i1}=b_i+O(bE^2)\) and
\(Z_{ia}=3b_i+O(bE^2)\) for \(a=2,3\).
Positivity of every \(W_{ij}\) follows for large \(R_0\) from
\(b\ge4n\), \(|C_{ij}|\le1\), and \(\delta\to0\).
These bounds justify the Taylor expansions even when the deviations
are not zero.

The first-layer kernel contribution to \(K_{11}\) is
\(O(b^2E^2)\): its factor \(g'(A_{j1})\) is \(O(E)\), while
the corresponding backward sum is \(O(b)\). Its off-diagonal
contributions vanish exactly. This accounts for every parameter block
in (15), with

\[
 \xi=\delta/R+\delta^2+b^2E^2
 =O(B_\beta R^{-4}+B_\beta^2R^{-6}+b^2R^{-16})
 =o(R^{-2}).
\]

Because \(K_{11}\asymp1\), dividing the kernel expansions is
legitimate and gives
\(\alpha=2Rhq^2T+\psi+O(q^2\xi)\).
This establishes \(\alpha\asymp q^2\), positive predictions
\(f_2,f_3\asymp q\), and \(Rh=1+O(q^2+\xi)\).
The latter relation excludes both coarse \(Rh\) boundaries
algebraically. It is not an assumption of future fitting.

## Mean motion and middle-row contraction

The exact row-sum equation is (18). Averaging it and the head equation
gives the principal expressions

\[
 \dot R=\kappa(\alpha h-2Rj^2)+O(q^2\xi/R),
 \qquad
 \dot b=\kappa(-d\alpha Rh+2eR^2j^2)+O(q^2\xi).
\]

Substituting the tracking relation reproduces (19). Since
\(Rh\to1\), \(d\to1\), \(e\to3\), and \(V/R^2\to1\),
the principal positive terms are respectively
\(4\kappa q^2/R\) and \(4\kappa q^2/R^2\).
The second tracking perturbation has magnitude at most
\((\kappa+o(1))\varepsilon q^2/R^2\), and the Taylor error is
\(o(q^2/R^2)\). Thus both lower and upper bounds in (21) follow.
In particular the proof has the upper bound on \(\dot b\) needed
for its thin row-sum region; a one-sided tracking inequality would not
have supplied it.

For the middle-row difference calculation, the function

\[
 F(x)=\alpha h'(x)-(f_2+f_3)j'(x)
\]

uses the current shared outputs as constants while differentiating in
\(x\). This is an ordinary pointwise expansion of the current vector
field. Its value is

\[
 F(b)=2Rh^2q^2(e-dT)-dh\psi+O(q^2\xi/R)
       =O(q^2/R^3).
\]

Its first derivative has a strict sign:
\(F'(x)/(q^2/R)\to6-18=-12\), uniformly for
\(|x-b|\le\delta\). This uses \(h''/h\to1\),
\(j''/j\to9\), \(\alpha/q^2\to6\), and
\((f_2+f_3)/q\to2\). Its second derivative is
\(O(q^2/R)\). Expanding \(w_iF(b_i)\) and subtracting the mean
then gives exactly the terms in (26), including
\(F'(b)(c_i\beta_i-\langle c\beta\rangle)\).

At either row-sum boundary the restoring term has order
\(B_\beta q^2/R^3\). The forcing from \(c_iF(b)\) has order
\(q^2/R^3\), with a leading constant independent of \(B_\beta\).
This justifies choosing \(B_\beta\) first and then increasing
\(R_0\) to absorb its appearances in the smaller errors. The
moving-boundary speed is only \(O(B_\beta q^2/R^5)\).
Both signs of the boundary have a strict inward margin.

## The remaining moving boundaries

A fixed cap on \(|c_i|\) would not generally have an inward vector
field at every boundary point. The candidate does not make that claim.
It uses an initial margin and an integrable drift estimate. With
\(G'=F\), subtracting the mean head equation gives

\[
 |\dot c_i|\le C\left(q^2R^{-3}\delta
                    +(q^2/R)\delta^2+q^2bE^2/R\right).
\]

Dividing by the positive \(\dot R\asymp q^2/R\) makes its total
variation bounded by a constant times
\(\int_{R_{\rm in}}^\infty(R^{-5}+bR^{-16})\,dR\).
The exact row-centered equation similarly gives
\(|\dot C_{ij}|\le Cq^2E^2\), with total variation controlled by
\(\int_{R_{\rm in}}^\infty R^{-15}\,dR\).
The initial \(1/4\) margins therefore keep both coordinates below
\(1/2\), inside the radius-one region. No sign assertion is missing
from this part of the first-exit argument.

The first-layer contraction also uses the exact nonlinear equations.
Entrywise positivity of \(W\), positive readouts, and negative tail
derivatives prevent cancellation in the backward sums. Their sizes
are \(\asymp b\) for the first sample and \(\asymp bq\) for
the other two. The signs of \(g'\) at its designated extrema give

\[
 \dot\eta_{j1}=-\kappa\alpha|B_{j1}|\sin\eta_{j1},
 \qquad
 \dot\eta_{ja}=-\kappa f_a|B_{ja}|\sin\eta_{ja}
 \quad(a=2,3).
\]

Thus \(D^+E\le-cbq^2E\). This applies to the maximum over all
coordinates using the upper right Dini derivative. The moving cap
\(R^{-8}\) has relative speed \(8\dot R/R=O(q^2/R^2)\),
which is strictly smaller than the contraction rate. That cap cannot
be crossed.

## Differentiating the exact tracking quotient

This is a necessary check because differentiating a bare \(O\)-term
would not suffice. The candidate instead differentiates the actual
forward pass and kernel blocks, using the vector-field estimates
already proved inside the bootstrap interval.

From the cancelled row-sum motion and the exact centered equation,
\(\dot b_i=O(q^2/R^2)\) and
\(\dot C_{ij}=O(q^2E^2)\). First-layer contraction gives
\(\dot U_{ja}=O(bq^2E^2)\). These imply

\[
 \dot Z_{ia}=O(q^2/R^2+b^2q^2E^2)=O(q^2/R^2).
\]

The readout and feature parts of \(\dot f_a\), for \(a=2,3\),
are respectively \(O((q^2/R)(q/R))\) and
\(O(R(q/R)(q^2/R^2))\). Both equal \(O(q^3/R^2)\).

Differentiating the readout and middle kernel blocks gives the scales
in (37). The potentially delicate remaining diagonal block also fits.
Writing \(B_{j1}=\sum_iW_{ij}w_i h'(Z_{i1})\), its three
differentiated factors give
\(\dot B_{j1}=O(bq^2/R^2)\). The estimate on \(\dot W\)
here uses \(\dot W_{ij}=\dot b_i/n+\dot C_{ij}\); using the
uncancelled row-sum bound would be insufficiently sharp. Therefore

\[
 \frac d{dt}\frac1n\sum_j[g'(A_{j1})B_{j1}]^2
 =O(b^3q^2E^2)+O(b^2q^2E^2/R^2)
 =O(q^2/R^2).
\]

The off-diagonal first-layer terms are identically zero. Combining all
blocks yields \(\dot K_{11}=O(q^2/R^2)\) and
\(\dot K_{1a}=O(q^3/R^2)\). With \(K_{1a}=O(q)\),
\(f_a=O(q)\), and \(K_{11}\asymp1\), the quotient rule gives
\(|\dot Q|\le Cq^4/R^2\), as stated.

The exact equation for \(\psi\) now has a restoring term of order
\(\varepsilon q^2/R^2\) on both boundaries. The quotient source
has relative size \(O(q^2/\varepsilon)\). The cap's derivative
has size \(O(q^4/R^4)\), because
\(q'(b)/q(b)=d-e\) and \(\dot b=O(q^2/R^2)\).
Both are smaller than the restoring term after increasing \(R_0\).
The two-sided tracking condition closes without a circular estimate:
all preceding bounds were obtained conditional on the bootstrap region.

## Global continuation and entry from zero readout

The positive-definite fixed-width mobility metric and the exact
dissipation identity bound displacement on every finite interval.
The smooth flow is therefore global. The simultaneous first-exit
argument controls every boundary in the proposed region, including
the integrated caps on \(c\) and \(C\). The lower bounds on
\(\dot R\) and \(\dot b\) imply \(R,b\to\infty\): if \(R\)
stayed bounded, \(Rh\in[1/2,2]\) would keep \(b\) bounded and
\(q^2/R\) bounded below, contradicting the bound on \(\dot R\).
The stated prediction limits then follow from (17).

The scalar dependency provides the replicated center orbit with
\(b,R\to\infty\), \(Rh\to1\), and loss tending to zero.
It has all deviation coordinates identically zero. The candidate
correctly supplies the additional tracking rate required to enter the
new region; fitting alone would not have supplied it.

On that orbit,
\(Q=2Rhq^2(1+deR^2)/(1+d^2R^2)\sim6q^2\),
\(K_{11}\to1\), \(\dot b\to0\), and \(\dot R/R\to0\).
Logarithmic differentiation therefore gives \(\dot Q/Q\to0\).
For sufficiently large positive times \(Q>0\), so the equation
for \(v=\alpha/Q\) is well defined. Its damping coefficient and
forcing both tend to \(\kappa>0\), which yields \(v\to1\)
by the integrating-factor formula. This proves \(\alpha=O(q^2)\).

The scalar equations then give \(\dot b=O(q^2)\),
\(\dot R/R=O(q^2/R^2)\), and \(\dot Q=O(q^4)\).
For \(z=\psi/q^4\), the exact equation is

\[
 \dot z=-\left(\kappa K_{11}
                +(q^4)^{\boldsymbol\cdot}/q^4\right)z
            -\dot Q/q^4.
\]

Its damping is bounded below by a positive constant eventually and
its forcing is bounded, since
\((q^4)^{\boldsymbol\cdot}/q^4=O(q^2)\). Thus \(z\) remains
bounded. Finally \(Rh\to1\) gives
\(q^2R^2\sim9e^{-2b}/(4b^2)\to0\), so
\(|\psi|=O(q^4)=o(q^2/R^2)\). This proves entry into the
strict tracking region at a finite time, as well as the other strict
conditions. No infinite-time continuity assertion is used for entry.

The finite-time solution map restricted to the initial slice \(w=0\)
is continuous. The center reaches an interior point of the trapping
region, so its preimage contains a nonempty open neighborhood of the
hidden center initialization. The Gaussian hidden law has a positive
density everywhere at every fixed finite width, regardless of how far
this neighborhood is from a typical initialization. Hence that open
preimage has strictly positive Gaussian probability. This establishes
more than a Gaussian-null synchronized orbit.

## Consequences and remaining boundary

On the open event, \(w_i=R+c_i\to\infty\) for every row, so all
normalized finite positive moments diverge. For each fixed width and
each fixed \(p>0\), Fatou's inequality gives both expectation
conclusions in (43). Every finite-time moment is still finite because
the bounded activation and loss bound give a deterministic bound linear
in time on every \(|w_i(t)|\). The infinite moments concern the
unbounded-time limit, with no finite-time explosion.

These conclusions exclude uniform all-time expected-moment bounds even
after discarding any finite collection of small widths. They also show
that an almost-sure all-time readout bound is false at every fixed
width. The event probabilities, entry times, and constants can depend
arbitrarily badly on width. Accordingly the proof leaves open

\[
 \lim_{M\to\infty}\limsup_{n\to\infty}
 \mathbb P\{\sup_{t\ge0}\|w(t)\|_{p,n}>M\}=0.
\]

It also leaves the positive-terminal-loss question open: its escaping
trajectories have zero terminal loss. The candidate's final probability
and limit qualifications accurately match what its proof establishes.

The checked version requires no mathematical revision for these
finite-width claims. This audit supports same-study internal checking;
it does not replace the separate independent review requirements for
promotion into maintained material.
