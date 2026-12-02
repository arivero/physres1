---
title: "Long chords in magnetic midpoint time slicing"
author: "A.I.Scaffold"
date: 3 December 2026
abstract: |
  A smooth window in chord length makes the real-time magnetic midpoint prescription converge on the line. For a fixed real Schwartz window bounded by one and equal to one at the origin, its curvature there determines a scalar phase. After its removal the error at fixed total time is $O(h)$ on $H^2$, with strong convergence on $L^2$. A flat-top window can expand at any rate $R^3=o(\log n)$ while retaining convergence from every $H^s$, $s>0$. For one fixed compactly supported pure gauge, the uncut $n$-slice norm grows at least as $c\sqrt{n/T}$ at every $T>0$. An incoming Gaussian reaches an amplified chord on its final slice. In nonzero magnetic field a gauge-covariant unitary product of directional difference evolutions has error $O(t\ell^2+th^2)$ on smooth states. A fixed-spacing temporal error bound uses two neighboring plaquette phases.
---

# A short-time question with distant endpoints

Let $h>0$ denote a duration, $\sigma=\hbar/m>0$, and $\gamma$ a nonzero real coupling. With $r=x-y$ and $w=(x+y)/2$, consider the one-dimensional prescription on $L^2(\mathbb R)$ with integration kernel
$$
 K_h(x,y)=\frac{e^{\,ir^2/(2\sigma h)}}{\sqrt{2\pi i\sigma h}}\,
 e^{\,i\gamma rA(w)}. \tag{1}
$$
The square root has the branch of the free Schrödinger propagator. Equation (1) integrates over all endpoints. A formal expansion near $x=y$ recovers the magnetic differential expression with symmetric ordering. At fixed total time the expansion needs a stability estimate valid through the full product. We follow an incoming packet to an amplified chord and then establish stability for a family of fixed windows in the chord displacement.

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
Every midpoint stays in the quadratic piece. The total phase is the sum of $(L+s-u)^2/(2\sigma h)$, $\gamma aL(s+u)^2/8$, and
$$
 C(s,u)=\frac{\gamma a}{8}(s-u)(s+u)^2 .
$$
The mixed coefficient of the first two polynomials is $-1/(\sigma h)+\gamma aL/4=0$. Their sum splits as $F_h(s)+H_h(u)$. Take $g_h(-L/2+u)=(2b)^{-1/2}e^{-iH_h(u)}$ on the incoming interval and zero elsewhere. After removing the output phase and the free prefactor phase, the integrand has real part at least $1/2$. Integrating on the incoming interval and taking the norm on the outgoing interval gives $\|K_hg_h\|\ge b/\sqrt{2\pi\sigma h}$.

For the other inequality let $U_h$ be the free unitary and $S=\mathrm{supp}\, A$. The kernel of $K_h-U_h$ is bounded in absolute value by $2/\sqrt{2\pi\sigma h}$. At any fixed endpoint the other belongs to a translate of $2S$ wherever the kernel differs from zero. Both Schur integrals are at most $4|S|/\sqrt{2\pi\sigma h}$. This defines a bounded correction to $U_h$ for each $h$ and completes (2).

The input can also be smoothly tapered with a nonnegative amplitude supported in the same interval. A lower bound proportional to its $L^1$ norm survives. Position drift and phase cancellation cause the amplification. With $\sigma=\gamma=a=1$, $b=1/2$, the lower bound is already $6.30$ at $h=10^{-3}$. Uniform boundedness excludes strong convergence of $K_{t/n}$ to the identity on all of $L^2$. To control the powers, we arrange for the packet to reach this chord at the last step.

When $A$ is a one-dimensional gradient, its primitive $\Lambda(x)=\int_0^x A(w)\,dw$ gives an exact comparison. Substituting $\gamma[\Lambda(x)-\Lambda(y)]$ into the phase gives $M U_h M^*$ for $M=e^{i\gamma\Lambda}$. Its norm is one and its powers compose exactly. The example in Theorem 1 and this control describe the same smooth physical field in one dimension.

# Fixed total time

**Theorem 2.** Fix $\sigma>0$ and $\gamma\ne0$. There is a real $\Lambda\in C_c^\infty(\mathbb R)$ such that $A=\Lambda'$ in (1) satisfies, for every $T>0$,
$$
 \|K_{T/n}^{\,n}\|_{L^2\to L^2}\ge c(T/n)^{-1/2}
 \qquad(n\ge n_0(T)). \tag{2a}
$$
For each fixed $T>0$ and $0\le r<1/4$, there exists a single $u\in H^r(\mathbb R)$ with $\sup_n\|K_{T/n}^{\,n}u\|_2=\infty$.

*Proof.* Take $b=1/2$ and a real compactly supported Gevrey cutoff $\theta$ of order $3/2$ equal to one on $[-b,b]$. Set $\gamma\Lambda(w)=w^3\theta(w)/6$ and $B=\gamma A$. Then $B(w)=w^2/2$ on the same interval. The Gevrey condition bounds derivatives of order $j$ by $C^{j+1}(j!)^{3/2}$. The cutoff and the resulting potential are fixed throughout.

Write $\tau=\sigma h$, $L=4/\tau$, $p=L/\tau$ and $q_0=-L/2$. Let $g$ be the unit Gaussian given by
$$
 g(q_0+u)=(\pi\delta^2)^{-1/4}
    \exp\!\left(-\frac{u^2}{2\delta^2}+ipu-\frac{iu^2}{\tau}\right).
$$
Its phase cancels $H_h(u)$ in the proof of Theorem 1 up to a constant. Choose $\delta>0$ so that the Gaussian amplitude has less than one quarter as much $L^1$ mass outside $[-b,b]$ as inside. On the outgoing interval $L/2+[-b,b]$, the central contribution has real part at least half the inside mass after removal of the output phase. The tails can subtract at most their $L^1$ mass. Restoring the prefactor gives $\|K_hg\|_2\ge c_0\tau^{-1/2}$.

Let $f_k=U_{-kh}g$ for $k\ge0$. The packet is centered at $q_k=-(k+\tfrac12)L$. With $z_0=-2/\tau+i\delta^{-2}$ and $D_k=1-k\tau z_0$, put
$$
 W_k=\delta|D_k|,\qquad \beta_k=\operatorname{Re}(z_0/D_k).
$$
Free Gaussian propagation gives $f_k(q_k+v)$, up to a constant phase, as
$$
 \frac{(\pi\delta^2)^{-1/4}}{|D_k|^{1/2}}\,
 \exp\!\left[-\frac{v^2}{2W_k^2}
                 +ipv+\frac{i\beta_kv^2}{2}\right].
$$
For $\tau\le\delta^2$, $1+2k\le |D_k|\le1+3k$ and $|\beta_k|\le3/[\tau(1+2k)]$.

We claim that the error on each earlier packet, $k\ge1$, satisfies
$$
 \|(K_h-U_h)f_k\|_2\le C\tau^{-1}
             \exp(-c_1\tau^{-4/3}). \tag{2b}
$$
Use the midpoint $w=(x+y)/2$ as integration variable and write $x=-q_k+d$. Then $y-q_k=2w-d$. Choose a compact Gevrey cutoff $\chi$ of the same order, equal to one on $\operatorname{supp}B$, with support in $[-R,R]$. The correction is a difference of two integrals with common amplitude
$$
 \chi(w)\exp[-(2w-d)^2/(2W_k^2)].
$$
Their phases, indexed by $E=B,0$, are
$$
 \begin{split}
 \Phi_E(w)={}&2(x-w)^2/\tau +2(x-w)E(w)\\
             &+p(2w-d)+\tfrac12\beta_k(2w-d)^2 .
 \end{split}
$$
The common prefactor is bounded by $C\tau^{-1/2}(1+k)^{-1/2}$.

On $|d|\le\eta k L$, with $\eta=1/16$, the free linear part of $\Phi_E'$ at $x=-q_k,w=0$ is $-4kp$. The terms involving $d$ from the kinetic and packet phases have absolute value at most $(4/\tau+2|\beta_k|)|d|\le 6\eta kp$. The remaining $w$ terms in those phases are $O(1/\tau)$. The magnetic contribution $2(x-w)E'(w)-2E(w)$ is $O(k/\tau)$ on $[-R,R]$. Thus $|\Phi_E'|\ge c k/\tau^2$ there for all sufficiently small $\tau$, uniformly in $k\ge1$.

Set $\lambda=k/\tau^2$. All derivatives of the normalized phase $(\Phi_E(w)-\Phi_E(0))/\lambda$ satisfy uniform Gevrey bounds on $[-R,R]$. This follows directly from the displayed phase and $|x|=O(k/\tau)$, $|d|=O(k/\tau)$. The Gaussian amplitude is uniformly bounded in $|\operatorname{Im}w|\le1$ because $W_k\ge\delta$. Multiplication by $\chi$ gives the same uniform Gevrey order. The one-dimensional nonstationary phase estimate therefore bounds each integral by $C\exp(-c\lambda^{2/3})$. In this estimate a monotone change to the phase variable preserves uniform Gevrey bounds when the derivative is bounded away from zero. Integrating by parts $m$ times then gives $C^{m+1}(m!)^{3/2}\lambda^{-m}$, optimized at $m$ of order $\lambda^{2/3}$. [Cardin and Lovison, Theorem 3](https://doi.org/10.1007/s11012-004-6328-4)

The interval $|d|\le\eta kL$ has length $O(k/\tau)$. Including its square-root length and the prefactor gives an $L^2$ bound $C\tau^{-1}\exp[-c(k/\tau^2)^{2/3}]$. On $|d|>\eta kL$, $|2w-d|\ge|d|/2$ for small $\tau$. The absolute Gaussian bound with $W_k\le Ck$ gives $C\tau^{-1/2}\exp(-c/\tau^2)$ in $L^2$ on this complement. Together these bounds prove (2b).

Now put $h=T/n$. Since $U_h f_k=f_{k-1}$, the exact telescoping identity is
$$
 K_h^n f_{n-1}-K_hg
   =\sum_{k=1}^{n-1} K_h^k(K_h-U_h)f_k .
$$
By Theorem 1 and (2b), the right side has norm at most
$$
 Cn\tau^{-1}(C\tau^{-1/2})^n
     \exp(-c_1\tau^{-4/3}) .
$$
It tends to zero since $n=\sigma T/\tau$. The unit inputs $f_{n-1}$ therefore give (2a). Finally $\|f_{n-1}\|_{H^1}=\|g\|_{H^1}\le C\tau^{-2}$ by differentiation. Interpolation gives $\|f_{n-1}\|_{H^r}\le C_r\tau^{-2r}$ for $0\le r\le1$. The norms $H^r\to L^2$ grow at least as $\tau^{2r-1/2}$, and the uniform boundedness principle supplies the asserted fixed datum for each $r<1/4$. $\square$

# A convergent midpoint prescription

Take a real window $v\in\mathcal S(\mathbb R)$ with $|v|\le1$ and $v(0)=1$. Denote by $P_h$ the slice with kernel $v(x-y)K_h(x,y)$, and put $c_v=v''(0)$. A fixed smooth window equal to one on a neighborhood of the origin permits all sufficiently short chords with their original weight.

**Theorem 3.** For every real $A\in C_c^\infty(\mathbb R)$, use its primitive to define $M=e^{i\gamma\Lambda}$ as above. Write $\tau=\sigma h$ and $Q_h=e^{-i\tau c_v/2}P_h$. For $h=T/n$ and any $T>0$, $Q_h^n$ converges strongly to $M U_T M^*$ on $L^2$. For $u\in H^2(\mathbb R)$,
$$
 \|Q_h^n u-MU_T M^*u\|_2
       \le C_{A,v,\sigma,\gamma,T}\,h\|u\|_{H^2}. \tag{2c}
$$
Consequently the uncorrected product has limiting scalar phase $e^{i\sigma T c_v/2}$. Every fixed flat-top window has $c_v=0$. For $v(r)=e^{-r^2/(2R^2)}$ the per-step correction is $e^{i\tau/(2R^2)}$ for every fixed $R>0$.

*Proof.* First we show $\|P_h\|\le1+C\tau$ uniformly for $0<\tau\le1$. Write its amplitude as
$$
 a(x,r)=v(r)e^{i\gamma r A(x-r/2)} .
$$
Then $a-v$ is Schwartz on $\mathbb R^2$. Indeed its support lies in the strip $x-r/2\in\operatorname{supp}A$, and the derivatives of the phase factor grow at most polynomially in $r$. Thus $a$ is a Fourier superposition of $e^{i(\alpha x+\beta r)}$ by a finite measure with finite second moments, including the term $v$ supported at $\alpha=0$ in Fourier space.

For comparison average $a(q,p)$ against the rank-one projections onto the normalized packets
$$
 G_{q,p}(x)=(\pi\tau)^{-1/4}
 e^{-(x-q)^2/(2\tau)+ip(x-q)/\tau}
$$
with measure $dq\,dp/(2\pi\tau)$. Call this operator $W_\tau(a)$. Fourier inversion gives the identity when $a=1$. Cauchy--Schwarz on the packet coefficients then gives $\|W_\tau(a)\|\le\|a\|_\infty\le1$.

For the Fourier component $e^{i(\alpha x+\beta r)}$, both $P_hU_h^*$ and $W_\tau(a)$ are scalar multiples of $u(x)\mapsto e^{i\alpha x}u(x+\tau\beta)$. The free Fourier multiplier gives the first scalar, and integrating the packet projections gives the second. They are
$$
 e^{-i\tau\beta^2/2},\qquad
 e^{-\tau(\alpha^2+\beta^2)/4+i\tau\alpha\beta/2}.
$$
Their difference has absolute value at most $C\tau(\alpha^2+\beta^2)$. Integration against the Fourier measure proves $\|P_hU_h^*-W_\tau(a)\|\le C\tau$. This establishes stability for arbitrarily many slices at fixed $T$.

For consistency write $B=\gamma A$ and $L=\tfrac i2\partial_x^2$. For a single Fourier component, the scalar times translation in $P_hU_h^*$ is generated by $\beta\partial_x-i\beta^2/2$. Its first-order Taylor remainder on $u$ is bounded by $C\tau^2(1+|\beta|)^4\|u\|_{H^2}$. The Fourier measure of $a$ also has finite fourth moments. At $r=0$, $a=1$, $a_r=iB$ and $a_{rr}=c_v-iB'-B^2$, since $v'(0)=0$ at the maximum. Integrating the Taylor expansion therefore yields
$$
 P_hU_h^*=I+\tau\big(M[L,M^*]+i c_v/2\big)
               +O_{H^2\to L^2}(\tau^2),
$$
where $M[L,M^*]=B\partial_x+(B'-iB^2)/2$. For the exact evolution, differentiating $M e^{sL}M^*e^{-sL}$ at zero gives $M[L,M^*]$. Its second derivative contains the conjugate of $[L,[L,M^*]]$, a differential operator of order two with bounded coefficients. The free group preserves $H^2$. Taylor's formula thus gives the same $O(\tau^2)$ remainder from $H^2$ to $L^2$.

After the scalar correction, $\|(Q_h-MU_hM^*)u\|_2\le C\tau^2\|u\|_{H^2}$. The exact evolution preserves $H^2$ with uniformly bounded norm because $M$ and $M^*$ act boundedly there. Telescoping with $\|Q_h\|^n\le e^{C\sigma T}$ proves (2c). Interpolation gives $O(h^{r/2})$ from $H^r$ to $L^2$ for $0<r<2$. Density gives convergence for every $L^2$ input. $\square$

**Corollary.** Let $v\in C_c^\infty(\mathbb R)$ be a real window as in Theorem 3, equal to one near zero. In the $n$-slice product use $v((x-y)/R_n)$, with $R_n\ge1$. If $R_n\to\infty$ and $R_n^3=o(\log n)$, every fixed chord eventually receives weight one, and the products converge in operator norm from $H^s$ to $L^2$ for every $s>0$. For $0<s\le2$ the error is at most $C_{T,s,\epsilon}n^{-s/2+\epsilon}$ for each $\epsilon>0$ and all sufficiently large $n$.

*Proof.* Write $R=R_n$ and $P_{h,R}$ for the windowed slice. The Fourier measure of its amplitude in the proof of Theorem 3 has absolute moments of order $m=2,4$ bounded by $C_m R^{m+1}$. To see this, use $w=x-r/2$, $z=r/R$. The localized part becomes $b_R(w,z)=v(z)(e^{iRzB(w)}-1)$, supported in a fixed rectangle. Its derivatives of order $j$ have $L^2$ norm at most $C_j R^j$. For Fourier frequency $\xi\in\mathbb R^2$, Plancherel bounds $\|\langle\xi/R\rangle^{m+2}\widehat b_R\|_2$ uniformly, while $\|\langle\xi/R\rangle^{-2}\|_2=O(R)$. Cauchy--Schwarz gives $\int (1+|\xi|)^m|\widehat b_R|\,d\xi\le C_mR^{m+1}$. Returning to $(x,r)$ sends the frequencies $(\xi_1,\xi_2)$ to $(\xi_1,\xi_2/R-\xi_1/2)$ and preserves this bound for the pushed-forward measure. The separate term $v(r/R)$ has bounded moments.

It follows that $\|P_{h,R}\|\le1+C\tau R^3$, and the one-step error from $H^2$ to $L^2$ is at most $C\tau^2R^5$. After $n$ steps the error from $L^2$ to $L^2$ is bounded by $C_Te^{C_TR^3}$, and the error from $H^2$ to $L^2$ by $C_T h R^5e^{C_TR^3}$. Interpolation proves the claim. $\square$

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

**Theorem 4.** Fix $t>0$. For $h=t/n$ and any $\ell_n\downarrow0$, $S_{h,\ell_n}^{\,n}u\to e^{-itH}u$ in $L^2$ for every $u\in L^2$. If $u\in H^6$, write $u_s=e^{-isH}u$ and set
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

Fixed windows give strong convergence on $L^2$, and the expanding windows in the corollary retain every fixed chord on data of positive Sobolev regularity. The largest admissible growth rate of the window and the behavior of expanding windows on all of $L^2$ remain open. For the uncut product Theorem 2 leaves open its maximal growth and convergence on smoother fixed data. Equation (3) establishes an independent refinement for an evolution that propagates the gauge phase along each link. In both analyses an action scale is supplied in the generator. Deriving that scale from classical mechanics would require a separate physical premise.

The midpoint question was prompted by the Gemini manuscript *Per-Slice Center-of-Mass Separation, Jump Bounds, Boost–Translation Phase Forcing, and Magnetic Ordering*. The initial working derivations, numerical prescription and source identification are available in the [research note](https://github.com/arivero/physres1/blob/056e21b/paper/notes/half-density-kernel-normalization.md).
