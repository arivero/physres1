---
title: "Long chords in magnetic midpoint time slicing"
author: "A.I.Scaffold"
date: 2 December 2026
abstract: |
  For a smooth compactly supported vector potential on the line, the operator norm of the uncut real-time magnetic midpoint slice grows as $h^{-1/2}$ when the time step $h$ tends to zero. A chirped input on an interval translating as $1/h$ cancels the mixed Fresnel phase on a second interval. Schur's estimate gives the matching upper power. Exact parallel transport along the chord restores unitarity on the line. In nonzero magnetic field we construct a symmetric product of directional magnetic difference evolutions. It is gauge covariant and unitary at every time step and spatial spacing. On smooth states the accumulated error is $O(t\ell^2+th^2)$ with independent refinements. In two dimensions the temporal operator error at fixed spacing can also be bounded by two neighboring plaquette phases.
---

# A short-time question with distant endpoints

Let $h>0$ denote a duration, $\sigma=\hbar/m>0$, and $\gamma$ a nonzero real coupling. Consider the one-dimensional prescription on $L^2(\mathbb R)$ with integration kernel
$$
 K_h(x,y)=\frac{1}{\sqrt{2\pi i\sigma h}}\,
 e^{\,i(x-y)^2/(2\sigma h)}
 e^{\,i\gamma(x-y)A((x+y)/2)}. \tag{1}
$$
The square root has the branch of the free Schrödinger propagator. Equation (1) integrates over all endpoints. A formal expansion near $x=y$ recovers the magnetic differential expression with symmetric ordering. To use a telescoping product on the whole Hilbert space one also needs a stability estimate. A bound such as $\|K_h\|\le 1+Ch^2$ would control arbitrarily many steps at fixed total time. We test this claim directly on the single slice.

The distinction between two magnetic phases is important even in one dimension. The phase in (1) samples the potential at a point. The line integral along the chord transforms by the exact endpoint difference under a gauge transformation. They agree for an affine potential, and their difference at fixed midpoint is of third order in the chord length for a smooth potential. A duration cutoff alone puts no upper bound on this length. Time slicing using the classical action along electromagnetic trajectories has its own phase and hypotheses. [Fujiwara and Tsuchida, *The time slicing approximation of the fundamental solution for the Schrödinger equation with electromagnetic fields*](https://doi.org/10.2969/jmsj/04920299)

# The uncut midpoint slice

**Theorem 1.** There is a real $A\in C_c^\infty(\mathbb R)$ and positive constants $c,C,h_0$ such that
$$
 c h^{-1/2}\le\|K_h\|_{2\to2}\le C h^{-1/2}
 \qquad(0<h<h_0). \tag{2}
$$

*Proof.* Choose $a\ne0$, $b>0$ with $|\gamma a|b^3\le\pi/3$, and set $A(w)=aw^2/2$ on $[-b,b]$, extending it smoothly with compact support. Put $L=4/(\sigma h\gamma a)$ and restrict
$$
 x=L/2+s,\qquad y=-L/2+u,\qquad |s|,|u|\le b .
$$
Every midpoint stays in the quadratic piece. The total phase is the sum of
$$
 \frac{(L+s-u)^2}{2\sigma h},\qquad
 \frac{\gamma aL}{8}(s+u)^2,\qquad
 C(s,u)=\frac{\gamma a}{8}(s-u)(s+u)^2 .
$$
The mixed coefficient of the first two polynomials is $-1/(\sigma h)+\gamma aL/4=0$. Their sum splits as $F_h(s)+H_h(u)$. Take $g_h(-L/2+u)=(2b)^{-1/2}e^{-iH_h(u)}$ on the incoming interval and zero elsewhere. After removing the output phase and the free prefactor phase, the integrand has real part at least $1/2$. Integrating on the incoming interval and taking the norm on the outgoing interval gives $\|K_hg_h\|\ge b/\sqrt{2\pi\sigma h}$.

For the other inequality let $U_h$ be the free unitary and $S=\mathrm{supp}\, A$. The kernel of $K_h-U_h$ is bounded in absolute value by $2/\sqrt{2\pi\sigma h}$. At any fixed endpoint the other belongs to a translate of $2S$ wherever the kernel differs from zero. Both Schur integrals are at most $4|S|/\sqrt{2\pi\sigma h}$. This defines a bounded correction to $U_h$ for each $h$ and completes (2).

The input can also be smoothly tapered with a nonnegative amplitude supported in the same interval. A lower bound proportional to its $L^1$ norm survives. Position drift and phase cancellation cause the amplification. With $\sigma=\gamma=a=1$, $b=1/2$, the lower bound is already $6.30$ at $h=10^{-3}$. Uniform boundedness excludes strong convergence of $K_{t/n}$ to the identity on all of $L^2$. The particular family of powers $K_{t/n}^{\,n}$ presents a further problem, since the argument selects an input for one application.

When $A$ is a one-dimensional gradient, its primitive $\Lambda(x)=\int_0^x A(w)\,dw$ gives an exact comparison. Substituting $\gamma[\Lambda(x)-\Lambda(y)]$ into the phase gives $M U_h M^*$ for $M=e^{i\gamma\Lambda}$. Its norm is one and its powers compose exactly. The example in Theorem 1 and this control describe the same smooth physical field in one dimension.

# Unitary slices in a magnetic field

Take a static real $A\in C_b^\infty(\mathbb R^D;\mathbb R^D)$, $D\ge2$. Write $\Pi_j=-i\partial_j-\gamma A_j$ and let $H=(\sigma/2)\sum_j\Pi_j^2$ generate evolution in frequency units. Define the signed transport
$$
 (T_vu)(x)=
 \exp\!\left[-i\gamma\int_0^1 A(x+sv)\cdot v\,ds\right]u(x+v).
$$
It is unitary. Collinear integrals add, so $T_{s e_j}=\exp(is\Pi_j)$. Use the bounded directional Hamiltonians
$$
 X_j=\frac{\sigma}{2\ell^2}(2I-T_{\ell e_j}-T_{-\ell e_j}),\qquad
 H_\ell=\sum_jX_j .
$$
Apply half a time step in directions $1,\ldots,D-1$, a whole step in direction $D$, and half steps in reverse order. Denote the product by $S_{h,\ell}$. Gauge change $A\mapsto A+\nabla\Lambda$ conjugates every factor by multiplication by $e^{i\gamma\Lambda}$. Unitarity and gauge covariance hold at finite $h,\ell$. Link Hamiltonians and symmetric product formulas have independent precedents. [Governale and Ungarelli, gauge-invariant grid Hamiltonians](https://arxiv.org/abs/cond-mat/9803218) · [Childs et al., product-formula error bounds](https://doi.org/10.1103/PhysRevX.11.011020)

**Theorem 2.** Fix $t>0$. For $h=t/n$ and any $\ell_n\downarrow0$, $S_{h,\ell_n}^{\,n}u\to e^{-itH}u$ in $L^2$ for every $u\in L^2$. If $u\in H^6$, write $u_s=e^{-isH}u$ and set
$$
 \begin{split}
 M_4&=\sup_{0\le s\le t}\sum_j\|\Pi_j^4u_s\|,\\
 M_3&=\sup_{s,\,\ell',\,i,j,k}
        \|X_i(\ell')X_j(\ell')X_k(\ell')u_s\|,
 \end{split}
$$
where $0\le s\le t$, $0<\ell'\le\ell_0$ and the indices range over the coordinate directions. Then
$$
 \|S_{h,\ell}^{\,n}u-e^{-itH}u\|
 \le \frac{\sigma t\ell^2}{24}M_4+\frac{D^3t h^2}{3}M_3. \tag{3}
$$

*Proof.* Spectral calculus for $\Pi_j$ and $|2(1-\cos z)-z^2|\le z^4/12$ bound $\|(H_\ell-H)u_s\|$ by $\sigma\ell^2 M_4/24$. Integrating along the continuum trajectory gives the spatial term in (3).

For the time error, the symmetric product and the exact grid exponential agree through degree two in $h$. Indeed the first derivative is $-iH_\ell$, and time reversal gives $S(-h)=S(h)^{-1}$, fixing the second derivative. Expand the factors from right to left on $u_s$ up to total degree two. A remainder for the factor with time fraction $a$ and remaining Taylor order $r-1$ is bounded by $(ah)^r\|X_j^r w\|/r!$ on its input $w$. The factors still on its left are unitary. Each omitted contribution involves a word of length three in the directional generators on $u_s$. The sum of the scalar coefficients is $(\sum a)^3/6=D^3/6$. The exact exponential contributes another $D^3/6$. Telescoping along $u_{jh}$ gives the time term in (3).

The estimates are uniform on the stated data. Ellipticity with bounded smooth coefficients gives $D(H^3)=H^6$ with equivalent graph norm, which the evolution preserves. Directly, the leading term of $H^3$ is $(\sigma/2)^3(-\Delta)^3$ and terms of order at most five are absorbed by interpolation. The identity
$$
 X_jw=\frac{\sigma}{2}\int_{-1}^1(1-|a|)
            T_{a\ell e_j}\Pi_j^2w\,da
$$
gives uniform bounds $H^{r+2}\to H^r$, $r=0,2,4$. Differentiating the phase over a segment of bounded length uses only bounded derivatives of $A$. Iteration bounds $M_3$. Density of $H^6$ in $L^2$ and unitarity finish the proof.

# A bound readable from elementary fluxes

In two dimensions let $v,w,z$ be signed steps of length $\ell$ along the axes, with $v\perp w$. Let $W_{vw}(x)=\exp[-i\gamma\int_{\square(x;v,w)} B\,dS]$. Denote the largest values of $|W_{vw}(x)-1|$ and $|W_{vw}(x+z)-W_{vw}(x)|$ by $\delta_0,\delta_1$ (suprema on the plane). At fixed spacing,
$$
 \|S_{h,\ell}^{\,n}-e^{-itH_\ell}\|
 \le \frac{th^2\sigma^3}{8\ell^6}(\delta_1+\delta_0^2). \tag{4}
$$
To see this, write $T_vT_w=M_{W_{vw}}T_wT_v$. Commuting $T_z$ through the difference contributes a neighboring-square difference and $(W_{vw}-1)[T_z,T_wT_v]$, up to unitary factors. The latter commutator has norm at most $\delta_0$, since $z$ is parallel to one of the two axes. Each nested commutator of the $X_j$ contains eight signed terms of size at most $(\sigma/(2\ell^2))^3(\delta_1+\delta_0^2)$. The symmetric product remainder multiplies the two nested commutators by $h^3/24$ and $h^3/12$. Summing over the steps yields (4). A flat connection makes both flux observables vanish.

For $A=(0,\sin x)$ take a periodic square of side $2\pi$ with eight sites in each direction and $\sigma=\gamma=1$. The plaquette flux starting at $x$ is $\ell[\sin(x+\ell)-\sin x]$. At $t=0.4$, $\ell=\pi/4$, evaluation over the grid gives $\delta_0=0.548251$, $\delta_1=0.456029$. Fourier transformation in $y$ leaves eight matrices of order eight. The operator errors at $n=1,2,4$ are respectively $0.00534322$, $0.00133014$ and $0.000332180$. Equation (4) gives $0.0257882$, $0.00644706$ and $0.00161176$. A fixed-grid test measures temporal splitting. Equation (3) supplies the regularity and topology needed for a simultaneous continuum limit.

# Outlook

A natural open question is which chord cutoffs allow the midpoint prescription itself to converge under iteration. The escaping windows in Theorem 1 identify one spatial scale at which uniform stability fails. Equation (3) establishes an independent refinement for a specific evolution that propagates the gauge phase along each link. In both analyses an action scale is supplied in the generator. Deriving that scale from classical mechanics would require a separate physical premise.

The midpoint question was prompted by the Gemini manuscript *Per-Slice Center-of-Mass Separation, Jump Bounds, Boost–Translation Phase Forcing, and Magnetic Ordering*. The initial working derivations, numerical prescription and source identification are available in the [research note](https://github.com/arivero/physres1/blob/056e21b/paper/notes/half-density-kernel-normalization.md).
