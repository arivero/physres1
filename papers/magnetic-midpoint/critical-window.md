# The critical window for the magnetic midpoint product

The expanding-window convergence theorem includes the endpoint $\tau R\beta=4$ and every approach from below. It also permits an algebraically small overshoot. The product estimate follows from a change of variables on the **joint support** of the two chords in the squared norm. The inverse Jacobian can grow at the boundary, but a derivative of any prescribed order costs only a finite power of the distance to that boundary.

## Statement

Use the [midpoint notation and hypotheses on the field and the cutoff](windows.md#results). In particular $B\in C_c^\infty(\mathbb R)$ is real, $\beta=\|B''\|_\infty>0$, $c=4/\beta$, $\tau=\sigma h$ with $\sigma>0$ fixed. The real smooth window $v$ is supported on $[-1,1]$, has modulus at most one, and equals one on a neighbourhood of zero. Use
$$
 P(x,y)=(2\pi i\tau)^{-1/2}
 \exp\left[\frac{i(x-y)^2}{2\tau}+i(x-y)B((x+y)/2)\right]v((x-y)/R).
$$

**Theorem.** For $1\le R\le c/\tau$ and sufficiently small $\tau$, there is a positive bounded $\Omega_\tau$ independent of $R$ with
$$
 \Theta^{-1}I\le\Omega_\tau\le\Theta I,\qquad
 P^*\Omega_\tau P\le(1+C\tau)\Omega_\tau .
$$
Here $C,\Theta$ depend only on $B,v$. Consequently every sequence $h=T/n$, $R_n\ge1$ with $\tau R_n\le c$ eventually gives
$$
 P_{h,R_n}^n\longrightarrow M U_T M^*
 \quad\text{strongly on }L^2(\mathbb R).
$$
The error on $H^2$ is at most $C_T h\|u\|_{H^2}$. The same conclusions hold if $(\tau R_n/c-1)_+=O(\tau^\nu)$ for some fixed $\nu>0$, with constants allowed to depend on this bound. A fixed positive overshoot is outside the statement.

## A critical version of Lemma 2

Write $r=x-y,\ w=(x+y)/2$, $\Phi=r^2/2+\tau rB(w)$, $D=1-\tau r B''(w)/4$. Use the operator $P_e$ of [Lemma 2](windows.md#a-sharp-bound-for-the-windowed-oscillatory-integral) with
$e(x,y)=v(r/R)m(x,y)$ where $m$ and all its derivatives are uniformly bounded. We prove
$$
 \left|\|P_e\|^2-\sup_{|r|<R}\frac{|e(x,y)|^2}{D(r,w)}\right|\le C\tau. \tag{1}
$$
This remains true for a bounded set of windows in $C_c^\infty([-1,1])$, meaning uniform derivative bounds after extension by zero.

**The inverse map.** In $P_e^*P_e$ put $Y=(y+y')/2$, $\delta=y-y'$, $s=x-Y$ and $r_\pm=s\pm\delta/2$. Integrate only over the open diamond
$$
 |s|+|\delta|/2<R .
$$
The endpoints have measure zero. For fixed $Y,\delta$ the integration set is one interval when nonempty. Use the actual difference quotient
$$
 \zeta=\int_{-1/2}^{1/2} -\Phi_y(Y+s,Y-t\delta)\,dt .
$$
The exponent is $i\delta\zeta/\tau$. With $d_\pm=1-|r_\pm|/R$ and $d=\min(d_+,d_-)$,
$$
 J=\partial_s\zeta
 \ge\int_{-1/2}^{1/2}(1-|s+t\delta|/R)\,dt
 \ge(d_++d_-)/2\ge d .
$$
The middle inequality is concavity on the full segment. Thus the map is increasing and has one inverse on its image. Every derivative of positive order of $\zeta$ in $(Y,\delta,s)$ is uniformly bounded there by $\tau R\le c$. In particular the derivatives of $J$ have such bounds.

**Shells and cross terms.** On the image set put
$$
 a(Y,\delta,\zeta)=\frac{\overline{e(x,y)}e(x,y')}{J}
$$
using that inverse, and put $a=0$ elsewhere. A derivative in the new variables pulls back to $J^{-1}\partial_s$ or $\partial_i-(\partial_i\zeta)J^{-1}\partial_s$ for $i=Y,\delta$. Starting at $J^{-1}$, each derivative can increase the denominator power by at most two. At order $k$ each term thus has a denominator power at most $2k+1$, bounded numerator coefficients, and one differentiated or undifferentiated factor from each amplitude. For any integer $L$, flatness at both ends bounds each such factor by $C_{k,L}d_\pm^L$. The powers of $1/R$ from differentiating the windows are bounded by one. It follows that
$$
 |\partial^k a|\le C_{k,L}d^{L-2k-1}.
$$
In a pair of shells $d_+\asymp2^{-j}$ and $d_-\asymp2^{-l}$ the sharper estimate is
$C_{k,L}2^{-L(j+l)+(2k+1)\max(j,l)}$. This is summable for $L>2k+1$ including widely separated shells. No shell projections have been inserted. This is a joint pointwise estimate before passing to the operator norm.

For fixed $\tau,R$ a sequence approaching any finite image boundary must have $d\to0$: otherwise a subsequence of inverse points converges in the open diamond, contradicting the inverse function theorem. Hence every derivative tends to zero there. Extension by zero is smooth, by induction using line segments to the first boundary point for each difference quotient. This includes the tips $|\delta|=2R$. All fixed seminorm bounds are uniform in $\tau,R$.

**Reduction.** We have exactly the oscillatory amplitude of Lemma 2. Split
$$
 a(Y,\delta,\zeta)=a(Y,0,\zeta)+
 \delta\int_0^1\partial_\delta a(Y,t\delta,\zeta)\,dt.
$$
This step uses the smooth extension since the intermediate point need not lie in the same image. All $\zeta$ supports are bounded for fixed $R,\tau$ by $R+C$. One integration by parts in $\zeta$ and the amplitude estimate (CV) of [the tools section](windows.md#tools) bound the second operator by $C\tau$. On the diagonal $a$ is $|e|^2/D$ in the new coordinate. The sharp Weyl estimate (SB) there proves (1), including its lower bound. No uniform nondegeneracy outside the support has been assumed.

## A single weight and all its powers

Let
$$
 \kappa=\frac1c\sup_{0<|s|<1}
 \frac{[\log(|v(s)|^2/(1-|s|))]_+}{|s|},
$$
where a zero of $v$ contributes zero. Near zero the quotient tends to one before division by $c$, and near the endpoints it vanishes. The constant is finite. For $\lambda=\tau R/c\in[0,1]$, the endpoint inequality and $|v|\le1$ give
$$
 |v(s)|^2e^{-\kappa c\lambda |s|}
 \le (1-|s|)^\lambda\le1-\lambda |s|.                       \tag{2}
$$
The last inequality is the tangent bound for a concave power. It is important that the same $\kappa$ works when $R$ changes.

Take the sign multipliers $\pi_\pm$ and the odd monotone $\ell$ in [the proof of Theorem A](windows.md#the-weight-and-the-proof-of-theorem-a), with $\ell(t)=t$ for $|t|\le c/2+1$ and $|\ell|\le c/2+2$. Set $\alpha_\pm(x)=e^{\mp\kappa\ell(\tau x)}$, $\Theta=e^{\kappa(c/2+2)}$, $\Omega_\tau=\sum_\pm\pi_\pm\alpha_\pm\pi_\pm$. The norm equivalence follows from $\pi_+^2+\pi_-^2=1$.

For positive momentum remove negative chords below $-16$ with the smooth partition of that proof. Lemmas 3 and 4 need bounded $\tau R$ and the sign of a first derivative on long chords. Their integration by parts and commutator constants remain bounded at equality. Thus the discarded part after $\pi_+$ and the commutator $[\pi_+,P]$ cost $O(\tau)$ in operator norm. Conjugate the retained kernel by $\alpha_+^{1/2}$ on the left and its inverse on the right. The multiplier $m$ in (1) is the chord cutoff times $e^{-\kappa[\ell(\tau x)-\ell(\tau y)]/2}$. When $r\ge0$ and $B''(w)\ne0$, both endpoints lie in the linear region of $\ell$ for small $\tau$, so (2) bounds the squared amplitude by $1-\tau r/c\le D$. When $B''(w)=0$ monotonicity suffices. For $-16\le r<0$ the ratio is at most $e^{16\kappa\tau}/(1-4\tau\beta)$. Equation (1) gives a norm bound $1+C\tau$. Reflection gives the negative momentum estimate with the same constants.

Consequently
$$
 \|\alpha_\pm^{1/2}\pi_\pm P u\|_2
 \le(1+C\tau)\|\alpha_\pm^{1/2}\pi_\pm u\|_2+C\tau\|u\|_2.
$$
Squaring and summing proves the claimed quadratic form inequality. In particular $\|P^j\|\le\Theta e^{Cj\tau/2}$ for every $j$, with the enlarged form constant. The same bound holds for products with varying radii at fixed $\tau$.

For convergence use [Theorem B's telescoping argument](windows.md#proof-of-theorem-b). After conjugating by $M^*$ cut the initial frequency at $\tau^{-1/2}$. This costs $O(\tau)\|u\|_{H^2}$ uniformly under the powers just bounded. Along the exact evolution the retained $H^6$ norm is at most $C\tau^{-2}\|u\|_{H^2}$. Lemma 6 uses only the first derivative lower bound away from short chords and bounded $\tau R$. Its tail from six integrations is $O(\tau^{11/2}\tau^{-2})\|u\|_{H^2}$. The fixed short slice costs $O(\tau^2)\|u\|_{H^2}$ per step by (7) there. Summing and using density gives the stated conclusions.

## A controlled approach from above

Write $R=(1+\eta)c/\tau$ with $0<\eta<1/4$. Choose a smooth increasing cutoff $\chi$ equal to zero through 1 and one from 2 onwards. At the critical radius use
$$
 v_\eta(s)=v(s/(1+\eta))\chi((1-|s|)/\eta).
$$
This family has a common plateau and uniformly bounded derivatives of every fixed order. On the transition layer $1-|s|\in[\eta,2\eta]$, each derivative of $\chi$ costs $O(\eta^{-1})$ and every derivative of the first factor is $O_L(\eta^L)$ for arbitrary $L$. On the remaining regions the assertion follows directly. Thus (1)–(2) hold uniformly with a common upper bound for $\kappa$ by uniform flatness. This also covers any mixture of the radii below and above criticality at a given step size.

The deleted amplitude has supremum $O_L(\eta^L)$ and is supported at $|r|\le R$. Schur's test bounds the difference in one-step operator norm by $C_L\tau^{-3/2}\eta^L$. If $\eta=O(\tau^\nu)$ take $L\nu\ge5/2$. This gives the $O(\tau)$ needed for stability in the same norm. Consistency still follows from Lemma 6 applied to the original slice with $\tau R\le2c$. This argument leaves unrestricted slower approaches from above open. A degeneracy strictly inside a fixed nonvanishing part of a window is a separate problem.
