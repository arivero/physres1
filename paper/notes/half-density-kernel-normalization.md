# Half-Density Kernels: Composition Fixes the \(t^{-d/2}\) Normalization

Internal supporting note. The Gaussian calculation determines the short-time normalization after the zero Fourier mode is fixed. The one-dimensional estimates below quantify how accurately free-slice separation or a cubic gauge scan tests a Gaussian limit. A compact magnetic potential tests the real-time midpoint stability claim.

## Setup (Flat space, translation invariance)
Let \(M=\mathbb R^d\). Write the propagator kernel as a **bi-half-density**
\[
K_t(x,y)=k_t(x,y)\,|dx|^{1/2}|dy|^{1/2}.
\]
Composition is the canonical pairing in the intermediate variable:
\[
K_{t+s}(x,z)=\int_{\mathbb R^d} K_t(x,y)\,K_s(y,z).
\]
In scalar coordinates this reads
\[
k_{t+s}(x,z)=\int_{\mathbb R^d} k_t(x,y)\,k_s(y,z)\,dy,
\]
because the half-density factors multiply to \(|dy|\).

Assume translation invariance: \(k_t(x,y)=\kappa_t(x-y)\).

## Gaussian ansatz and semigroup constraint
The free-particle phase suggests the quadratic form
\[
\kappa_t(u)=A(t)\,\exp\!\left(\frac{i}{\hbar}\,B(t)\,\|u\|^2\right),
\]
with scalar functions \(A(t)\), \(B(t)\) (possibly complex, with the usual \(i0\) prescription understood).

The semigroup relation becomes a convolution:
\[
\kappa_{t+s} = \kappa_t * \kappa_s.
\]
Compute \((\kappa_t * \kappa_s)(u)\) by completing the square:
\[
(\kappa_t * \kappa_s)(u)
=A(t)A(s)\int_{\mathbb R^d}
\exp\!\left(\frac{i}{\hbar}\left[B(t)\|u-v\|^2+B(s)\|v\|^2\right]\right)\,dv.
\]
Expand the quadratic form:
\[
B(t)\|u-v\|^2+B(s)\|v\|^2
=\left(B(t)+B(s)\right)\left\|v-\frac{B(t)}{B(t)+B(s)}u\right\|^2
+ \frac{B(t)B(s)}{B(t)+B(s)}\|u\|^2.
\]
Thus the convolution is again Gaussian:
\[
(\kappa_t * \kappa_s)(u)
=A(t)A(s)\,I_d\!\left(\frac{B(t)+B(s)}{\hbar}\right)\;
\exp\!\left(\frac{i}{\hbar}\,\frac{B(t)B(s)}{B(t)+B(s)}\|u\|^2\right),
\]
where \(I_d(\cdot)\) is the standard Fresnel/Gaussian integral factor
\[
I_d(\lambda)\propto \lambda^{-d/2}
\quad\text{(up to a phase independent of \(u\))}.
\]
Semigroup closure therefore forces the **Riccati-like** constraint on \(B\):
\[
B(t+s)=\frac{B(t)B(s)}{B(t)+B(s)}
\quad\Longleftrightarrow\quad
\frac{1}{B(t+s)}=\frac{1}{B(t)}+\frac{1}{B(s)}.
\]
For a continuous nondegenerate family, additivity gives \(1/B(t)=c\,t\). Writing \(c=2/m\) yields
\[
B(t)=\frac{m}{2t}.
\]

Now the amplitude prefactor must satisfy
\[
A(t+s)=A(t)A(s)\,\big(B(t)+B(s)\big)^{-d/2}\times(\text{phase}).
\]
Using \(B(t)=m/(2t)\) gives \(B(t)+B(s)=\frac{m}{2}\frac{t+s}{ts}\), hence
\[
\big(B(t)+B(s)\big)^{-d/2}
\propto (t+s)^{-d/2}\,t^{d/2}\,s^{d/2}.
\]
With the normalized Fresnel branch, the continuous nonzero solutions are
\[
 A(t)=e^{bt}\left(\frac{m}{2\pi i\hbar t}\right)^{d/2}.
\]
The multiplier condition \(f_t(0)=1\) fixes \(b=0\). Composition gives the multiplicative time character before this zero-mode calibration. The exponent \(d/2\) here uses the assumed Gaussian spatial dependence.

## Quantitative free-slice separation and magnetic stability

### What is measured

In one dimension use the Fourier convention $f(k)=\int e^{-ikx}\,\mu(dx)$ for a normalized symmetric probability step. In a symmetric Lévy semigroup of duration $h$, $f_h=e^{-h\psi}$ with
$$
 \psi(k)=d k^2/2+\int(1-\cos kx)\,\nu(dx),\qquad d\ge0,\quad
 \int(1\wedge x^2)\,\nu(dx)<\infty.
$$
Here $\nu$ is the intensity **per unit time**, and $d$ is the Gaussian variance per unit time. For two independent equal-mass steps the diagonal separation measurement is $D_h(k)=f_h(2k)-f_h(k)^4$. Its generator residual is
$$
 R(k)=4\psi(k)-\psi(2k)=2\int(1-\cos kx)^2\,\nu(dx).
$$
For an exact semigroup there is also a finite-duration formula
$hR(k)=\log f_h(2k)-4\log f_h(k)$, with both readings taken at the same $h$. If measured and true readings at both frequencies are at least $b>0$, and each absolute error is at most $e$, the inferred residual error is at most $5e/(hb)$. This conditioning matters at short durations and when attenuation is strong.

The Gemini source proves that exact zeros at two incommensurate wavenumbers kill all jumps and bounds the rate on a **compact** jump band from noisy residuals. Every fixed finite list admits arbitrarily large displacements with all phases arbitrarily close to zero modulo $2\pi$. To see this, fix a length unit $x_0$, take the points $(j k_i x_0/(2\pi)\bmod 1)_i$ for integer $j$, and subtract two far-apart terms of a converging subsequence on the finite torus. Symmetric atoms of any prescribed total rate at the resulting $\pm x$ have arbitrarily small residuals at every listed frequency. The same argument for a finite list of cubic gauge strengths uses $|x|^3=j x_0^3$. Thus a deterministic finite list with positive error bars lacks a universal tail-rate bound.

### Interval estimates for tails and generators

Set the scanned bandwidth $K>0$, the displacement resolution $r=K^{-1}$ and $E=K^{-1}\int_0^K R(k)\,dk$. An upper confidence limit or deterministic upper error bar on $E$ can be used in every bound below. Write $\operatorname{sinc}y=\sin y/y$ with value one at zero. Tonelli and the double-angle identity give
$$
 E=\int W(K|x|)\,\nu(dx),\qquad
 W(y)=2\int_0^1(1-\cos uy)^2du=3-4\operatorname{sinc}y+\operatorname{sinc}(2y).
$$
With $c_F=121/1440$ one has $W(y)\ge c_F\min(y^4,1)$. For $0\le y\le1$ use $1-\cos v\ge11v^2/24$ and integrate $u^4$. On $[1,\pi]$ each integrand increases. For $y\ge\pi$ the explicit formula gives $W(y)\ge 3-9/(2\pi)>c_F$. In particular,
$$
 K^4\int_{0<|x|\le r} x^4\,\nu(dx)+\nu(|x|>r)\le E/c_F,
 \qquad \nu(|x|\ge s)\le \frac{E}{c_F\min((Ks)^4,1)}\quad(s>0).
$$
This bound includes arbitrarily distant jumps and permits infinite activity at the origin.

Define $v_r=d+\int_{0<|x|\le r}x^2\nu(dx)$ and $q_r(k)=v_r k^2/2$. Taylor's inequality $|1-\cos v-v^2/2|\le v^4/24$ and $0\le1-\cos v\le2$ give, for every $P>0$,
$$
 \sup_{|k|\le P}|\psi(k)-q_r(k)|
 \le B(P):=\frac{E}{c_F}\max\left(2,\frac{(P/K)^4}{24}\right).
$$
Indeed, the two errors are bounded by $P^4 M_4/24$ and $2\nu(|x|>r)$, where $M_j=\int_{0<|x|\le r}|x|^j\nu(dx)$. The preceding *joint* moment and tail estimate gives the maximum of the two weights. The exact semigroup on this band therefore differs from $e^{-t q_r}$ in multiplier norm by at most $t B(P)$. If $v_r$ is unknown, calibrate at a fixed $0<k_*\le P$ using $v_*=2\psi(k_*)/k_*^2$. The band error against $v_* k^2/2$ is at most $[1+(P/k_*)^2]B(P)$, plus $(P/k_*)^2$ times the absolute error in $\psi(k_*)$.

Arbitrarily many very small jumps can supply the entire fitted variance. Total rate $a^{-2}$ at $\pm a$ gives $v_r=1$ for $0<a<r$ with $d=0$, while $E\sim K^4 a^2/10$. The data control the error of the *effective quadratic*, leaving its microscopic Brownian fraction undetermined. A tiny rate at a very distant jump also allows an arbitrarily large full second moment.

### Midpoint gauge scans and what their noise controls

For the cubic pure gauge $\Lambda_c(x)=c x^3/6$, $A=\Lambda_c'$, write $a=\gamma c/24$. A chord of signed length $x$ acquires the excess midpoint phase $-a x^3$ after endpoint gauge factors cancel. Its zero-frequency generator reading is $G(a)=\int(1-\cos(a x^3))\nu(dx)$. This reading uses the midpoint prescription. Using the full line integral of $A$ would give zero identically for every pure gauge. For $H>0$ write $J=H^{-1}\int_0^H G(a)\,da$ and now set $r=H^{-1/3}$. Thus $H$ refers to the physical phase coefficient, including $\gamma/24$. Then
$$
 J=\int(1-\operatorname{sinc}(H |x|^3))\nu(dx),\qquad
 H^2 M_6+\nu(|x|>r)\le J/c_G,\qquad c_G=11/72 .
$$
For $y\le1$, integrate $1-\cos(uy)\ge11u^2y^2/24$. Monotonicity up to $\pi$ and $1-\operatorname{sinc}y\ge1-1/\pi$ beyond it complete the bound. At arbitrary $s>0$ this gives $\nu(|x|\ge s)\le J/[c_G\min(H^2s^6,1)]$.

The small-jump weight here is sixth order. For $0<k_*\le r^{-1}$ a calibrated reading gives $M_2\le24\psi(k_*)/(11 k_*^2)$ by positivity of all contributions. Cauchy–Schwarz gives $M_4\le(M_2 M_6)^{1/2}$, so that
$$
 \sup_{|k|\le P}|\psi(k)-q_r(k)|\le
 \frac{P^4}{24H}\sqrt{\frac{24\psi(k_*)J}{11 k_*^2 c_G}}+\frac{2J}{c_G}.
$$
The calibration has content. With total rate $a^{-4}$ at $\pm a$ and $a\downarrow0$, $J=O(a^2)$ but $M_4=1$. At fixed $k>0$, $4\psi(k)-\psi(2k)\to k^4/2$; hence every quadratic fit on $[0,2k]$ has uniform error at least $k^4/10+o(1)$. A gauge interval alone does not give a vanishing absolute generator error for this family.

### Finite-duration probability steps and refinement

A general translation-invariant symmetric probability slice $\mu_h$ need not be infinitely divisible. There is a direct finite-duration version of both scans. Replace $\nu$ throughout the integral estimates by $\mu_h/h$ off zero, set $d=0$, and replace $\psi$ by $\psi_h=(1-f_h)/h$. This replacement gives exact integral identities. In particular the positive Fourier residual for a general step is
$$
 R_h(k)=\frac{3-4f_h(k)+f_h(2k)}{h}
 =\frac{D_h(k)+(1-f_h(k))^2(f_h(k)^2+2f_h(k)+3)}{h}.
$$
The second term measures the finite-duration correction to the raw two-body defect. An absolute multiplier reading error $e$ contributes at most $5e/h$ to $R_h$ using its linear formula and known unit normalization. Likewise $G_h(a)=h^{-1}\int(1-\cos(a x^3))\mu_h(dx)$ is the measured zero-mode gauge loss per time. Its averaged kernel contains the small finite-step Gaussian contribution as well as jump contributions.

A continuum average can be estimated with genuinely finite data. For a fixed slice choose $N$ independent uniform random frequencies on $[0,K]$, independently of the slice law. Each true $R_h$ lies in $[0,8/h]$. At confidence $1-\eta$, Hoeffding's one-sided bound places the true interval mean below the sample mean of the measured residuals plus
$$
 \frac{5e}{h}+\frac{8}{h}\sqrt{\frac{\log(1/\eta)}{2N}} .
$$
For independent uniform strengths on $[0,H]$ use $2/h$ in place of $8/h$ and the supplied absolute error bound on each $G_h$ reading in place of $5e/h$. The confidence statement is for a process fixed independently of the sample locations; an adversary choosing jumps after seeing a finite list still has the recurrence construction above.

With $q_h(k)=v_{h,r} k^2/2$, $v_{h,r}=h^{-1}\int_{|x|\le r}x^2\mu_h(dx)$, let $B_h(P)$ be either band estimate just proved and $Q_h=v_{h,r}P^2/2$. For $h=t/n$ a product of $n$ copies of the *same* slice satisfies
$$
 \sup_{|k|\le P}|f_h(k)^n-e^{-tq_h(k)}|
 \le t B_h(P)+\tfrac12 t h Q_h^2 .
$$
Indeed, a telescoping product of contractions bounds the error by $n|f_h-e^{-hq_h}|$, and $|1-hq_h-e^{-hq_h}|\le h^2 Q_h^2/2$. If the scan errors give $B_h(P)\to0$ for every fixed $P$ and $v_{h,r}\to v<\infty$ at fixed $r$, Plancherel and Fourier truncation give strong $L^2$ convergence to the Gaussian with multiplier $e^{-t v k^2/2}$. The same conclusion holds when a fixed nonzero reading of $\psi_h$ converges and $B_h(P)\to0$: it calibrates $v_{h,r}$ by the preceding estimate. No rate follows solely from a pointwise $o(h)$ separation hypothesis.

### Complex free amplitudes

For normalized even scalar contractions with a continuous first-order generator, exact equal-mass separation for all $(p,q)$ gives the parallelogram identity. Its continuous solutions are $\psi_m(k)=d_m k^2/2$ with $\operatorname{Re}d_m\ge0$, by integer induction, rational scaling and continuity. For unequal masses the remaining coefficient in the first-order defect is $-PQ(m_1d_1-m_2d_2)/(m_1+m_2)$. The phrase “some nonzero pair” in Gemini Theorem 2.1 requires **$PQ\ne0$** on each tested mass pair. Every point on either axis gives zero defect for all choices of $d_i$. A connected graph of valid pair tests suffices. Writing $z=m d_m$, the entire right half-plane is allowed, including $\operatorname{Re}z>0$ with $\operatorname{Im}z\ne0$. At positive real part the normalized free kernel in one dimension is $(m/(2\pi zt))^{1/2}\exp[-mx^2/(2zt)]$, with the branch obtained from $z>0$. At purely imaginary $z\ne0$ use the Fresnel boundary value. The $z=0$ kernel is a delta. These formulas identify the limiting free propagator. Individual approximate slices can have a different law, as the symmetric two-point step $\pm\sqrt{v h}$ shows. Its multiplier $\cos(k\sqrt{vh})$ has the required first-order expansion and its matched products converge to $e^{-t v k^2/2}$. The vertex integration by parts in Gemini Corollary 2.2 uses adjacent Gaussian kernels. Neither separation nor normalization fixes the value of $z$.

For complex amplitudes even a continuum of **diagonal** frequencies can miss a nonquadratic exponent. For $k\ne0$ set $\psi(k)=ik^2[1+\tfrac12\cos(2\pi\log_2(|k|/k_0))]$ with $k_0>0$ and $\psi(0)=0$. Then $f_h=e^{-h\psi}$ is even and unitary, $\psi(2k)=4\psi(k)$, and $D_h(k)=0$ exactly. Positivity of the Lévy measure was essential to the diagonal inference above.

A uniform **off-diagonal** hypothesis yields a different quantitative result for complex amplitudes. Suppose the absolute parallelogram residual of continuous, even $\psi$ with $\psi(0)=0$ and $\operatorname{Re}\psi\ge0$ is at most $\delta$ on all of $\mathbb R^2$. The functions $4^{-j}\psi(2^j k)$ are uniformly Cauchy, by applying the diagonal estimate at $2^jk$ and summing $\sum_{j\ge0}\delta/4^{j+1}=\delta/3$. In the limit the full parallelogram residual vanishes, and continuity yields $q(k)=c k^2$ with $\operatorname{Re}c\ge0$ and $\|\psi-q\|_\infty\le\delta/3$. The proof uses arbitrarily large frequencies. It does not infer a global estimate from noisy off-diagonal data collected on a finite band.

### A long-chord counterexample to the real-time midpoint norm estimate

Gemini §7.4 asserts a real-time one-step midpoint norm at most $1+Ch^2$ for smooth potentials with bounded derivatives. The following test works even with $A\in C_c^\infty(\mathbb R)$, as in its Theorem 7.2. Set $\sigma=\hbar/m>0$, $\gamma\ne0$, and use the exact slice kernel of that theorem,
$$
 K_h(x,y)=(2\pi i\sigma h)^{-1/2}
 \exp\left[i\frac{(x-y)^2}{2\sigma h}+i\gamma (x-y)A((x+y)/2)\right].
$$
Choose $A(w)=a w^2/2$ for $|w|\le b$ with $a\ne0$, smoothly cut off outside a larger interval. Take $b>0$ small enough that $|\gamma a| b^3\le\pi/3$. At duration $h$ put $L=4/(\sigma h\gamma a)$ and restrict the endpoints to
$x=L/2+s$, $y=-L/2+u$, $|s|,|u|\le b$. Their midpoints lie in the quadratic interval for every $h$. The phase there is precisely
$$
 \frac{(L+s-u)^2}{2\sigma h}
 +\frac{\gamma a L}{8}(s+u)^2
 +\underbrace{\frac{\gamma a}{8}(s-u)(s+u)^2}_{C(s,u)}.
$$
The mixed $su$ coefficient of the first two terms is $-1/(\sigma h)+\gamma a L/4=0$. Hence their sum is $F_h(s)+H_h(u)$, up to a constant absorbed in $F_h$. On the incoming interval take the unit vector $g_h(-L/2+u)=(2b)^{-1/2} e^{-iH_h(u)}$, zero elsewhere. Since $|C|\le |\gamma a|b^3\le\pi/3$, the real part of $e^{iC}$ is at least $1/2$. Removing the output phase and integrating over $|s|\le b$ gives
$$
 \|K_h g_h\|_2\ \ge\ \frac{b}{\sqrt{2\pi\sigma h}} .
$$
The upper estimate has the same power. With $U_h$ the free unitary and $S=\operatorname{supp} A$, the kernel of $K_h-U_h$ has absolute value at most $2(2\pi\sigma h)^{-1/2}$ and is supported on $(x+y)/2\in S$. Each row and each column has support of length at most $2|S|$. Schur's test gives $\|K_h\|\le 1+4|S|/\sqrt{2\pi\sigma h}$. Together these bounds prove $\|K_h\|=\Theta(h^{-1/2})$ for this compact smooth potential. The phase cancellation uses displacements of order $1/h$. A near-diagonal expansion on a fixed core misses the drifting inputs. By uniform boundedness, even the one-step family $K_{t/n}$ cannot converge strongly to the identity on all of $L^2$. The argument disproves the asserted norm estimate and its use to prove stability. The separate question of convergence of the particular matched powers $K_{t/n}^{\,n}$ requires an argument about those powers. As a positive control in one dimension, replacing the midpoint phase with the exact chord phase $\gamma\int_y^x A(w)dw$ conjugates the free propagator by the unitary multiplier $e^{i\gamma\int_0^x A(w)dw}$, giving norm one and exact composition at all durations.

### Reproducing the three tests

1. **Small jumps.** Set $K=1$, $d=0$ and total rate $a^{-2}$ at $\pm a$. Then $E=a^{-2}[3-4\operatorname{sinc}a+\operatorname{sinc}(2a)]$. Expanding both sinc functions gives $E/a^2\to1/10$.
2. **Finite probes.** Set $(k_1,k_2)=(1,\sqrt2)$ and place total unit rate at $\pm2\pi\cdot408$. The first residual vanishes; the second is $2[1-\cos(2\pi(408\sqrt2-577))]^2$ while the interval average for $K=1$ equals $3$. Continued-fraction denominators of $\sqrt2$ extend this example to arbitrarily distant jumps.
3. **Midpoint phase.** In units $\sigma=\gamma=a=1$ take $b=1/2$, $L=4/h$. The incoming chirp can be chosen with $H_h(u)=(-Lu+u^2)/h$. Expanding the polynomial above leaves $F_h(s)=(L^2/2+Ls+s^2)/h$ and $C=(s-u)(s+u)^2/8$. The lower bound at $h=10^{-3}$ exceeds $6.30$ for a unit input. With the chord prescription the norm equals one for the same potential.

**Sources and scope.** The input is the supplied *Per-Slice Center-of-Mass Separation, Jump Bounds, Boost–Translation Phase Forcing, and Magnetic Ordering*, Theorems 2.1 and 3.1, Proposition 7.3 and §7.4 (PDF SHA-256 `c7a535e3d135bd1d26798d26122f6925e3118b9cbc4ce0186078cd922e57b211`). Those results supply the exact two-frequency residuals and the midpoint kernel tested above. The interval estimates and long-chord calculation are derived here. The repository's [normalization paper](../../docs/path-integral-normalization/main.md) §2 computes Gaussian composition, the [composition note](composition-forcing-vs-compatibility.md) §8 distinguishes action-scale existence from mass matching, and the [ordering notebook](../../notebooks/ordering-unitarity-dilation-generator.md) separates formal symmetry from evolution on the Hilbert space.

## Stable real-time evolution in a nonzero magnetic field

The long-chord counterexample raises a concrete question. Can a slice retain exact gauge covariance, have norm one even on arbitrarily high input momenta, and recover the magnetic Schrödinger evolution when the field has nonzero curl? The following construction gives all three. Two neighboring rectangular magnetic-flux measurements also control its time-splitting error at fixed spatial resolution.

### The unitary slice and continuum limit

Let $A\in C_b^\infty(\mathbb R^D;\mathbb R^D)$ be static, $D\ge2$, and put $\Pi_j=-i\partial_j-\gamma A_j$, $H=(\sigma/2)\sum_j\Pi_j^2$, $\sigma=\hbar/m>0$. Thus $H$ is a frequency generator. For a signed coordinate displacement $v$, define
$$
 (T_v u)(x)=\exp\left(-i\gamma\int_0^1 A(x+sv)\cdot v\,ds\right)u(x+v).
$$
These are unitary translations with parallel transport. Along each axis $T_{s e_j}=e^{is\Pi_j}$, as differentiation at $s=0$ gives the generator and collinear integrals add. For spacing $\ell>0$ define
$$
 X_j=\frac{\sigma}{2\ell^2}(2I-T_{\ell e_j}-T_{-\ell e_j}),\qquad H_\ell=\sum_j X_j .
$$
Each $X_j$ is bounded, self-adjoint and nonnegative. It acts directly on $L^2(\mathbb R^D)$, or on any invariant translated grid as a difference operator. Form $S_{h,\ell}$ by composing $e^{-ih X_1/2},\ldots,e^{-ih X_{D-1}/2},e^{-ihX_D},e^{-ihX_{D-1}/2},\ldots,e^{-ihX_1/2}$ in that order. Every slice and every power is unitary. If $A$ changes by $\nabla\Lambda$, each link and the complete evolution are conjugated by multiplication by $e^{i\gamma\Lambda}$. This follows from the endpoint difference of $\Lambda$ and is exact before either limit. The construction uses only line integrals and one-dimensional evolution. In particular,
$$
 e^{-isX_j}= e^{-iz}\sum_{p\in\mathbb Z}i^p J_p(z)T_{p\ell e_j},\qquad z=\sigma s/\ell^2,
$$
by the Fourier series of $e^{iz\cos\theta}$. Normalization at $A=0$, $k=0$ is one.

**Convergence theorem.** Fix $t>0$, $h=t/n$, and any $\ell_n\downarrow0$. Then $S_{h,\ell_n}^{\,n}u\to e^{-itH}u$ in $L^2$ for every $u\in L^2$. For $u\in H^6(\mathbb R^D)$, $0<\ell\le\ell_0$ with $\ell_0$ fixed, set $u_s=e^{-isH}u$ and
$$
 M_4=\sup_{0\le s\le t}\sum_j\|\Pi_j^4u_s\|_2,\qquad
 M_3^{\rm prod}=\sup_{\substack{0\le s\le t,\ 0<\ell'\le\ell_0\\i,j,k\in\{1,\ldots,D\}}}
 \|X_i(\ell')X_j(\ell')X_k(\ell')u_s\|_2 .
$$
The following estimates hold without coupling $h$ to $\ell$:
$$
 \|S_{h,\ell}^{\,n}u-e^{-itH}u\|_2\le
 \frac{\sigma t\ell^2}{24}M_4+\frac{D^3t h^2}{3}M_3^{\rm prod}.
$$

*Proof.* The scalar bound $|2(1-\cos a)-a^2|\le a^4/12$ and the spectral calculus give $\|(H_\ell-H)u_s\|\le\sigma\ell^2 M_4/24$. Duhamel with $e^{-i\tau H_\ell}$ unitary therefore bounds the spatial error over each duration $h$ by $h\sigma\ell^2 M_4/24$ along the continuum trajectory.

For the time error, the product and $e^{-ihH_\ell}$ have the same polynomial through degree two. Indeed the product's first derivative is $-iH_\ell$ and its reversal gives $S(-h)=S(h)^{-1}$, fixing its second derivative as $-H_\ell^2$. Expand its factors on $u_s$ from right to left, using the remaining degree allowance at each factor. An integral Taylor remainder of order $r$ for a unitary factor of duration $a h$ has norm at most $(ah)^r\|X_j^r w\|/r!$ on input $w$. The still-unexpanded factors on its left are unitary. Each omitted term is bounded by an ordered product of three $X_j$ on $u_s$; the total weight is $(\sum a)^3/6=D^3/6$. The exact exponential contributes another $D^3/6$ by expanding $H_\ell^3$ into ordered triples. Applying these one-step estimates to $u_{jh}$ and telescoping gives the stated result.

Both constants are finite. The principal part of $H^3$ is $(\sigma/2)^3(-\Delta)^3$; its remaining terms have order at most five and bounded coefficients. Elliptic regularity gives $D(H^3)=H^6$ with equivalent graph norm (on smooth functions absorb the order-five terms by Fourier interpolation, then close; the same estimate iterated for $H$ gives domain regularity). The evolution preserves this graph norm. For $r=0,2,4$, the identity
$$
 X_j w=\frac{\sigma}{2}\int_{-1}^{1}(1-|a|) T_{a\ell e_j}\Pi_j^2 w\,da
$$
bounds $X_j:H^{r+2}\to H^r$ uniformly for $\ell\le\ell_0$: differentiation of the link phase up to order $r$ involves bounded derivatives of $A$ integrated over a segment of length at most $\ell_0$. Iteration controls $M_3^{\rm prod}$. Unitary stability and density of $H^6$ give the strong limit. The theorem concerns a replacement slice; convergence of the unmodified midpoint powers remains a separate question.

### A second error bound from adjacent fluxes

Take $D=2$ and let $v,w,z$ range over the four signed coordinate steps of length $\ell$. For $v\perp w$, write $W_{vw}(x)=\exp[-i\gamma\int_{\square(x;v,w)} B\,dS]$, where the square is oriented first along $v$, then $w$, and $B=\partial_1 A_2-\partial_2A_1$. Define two dimensionless observables
$$
 \delta_0=\sup_{x,v\perp w}|W_{vw}(x)-1|,\qquad
 \delta_1=\sup_{x,v\perp w,z}|W_{vw}(x+z)-W_{vw}(x)|.
$$
They can be bounded either from field derivatives or from rectangle phases over the domain. A finite set of readings on an unbounded continuum needs an independent uniform field or interpolation bound for these suprema. On a finite periodic grid every square can be read. If each complex phase there has error at most $e$, add $e$ and $2e$ respectively to the measured maxima.

At fixed $\ell$, for **every** $L^2$ input, the temporal discretization satisfies
$$
 \boxed{\quad\|S_{t/n,\ell}^{\,n}-e^{-itH_\ell}\|\le
 \frac{t h^2\sigma^3}{8\ell^6}(\delta_1+\delta_0^2).\quad}
$$
This estimate isolates splitting error; the spatial term in the continuum theorem must be added to compare with the continuum evolution on a regular input. Its field-only version uses $\delta_0\le |\gamma|\ell^2\|B\|_\infty$ and $\delta_1\le |\gamma|\ell^3\max_j\|\partial_j B\|_\infty$. A spatially constant field makes $\delta_1=0$. A pure gauge makes both observables zero, and the directional generators then commute exactly.

*Proof.* Stokes' theorem gives $T_vT_w=M_{W_{vw}}T_wT_v$, where $M$ denotes multiplication. Thus $\|[T_v,T_w]\|\le\delta_0$. Using $T_z M_f=M_{f(\cdot+z)}T_z$ in the second commutator yields
$$
 \|[T_z,[T_v,T_w]]\|\le\delta_1+\delta_0\|[T_z,T_wT_v]\|
 \le\delta_1+\delta_0^2 .
$$
In two dimensions $z$ is parallel to one of $v,w$, and collinear translations commute. Expanding either $[X_1,[X_1,X_2]]$ or $[X_2,[X_2,X_1]]$ leaves eight signed-shift terms with coefficient magnitude $(\sigma/(2\ell^2))^3$. For $e^{-ih X_1/2}e^{-ih X_2}e^{-ih X_1/2}$ the bounded-operator symmetric product estimate gives the two nested-commutator norms with respective coefficients $h^3/24$ and $h^3/12$. The coefficients sum to $h^3/8$; telescoping $n$ unitary steps proves the box. This estimate uses the integral product remainder and holds for every $h$, independent of the convergence of a formal logarithmic expansion. [Childs et al., Proposition 16 and equation (152)](https://arxiv.org/pdf/1912.08854).

### Nonconstant field and reproducible calculation

For a smooth nonzero field choose $A(x,y)=(0,B_0 L\sin(x/L))$, $L>0$, $B_0\ne0$. Then $B=B_0\cos(x/L)$ and the positively oriented rectangle flux is
$$
 \Phi(x)= B_0 L\ell[\sin((x+\ell)/L)-\sin(x/L)].
$$
This gives both observables from a single spatial profile. In particular, with $\sigma=\gamma=B_0=L=1$, use a periodic $8\times8$ grid of side $2\pi$, $\ell=\pi/4$, $t=0.4$. The full-grid values are $\delta_0=0.548251$, $\delta_1=0.456029$. For a direct reproduction Fourier transform in $y$: in each mode $q=0,\ldots,7$, $X_1=(2I-V-V^*)/(2\ell^2)$ with $V$ the cyclic $x$ shift, and $X_2$ is diagonal with entries $[1-\cos(\ell(q-\sin(j\ell)))]/\ell^2$. Use ordinary $8\times8$ matrix exponentials, subtract the exact grid propagator $e^{-it(X_1+X_2)}$ from the $n$-step product, and take the largest singular value over the eight modes.

| Steps $n$ | Measured operator error | Upper bound from the rectangles |
|---:|---:|---:|
| 1 | 0.00534322 | 0.0257882 |
| 2 | 0.00133014 | 0.00644706 |
| 4 | 0.000332180 | 0.00161176 |
| 8 | 0.0000830228 | 0.000402941 |

The grid calculation tests the flux certificate at fixed spatial spacing. The continuum estimate and unitarity supply the refinement proof for this same smooth potential on $\mathbb R^2$.

**Relation to existing constructions.** Wilson link discretization for a magnetic Schrödinger Hamiltonian and symmetric product formulas are established methods. The calculations here convert their nested-commutator error into two gauge-invariant rectangle observables and prove a joint continuum and time limit for the unitary replacement. Fujiwara and Tsuchida construct electromagnetic time slices from the action of piecewise classical trajectories under field hypotheses. Their phase construction and estimates concern a different kernel from the midpoint sample in the counterexample. [Governale and Ungarelli, gauge-invariant grid Hamiltonian](https://arxiv.org/abs/cond-mat/9803218) · [Childs et al., product-formula error](https://doi.org/10.1103/PhysRevX.11.011020) · [Fujiwara and Tsuchida, electromagnetic time slicing](https://doi.org/10.2969/jmsj/04920299).
