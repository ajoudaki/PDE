# Width-uniform positive route: unresolved bridge

This prompt-only attempt proves neither requested statement:
\[
\Pr\{L_n(\infty)=0\}\to1,
\qquad
\Pr\{L_n(\infty)>\varepsilon\}\to0.
\]
No deterministic width-independent near-fitting horizon was obtained. The following check identifies why readout homogeneity does not repair the support/transport gap; it is not a substitute convergence theorem.

For the assigned network, let \(r=f-y\), \(L_n=\|r\|^2/m\), and \(S_n=\|w\|^2/n\). The zero-initialized readout obeys
\[
\dot w=-\frac2m Hr,
\qquad
\dot S_n=-\frac4m r\cdot f.
\]
Loss dissipation gives \(\int_0^\infty\|\dot w\|^2/n\,dt<\infty\). For every fixed \(T\),
\[
\frac{\|w(t)\|}{\sqrt{nt}}
\le \frac{\|w(T)\|}{\sqrt{nt}}
+\sqrt{\frac{t-T}{t}}
\left(\int_T^\infty\frac{\|\dot w(s)\|^2}{n}\,ds\right)^{1/2}.
\]
First taking \(t\to\infty\), then \(T\to\infty\), proves \(S_n(t)/t\to0\) without assuming bounded parameters. Hence
\[
\frac1t\int_0^t r(s)\cdot f(s)\,ds\to0.
\]
If the residual converges, its limit must satisfy
\[
r_\infty\cdot(y+r_\infty)=0.
\]
This still allows a nonzero residual orthogonal to the limiting fitted output. It does not prove residual convergence and gives no width-uniform fitting time.

The remaining support/transport gap is quantitative and dynamical. Full feature support at every finite time does not ensure that the smallest feature-covariance eigenvalue has a divergent time integral. Moreover, the exact identity
\[
\dot Z=\dot W\,U+W\dot U
\]
shows why a small readout coefficient or small outer derivative in one row cannot by itself protect that row's delayed fitting features: neither suppresses the contribution of the other rows to \(W\dot U\). No estimate controlling that term sufficiently for the actual coupled flow was obtained.

A finite-horizon limit theorem would prove the weaker target only after one also proved that the limiting dynamics reaches arbitrarily small loss at finite deterministic times. That second assertion remains open here. Loss monotonicity would then transfer near-fitting to \(L_n(\infty)\); exact zero loss at finite width would require a further argument. None of these missing bridges is supplied by the necessary orthogonality condition above. This report identifies a failed proof route, not a counterexample to either target.
