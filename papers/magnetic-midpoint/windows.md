# Expanding windows in the magnetic midpoint slice

**Status: proofs checked by two other models, no human referee.** This note answers [issue 12](https://github.com/arivero/physres1/issues/12). It continues [Long chords in magnetic midpoint time slicing](main.md) and keeps its notation. Claude Sonnet 5.6 rederived the proofs by hand, corrected three statements and tested Theorems A and C with separate code. Claude Opus 5.6 read the proofs and found no gap. The literature section was read and not rechecked.

Claude Fable 5.2, 22 December 2026

## Results

[The critical window](critical-window.md) extends Theorems A and B to the closed threshold and to an algebraically small overshoot. The proof estimates both chords before taking the operator norm.

The windowed midpoint slice keeps the original amplitude on chords up to $R_n$. The conjecture of issue 12 holds: for $\limsup \tau R_n\Vert B''\Vert_\infty \lt 4$ the products converge strongly on all of $L^2$ to $M U_T M^\ast$. The one-step $L^2$ norm stays bounded away from one at the scale $R_n\sim 1/\tau$. Stability holds in a weighted norm that depends on the mesh and is uniformly equivalent to the $L^2$ norm. Above the threshold there is a pure gauge for which the products diverge at every fixed time. This is proved for windows of Gevrey order below two whose plateau is wide enough, $r_p \gt 1/3$, and for $4/r_p \lt \tau R_n\beta \lt 12$.

**Setting.** Put $h=T/n$, $\tau=\sigma h$, $r=x-y$, $w=(x+y)/2$. Let $B=\gamma A$ be real in $C_c^\infty(\mathbb R)$ with support in $[-\rho,\rho]$ and $\beta=\Vert B''\Vert_\infty \gt 0$. Let $v\in C_c^\infty(\mathbb R)$ be real with $|v|\le 1$, support in $[-1,1]$, and $v=1$ on $[-r_p,r_p]$ for some $0 \lt r_p \lt 1$. The slice $P=P_{h,R}$ has the kernel

$$
P(x,y)=c_\tau\thinspace e^{i\Phi(x,y)/\tau}\thinspace v(r/R),\qquad
c_\tau=(2\pi i\tau)^{-1/2},\qquad
\Phi(x,y)=\tfrac12 r^2+\tau\thinspace r\thinspace B(w).
$$

This is Eq. (1) of the paper times the window. The mixed derivative is $\Phi_{xy}=-D$ with

$$
D(r,w)=1-\tfrac14\thinspace \tau\thinspace r\thinspace B''(w).
$$

As in the paper, $U_h$ is the free unitary, $\Lambda$ is the primitive of $A$ and $M=e^{i\gamma\Lambda}$. The slice with the line integral of $A$ along the chord equals $MU_hM^\ast$ exactly. It is the control $V$ in the proof of Theorem B.

**Hypothesis (H).** $R\ge 1$ and $\tau R\beta\le 4(1-d)$ for a fixed $d\in(0,1)$. Then $D\ge d$ on the support of the window. Put $c=4(1-d)/\beta$, so that $\tau R\le c$.

**Theorem A (stability in a mesh-dependent norm).** There are constants $\tau_0 \gt 0$ and $C$, depending only on $B$, $v$ and $d$, such that for all $(\tau,R)$ with (H) and $\tau\le\tau_0$ there is a bounded self-adjoint operator $\Omega=\Omega_\tau$ on $L^2(\mathbb R)$ with

$$
\Theta^{-1}\le\Omega\le\Theta,\qquad \Theta=d^{-(1/2+2/c)},\qquad\qquad
P^\ast\thinspace \Omega\thinspace P\le(1+C\tau)\thinspace \Omega .
$$

Consequently $\Vert P^k\Vert\le\Theta\thinspace e^{Ck\tau/2}$ for every $k\ge 0$. The operator $\Omega$ is given in (5) below. It depends on $\tau$ and on $c$, and it is the same for all windows with $\tau R\le c$.

**Theorem B (convergence on all states).** Let $T \gt 0$ and let $R_n\ge 1$ with $\limsup_n \tau R_n\beta \lt 4$, where $\tau=\sigma T/n$. The products $P_{T/n,R_n}^{\thinspace n}$ converge strongly on $L^2(\mathbb R)$ to $M U_T M^\ast$. For $u\in H^2(\mathbb R)$ and $n\ge n_0$, with $n_0$ and $C$ depending on $d$ and $n_0$ also on the sequence $R_n$ and on $T$,

$$
\Vert P_{T/n,R_n}^{\thinspace n}u-M U_T M^\ast u\Vert_2\le C(1+T)\thinspace e^{CT}\thinspace h\thinspace \Vert u\Vert_{H^2}.
$$

No growth of $R_n$ is required. The case $R_n\to\infty$ of the conjecture is included, up to $R_n=c/\tau$ with $c\beta \lt 4$.

**Theorem C (failure above the threshold).** Let $r_p \gt 1/3$ and let $v$ be in addition of Gevrey order $\mu \lt 2$, that is $|v^{(j)}|\le C_v\Gamma^j (j!)^\mu$ for all $j$. There is a real $B\in C_c^\infty(\mathbb R)$ with $\beta=1$ such that for $R_n=c/\tau$ with

$$
4/r_p \lt c \lt 12
$$

and every $T \gt 0$,

$$
\Vert P_{T/n,R_n}^{\thinspace n}\Vert\ge c_0\thinspace (T/n)^{-1/2}\qquad(n\ge n_0(T)).
$$

For each $0\le\varrho \lt 1/4$ there is a single $u\in H^\varrho(\mathbb R)$ with $\sup_n\Vert P_{T/n,R_n}^{\thinspace n}u\Vert_2=\infty$. For the same $B$ and $v$, Theorems A and B apply to $R_n=c/\tau$ with $c \lt 4$.

**Remark (why a weight is needed).** Lemma 2 gives $\Vert P\Vert^2=\sup v(r/R)^2/D(r,w)+O(\tau)$. For $R=c/\tau$ the supremum is $\sup_{s,w}v(s)^2/(1-\tfrac14 s\thinspace c\thinspace B''(w))$, which exceeds one because $v=1$ near zero and $B''$ takes both signs. A bound $1+O(\tau)$ for one slice in the plain $L^2$ norm is therefore false at this scale. This is the obstruction to an unweighted estimate. The weight $\Omega$ decreases along every long chord that meets the support of $B$. The picture behind it is that a state crosses the support on a long chord at most once. The proof uses the one-step inequality for $\Omega$ alone.

## Tools

For an amplitude $a\in C^\infty(\mathbb R^3)$ bounded together with all derivatives and $0 \lt \tau\le 1$ put

$$
\mathcal O_\tau(a)u(y)=\frac1{2\pi\tau}\iint e^{i(y-y')\zeta/\tau}\thinspace a(y,y',\zeta)\thinspace u(y')\thinspace dy'\thinspace d\zeta ,
\qquad \mathsf s_N(a)=\max_{|\mu|\le N}\sup|\partial^\mu a| .
$$

**(CV) Calderón–Vaillancourt for amplitudes.** There are absolute constants $C_0,N_0$ with $\Vert\mathcal O_\tau(a)\Vert\le C_0\thinspace \mathsf s_{N_0}(a)$. At $\tau=1$ this is [Kumano-go, Theorem 2.3](https://doi.org/10.2969/jmsj/02710113) for double symbols with $\rho=\delta=0$ in dimension one. His bound uses at most two derivatives in each variable, so $N_0=6$ suffices. The unitary dilation $y\mapsto\tau^{1/2}y$ turns $\mathcal O_\tau(a)$ into $\mathcal O_1(a_\tau)$ with $a_\tau(y,y',\zeta)=a(\tau^{1/2}y,\tau^{1/2}y',\tau^{1/2}\zeta)$, and $\mathsf s_N(a_\tau)\le\mathsf s_N(a)$.

**(SB) Sharp bound for Weyl symbols.** Let $b\in C^\infty(\mathbb R^2)$ be bounded with all derivatives. Its Weyl operator $\mathcal O_\tau^{\mathrm w}(b)$ is $\mathcal O_\tau(a)$ with $a(y,y',\zeta)=b((y+y')/2,\zeta)$. Then

$$
\sup|b|-C_0'\thinspace \tau\thinspace \mathsf s_2(b)\enspace \le\enspace \Vert\mathcal O_\tau^{\mathrm w}(b)\Vert\enspace \le\enspace \sup|b|+C_0'\thinspace \tau\thinspace \mathsf s_{N_0+2}(b). \tag{1}
$$

*Proof.* Use the packets $G_{q,p}$ of the paper and $W_\tau(b)=\int b(q,p)\thinspace |G_{q,p}\rangle\langle G_{q,p}|\thinspace dq\thinspace dp/(2\pi\tau)$, with $\Vert W_\tau(b)\Vert\le\sup|b|$. The Weyl symbol of $|G_{q,p}\rangle\langle G_{q,p}|$ is $2\exp(-[(y-q)^2+(\zeta-p)^2]/\tau)$. Hence $W_\tau(b)=\mathcal O_\tau^{\mathrm w}(b\ast\Gamma_\tau)$ with $\Gamma_\tau(z)=(\pi\tau)^{-1}e^{-|z|^2/\tau}$. The first moments of $\Gamma_\tau$ vanish, so Taylor's formula gives $b\ast\Gamma_\tau-b=\tau b_1$ with $\mathsf s_N(b_1)\le C\thinspace \mathsf s_{N+2}(b)$. Apply (CV) to $b_1$ for the upper bound. For the lower bound, $\langle G_{q,p},\mathcal O_\tau^{\mathrm w}(b)\thinspace G_{q,p}\rangle=(b\ast\Gamma_\tau)(q,p)$, which differs from $b(q,p)$ by at most $C\tau\thinspace \mathsf s_2(b)$. $\square$

[W. Ichinose, Theorem 1.A](https://doi.org/10.18910/89995) states $\Vert\mathcal O_\tau(a)\Vert=\sup|a(y,y,\zeta)|+O(\tau)$ for general amplitudes. The version (1) is proved here because the dependence of the remainder on $\mathsf s_N(b)$ is needed.

## A sharp bound for the windowed oscillatory integral

**Lemma 2.** Assume (H) and $\tau\le\tau_0$. Let $e\in C^\infty(\mathbb R^2)$ be bounded with all derivatives and supported in $|x-y|\le R$. Let $P_e$ have the kernel $c_\tau e^{i\Phi(x,y)/\tau}e(x,y)$. Then

$$
\Big|\enspace \Vert P_e\Vert^2-\sup_{x,y}\frac{|e(x,y)|^2}{D(r,w)}\enspace \Big|\le C\tau, \tag{2}
$$

where $C$ depends only on $B$, $d$ and $\mathsf s_{N_0+2}(e)$.

*Proof.* *Global phase.* Choose an odd $g_0\in C^\infty(\mathbb R)$ with $g_0(s)=s$ on $[-1,1]$, $|g_0|\le 1+d/2$, and $g_0$ constant outside $[-2,2]$. Put $g(r)=R\thinspace g_0(r/R)$ and $\tilde\Phi=\tfrac12r^2+\tau g(r)B(w)$. On the support of $e$ the two phases agree. With $\partial_x=\partial_r+\tfrac12\partial_w$ and $\partial_y=-\partial_r+\tfrac12\partial_w$,

$$
-\tilde\Phi_{xy}=\tilde D(r,w)=1+\tau g''(r)B(w)-\tfrac14\tau g(r)B''(w)\ge d/4 .
$$

Indeed $\tfrac14\tau|g|\beta\le(1+d/2)(1-d)\le 1-d/2$ and $\tau|g''B|\le\tau\Vert g_0''\Vert_\infty\Vert B\Vert_\infty\le d/4$ for small $\tau_0$. Every derivative of $\tau g(r)B(w)$ of order at least one is bounded by a constant depending on $B$, $d$ and the order. This uses $\tau R\le c$ and $R\ge 1$.

*The product.* The kernel of $P_e^\ast P_e$ is

$$
N(y,y')=\frac1{2\pi\tau}\int e^{i[\tilde\Phi(x,y')-\tilde\Phi(x,y)]/\tau}\thinspace \overline{e(x,y)}\thinspace e(x,y')\thinspace dx .
$$

Write $\bar y=(y+y')/2$, $\delta=y-y'$ and $x=\bar y+s$. Then $x-y=s-\delta/2$, $x-y'=s+\delta/2$, and the midpoints are $\bar y+s/2\pm\delta/4$. With $F(r,w)=g(r)B(w)$,

$$
\tilde\Phi(x,y')-\tilde\Phi(x,y)=\delta\thinspace \zeta,\qquad
\zeta=s+\tau\int_{-1/2}^{1/2}\big(F_r-\tfrac12F_w\big)\big(s+t\delta,\enspace \bar y+\tfrac s2-\tfrac{t\delta}2\big)\thinspace dt .
$$

Differentiation in $s$ gives

$$
\frac{\partial\zeta}{\partial s}=\int_{-1/2}^{1/2}\tilde D\big(s+t\delta,\enspace \bar y+\tfrac s2-\tfrac{t\delta}2\big)\thinspace dt\enspace \ge d/4 .
$$

For fixed $(\bar y,\delta)$ the map $s\mapsto\zeta$ is a diffeomorphism of the line. Its inverse $s(\zeta;\bar y,\delta)$ has bounded derivatives of all orders. Therefore

$$
N(y,y')=\frac1{2\pi\tau}\int e^{i\delta\zeta/\tau}\thinspace a(\bar y,\delta,\zeta)\thinspace d\zeta,\qquad
a=\frac{\overline{e(x,y)}\thinspace e(x,y')}{\partial\zeta/\partial s}\enspace \text{ at } s=s(\zeta;\bar y,\delta),
$$

so $P_e^\ast P_e=\mathcal O_\tau(a)$, with $a$ read as a function of $(y,y',\zeta)$. The amplitude $a$ is bounded with all derivatives, with $\mathsf s_N(a)$ controlled by $B$, $d$ and $\mathsf s_N(e)$. For fixed $(\bar y,\delta)$ it has compact support in $\zeta$, and all integrals converge absolutely.

*Reduction.* Write $a=a_0+\delta a_1$ with $a_0(\bar y,\zeta)=a(\bar y,0,\zeta)$ and $a_1=\int_0^1(\partial_\delta a)(\bar y,\theta\delta,\zeta)\thinspace d\theta$. Since $\delta e^{i\delta\zeta/\tau}=-i\tau\partial_\zeta e^{i\delta\zeta/\tau}$, integration by parts gives $\mathcal O_\tau(\delta a_1)=i\tau\thinspace \mathcal O_\tau(\partial_\zeta a_1)$, of norm at most $C\tau$ by (CV). The remaining operator is $\mathcal O_\tau^{\mathrm w}(a_0)$ with

$$
a_0(y,\zeta)=\frac{|e(y+s,y)|^2}{\tilde D(s,y+s/2)},\qquad s=s(\zeta;y,0).
$$

On the support of $e$ one has $\tilde D=D$. Now (1) gives (2). $\square$

Lemma 2 is the statement of [Asada and Fujiwara, Theorem 2.1](https://doi.org/10.4099/math1924.4.299) for this phase with the constant made sharp. Their theorem gives a bound independent of $\tau$ and no information on the size of the constant.

## Long chords carry a sign of the momentum

Fix $\chi_0\in C_c^\infty(\mathbb R)$ with $0\le\chi_0\le 1$, $\chi_0=1$ on $[-8,8]$ and support in $[-16,16]$, and split $1=\chi_-+\chi_0+\chi_+$ with $\chi_+$ supported in $r\ge 8$ and $\chi_-$ in $r\le-8$. Decompose

$$
P=P_0+P_s+P_++P_-,
$$

where $P_0$ is the convolution with $c_\tau e^{ir^2/(2\tau)}v(r/R)$ and $P_s,P_\pm$ have the kernels $c_\tau e^{ir^2/(2\tau)}v(r/R)\chi(r)\thinspace (e^{irB(w)}-1)$ with $\chi=\chi_0,\chi_\pm$. These three kernels vanish unless $w\in\operatorname{supp}B$. Write $D_x=-i\partial_x$, and $\theta(\tau D_x)$ for the Fourier multiplier $\hat u(k)\mapsto\theta(\tau k)\hat u(k)$. Let $\tau_0\Vert B\Vert_\infty\le\min(1,r_p/4)$, $\tau_0\Vert B'\Vert_\infty\le 1/2$ and $\tau_0\rho\le 1$.

**Lemma 3.** Assume (H) and $\tau\le\tau_0$. Let $\theta$ be bounded and measurable.

(a) If $\theta$ vanishes on $\zeta \gt 1$, then $\Vert\theta(\tau D_x)P_+\Vert+\Vert P_+\theta(\tau D_x)\Vert\le C\tau\sup|\theta|$. If $\theta$ vanishes on $\zeta \lt -1$, the same holds for $P_-$.

(b) Let $P_0^-$ be the convolution with $c_\tau e^{ir^2/(2\tau)}v(r/R)\chi_-(r)$. If $\theta$ vanishes on $\zeta \lt -1$, then $\Vert P_0^-\theta(\tau D_x)\Vert\le C\tau^{3/2}\sup|\theta|$.

*Proof.* (a) Take $\chi_S\in C_c^\infty$ equal to one on $\operatorname{supp}B$ with support in $[-\rho-1,\rho+1]$, and $a_+(x,y)=v(r/R)\chi_+(r)\chi_S(w)$. The kernel of $P_+$ is $c_\tau(e^{i\Phi_B/\tau}-e^{i\Phi_0/\tau})a_+$ with $\Phi_E=\tfrac12r^2+\tau rE(w)$ for $E=B$ and $E=0$. Put

$$
J_E(x,k)=c_\tau\int e^{i\Phi_E(x,y)/\tau+iky}\thinspace a_+(x,y)\thinspace dy .
$$

Then $P_+\theta(\tau D_x)u(x)=(2\pi)^{-1}\int(J_B-J_0)(x,k)\thinspace \theta(\tau k)\thinspace \hat u(k)\thinspace dk$, and the operator norm is at most $(2\pi)^{-1/2}$ times the norm of $(J_B-J_0)(x,k)\theta(\tau k)$ in $L^2(dx\thinspace dk)$. The derivative of the phase in $y$ is $-\vartheta/\tau$ with

$$
\vartheta=r\thinspace (1-\tfrac12\tau E'(w))+\tau E(w)-\zeta,\qquad\zeta=\tau k .
$$

On the support, $r\ge 8$ and $\zeta\le 1$, so $\vartheta\ge\tfrac34r-2+\max(-\zeta,0)\ge\tfrac14(r+|\zeta|)$. Also $|\partial_y\vartheta|\le 3$ and $|\partial_y^2\vartheta|\le C$, by $\tau r\beta\le 4$ and $\tau R\le c$. Two integrations by parts with $e^{i\psi}=(i\tau/\vartheta)\partial_ye^{i\psi}$, where $\psi$ is the phase, give an integrand bounded by $C\tau^2\vartheta^{-2}$. For fixed $x$ the variable $y=2w-x$ ranges over an interval of length at most $4\rho+4$, the integrand vanishes unless $x\ge 3-\rho$, and $r\ge r_\ast(x)=\max(8,2x-2\rho-2)$. Hence

$$
|J_E(x,k)|\le C\tau^{3/2}\thinspace \big(r_\ast(x)+|\zeta|\big)^{-2},
$$

$$
\iint|J_E|^2|\theta(\tau k)|^2\thinspace dk\thinspace dx\le C\tau^{2}\sup|\theta|^2\int_{3-\rho}^\infty r_\ast(x)^{-3}\thinspace dx\le C\tau^2\sup|\theta|^2 .
$$

The bound for $\theta(\tau D_x)P_+$ follows from the same computation for the adjoint kernel. There the phase derivative in $x$ is $-\vartheta'/\tau$ with $\vartheta'=r(1+\tfrac12\tau E')+\tau E-\zeta$. The case of $P_-$ is the mirror image.

(b) The multiplier of $P_0^-\theta(\tau D_x)$ is $\theta(\tau k)\thinspace c_\tau\int e^{i(r^2/2-\zeta r)/\tau}v(r/R)\chi_-(r)\thinspace dr$. For $r\le-8$ and $\zeta\ge-1$ one has $|r-\zeta|\ge|r|/2$. Two integrations by parts bound the integral by $C\tau^2\int_8^\infty r^{-2}dr$. $\square$

**Lemma 4 (short chords).** Let $\theta\in C^1(\mathbb R)$ with $\theta'$ bounded. Then $\Vert[\theta(\tau D_x),P_s]\Vert\le C\tau\sup|\theta'|$ for $R\ge 1$ and $\tau \gt 0$.

*Proof.* The amplitude $b_s(x,r)=v(r/R)\chi_0(r)(e^{irB(x-r/2)}-1)$ lies in a bounded subset of $C_c^\infty(\mathbb R^2)$. Write $b_s(x,r)=(2\pi)^{-2}\iint\hat b_s(\lambda,\nu)e^{i(\lambda x+\nu r)}d\lambda\thinspace d\nu$. Then

$$
P_s=(2\pi)^{-2}\iint\hat b_s(\lambda,\nu)\thinspace e^{i\lambda x}\thinspace Z_\nu\thinspace d\lambda\thinspace d\nu ,
$$

where $Z_\nu$ is the Fourier multiplier $e^{-i\tau(k-\nu)^2/2}$, of norm one. It commutes with $\theta(\tau D_x)$, and $[\theta(\tau D_x),e^{i\lambda x}]=e^{i\lambda x}(\theta(\tau D_x+\tau\lambda)-\theta(\tau D_x))$ has norm at most $\tau|\lambda|\sup|\theta'|$. Integrate against $|\hat b_s|$. $\square$

## The weight and the proof of Theorem A

**Momentum sectors.** Choose $\theta_0\in C^\infty(\mathbb R)$ nondecreasing with $\theta_0=0$ on $\zeta\le-1$, $\theta_0=\pi/2$ on $\zeta\ge 1$ and $\theta_0(-\zeta)=\pi/2-\theta_0(\zeta)$. Put $\pi_+=\sin\theta_0$ and $\pi_-=\cos\theta_0$. Then $\pi_+^2+\pi_-^2=1$, $\pi_-(\zeta)=\pi_+(-\zeta)$, $\pi_+$ vanishes on $\zeta\le-1$ and $1-\pi_+$ vanishes on $\zeta\ge 1$. Write $\pi_\pm$ also for the operators $\pi_\pm(\tau D_x)$.

**Position weight.** Choose $\ell\in C^\infty(\mathbb R)$ odd and nondecreasing with $0\le\ell'\le 1$, $\ell(t)=t$ for $|t|\le c/2+1$ and $|\ell|\le c/2+2$. Put

$$
\kappa=\frac1c\log\frac1d,\qquad\alpha_\pm(x)=\exp\big(\mp\kappa\thinspace \ell(\tau x)\big). \tag{3}
$$

The choice of $\kappa$ gives, by convexity of $t\mapsto-\log(1-t\beta/4)$,

$$
e^{-\kappa t}\le 1-\tfrac14 t\beta\qquad(0\le t\le c). \tag{4}
$$

**The operator.**

$$
\Omega=\pi_+\thinspace \alpha_+\thinspace \pi_++\pi_-\thinspace \alpha_-\thinspace \pi_- . \tag{5}
$$

Since $\kappa(c/2+2)=\log\Theta$, one has $\Theta^{-1}\le\alpha_\pm\le\Theta$. With $\pi_+^2+\pi_-^2=1$ this gives $\Theta^{-1}\le\Omega\le\Theta$. Right-moving states are weighted by a function that decreases to the right at the rate $\kappa\tau$. Left-moving states carry the mirror weight.

**Proposition 5.** Assume (H) and $\tau\le\tau_0$. For all $u\in L^2$,

$$
\Vert\alpha_+^{1/2}\pi_+Pu\Vert\le(1+C\tau)\thinspace \Vert\alpha_+^{1/2}\pi_+u\Vert+C\tau\Vert u\Vert, \tag{6}
$$

and the same holds with the minus signs.

*Proof.* *Commutator.* $P_0$ commutes with $\pi_+$. Lemma 4 bounds $[\pi_+,P_s]$. Further $[\pi_+,P_+]=-(1-\pi_+)P_++P_+(1-\pi_+)$ and $[\pi_+,P_-]=\pi_+P_--P_-\pi_+$, and Lemma 3(a) bounds the four terms. Hence $\Vert[\pi_+,P]\Vert\le C\tau$.

*Negative chords.* Split $P=P^{\ge}+P^{\lt}$, where $P^{\lt}=P_0^-+P_-$ has the kernel $c_\tau e^{i\Phi/\tau}v(r/R)\chi_-(r)$. Lemma 3 gives $\Vert P^{\lt}\pi_+\Vert\le C\tau$.

*Conjugation.* The operator $\alpha_+^{1/2}P^{\ge}\alpha_+^{-1/2}$ is $P_e$ with

$$
e(x,y)=v(r/R)\thinspace (\chi_0+\chi_+)(r)\thinspace \exp\big(-\tfrac12\kappa[\ell(\tau x)-\ell(\tau y)]\big).
$$

Its support lies in $-16\le r\le R$. There the exponent is at most $8\kappa\tau$, and all derivatives of $e$ are bounded uniformly. We bound $|e|^2/D$. For $-16\le r \lt 0$, $|e|^2\le e^{16\kappa\tau}$ and $D\ge 1-4\tau\beta$. For $r\ge 0$ and $B''(w)=0$, $D=1$ and $|e|\le 1$ because $\ell$ is nondecreasing. For $r\ge 0$ and $B''(w)\ne 0$, both endpoints satisfy $\tau|x|,\tau|y|\le c/2+\tau\rho\le c/2+1$, so $\ell(\tau x)-\ell(\tau y)=\tau r$ and, by (4) with $t=\tau r\le c$,

$$
\frac{|e|^2}{D}\le\frac{e^{-\kappa\tau r}}{1-\tfrac14\tau r\beta}\le 1 .
$$

Lemma 2 gives $\Vert\alpha_+^{1/2}P^{\ge}\alpha_+^{-1/2}\Vert\le 1+C\tau$.

*Conclusion.* $\alpha_+^{1/2}\pi_+Pu=\alpha_+^{1/2}P^{\ge}\alpha_+^{-1/2}\thinspace \alpha_+^{1/2}\pi_+u+\alpha_+^{1/2}P^{\lt}\pi_+u+\alpha_+^{1/2}[\pi_+,P]u$, which proves (6).

*Minus signs.* Let $(\mathcal Ru)(x)=u(-x)$. Then $\mathcal RP\mathcal R$ is the slice for $\tilde B(w)=-B(-w)$ and $\tilde v(s)=v(-s)$, which satisfy the same hypotheses with the same constants. Also $\mathcal R\pi_\pm\mathcal R=\pi_\mp$ and $\mathcal R\alpha_\pm\mathcal R=\alpha_\mp$. Apply (6) to the reflected slice. $\square$

*Proof of Theorem A.* Put $a_\pm=\Vert\alpha_\pm^{1/2}\pi_\pm u\Vert$, so $\langle u,\Omega u\rangle=a_+^2+a_-^2$ and $\Vert u\Vert^2\le\Theta\langle u,\Omega u\rangle$. Squaring (6) and adding the two signs,

$$
\langle Pu,\Omega Pu\rangle\le(1+C\tau)^2(a_+^2+a_-^2)+C\tau\Vert u\Vert(a_++a_-)+C\tau^2\Vert u\Vert^2\le(1+C'\tau)\langle u,\Omega u\rangle .
$$

Iteration gives $\Vert P^ku\Vert^2\le\Theta\langle P^ku,\Omega P^ku\rangle\le\Theta^2(1+C'\tau)^k\Vert u\Vert^2$. $\square$

**Comparison with the weight proposed in the issue.** The issue proposes $\exp[-K\phi(x)\psi(p)]$ with $\phi$ equal to the sign outside a fixed compact set. The weight (5) uses the same two ingredients, a sign of the momentum and a monotone function of position. Its position profile varies on the scale $1/\tau$. On a chord of length $r$ the weight then changes by the factor $e^{-\kappa\tau r}$, which matches the amplification $1/D\le(1-\tau r\beta/4)^{-1}$ for every chord length at once, and the change over bounded chords is $O(\tau)$ without any positivity argument at bounded momenta.

## Proof of Theorem B

Let $V=MU_hM^\ast$ and let $P_{h,1}$ be the slice with the fixed window $v(r)$. Its curvature at the origin vanishes, and the proof of Theorem 3 of the paper gives

$$
\Vert(P_{h,1}-V)u\Vert_2\le C\tau^2\Vert u\Vert_{H^2}. \tag{7}
$$

**Lemma 6 (long-chord tail).** Assume $R\ge 1$, $\tau R\le c$ and $\tau\le\tau_0$. For every integer $N\ge 2$ and $F\in H^N(\mathbb R)$,

$$
\Vert(P_{h,R}-P_{h,1})F\Vert_2\le C_N\thinspace \tau^{N-1/2}\thinspace \Vert F\Vert_{H^N}.
$$

*Proof.* The kernel is $c_\tau e^{i\Phi/\tau}a_t$ with $a_t=v(r/R)-v(r)$, supported in $r_p\le|r|\le R$ with bounded derivatives. In the variable $y$ the phase has derivative $-\vartheta/\tau$ with $\vartheta=r(1-\tfrac12\tau B')+\tau B$, so $|\vartheta|\ge|r|/2$ on the support, and the derivatives of $\vartheta$ of order at least one are bounded. After $N$ integrations by parts the integrand is $\tau^N\sum_{j\le N}c_j(x,y)F^{(j)}(y)$ with $|c_j|\le C|r|^{-N}$ on $|r|\ge r_p$. Young's inequality with $\int_{|r|\ge r_p}|r|^{-N}dr \lt \infty$ and $|c_\tau|\le\tau^{-1/2}$ gives the claim for Schwartz $F$, and density extends it. $\square$

*Proof of Theorem B.* For large $n$ hypothesis (H) holds with some fixed $d$, and $\tau\le\tau_0$. Theorem A gives $\Vert P^k\Vert\le C_s:=\Theta e^{C\sigma T/2}$ for $k\le n$.

Let $u\in H^2$ and $f=M^\ast u$, so $\Vert f\Vert_{H^2}\le C\Vert u\Vert_{H^2}$. Put $K=\tau^{-1/2}$, let $f_K$ be the restriction of $f$ to frequencies $|k|\le K$, and $u_K=Mf_K$. Then $\Vert u-u_K\Vert_2\le K^{-2}\Vert f\Vert_{H^2}=\tau\Vert f\Vert_{H^2}$. Telescoping,

$$
P^nu_K-V^nu_K=\sum_{k=0}^{n-1}P^{\thinspace n-1-k}\thinspace (P-V)\thinspace V^ku_K,\qquad V^ku_K=M\thinspace U_h^kf_K .
$$

The state $U_h^kf_K$ has frequencies in $|k|\le K$ and the same $H^2$ norm as $f_K$, so $\Vert MU_h^kf_K\Vert_{H^N}\le C_NK^{N-2}\Vert f\Vert_{H^2}$ for $N\ge 2$. By (7) and Lemma 6 with $N=6$,

$$
\Vert(P-V)V^ku_K\Vert_2\le C\tau^2\Vert f\Vert_{H^2}+C\tau^{11/2}\tau^{-2}\Vert f\Vert_{H^2}\le C\tau^2\Vert f\Vert_{H^2}.
$$

Summation over $k$ and the two terms $\Vert P^n(u-u_K)\Vert$, $\Vert V^n(u-u_K)\Vert$ give

$$
\Vert P^nu-V^nu\Vert_2\le\big(C_s\thinspace n\thinspace C\tau^2+(C_s+1)\tau\big)\Vert f\Vert_{H^2}\le C(1+T)e^{CT}\thinspace h\thinspace \Vert u\Vert_{H^2}.
$$

Since $V^n=MU_TM^\ast$, this is the rate. Strong convergence on $L^2$ follows from the uniform bound $C_s$ and the density of $H^2$. $\square$

## Proof of Theorem C

**The potential.** Let $\eta\in C_c^\infty(\mathbb R)$ be even with $0\le\eta\le 1$, $\eta=1$ on $[-\tfrac12,\tfrac12]$ and support in $[-1,1]$. Define $B$ by

$$
B''(w)=\eta(w)-\tfrac12\eta(w-2)-\tfrac12\eta(w+2),\qquad B(w)=\int_{-\infty}^w(w-t)\thinspace B''(t)\thinspace dt .
$$

The moments of order zero and one of $B''$ vanish, so $B\in C_c^\infty$ with support in $[-3,3]$. It is even, $\beta=\Vert B''\Vert_\infty=1$, and $B(w)=B_0+\tfrac12w^2$ on $[-\tfrac12,\tfrac12]$ with $B_0=B(0)$. Put $\gamma\Lambda=\int_0^xB$.

**One step.** Put $L=4/\tau$ and $x=L/2+s$, $y=-L/2+u$ with $|s|,|u|\le\tfrac12$. Then $w=(s+u)/2$ lies in the quadratic patch and $r=L+s-u$. Since $r/R=4/c+O(\tau)$ and $4/c \lt r_p$, the window equals one on this block for small $\tau$. As in Theorem 1 of the paper the mixed term of the phase cancels at $L=4/\tau$:

$$
\frac{r^2}{2\tau}+rB(w)=F(s)+H(u)+\tfrac18(s-u)(s+u)^2,\qquad
H(u)=-pu+\frac{u^2}\tau,\quad p=\frac4{\tau^2}+B_0 .
$$

The cubic term is at most $1/8$ in absolute value. Take the unit Gaussian $g(-L/2+u)=(\pi\delta^2)^{-1/4}\exp(-u^2/(2\delta^2)+ipu-iu^2/\tau)$ with $\delta=1/4$. Its amplitude has less than one quarter as much $L^1$ mass outside $|u|\le\tfrac12$ as inside. On the outgoing interval the inner contribution to $Pg$ has modulus at least $|c_\tau|\cos(1/8)$ times the inner mass, and the outer contribution is at most $|c_\tau|$ times the outer mass because $|v|\le 1$. Hence

$$
\Vert Pg\Vert_2\ge c_0\thinspace \tau^{-1/2}. \tag{8}
$$

Also $\Vert P\Vert\le\Vert P_0\Vert+\Vert P-P_0\Vert\le C\tau^{-1/2}$. The first term is bounded by $\Vert v\Vert_{H^1}$, see (9). The second has a kernel bounded by $2|c_\tau|$ and supported in $w\in[-3,3]$, and the Schur test applies as in Theorem 1.

**Earlier packets.** Put $f_k=U_h^{-k}g$ for $k\ge 0$. As in the proof of Theorem 2, $|f_k|$ is a Gaussian centered at $q_k=-L/2-k\tau p$ with width $W_k=\delta|D_k|$, where $1+2k\le|D_k|\le 1+3k$ for $\tau\le\delta^2$, and $\sup|f_k|\le(\pi\delta^2)^{-1/4}$.

*Magnetic part.* The kernel of $P-P_0$ vanishes unless $|y|\le R/2+3$. For $k\ge 1$ and $c \lt 12$ the distance from $q_k$ to this interval is at least

$$
\frac{4k+2-c/2}\tau-k\tau|B_0|-3\enspace \ge\enspace \frac{k\thinspace (6-c/2)}{2\tau}
$$

for small $\tau$, because $4k+2-c/2\ge k(6-c/2)$ when $c\ge 4$. With $W_k\le 4\delta k$ the packet is bounded there by $C\exp(-(6-c/2)^2/(128\thinspace \delta^2\tau^2))$. Hence $\Vert(P-P_0)f_k\Vert_2\le C\tau^{-1/2}R^{1/2}\exp(-c_1/\tau^2)$.

*Free part.* With $\varepsilon=\tau/R^2$ and $F_\varepsilon=e^{i\varepsilon\partial_s^2/2}$, the multiplier of $P_0$ is

$$
m(k)=e^{-i\tau k^2/2}\thinspace (F_\varepsilon v)(\tau k/R). \tag{9}
$$

This follows by inserting the Fourier representation of $v$. In particular $|m|\le\sup|F_\varepsilon v|\le\Vert v\Vert_{H^1}$. Taylor's formula for the unitary group $F_\varepsilon$ on $H^1$ reads

$$
F_\varepsilon v=\sum_{j \lt N}\frac{(i\varepsilon/2)^j}{j!}v^{(2j)}+\frac{(i\varepsilon/2)^N}{(N-1)!}\int_0^1(1-\theta)^{N-1}F_{\theta\varepsilon}v^{(2N)}\thinspace d\theta .
$$

At a point $s$ of the plateau $v=1$ and all derivatives of $v$ of order at least one vanish. Since the sup norm is at most the $H^1$ norm,

$$
|(F_\varepsilon v)(s)-1|\le\frac{(\varepsilon/2)^N}{N!}\Vert v^{(2N)}\Vert_{H^1}\le C\thinspace (3N)^\mu\big[C_1\thinspace \varepsilon\thinspace N^{2\mu-1}\big]^N\qquad(|s|\le r_p,\enspace N\ge 1),
$$

by the Gevrey bounds and $N!\ge(N/e)^N$. Choosing $N$ as the largest integer with $C_1\varepsilon N^{2\mu-1}\le\tfrac12$ gives

$$
\sup_{|s|\le r_p}|(F_\varepsilon v)(s)-1|\le C\exp\big(-c_2\thinspace \varepsilon^{-1/(2\mu-1)}\big)=C\exp\big(-c_3\thinspace \tau^{-3/(2\mu-1)}\big).
$$

The Fourier transform of $f_k$ has the modulus of $\hat g$, a Gaussian centered at $p$ with $|\hat g(k)|^2\le C\exp(-(k-p)^2\tau^2/(5\delta^2))$ for $\tau\le\delta^2$. The plateau $|\tau k/R|\le r_p$ contains $|k-p|\le(r_pc-4)/(2\tau^2)$ for small $\tau$. Outside it the mass of $\hat g$ is at most $C\exp(-c_4/\tau^2)$. Therefore

$$
\Vert(P_0-U_h)f_k\Vert_2\le C\exp\big(-c_3\tau^{-3/(2\mu-1)}\big)+C\exp(-c_4/\tau^2).
$$

**Telescoping.** With $\omega=\min(2,3/(2\mu-1)) \gt 1$ the two parts give $\Vert(P-U_h)f_k\Vert_2\le C\exp(-c_5\tau^{-\omega})$ for $1\le k\le n-1$. Since $U_hf_k=f_{k-1}$,

$$
P^nf_{n-1}-Pg=\sum_{k=1}^{n-1}P^k(P-U_h)f_k,
$$

and the right side has norm at most $n\thinspace (C\tau^{-1/2})^n\thinspace C\exp(-c_5\tau^{-\omega})$, which tends to zero because $n=\sigma T/\tau$. With (8) this proves the lower bound. Finally $\Vert f_{n-1}\Vert_{H^\varrho}\le C\tau^{-2\varrho}$ as in the paper, and the uniform boundedness principle gives the fixed datum for $\varrho \lt 1/4$. $\square$

The proof uses only Gaussian tails for the magnetic part. The condition $c \lt 12$ keeps the chord of the packet $f_1$ outside the window. For $c\ge 12$ the estimate (2b) of the paper would have to be redone with the window in the amplitude.

## Numerical check

[windows_check.py](windows_check.py) discretises one slice on a periodic grid. The free part is a Fourier multiplier and the magnetic part is a band around the antidiagonal. The fast operator was compared with a direct evaluation of the kernel on single columns. The potential has $B''=\beta=4$ on a central patch, $|B''|\le\beta$, and support $[-2.4,2.4]$. The window is flat on $|s|\le 0.8$. The command `OPENBLAS_NUM_THREADS=1 python3 windows_check.py` runs in about 25 seconds. The option `--long` adds the rows marked with a star and takes about four minutes.

**Below the threshold.** Here $c\beta=3.6$ and $c\beta=3$. The column `norm` is $\Vert P\Vert$. Lemma 2 predicts the limits $1.9841$ and $1.6209$. The column `plain` is the maximum of $\Vert Pu\Vert^2/\Vert u\Vert^2-1$ and the column `weighted` is the maximum of $\langle Pu,\Omega Pu\rangle/\langle u,\Omega u\rangle-1$, both over states supported in $|x|\le R/2+\rho+1$. This interval contains every input that a chord meeting the support of $B$ can reach. The weight is (5) with the profiles of (3).

```
   c     tau      R     norm    plain   weighted  weighted/tau
  0.90  0.100    9.00  1.7243  1.9732   0.0361     0.361
  0.90  0.070   12.86  1.8447  2.4030   0.0235     0.336
  0.90  0.050   18.00  1.9217  2.6931   0.0158     0.315
  0.90  0.035   25.71  1.9667  2.8679   0.0104     0.297   *
  0.75  0.100    7.50  1.5147  1.2942   0.0164     0.164   *
  0.75  0.070   10.71  1.5673  1.4565   0.0085     0.121   *
  0.75  0.050   15.00  1.5971  1.5507   0.0048     0.097   *
  0.75  0.035   21.43  1.6137  1.6042   0.0030     0.087   *
```

The one-step norm approaches the value of Lemma 2. The plain quotient approaches $1.9841^2-1=2.937$ and $1.6209^2-1=1.627$. The weighted quotient stays below $0.37\thinspace\tau$, in agreement with Theorem A.

**Products at $n\tau=1$.** The table gives $\Vert P^n\Vert$ for $c=0.9$, below the threshold, and for $c=1.4$, where $r_pc\beta=4.48$.

```
   tau     n    c = 0.9   c = 1.4
  0.200    5    1.8245    1.8971
  0.140    7    1.6370    2.2977
  0.100   10    1.7125    2.7876
  0.070   14    1.8035    3.4325   *
```

Below the threshold the product norm stays under the one-step norm, whose limit is $1.9841$. Above it the product norm grows roughly as $\tau^{-1/2}$, like the one-step norm, for which $\Vert P\Vert\sqrt\tau$ equals $0.861$, $0.891$, $0.924$, $0.946$ at $\tau=0.2$, $0.14$, $0.1$, $0.07$.

**Limits of the check.** The steps are moderate, $\tau\ge 0.035$. The weighted inequality is tested on a subspace and with one choice of the profiles. The rate of Theorem B and the lower bound of Theorem C are not tested beyond the norms above. The proofs do not use the numbers.

## Literature

Sources marked (r) were read in the original for this note. Sources marked (s) were opened by a bibliographic subagent, and their statements are given as it reported them.

**Known.**

- (r) [Kumano-go, *Pseudo-differential operators of multiple symbol and the Calderón–Vaillancourt theorem*](https://doi.org/10.2969/jmsj/02710113), J. Math. Soc. Japan 27 (1975) 113–120, Theorem 2.3. For a double symbol $p(x,\xi,x')$ of order zero with $0\le\delta \lt 1$, the operator $u\mapsto(2\pi)^{-n}\iint e^{i(x-x')\xi}p(x,\xi,x')u(x')\thinspace dx'\thinspace d\xi$ is bounded on $L^2$ by a constant times a seminorm of $p$. For $\rho=\delta=0$ and $n=1$ the seminorm contains the derivatives of order at most two in each of the three variables. The original theorem of [Calderón and Vaillancourt](https://doi.org/10.2969/jmsj/02320374) (s) treats symbols $p(x,\xi)$.
- (r) [W. Ichinose, *On the mathematical formulation of the restricted Feynman path integrals through broken line paths*](https://doi.org/10.18910/89995), Osaka J. Math. 60 (2023) 105–132, Theorem 1.A. If all derivatives of $p(x,\xi,x')$ are bounded, the operator with amplitude $p(x,\hbar\xi,x')$ has norm $\sup|p(x,\xi,x)|+O(\hbar)$. The paper derives it from Theorem 13.13 of Zworski's *Semiclassical Analysis*.
- (s) [Asada and Fujiwara, *On some oscillatory integral transformations in L²(Rⁿ)*](https://doi.org/10.4099/math1924.4.299), Japan. J. Math. 4 (1978) 299–361, Theorem 2.1. For a real phase whose mixed Hessian has determinant bounded below in absolute value, with entries bounded together with all derivatives, and an amplitude bounded with all derivatives, the operator with large parameter $\nu$ has norm at most $C\nu^{-n/2}$. In the normalisation used here this is a bound uniform in $\tau$. It gives no bound $1+O(\tau)$.
- (r) [W. Ichinose, *On convergence of the Feynman path integral in phase space*](https://doi.org/10.18910/10110), Osaka J. Math. 39 (2002) 181–208. The hypotheses are bounded derivatives of order at least one of the electric field, decay $\langle x\rangle^{-1-\delta}$ of the derivatives of order at least one of the magnetic field, a vector potential that is bounded with all derivatives or affine, and growth conditions on the scalar potential. Theorem 4.3 gives $\Vert G(t,s)f\Vert\le e^{K(t-s)}\Vert f\Vert$ in the plain $L^2$ norm for short $t-s$. The proof writes $G^\ast G$ as the identity plus $(t-s)$ times an operator with a bounded double symbol and applies the Calderón–Vaillancourt theorem. Lemma 2 follows the same route. In that setting the Jacobian of the change of variable is $1+O(t-s)$. Here it is $1/D$.
- (s) [W. Ichinose, *On the formulation of the Feynman path integral through broken line paths*](https://doi.org/10.1007/s002200050189), Comm. Math. Phys. 189 (1997) 17–33. The phase is the action along the straight segment, so the vector potential enters through its average over the chord. The 2002 paper cites its Theorem 3.7 for the analogous bound in configuration space. The full text was not opened.
- (s) [Fujiwara and Tsuchida](https://doi.org/10.2969/jmsj/04920299), J. Math. Soc. Japan 49 (1997) 299–327. The phase is the classical action along classical paths. The hypotheses are bounded derivatives of the vector potential of order at least one, decay $(1+|x|)^{-1-\epsilon}$ of the derivatives of the magnetic field, and bounded derivatives of order at least two of the scalar potential. Convergence holds at the level of the kernel for short times.
- (s) [T. Ichinose](https://www.kurims.kyoto-u.ac.jp/~kyodo/kokyuroku/contents/pdf/1958-08.pdf), RIMS Kôkyûroku 1958 (2015) 117–142, writes the real-time midpoint kernel over all chords and states strong convergence by Chernoff's theorem under conditions left unspecified. Theorems 1 and 2 of the paper give a smooth compactly supported pure gauge in one dimension for which the slice norm grows as $h^{-1/2}$ and the products diverge at fixed time.
- (s) Windows in the chord. [Ruzhansky and Sugimoto](https://arxiv.org/abs/math/0311219), Theorem 2.1, ask for the conditions on the phase only on the support of the amplitude. On compact manifolds [Miyanishi](https://arxiv.org/abs/1512.06407) and [Fukushima](https://arxiv.org/abs/2009.13281) use windows in the distance together with the classical action. The second paper has the bound $\Vert E(t)\Vert\le e^{C\hbar t}$ for one step.
- (s) The midpoint rule. [Gaveau et al.](https://arxiv.org/abs/quant-ph/0403019) derive the average of the end points formally and drop the difference from the midpoint. [Loo](https://arxiv.org/abs/math-ph/0012016) proves a strong limit for products of unitary factors. [Albeverio, Cangiotti and Mazzucchi](https://arxiv.org/abs/1907.11928) integrate the vector potential along straight segments. Smolyanov, Tokarev and Truman, J. Math. Phys. 43 (2002) 5161–5171, treat the midpoint rule without a magnetic coupling (known from papers that cite it). None of them states a bound for the midpoint kernel with long chords.

**The closest stability theorem.** It is Theorem 4.3 of W. Ichinose (2002) together with its Remark 4.1, quoted here as the subagent read it. The remark allows the phase $S_c+F$, where $S_c$ is the action along the straight segment, when the average $\int_0^1(\partial_yF)(z,y+\theta(x-y))\thinspace d\theta$ has bounded derivatives of every order at least one. It states that the proof of Theorem 4.3 carries over and gives no further argument. For the midpoint phase, $F=rB(w)-\gamma\Lambda(x)+\gamma\Lambda(y)$ and $\partial_x\partial_yF=rB''(w)/4$, which is unbounded on long chords. The uncut midpoint kernel therefore lies outside that hypothesis. With a window of fixed size the one-step norm is $1+O(\tau)$ by Theorem 3 of the paper. The amplitude-operator method of W. Ichinose should give the same bound. This was not checked here. With a window of size $c/\tau$ the plain one-step norm tends to a constant larger than one, by Lemma 2.

**New here, to the author's knowledge.** The weight (5) and the estimate $P^\ast\Omega P\le(1+C\tau)\Omega$; strong convergence on all of $L^2$ with the original amplitude on chords up to $c/\tau$, $c\beta \lt 4$; the failure of the same family for $4/r_p \lt c \lt 12$. The literature search covered the items above and found no statement on the midpoint phase with long chords. It was a search of a few hours, and absence of earlier work is unproved.

## What stays open

- Slower approaches from above beyond the [critical window estimate](critical-window.md), and fixed values in the taper between the critical edge and the plateau.
- Theorem C for $c\ge 12$ and for windows of Gevrey order two or larger, and for smooth windows without Gevrey bounds. The proof needs an error smaller than $\exp(-C\tau^{-1}\log(1/\tau))$ per slice.
- Divergence on smoother fixed data, $\varrho\ge 1/4$, as in Theorem 2.
- Potentials without compact support. If $B''$ does not decay, a state can meet an amplifying chord at every slice, and the weight (5) gives no bound.
- Dimension two and higher with a genuine magnetic field. The mixed Hessian is the identity minus $\tfrac14\tau\thinspace r_k\partial_i\partial_jA_k$, up to a term of order $\tau$ that contains the field strength. The same scale appears. A weight along the direction of motion is the natural candidate. No estimate has been attempted.
- The constants. The bound $\Theta e^{CT}$ is far from the computed norms.

Claude Fable 5.2, 22 December 2026
