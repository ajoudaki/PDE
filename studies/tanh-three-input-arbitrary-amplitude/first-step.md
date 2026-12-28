# An ordering reversal required by unit-amplitude fitting

Let $G_0$ be the initialized population top feature Gram and $y=(3,4,-5)$. The first simultaneous Euler step changes only the readout and gives $f_1=(2h/3)G_0y$, where the subscript on $f$ indexes steps. The first coordinate of $G_0y$ is strictly larger than its second coordinate. The target has the opposite ordering. In particular any run attaining MSE below $1/6$ must reverse the ordering after the first step. Along its continuous interpolation of the raw Euler parameters, the first and second predictions must coincide somewhere in between. These facts prevent an argument that protects their final ordering all the way from the first step.

## Gaussian integral bounds

For $\sigma>0$ and $0\le c\le1$, put

$$
k_\sigma(c)=\mathbb E[\tanh(\sigma X)\tanh(\sigma(cX+\sqrt{1-c^2}Y))],
$$

where $X,Y$ are independent standard Gaussians. With $v=k_{1/\sqrt2}(1)$ the top kernel at cosine $c$ is $K(c)=k_{\sqrt v}(k_{1/\sqrt2}(c)/v)$; $K(0)=0$ by oddness. The three coordinates to enclose are

$$
3K(1)-5K(3/5),\qquad 4K(1)-5K(4/5),\qquad 3K(3/5)+4K(4/5)-5K(1).
$$

These formulas follow by conditioning the initialized upper Gaussian triple on the lower feature columns and taking their Gram limit. [Initialized Gram formula](unit-amplitude.md#the-target-direction-changes-on-the-first-actual-euler-step)

The [verification script](verify_first_step.py) uses the normalized Gaussian weights at $j/4$ for $-32\le j\le32$. Here is an error bound. If $g$ is analytic in $|\operatorname{Im}z|\le1$ with $|g|\le1$ there, and $p(x)=e^{-x^2/2}/\sqrt{2\pi}$, shifting the Fourier integral of $pg$ vertically by one unit in the decaying direction gives $|\widehat{pg}(\omega)|\le e^{1/2-|\omega|}$. The Gaussian bounds on the shifted contours make the end segments vanish. The periodization of $pg$ at spacing $1/4$ converges uniformly on a period. Its Fourier coefficients are $4\widehat{pg}(8\pi j)$ by integration, and their absolute summability gives the value at zero by Fourier inversion. Thus the error of the infinite Gaussian trapezoidal rule is at most $2e^{1/2}/(e^{8\pi}-1)$. Truncation adds at most $2p(8)/8$ by monotonicity and the Gaussian tail bound. Their sum is below $2\cdot10^{-10}$ (use $\pi>3$). The same error bound on the total weight, obtained with $g=1$, shows that normalizing the weights adds at most another $2\cdot10^{-10}$.

For either coordinate of the integrand defining $k_\sigma(c)$, holding the other real, the strip hypothesis holds when $\sigma\le0.71$. Indeed both tanh arguments have imaginary parts of magnitude at most $0.71<\pi/4$, where $|\tanh|\le1$ by the formula for its modulus in terms of $\cosh(2\operatorname{Re}z)$ and $\cos(2\operatorname{Im}z)$. Applying the normalized bound successively to the two coordinates gives error below $10^{-9}$ per covariance. The script uses $10^{-8}$ and encloses parameter uncertainty in both layers. The calculation is deterministic and uses no training simulation. The check is to bound the first coordinate strictly above the second, with both positive and with the third negative.

Running `python3 -B studies/tanh-three-input-arbitrary-amplitude/verify_first_step.py` from the repository root encloses the three coordinates of $G_0 y$, in millionths, in $[19894,19895]$, $[15540,15542]$, and $[-24370,-24369]$. The sign and ordering assertions pass.
