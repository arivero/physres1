# Gap Derivatives Under a Moving Representation and a Moving Energy Zero

## Question

A differentiable family $H(t)$ has an isolated level. A second description uses

$$
\widetilde H(t)=a(t)\thinspace U(t)H(t)U(t)^\dagger+b(t)\thinspace I,\qquad a>0,
$$

with $U(t)$ unitary. Which part of the change of an energy, a gap or a pole weight is fixed by the physics, and which part comes from the choice of $U$, $a$ and $b$? The position-dependent-mass oscillator serves as the control, and two examples show how a moving domain or an untransported source changes the inferred response.

## 1. Feynman–Hellmann with a moving identification

**Spectral invariance.** Unitary equivalence gives $\widetilde E_n=aE_n+b$ exactly, with eigenvectors $\widetilde\psi_n=U\psi_n$. Hence

$$
\frac{d\widetilde E_n}{dt}=a'E_n+aE_n'+b',\qquad
\widetilde\Delta_n:=\widetilde E_n-\widetilde E_0=a\Delta_n,\qquad
\frac{d}{dt}\ln\widetilde\Delta_n=\frac{a'}{a}+\frac{d}{dt}\ln\Delta_n .
$$

The ground subtraction removes $b$. A common physical time unit fixes $a\equiv1$. Without it, the ratio $\Delta_n/\Delta_{\rm ref}$ to an independent reference gap of the same Hamiltonian is the invariant quantity:

$$
\frac{d}{dt}\ln\frac{\widetilde\Delta_n}{\widetilde\Delta_{\rm ref}}=\frac{d}{dt}\ln\frac{\Delta_n}{\Delta_{\rm ref}} .
$$

**The insertion on a common form domain.** Let $h_t$ be the closed semibounded form of $H(t)$ on a $t$-independent form domain $\mathcal Q$. Assume $t\mapsto h_t[\varphi]$ is $C^1$ for $\varphi\in\mathcal Q$, with $\partial_th_t$ bounded relative to $h_t$ (Kato's type (B) setting), and that the normalized eigenvector $\psi(t)$ of the isolated eigenvalue $E(t)$ is $C^1$ in the form norm. Then

$$
E'(t)=(\partial_th_t)[\psi(t)] .
$$

The terms from $\psi'$ cancel because $h_t(\psi,\chi)=E\langle\psi,\chi\rangle$ for every $\chi\in\mathcal Q$ and $\operatorname{Re}\langle\psi,\psi'\rangle=0$.

Apply this to $\widetilde h_t[\varphi]=a\thinspace h_t[U^\dagger\varphi]+b\|\varphi\|^2$ on the fixed domain $\widetilde{\mathcal Q}=U(t)\mathcal Q$, which is $t$-independent if $U(t)$ preserves $\mathcal Q$. Write $K=iU^\dagger U'$, which is symmetric. Then $(U^\dagger)'U=iK$, and at $\varphi=U\psi$

$$
(\partial_t\widetilde h_t)[U\psi]=a'E+a\thinspace (\partial_th_t)[\psi]+b'+2a\operatorname{Re}h_t(\psi,iK\psi).
$$

If $K\psi\in\mathcal Q$, the last term is $2aE\operatorname{Re}\big(i\langle\psi,K\psi\rangle\big)=0$. The commutator $-i[K,H]$ contributed by the moving identification drops out exactly when the generator of the identification maps the eigenvector into the form domain. The result then agrees with spectral invariance.

**Degenerate or clustered levels.** Let $P(t)$ be the spectral projection of an isolated cluster. The derivatives of the cluster eigenvalues at $t_0$ are the eigenvalues of the projected form $P\thinspace (\partial_th_t)\thinspace P$ (Rellich–Kato). The identification adds $P(-i[K,H])P=-i[PKP,PHP]$. For an exactly degenerate cluster, $PHP=EP$ and this vanishes. For a split cluster it is a commutator with $PHP$ and has zero diagonal entries in the eigenbasis of $PHP$, so the first-order eigenvalue shifts are unchanged.

**Sources and their normalization.** Pole weights $Z_n=|\langle0|O|n\rangle|^2$ are invariant if the source is transported, $\widetilde O=c(t)\thinspace U O U^\dagger$, up to $|c|^2$. Ratios $Z_n/Z_{\rm ref}$ with a reference matrix element of the same transported source remove $c$. If $O$ is held fixed while $U$ moves, then the derivative of $\langle0|O|n\rangle$ acquires $\langle0|[O,K]|n\rangle$-type terms. These describe a different operator and are physical only if the untransported $O$ is the measured source.

## 2. The position-dependent-mass oscillator

Take $m(q)=m_0/f(q)$ with $f(q)=1+\alpha q^2$, $V=\tfrac12m_0\omega^2q^2$, oscillator length $a_0=\sqrt{\hbar/(m_0\omega)}$, $\alpha_0=\alpha a_0^2$ and $\tilde q=q/a_0$. The orderings are

$$
H_{\rm W}=\tfrac1{2m_0}pfp-\tfrac{\hbar^2f''}{8m_0}+V,\quad
H_{\rm LR}=\tfrac1{4m_0}(fp^2+p^2f)+V=H_{\rm W}-\tfrac{\hbar^2f''}{8m_0},
$$

$$
H_{\rm HD}=-\tfrac{\hbar^2}{2m_0}f^{1/4}\partial f^{1/2}\partial f^{1/4}+V
=H_{\rm W}+\frac{\hbar^2(f')^2}{32m_0f}.
$$

For the last identity expand $f^{1/4}\partial f^{1/2}\partial f^{1/4}=f\partial^2+f'\partial+\tfrac14f''-\tfrac1{16}(f')^2/f$. With $\hbar^2\alpha/m_0=\hbar\omega\alpha_0$,

$$
H_{\rm HD}-H_{\rm LR}=\frac{\hbar\omega\alpha_0}{4}+\frac{\hbar\omega\alpha_0^2}{8}\tilde q^2+O(\alpha_0^3).
$$

**Varying the kinetic coefficient versus a coordinate change.** In one dimension the half-density Laplacian is flat in the arc-length coordinate $Q=\int\negthinspace  dq/\sqrt{f}=\operatorname{arsinh}(\sqrt\alpha q)/\sqrt\alpha$. The point transformation $U(\alpha)$, $\psi\mapsto f^{1/4}\psi$ composed with the change of variable, gives the exact unitary equivalence

$$
U(\alpha)H_{\rm HD}(\alpha)U(\alpha)^\dagger=\frac{p_Q^2}{2m_0}+\frac{m_0\omega^2}{2}\thinspace \frac{\sinh^2(\sqrt\alpha\thinspace Q)}{\alpha}
=\frac{p_Q^2}{2m_0}+\frac{m_0\omega^2}{2}\Big(Q^2+\frac{\alpha}{3}Q^4+O(\alpha^2)\Big).
$$

A pure coordinate change at fixed $\alpha$ leaves every level, gap and transported weight unchanged. A change of $\alpha$ amounts to a change of the potential shape in the flat coordinate. The generator of $U(\alpha)$ is a first-order differential operator with polynomial coefficients. It maps the Gaussian-decaying eigenvectors into the form domain, so by §1 the insertion can be computed in either frame. With $\langle n|\tilde q^4|n\rangle=\tfrac34(2n^2+2n+1)$ and $\langle n|\tilde p\thinspace \tilde q^2\tilde p|n\rangle=\tfrac14(2n^2+2n+3)$,

$$
\frac{\partial E_n}{\partial\alpha_0}\Big|_0=\frac{\hbar\omega}{8}(2n^2+2n+1)\ \ ({\rm HD},\ {\rm W}),\qquad
\frac{\hbar\omega}{8}(2n^2+2n-1)\ \ ({\rm LR}),
$$

$$
\frac{\partial\Delta_n}{\partial\alpha_0}\Big|_0=\frac{\hbar\omega}{4}\thinspace n(n+1),\qquad
\frac{\partial}{\partial\alpha_0}\frac{\Delta_2}{\Delta_1}\Big|_0=\frac12 .
$$

The first-order gap response is the same for all three orderings, and the gap ratio moves. A common offset $b$ or a change of time unit $a$ cannot move a gap ratio, so the response reflects a changed potential.

**First nonconstant ordering correction.** The constant $\hbar\omega\alpha_0/4$ cancels in every gap. The $\tilde q^2$ term evaluated in oscillator states gives

$$
E_n^{\rm HD}-E_n^{\rm W}=\frac{\hbar\omega\alpha_0^2}{8}\Big(n+\frac12\Big)+O(\alpha_0^3),\qquad
\Delta_n^{\rm HD}-\Delta_n^{\rm W}=\Delta_n^{\rm HD}-\Delta_n^{\rm LR}=\frac{\hbar\omega\alpha_0^2}{8}\thinspace n+O(\alpha_0^3).
$$

For $n=0$ this reproduces $|\Delta E_0|=\hbar\omega\alpha_0^2/16$ of the deformation-equivalence notebook. The gap correction is twice the ground-state coefficient per quantum. The correction is a harmonic term, so it renormalizes the frequency, $\omega^2\to\omega^2(1+\alpha_0^2/4)$. All gaps scale by $1+\alpha_0^2/8$. In units of an independent reference gap of the same system, or in any gap ratio, the ordering difference therefore vanishes at order $\alpha_0^2$. It is visible only in an absolute gap measured in an external time unit, at fixed $\omega$, $m_0$ and $\alpha$. When $m_0$ is varied at fixed spring constant $k$, both $\omega=\sqrt{k/m_0}$ and $\alpha_0=\alpha\hbar/\sqrt{km_0}$ change, and the oscillator length must be varied with them.

A finite-difference diagonalization of the three orderings, with $\hbar=m_0=\omega=1$ on $[-12,12]$ and 6000 points, reproduces $(E_n^{\rm HD}-E_n^{\rm W})/\alpha_0^2\to(n+\tfrac12)/8$, $\partial_{\alpha_0}E_n=0.125,0.625,1.625,3.125$ and $\partial_{\alpha_0}(\Delta_2/\Delta_1)=0.5000$. It also confirms that the $H_{\rm HD}$ and $\sinh^2$ spectra agree to $10^{-6}$ at $\alpha_0=0.04$.

## 3. When the inferred response changes

**A moving domain.** For a particle in the box $[0,L]$ with Dirichlet conditions, $H(L)=-\tfrac{\hbar^2}{2m}\partial_x^2$ has the same differential expression for every $L$. A naive insertion that sets $\partial_LH=0$ predicts $E_n'=0$. The form domain $H^1_0(0,L)$ moves, so the theorem of §1 does not apply. The dilation $(U\psi)(y)=\sqrt L\thinspace \psi(Ly)$ maps it onto the fixed $H^1_0(0,1)$ and gives $UHU^\dagger=L^{-2}H_1$. On this common domain the insertion yields $E_n'=-2E_n/L$, the correct result. In the original frame the generator $K=-i(x\partial_x+\tfrac12)$ violates the hypothesis $K\psi_n\in H^1_0(0,L)$, since $L\psi_n'(L)\neq0$. The commutator term survives as the boundary flux

$$
\frac{dE_n}{dL}=-\frac{\hbar^2}{2m}|\psi_n'(L)|^2=-\frac{2E_n}{L},\qquad\psi_n=\sqrt{2/L}\thinspace \sin(n\pi x/L),
$$

the Hadamard formula. The naive virial identity $\langle[H,xp]\rangle=0$ fails for the same reason. The invariant result requires a fixed form domain after identification, or the explicit boundary term.

**An untransported source.** In the frequency family $H(\omega)=p^2/2m+m\omega^2x^2/2$ one has exactly $H(\omega)=a\thinspace U H(\omega_0)U^\dagger$ with $a=\omega/\omega_0$ and $U$ the dilation by $\lambda=\sqrt{\omega_0/\omega}$. The only convention-free content is $a$: all gap ratios are constant, and every gap scales as $\omega$ in a fixed time unit. The source $x$ held fixed has $Z_1=\hbar/(2m\omega)$, so $d\ln Z_1/d\ln\omega=-1$. The transported source $UxU^\dagger$ gives zero. Both results are correct for their own operators. Inferring a response of "the" pole weight requires stating which source is measured and how its normalization is fixed, for example by a reference matrix element of the same source.

## Conclusions

1. The commutator from a moving identification drops out of the Feynman–Hellmann insertion exactly when the identification's generator maps the eigenvector into a common form domain. Gaps remove the energy zero, and gap ratios remove the time unit as well.
2. In the position-dependent-mass oscillator the first-order gap response to the inverse-mass curvature, $\hbar\omega\thinspace n(n+1)/4$, is ordering-independent and moves gap ratios. The first ordering-dependent gap correction is $\hbar\omega\alpha_0^2n/8$. That correction is a frequency renormalization and is invisible in gap ratios at that order.
3. A moving Dirichlet wall and an untransported source are concrete cases where dropping the domain or transport hypothesis changes the inferred response.
