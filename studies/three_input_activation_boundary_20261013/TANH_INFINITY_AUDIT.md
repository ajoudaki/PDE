# Internal audit of the tanh basins at infinity

**The large-width Gaussian question remains open.** The audited propositions
do establish bad trajectories for the stated shallow system and for the
actual two-hidden-layer tanh architecture at width one. They do not establish
a failure event whose probability stays positive as width grows.

I found no mathematical error in either proposition after checking the exact
gradients, trapping constants, limiting arguments, zero-readout entry, and
finite representability of the labels. The shallow clock wording was
clarified during this audit; its current version is correct. This is an
internal same-study cross-check, not an independent promotion review.
No experiment was run.

The audited source is `TANH_GLOBAL_ROUTE.md`, sections “Actual bad trajectories
at infinity in the shallow row system” and “The bad basin persists with two
trained tanh layers at width one,” at SHA-256
`53a781bd9704da7a326d30e541cc2a042f701d8d822ca17c5ac9f15ef53608fc`.
The required proof, adversarial-audit, and canonical-notation instructions
were applied. Earlier literature claims in that file were not part of this
audit.

## Normalization and representability

Retain the source's constants \(a>0\), \(0<s<q<1\),
\(c=\sqrt{1-s^2}\), \(\varepsilon=\sqrt{1-q^2}\), unit input columns

\[
X=\begin{pmatrix}c&c&0\\s&-s&q\\0&0&\varepsilon\end{pmatrix},
\qquad y=(2a,-2a,-a)^\top.
\]

The input arguments here use the source's unit-input convention. The
determinant is \(-2cs\varepsilon\ne0\), so every finite vector of three
first preactivations is realized by a unique finite first-layer weight.

For first-layer weight \(\theta=(u,b,d)^\top\), let
\(z=X^\top\theta\), \(r=f-y\). In the two-hidden-layer model,

\[
f_i=w\tanh(v\tanh z_i).
\]

For the half-sum loss \(\mathcal E=\frac12\sum_i r_i^2\), direct
differentiation gives

\[
\begin{aligned}
\dot w&=-\sum_i r_i\tanh(v\tanh z_i),\\
\dot v&=-w\sum_i r_i\operatorname{sech}^2(v\tanh z_i)\tanh z_i,\\
\dot\theta&=-wv\sum_i r_i
       \operatorname{sech}^2(v\tanh z_i)\operatorname{sech}^2z_i\,x_i.
\end{aligned}
\]

These reproduce the source equations, including the factors of \(v\).
At width one, all canonical block mobilities equal one. The mean loss
\(\mathcal L=\frac13\sum_i r_i^2\) multiplies every displayed velocity
by \(2/3\), preserving parameter orbits. Accordingly, the shallow
asymptotic constant is

\[
\lim_{t\to\infty}\frac{e^{2sb(t)}}t
=16a^2s^2\quad\text{in the half-sum clock},
\qquad
=\frac{32}{3}a^2s^2\quad\text{in the mean-loss clock}.
\]

The limiting residual \((-a,a,2a)\) has half-sum loss \(3a^2\) and mean
loss \(2a^2\). Zero-readout initialization has mean loss \(3a^2\), so the
bad trajectory does undergo a nonzero loss decrease.

The failure is not caused by inability to represent the labels. In the
shallow system, take \(w_*=4a\) and
\(z_{*,i}=\operatorname{artanh}(y_i/(4a))\). In the two-hidden-layer system,
take \(w_*=4a\), \(v_*=1\), and

\[
z_{*,i}=\operatorname{artanh}
             \!\left(\operatorname{artanh}\frac{y_i}{4a}\right).
\]

All entries are finite: the largest inner absolute value is
\(\operatorname{artanh}(1/2)=\frac12\log3<1\).
In either case, \(\theta_*=(X^\top)^{-1}z_*\) produces \(f=y\) exactly.

## Shallow proposition

The transformed positive margins
\(t_+=sb+cu\), \(t_-=sb-cu\), \(t_3=qb+\varepsilon d\) give the
correct residual signs and all four displayed scalar equations.
For \(h(t)=\tanh t\), the auxiliary function
\(F_w(t)=(2a-wh(t))h'(t)\) is positive and decreasing in the proposed
trap because \(2a-wh(t)\ge3a/4\).

The estimates used to close the trap have the correct constants:

| Check | Verified estimate or consequence |
|---|---|
| Readout boundaries | Positive velocity at \(w=0\); negative at \(5a/4\) |
| Readout entry | \(\dot w>a\) for \(0\le w\le a/2\), hence entry by time \(1/2\) in the half-sum clock |
| Longitudinal motion | \((3as/4)we^{-2sb}\le\dot b\le16as\cosh(2cU)we^{-2sb}\) |
| Third-coordinate drift | Total decrease at most \(6\varepsilon e^{2\varepsilon D}e^{-2(q-s)b(0)}/[s(q-s)]<D/2\) |
| Transverse motion | The sign of \(\dot u\) points toward zero; the quantitative contraction constant matches the source |

The strict drift bound keeps \(d\) above \(-D\), including all permitted
initial values \(|d(0)|<D/2\). The boundary arguments also cover \(w(0)=0\):
initial hidden velocities vanish, but the readout enters the positive region
immediately. Bounded velocities on every finite interval rule out finite-time
escape.

Once \(w\ge a/2\), the bounds on \(\dot b\) imply linear upper and lower
bounds on \(e^{2sb}\), hence \(b\to\infty\). The upper bound on \(\dot b\)
also implies \(\int_0^\infty we^{-2sb}\,dt=\infty\), which is the needed
step for \(u\to0\). The readout's scalar linear equation has limiting
coefficients \(P\to3a\), \(Q\to3\), giving \(w\to a\).
The active-pair contribution to \(e^{2sb}\dot b\) tends to \(8a^2s\);
the third-sample contribution vanishes because \(q>s\). This verifies the
stated logarithmic asymptotic and residual limit.

## Two-hidden-layer proposition

The new quantity \(C=\sinh^2v-w^2\) is not assumed to be conserved.
Writing \(S(v)=\sinh v\cosh v\), exact differentiation gives

\[
\dot C=2w\sum_i r_i B_v(\tanh z_i),\qquad
B_v(h)=\tanh(vh)-S(v)h\operatorname{sech}^2(vh).
\]

The signs in this identity are correct. For positive margins, the two active
samples contribute positively and the third negatively. On the source's
domain \(v\ge V\), \(h\ge h_0=31/32\), the displayed derivatives prove that
\(B_v\) is increasing, negative, and concave, with \(B_v(1)=0\). In
particular, \(-B_v\) is convex and zero at one, which gives precisely

\[
\frac{|B_v(h_3)|}{|B_v(h_i)|}
\le\frac{1-h_3}{1-h_i}\qquad(h_3\ge h_i).
\]

This ratio is in the correct direction. With
\(\kappa(b)=2e^{2\varepsilon D+2cU}e^{-2(q-s)b}\), the condition
\(\kappa\le s/(6q)\) is sufficient for both the claimed lower bound on
\(\dot C\) and the lower bound
\(\dot b\ge(3as/8)wv(J_++J_-)\). The estimate
\(J_3\le\kappa(J_++J_-)\) follows from the two individual bounds
\(J_3\le2\kappa J_\pm\); no missing factor of two remains.
The integrated \(d\)-drift bound matches the chosen condition on \(R\).

The power-series estimate for
\(D_v(h)=S(v)h-S(vh)\) also checks:

\[
\frac23v^2h\le\frac{D_v(h)}{v(1-h^2)}
\le\frac12\cosh(2v).
\]

The lower bound retains the cubic term of \(S\). For the upper bound,
\((1-h^{2k})/(1-h^2)\le k\) produces
\([v\cosh(2v)-S(v)]/2\) before division by \(v\), as stated.
Combining this estimate with the bounds on \(\dot C\) and \(\dot b\) gives
the source's constants

\[
\frac{V^2h_0}{4s}\le\frac{dC}{db}
\le\frac{16}{3s}\cosh(2v)\le K(C+1).
\]

The use of \(b\) as a coordinate is justified for every positive time,
including when \(w(0)=0\), because then \(w>0\) and \(\dot b>0\).
The upper inequality rules out unbounded \(v\) while \(b\) stays bounded;
bounded \(b,v\) would force \(\dot b\) to stay strictly positive.
Thus \(b\to\infty\), and the lower inequality forces \(v\to\infty\).
There is no finite-time divergence: \(w\) is bounded, \(\dot v\) is bounded,
and the first-layer velocities are bounded by a constant times \(v\) on
finite intervals.

Finally, the logarithmic derivative of \(F_{v,w}\) is at most \(-2h_0\).
Its integrated ratio estimate has the stated argument
\(\tanh(2h_0c|u|)\), and division by the positive longitudinal velocity
gives the correct inequality direction. Hence \(u\to0\); the remaining
limits then follow from the trapped margins and the scalar readout equation.

## Probability statement and remaining boundary

At width one and zero readout, the strict hidden conditions contain

\[
|u(0)|<U,\qquad b(0)>R,\qquad |d(0)|<D/2,\qquad v(0)>V.
\]

Independent standard Gaussian hidden parameters assign positive probability
to this product of intervals and half-lines. The degenerate readout
initialization is therefore handled on its actual zero-readout slice;
positive probability is not incorrectly assigned to an open set in an
ambient distribution with a random readout.

This proves a width-one failure event and disproves an unconditional claim
of fitting for every initialization or every width. It does not disprove
fitting with probability tending to one at sufficiently large width.
Requiring every row to enter an analogous prescribed region gives a
probability of the form \(p^n\), not a nonvanishing lower bound.
The source's complementary sign-pattern discussion identifies a genuine
possible correcting population, but neither its persistence nor its removal
by the interacting wide flow is proved. That remains the decisive missing
bridge to the study's large-width target.
