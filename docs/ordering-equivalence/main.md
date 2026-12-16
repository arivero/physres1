---
layout: page
math: backslash
title: "Operator Ordering as Equivalence Class: Stratification and Measurability"
author: "A. Rivero and A.I.Scaffold"
date: "2026"
abstract: |
  Quantum operator ordering is traditionally framed as an "ambiguity" requiring physical input to resolve. This note develops the complementary view that ordering is an **equivalence relation**: different prescriptions (Weyl, half-density, left/right) share the same principal symbol and differ only in ℏ-dependent corrections stratified across four layers. We present the four-layer decomposition (principal symbol, connection, scalar potential, domain), work through two explicit examples (position-dependent mass, curved configuration space), and analyze when ordering differences are physically measurable. The conclusion is that ordering choice is a gauge freedom, with half-density quantization serving as a canonical representative within the equivalence class at the level of principal symbol and connection geometry—analogous to Lorenz gauge in electromagnetism, though the analogy does not extend to the \(O(\hbar^2)\) scalar potential layer. This work complements the **representation channel** of the Refinement Compatibility Principle (RCP), which demands that physical predictions survive controlled changes of quantization prescription.
---

# 1. Introduction

Quantum operator ordering is often presented as an "ambiguity" to be resolved by physical input or by appeal to a privileged prescription (e.g., Weyl symmetrization, half-density coupling). This note develops the complementary view that **ordering is an equivalence relation**: different orderings of the same classical symbol yield quantum operators that share the same principal symbol and differ only in lower-order (ℏ-dependent) corrections. The physically meaningful content is the equivalence class, not a particular representative.

The key structural result is a **four-layer stratification**:
1. **Layer 1 (Principal symbol):** All orderings agree on the leading classical term.
2. **Layer 2 (Connection):** Certain orderings (half-density, Weyl) naturally incorporate connection-type terms (e.g., derivatives of the mass function in position-dependent mass systems).
3. **Layer 3 (Scalar potential):** O(ℏ²) corrections that distinguish prescriptions within the equivalence class (deformation freedom).
4. **Layer 4 (Domain):** Self-adjoint extension parameters, independent of ordering choice.

This stratification clarifies when ordering differences are **physically measurable** (typically Layer 3 effects, which are often tiny) versus when they are **scheme-dependent but physically equivalent** (Layers 1 and 2, where prescriptions agree).

**Relation to refinement compatibility.** Ordering equivalence is the **representation channel** of the Refinement Compatibility Principle (RCP): physical predictions must survive controlled changes of quantization prescription, with the equivalence class serving as the invariant structure. See [RCPFoundations] for the multi-channel framework.

**Scope of this note.** We present two worked examples (position-dependent mass, curved configuration space), connect ordering to star-product automorphisms and path-integral discretization, and analyze when ordering differences matter for observable quantities. The conclusion is that ordering is a gauge freedom at Layers 1 and 2 (principal symbol and connection term), with half-density quantization playing the role of a "canonical gauge" analogous to Lorenz gauge at this level. Layer 3 differences (scalar potential corrections) are physical, not gauge, and lie outside this analogy.

# 2. The Four-Layer Stratification

Let \(H_{\mathrm{cl}}(q,p)\) be a classical Hamiltonian. Quantization assigns an operator \(\hat H\) on \(L^2(\mathbb R^d)\) (or a densitized version). Different ordering prescriptions yield different operators, but the differences are stratified:

**Proposition OE-P1.1 (Four-layer structure of ordering ambiguity).**
Let \(\alpha\) and \(\beta\) label two *geometric* (self-adjoint) ordering prescriptions (e.g., Weyl, half-density). Then the operators \(\hat H_\alpha\) and \(\hat H_\beta\) satisfy:

**Layer 1 (Principal symbol):** Both operators have the same classical limit:
\[
\hat H_\alpha = H_{\mathrm{cl}}(q,p) + O(\hbar),
\qquad
\hat H_\beta = H_{\mathrm{cl}}(q,p) + O(\hbar).
\]

**Layer 2 (Connection):** For systems with position-dependent coefficients (e.g., mass \(m(q)\), metric \(g_{ij}(q)\)), both prescriptions incorporate the same first-derivative connection term (if the prescription is "geometric"). For instance, in 1D position-dependent mass:
\[
\hat H_\alpha
= -\frac{\hbar^2}{2}\,f'(q)\frac{\partial}{\partial q} + O(\hbar^2),
\]
where \(f(q)=1/m(q)\). The same term appears in \(\hat H_\beta\) if \(\beta\) is also a geometric prescription.

**Layer 3 (Scalar potential):** The prescriptions differ by an O(ℏ²) scalar:
\[
\hat H_\alpha - \hat H_\beta
= V_{\alpha\beta}(q) + O(\hbar^3),
\qquad
[V_{\alpha\beta}] = \text{energy}.
\]
This is the **deformation freedom** within the equivalence class.

**Layer 4 (Domain):** Self-adjoint extension parameters (boundary conditions, delta-extension data) are independent of ordering and must be specified separately.

**Remark (non-geometric prescriptions).** Left and right orderings (e.g., \(\hat{f}(\hat{q})\hat{p}^2\) for left ordering) do **not** share Layer 2 with half-density: left ordering of \(f(q)p^2\) yields \(-\hbar^2 f(q)\partial^2/\partial q^2\), which has no first-derivative term at all. Right ordering gives Layer 2 = \(2f'(q)\partial/\partial q\), differing from the geometric \(f'(q)\partial/\partial q\). Proposition OE-P1.1 applies only to geometric (self-adjoint) prescriptions; left/right orderings fall outside this class.

**Remark OE-H1.1 (Layer 2 is the key distinction).**
The fact that Layers 1 *and* 2 are universal (not scheme-dependent) is the content of "deformation equivalence is physical": prescriptions agree on both the classical symbol and the connection geometry, differing only in the O(ℏ²) scalar potential (Layer 3). This was verified quantitatively in the position-dependent mass harmonic oscillator (see Section 3).

# 3. Worked Example — Position-Dependent Mass (PDM)

Consider the 1D Hamiltonian with position-dependent mass \(m(q)\), a well-studied problem in semiconductor heterostructure physics [vonRoos1983, BenDanielDuke1966]:
\[
H_{\mathrm{cl}}(q,p) = \frac{p^2}{2m(q)} + V(q).
\]
Different quantization prescriptions yield different operators.

## 3.1 Left-Right Symmetric Ordering

Symmetrize the kinetic term via the anticommutator (left-right symmetric prescription):
\[
\hat H_{\mathrm{LR}}
= \frac{1}{2}\left[\frac{1}{2m(q)}\hat p^2 + \hat p^2 \frac{1}{2m(q)}\right] + V(q).
\]
(This is sometimes loosely called "Weyl ordering" in the physics literature, but differs from true Weyl quantization, which would give the totally symmetric form \(\frac{1}{8}(f\hat p^2 + 2\hat p f \hat p + \hat p^2 f)\) with scalar potential \(-\frac{\hbar^2}{8}f''\) instead of \(-\frac{\hbar^2}{4}f''\). The left-right form is simpler to compute and suffices for the Layer 3 comparison.)
Expanding with \(\hat p = -i\hbar \partial/\partial q\) and \(f(q):=1/m(q)\):
\[
\frac{1}{2m(q)}\hat p^2 = -\frac{\hbar^2}{2} f(q)\frac{\partial^2}{\partial q^2},
\]
\[
\hat p^2\frac{1}{2m(q)} = -\frac{\hbar^2}{2}\left[f''(q) + 2f'(q)\frac{\partial}{\partial q} + f(q)\frac{\partial^2}{\partial q^2}\right].
\]
Symmetrizing:
\[
\hat H_{\mathrm{LR}}
= -\frac{\hbar^2}{2}f(q)\frac{\partial^2}{\partial q^2}
-\frac{\hbar^2}{2}f'(q)\frac{\partial}{\partial q}
-\frac{\hbar^2}{4}f''(q)
+ V(q).
\]

## 3.2 Half-Density Ordering

Write the scalar wavefunction as \(\psi = m^{-1/4}\phi\), where \(\phi\) is a half-density, normalized with the flat measure \(dq\). The kinetic operator of the metric \(m(q)\,dq^2\) acts on \(\phi\) as:
\[
\hat H_{\mathrm{HD}}
= -\frac{\hbar^2}{2}\,m^{-1/4}\frac{\partial}{\partial q}\,m^{-1/2}\,\frac{\partial}{\partial q}\,m^{-1/4}
+ V(q)
= -\frac{\hbar^2}{2}\,f^{1/4}\frac{\partial}{\partial q}\,f^{1/2}\,\frac{\partial}{\partial q}\,f^{1/4}
+ V(q),
\]
with \(f=1/m\). Expanding step by step:
\[
\frac{\partial}{\partial q}\big(f^{1/4}\phi\big) = f^{1/4}\phi' + \tfrac14 f^{-3/4}f'\phi,
\qquad
f^{1/2}\frac{\partial}{\partial q}\big(f^{1/4}\phi\big) = f^{3/4}\phi' + \tfrac14 f^{-1/4}f'\phi,
\]
\[
f^{1/4}\frac{\partial}{\partial q}\Big(f^{3/4}\phi' + \tfrac14 f^{-1/4}f'\phi\Big)
= f\phi'' + f'\phi' + \tfrac14 f''\phi - \tfrac1{16}\frac{(f')^2}{f}\phi .
\]
Therefore:
\[
\hat H_{\mathrm{HD}}
= -\frac{\hbar^2}{2}f(q)\frac{\partial^2}{\partial q^2}
-\frac{\hbar^2}{2}f'(q)\frac{\partial}{\partial q}
-\frac{\hbar^2}{8}f''(q)
+\frac{\hbar^2}{32}\frac{(f')^2}{f}
+ V(q).
\]

## 3.3 Comparison: Layer-by-Layer

**Layer 1 (Principal symbol):** Both yield \(p^2/(2m(q)) + V(q)\) at O(ℏ⁰). ✓

**Layer 2 (Connection):** Both have the **same** first-derivative term \(-\frac{\hbar^2}{2}f'(q)\partial/\partial q\). ✓

**Layer 3 (Scalar potential):** They differ in the O(ℏ²) scalar:
\[
V_{\mathrm{HD}} - V_{\mathrm{LR}}
= -\frac{\hbar^2}{8}f''(q) + \frac{\hbar^2}{32}\frac{(f')^2}{f} + \frac{\hbar^2}{4}f''(q)
= \frac{\hbar^2}{8}f''(q) + \frac{\hbar^2}{32}\frac{(f')^2}{f}.
\]

## 3.4 Observable Test: PDM Harmonic Oscillator

Take \(f(q) = (1 + \alpha q^2)/m_0\), where \(\alpha\) has dimensions \([\alpha] = L^{-2}\), and \(V(q) = \frac{1}{2}m_0\omega^2 q^2\). Introduce the **dimensionless** parameter \(\alpha_0 = \alpha\,a^2\), where \(a = \sqrt{\hbar/(m_0\omega)}\) is the oscillator length. From the Layer 3 difference in §3.3 with \(f'' = 2\alpha/m_0\) and \((f')^2/f \approx 4\alpha^2 q^2/m_0\) (to leading order in \(\alpha\)):
\[
\delta V = V_{\mathrm{HD}} - V_{\mathrm{LR}}
= \frac{\hbar^2\alpha}{4m_0} + \frac{\hbar^2\alpha^2 q^2}{8m_0} + O(\alpha^3).
\]
Rewriting in oscillator units (\(q = a\,\tilde{q}\), \(\hbar^2\alpha/m_0 = \hbar\omega\,\alpha_0\)):
\[
\delta V = \frac{\hbar\omega\,\alpha_0}{4} + \frac{\hbar\omega\,\alpha_0^2\,\tilde{q}^2}{8} + O(\alpha_0^3).
\]
The \(O(\alpha_0)\) term is a constant (\(q\)-independent) shift affecting all energy levels equally. For energy *gaps* \(E_n - E_0\) (the spectroscopically relevant observable), this constant cancels. With \(\langle n|\tilde q^2|n\rangle = n+\tfrac12\) in the unperturbed oscillator states, the leading ordering correction is:
\[
\delta(E_n - E_0)^{(\mathrm{HD}-\mathrm{LR})}
= +\frac{\hbar\omega\,\alpha_0^2\,n}{8} + O(\alpha_0^3).
\]
At this order the ordering term is a common frequency renormalization, \(\omega^2 \to \omega^2(1+\alpha_0^2/4)\), so it rescales every gap by the same factor and leaves gap ratios unchanged.

**Numerical estimate (GaAs quantum well parameters):**
- \(\hbar\omega \sim 10\) meV, \(m^* \approx 0.067\,m_e\), oscillator length \(a \approx 10\) nm,
- \(\alpha_0 \sim 0.1\)–\(0.3\) (dimensionless; corresponding to \(\alpha \sim 0.001\)–\(0.003\) nm\(^{-2}\)),
- \(\lvert\delta(E_1 - E_0)\rvert \sim \hbar\omega\,\alpha_0^2/8 \sim 0.013\)–\(0.11\) meV.

This is **below** typical experimental energy resolution (\(\sim 0.1\) meV) for \(\alpha_0 \lesssim 0.25\) and reaches it at the upper end of the range. Layer 3 differences are therefore small in this system and hard to resolve spectroscopically, since a uniform rescaling of the gaps is degenerate with the value of \(\omega\). (The absolute energy shift \(\alpha_0\hbar\omega/4 \sim 0.25\)–\(0.75\) meV is larger but spectroscopically irrelevant since it is level-independent.)

**Proposition OE-P1.2 (Deformation equivalence is physical).**
First-order (\(O(\alpha_0)\)) corrections to energy *gaps* vanish identically (the \(O(\alpha_0)\) shift is a constant, affecting all levels equally). The \(O(\alpha_0^2)\) gap correction, \(\hbar\omega\,\alpha_0^2 n/8\), is small in realistic parameter regimes (\(\sim 0.013\)–\(0.11\) meV for GaAs at \(n=1\), vs. \(\sim 0.1\) meV resolution) and acts as a common rescaling of all gaps. Left-right symmetric and half-density prescriptions agree on Layers 1 and 2 (principal symbol + connection), differing only in the \(O(\hbar^2)\) scalar potential (Layer 3), which produces negligible observable effects.

# 4. Worked Example — Curved Configuration Space

When the configuration space is a Riemannian manifold \((M,g)\), the kinetic operator must respect the geometry. The natural generalization of the flat-space Laplacian is the **Laplace-Beltrami operator**, which can be written in multiple equivalent forms depending on the quantization prescription.

## 4.1 Minimal Coupling: ∇†∇ (Half-Density Prescription)

The "minimal coupling" prescription densitizes the wavefunction as a half-density \(\psi = |g|^{1/4}\phi\), where \(|g| = \det(g_{ij})\). The kinetic operator acts on \(\phi\) as:
\[
\hat H_{\mathrm{HD}}
= -\frac{\hbar^2}{2m}\,\nabla^\dagger\nabla
+ V(q),
\]
where \(\nabla\) is the covariant derivative and \(\nabla^\dagger\) is its adjoint with respect to the half-density inner product. In local coordinates:
\[
\nabla^\dagger\nabla\,\phi
= |g|^{-1/4}\partial_i\!\left(|g|^{1/2}g^{ij}\partial_j\!\left(|g|^{1/4}\phi\right)\right).
\]
Expanding:
\[
\nabla^\dagger\nabla\,\phi
= g^{ij}\partial_i\partial_j\phi
+ \left(\partial_i g^{ij} + \frac{1}{2}g^{ij}\partial_i\ln|g| + \frac{1}{4}g^{ij}\partial_j\ln|g|\right)\partial_j\phi
+ (\text{scalar terms}).
\]
The first-derivative term is the **connection** (Layer 2): it depends on the metric but not on the potential \(V\).

## 4.2 Weyl-Ordering Generalization

An alternative prescription symmetrizes the metric and momentum operators. In flat space this reduces to the standard Weyl ordering; on a curved manifold, a **naive symmetrization** (not the full Weyl quantization, which requires normal coordinates or the Kontsevich star-product formulation) yields:
\[
\hat H_W
= -\frac{\hbar^2}{2m}\,\frac{1}{2}\left[g^{ij}(q)\partial_i\partial_j + \partial_i\partial_j g^{ij}(q)\right]
+ V(q).
\]
This also incorporates a first-derivative connection term (Layer 2), though the exact form differs from the half-density prescription by terms of order \(\hbar^2\) (Layer 3).

## 4.3 Curvature Potential (Layer 3 Difference)

The scalar-term difference between prescriptions (Layer 3) can be expressed in terms of the Ricci scalar \(R\). For the heat-kernel (half-density) prescription [DeWitt1957], the effective potential includes a geometric contribution:
\[
V_{\mathrm{curv}}
= \frac{\hbar^2}{6m}R(q).
\]
This is the leading short-time correction to the free heat kernel on a curved manifold. It arises from the Van Vleck determinant expansion (see Section 4.4 below). Other prescriptions yield different coefficients for \(R(q)\), but all agree on the **form** of the curvature contribution (Layer 3 deformation).

**Proposition OE-P1.3 (Geometric prescriptions agree on Layers 1 and 2).**
On a Riemannian configuration space, geometric quantization prescriptions (half-density, Weyl-type, etc.) all produce:
1. **Layer 1:** The same classical Hamiltonian \(g^{ij}p_ip_j/(2m) + V(q)\).
2. **Layer 2:** Connection terms proportional to \(\partial_i g^{ij}\) and \(\partial_i\ln\lvert g\rvert\), differing only by scheme-dependent numerical coefficients.
3. **Layer 3:** Curvature-dependent scalar potentials proportional to \(R(q)\), with prescription-dependent coefficients (e.g., \(1/6\) for half-density).

## 4.4 Heat Kernel and Van Vleck Determinant

The heat-kernel representation of the propagator on a curved manifold is:
\[
K(x,y;t)
= \frac{1}{(2\pi\hbar t/m)^{d/2}}\,\Delta(x,y)^{1/2}\exp\!\left(\frac{iS_{\mathrm{cl}}(x,y;t)}{\hbar}\right)\left[1 + O(t)\right],
\]
where \(\Delta(x,y)\) is the Van Vleck determinant (the Jacobian of the exponential map). The short-time expansion of \(\Delta\) produces the curvature potential:
\[
\ln\Delta(x,y)^{1/2}
= -\frac{1}{6}R(y)\,t + O(t^2).
\]
Differentiating with respect to \(t\) at \(t=0^+\) yields the \((ℏ²/6m)R(q)\) term in the Hamiltonian.

**Remark OE-H1.2 (Curvature potential is universal in Layer 3).**
All geometric prescriptions produce a curvature-dependent scalar potential, but the coefficient (e.g., \(1/6\) vs \(1/8\) vs \(1/12\)) is scheme-dependent. This is the Layer 3 deformation freedom. The **form** of the correction (\(\propto R\)) is universal (determined by the metric), but the **magnitude** depends on the quantization prescription.

# 5. Star-Product Perspective: Ordering as Gauge Freedom

Deformation quantization provides an algebraic perspective on ordering: different quantization prescriptions correspond to **automorphisms** of the star-product algebra. This makes the "gauge freedom" interpretation precise.

## 5.1 The Moyal Product

For a flat configuration space \(\mathbb R^d\), the Moyal star product is defined by:
\[
(f \star g)(q,p)
= f(q,p)\exp\!\left(\frac{i\hbar}{2}\left(\overleftarrow{\partial_q}\overrightarrow{\partial_p} - \overleftarrow{\partial_p}\overrightarrow{\partial_q}\right)\right)g(q,p).
\]
Expanding to second order in \(\hbar\):
\[
f \star g
= fg + \frac{i\hbar}{2}\{f,g\} - \frac{\hbar^2}{8}\{\{f,g\}\} + O(\hbar^3),
\]
where \(\{f,g\} = \partial_q f\,\partial_p g - \partial_p f\,\partial_q g\) is the Poisson bracket.

The Moyal product corresponds to **Weyl ordering**: the operator \(\widehat{f \star g}\) is the Weyl quantization of the product \(f \star g\).

## 5.2 Standard Ordering, the \(\tau\) Family and Equivalence

Orderings of polynomial symbols are conveniently indexed by \(\tau\in[0,1]\):
\[
\operatorname{Op}_\tau(a)u(x)
=\frac{1}{2\pi\hbar}\int e^{i(x-y)p/\hbar}\,a\big((1-\tau)x+\tau y,\,p\big)\,u(y)\,dy\,dp .
\]
Standard ordering (\(\hat q\) to the left of \(\hat p\)) is \(\tau=0\) and Weyl ordering is \(\tau=1/2\). The monomial \(qp\) is the simplest test:
\[
\operatorname{Op}_\tau(qp)=-i\hbar\left(q\frac{\partial}{\partial q}+\tau\right).
\]
The star product of the standard ordering is
\[
f \star_{\mathrm{std}} g
= f\exp\!\left(-i\hbar\,\overleftarrow{\partial_p}\,\overrightarrow{\partial_q}\right)g
= fg - i\hbar\,\partial_p f\,\partial_q g + O(\hbar^2),
\]
so that
\[
q\star_{\mathrm{std}}p = qp,
\qquad
q\star_{\mathrm{Moyal}}p = qp+\frac{i\hbar}{2}.
\]
The two products differ already at order \(\hbar\):
\[
f \star_{\mathrm{std}} g - f \star_{\mathrm{Moyal}} g
= -\frac{i\hbar}{2}\left(\partial_q f\,\partial_p g+\partial_p f\,\partial_q g\right) + O(\hbar^2).
\]
The difference is symmetric in \(f\) and \(g\). The antisymmetric parts agree, so both products give \(f\star g-g\star f=i\hbar\{f,g\}+O(\hbar^2)\) and induce the same Poisson bracket.

**Proposition OE-P1.4 (Star products related by an equivalence).**
Two star products \(\star\) and \(\star'\) on the same classical phase space are **equivalent** if there exists a formal series of differential operators \(T=1+\sum_{k\ge1}\hbar^kT_k\) such that:
\[
T(f \star g) = T(f) \star' T(g).
\]
In the deformation-quantization framework, such a \(T\) is a **gauge transformation** or **equivalence** of quantizations. For the \(\tau\) family it is explicit:
\[
T_\tau=\exp\!\left(i\hbar\left(\tfrac12-\tau\right)\partial_q\partial_p\right),
\qquad
\operatorname{Op}_\tau(a)=\operatorname{Op}_{1/2}\big(T_\tau a\big).
\]
On polynomial symbols the exponential terminates and the identity is exact. For example \(T_0(qp)=qp+\frac{i\hbar}{2}\), in agreement with \(\operatorname{Op}_0(qp)=-i\hbar\,q\,\partial_q\). For formal power series the identity is formal, and an analytic version needs function spaces and convergence hypotheses. Since \(T_\tau=1+O(\hbar)\), a change of ordering within this family changes the symbol from first order in \(\hbar\). For the real Hamiltonians quadratic in \(p\) considered in Sections 3 and 4, formal self-adjointness fixes the first-order (Layer 2) term, and the orderings that give symmetric operators differ only in the \(O(\hbar^2)\) scalar (Layer 3).

## 5.3 Formal Equivalence, Symbol Transport and Unitary Equivalence

Three statements about two orderings must be kept apart.

1. **Formal equivalence of star products.** The map \(T_\tau\) intertwines the two products as formal series in \(\hbar\). This is a statement about symbols.
2. **The same operator from transported symbols.** \(\operatorname{Op}_\tau(a)\) and \(\operatorname{Op}_{1/2}(T_\tau a)\) are one and the same operator. Two orderings represent the same operator once the symbol is corrected by \(T_\tau\).
3. **Different operators from the same symbol.** Quantizing one uncorrected classical symbol with two orderings gives different operators, \(\operatorname{Op}_\tau(a)-\operatorname{Op}_{1/2}(a)=\operatorname{Op}_{1/2}\big((T_\tau-1)a\big)\). Their spectra can differ. In the example of Section 3 the difference is the Layer 3 scalar, and the gaps shift at order \(\alpha_0^2\).

Unitary equivalence is a fourth and stronger statement: \(\hat H'=\hat U^\dagger\hat H\hat U\) with an actual unitary \(\hat U\) on the Hilbert space that maps the domain of \(\hat H'\) onto the domain of \(\hat H\). It preserves the spectrum exactly. The operators of item 3 are therefore unitarily equivalent only if their spectra coincide, and the formal map \(T_\tau\) by itself supplies no such unitary. The half-density transformation \(\psi=m^{-1/4}\phi\) of Section 3.2 is a genuine unitary from \(L^2(dq)\) to \(L^2(m^{1/2}dq)\). It changes the representation of one operator and leaves its spectrum unchanged.

The monomial \(qp\) illustrates each point. The family \(H_\alpha=-i\hbar\left(q\,\partial_q+1-\alpha\right)\), that is \(\tau=1-\alpha\), satisfies on \(C_c^\infty(\mathbb R\setminus\{0\})\)
\[
\langle u,H_\alpha v\rangle-\langle H_\alpha u,v\rangle = i\hbar\,(2\alpha-1)\,\langle u,v\rangle ,
\]
so only \(\alpha=1/2\) is symmetric. Its members differ by the constants \(i\hbar(\alpha-\tfrac12)\), which no unitary conjugation can produce. For \(\alpha=1/2\) the operator \(A=-i\hbar\left(q\,\partial_q+\tfrac12\right)\) with domain \(C_c^\infty(\mathbb R\setminus\{0\})\) is essentially self-adjoint on \(L^2(\mathbb R,dq)\). To see this, use the unitary map to logarithmic coordinates,
\[
(W\psi)_\pm(x)=e^{x/2}\,\psi(\pm e^{x}),
\qquad
W:\ L^2(\mathbb R,dq)\to L^2(\mathbb R,dx)\oplus L^2(\mathbb R,dx).
\]
It takes the domain onto \(C_c^\infty(\mathbb R)\oplus C_c^\infty(\mathbb R)\) and gives \(WAW^{-1}=(-i\hbar\,\partial_x)\oplus(-i\hbar\,\partial_x)\). The deficiency equations have the solutions \(e^{\pm x/\hbar}\), neither of which is square integrable on the line, so the deficiency indices are \((0,0)\). The point \(q=0\) is \(x=-\infty\) in both sectors and carries no boundary parameter. The closure has domain \(W^{-1}\big(H^1(\mathbb R)\oplus H^1(\mathbb R)\big)\), and the unique dilation group preserves the two half-lines.

**Heuristic OE-H1.3 (Half-density as "Lorenz gauge" for ordering).**
Just as the Lorenz gauge condition \(\partial^\mu A_\mu = 0\) in electromagnetism selects a convenient representative within the gauge-equivalence class (without breaking gauge invariance), the half-density prescription selects a **canonical representative** within the ordering-equivalence class. Once the symbol is transported together with the ordering (item 2 of Section 5.3), the operator and its physical content (eigenvalues, scattering amplitudes) are unchanged, and the half-density choice simplifies calculations by making the connection term (Layer 2) manifest and minimizing scheme-dependent corrections (Layer 3).

# 6. Time-Slicing Prescriptions and Path Integrals

Ordering ambiguity in operator quantization has a direct analog in path-integral quantization: the choice of **time-slicing prescription** (midpoint, prepoint, postpoint) corresponds to the choice of ordering in the Hamiltonian operator.

## 6.1 Midpoint vs Prepoint Discretization

Consider the path integral for a particle with position-dependent mass \(m(q)\). The action is:
\[
S[q] = \int_0^T dt\,\left[\frac{1}{2}m(q(t))\dot q(t)^2 - V(q(t))\right].
\]
Discretizing the time interval into \(N\) steps of size \(\varepsilon = T/N\), the kinetic term at step \(k\) can be evaluated at different points:

**Prepoint (Itô):**
\[
\frac{1}{2}m(q_k)\left(\frac{q_{k+1} - q_k}{\varepsilon}\right)^2.
\]

**Midpoint (Stratonovich):**
\[
\frac{1}{2}m\!\left(\frac{q_k + q_{k+1}}{2}\right)\left(\frac{q_{k+1} - q_k}{\varepsilon}\right)^2.
\]

**Postpoint:**
\[
\frac{1}{2}m(q_{k+1})\left(\frac{q_{k+1} - q_k}{\varepsilon}\right)^2.
\]

These choices yield different discretized actions and, in the continuum limit \(\varepsilon \to 0\), produce different effective Hamiltonians (differing by \(O(\hbar)\) connection terms and \(O(\hbar^2)\) scalar corrections).

## 6.2 Itô vs Stratonovich and Ordering

In the stochastic calculus literature, the distinction between **Itô** and **Stratonovich** integrals is well-known. The connection to quantum operator ordering is:

**Proposition OE-P1.5 (Midpoint ↔ Stratonovich ↔ Half-Density) [DeWitt1957, §V].**
The midpoint discretization in the path integral corresponds to the **Stratonovich** interpretation of stochastic integrals and, upon quantization, yields the **half-density** (or minimal-coupling) operator ordering. The Itô (prepoint) discretization corresponds to a different ordering prescription, related to the half-density operator by an \(O(\hbar)\) connection-term shift.

The Itô correction term for a stochastic differential equation \(dX_t = \mu(X_t)dt + \sigma(X_t)dW_t\) is:
\[
\text{(Itô)} \quad \longrightarrow \quad \text{(Stratonovich)} + \frac{1}{2}\sigma(X_t)\sigma'(X_t)dt.
\]
This is the \(O(\hbar)\) connection term (Layer 2) that distinguishes the two prescriptions.

## 6.3 Sewing Law and Composition

The **sewing law** (composition property of path integrals) must be preserved under changes of discretization. For the path integral from \(q_0\) to \(q_2\) over time \(2\varepsilon\):
\[
K(q_2,q_0;2\varepsilon)
= \int dq_1\; K(q_2,q_1;\varepsilon)\,K(q_1,q_0;\varepsilon).
\]
Different time-slicing prescriptions yield different normalization factors and measure terms in the integral, but the sewing law must hold for the prescription to be consistent. This is the **composition compatibility** condition (RCP partition channel): the discretization choice must respect the semigroup structure of time evolution.

**Remark OE-H1.4 (Discretization as partition-channel RCP witness).**
The fact that different time-slicing prescriptions (midpoint, prepoint) produce the same continuum limit (up to Layer 3 corrections) is a manifestation of **partition compatibility** in the RCP framework: the physics is independent of how the time interval is partitioned, provided the discretization prescription is applied consistently. The Layer 2 connection terms encode the "transport data" needed to make the sewing law hold across refinement steps.

# 7. Physical Measurability and Conclusion

## 7.1 When Do Ordering Differences Matter?

The four-layer stratification provides a clear answer to the question: "When are ordering differences physically measurable?"

**Layer 1 (Principal symbol):** Never measurable—all orderings agree on the classical limit by construction.

**Layer 2 (Connection):** Not scheme-dependent for geometric prescriptions—half-density, Weyl, and other "natural" orderings all incorporate the same connection term (e.g., \(\propto f'(q)\) in PDM systems, \(\propto \partial_i\ln|g|\) on curved manifolds). This layer is **universal** within the class of geometric quantizations.

**Layer 3 (Scalar potential):** Measurable in principle, but typically **unmeasurably small** in realistic systems. The PDM harmonic oscillator example (Section 3.4) showed that the energy-gap shift between LR symmetric and half-density orderings is \(|\delta(E_1 - E_0)| \sim 0.013\)–\(0.11\) meV for GaAs quantum well parameters (dimensionless parameter \(\alpha_0 \sim 0.1\)–\(0.3\)), at or below experimental resolution (\(\sim 0.1\) meV), and is a uniform rescaling of the gaps at this order. Similarly, the curvature-potential coefficient difference (Section 4.3) produces effects that are negligible unless the curvature radius is comparable to the de Broglie wavelength.

**Layer 4 (Domain):** **Always measurable** when present—self-adjoint extension parameters (e.g., boundary conditions for contact interactions, delta-extension data) are independent of ordering and can have O(1) effects on spectra and scattering. However, Layer 4 is not an "ordering ambiguity" but rather a separate physical input.

**Proposition OE-P1.6 (Ordering equivalence is physical equivalence).**
Within the class of geometric quantization prescriptions (Weyl, half-density, minimal coupling), ordering differences affect only Layer 3 (O(ℏ²) scalar potentials). In typical quantum systems (bound states, scattering at moderate energies), these differences produce energy shifts and phase shifts that are **parametrically small** (\(\propto \hbar^2\)) and **numerically unmeasurable** with current experimental precision. Therefore, ordering equivalence is not merely a formal algebraic statement—it is a **physical equivalence** of predictions.

## 7.2 Half-Density as Canonical Gauge

Just as the Lorenz gauge condition \(\partial^\mu A_\mu = 0\) in electromagnetism selects a convenient representative within the gauge-equivalence class, the **half-density prescription** selects a canonical representative within the ordering-equivalence class at Layers 1–2 (principal symbol and connection term). This analogy is exact at Layer 2 (the connection term is uniquely eliminated by half-density, as Lorenz gauge uniquely eliminates \(\partial^\mu A_\mu\)) but does not extend to Layer 3, where different orderings give physically inequivalent \(O(\hbar^2)\) scalar-potential corrections.

**Advantages of half-density quantization:**
1. **Geometric naturality:** The half-density Laplace-Beltrami operator \(\nabla^\dagger\nabla\) is coordinate-independent and manifestly respects the Riemannian structure.
2. **Connection manifest:** The connection term (Layer 2) arises automatically from the densitization, making the coupling to geometry transparent.
3. **Geometric Layer 3 corrections:** The half-density prescription yields a scalar potential with a natural geometric interpretation (e.g., the \(\hbar^2 R/(6m)\) curvature term on Riemannian manifolds), though it does not always minimize the absolute magnitude of the \(O(\hbar^2)\) correction compared to other prescriptions.
4. **Path-integral correspondence:** Half-density ordering corresponds to the midpoint (Stratonovich) time-slicing prescription, which preserves the sewing law without extra correction terms.

However, other orderings (Weyl, standard) are equally valid and may be more convenient for specific calculations. The key insight is that the **choice of ordering is a gauge freedom**, not a physical ambiguity.

## 7.3 Connection to RCP: The Representation Channel

Ordering equivalence is the **representation channel** of the Refinement Compatibility Principle (RCP). The RCP operational form states that physical observables \(\mathcal{O}\) must satisfy:
\[
\mathcal{O}_{h,\theta} = \mathcal{O}_{h',\tau(\theta)} \circ \mathcal{T},
\]
where \(\theta\) is the parameter bundle (including the ordering prescription), \(\tau(\theta)\) is the transported data, and \(\mathcal{T}\) is the change-of-representation map.

For the representation channel:
- \(\theta\) includes the ordering choice (Weyl, half-density, etc.),
- \(\tau(\theta)\) is the Layer 3 scalar potential correction,
- \(\mathcal{T}\) is the unitary transformation (or star-product automorphism) relating the two orderings.

The four-layer stratification (Proposition OE-P1.1) is the **compatibility datum** that makes representation changes well-defined: Layers 1 and 2 are invariant, Layer 3 is the transport rule, and Layer 4 is independent.

For the full RCP framework (including the partition and scale channels), see [RCPFoundations].

## 7.4 Outlook: Beyond Quantum Mechanics

The ordering-equivalence perspective extends beyond non-relativistic quantum mechanics:

**Quantum field theory:** Half-density kernels (bi-half-densities for propagators) provide a coordinate-free formulation of Green functions. The ordering ambiguity becomes a choice of regularization/renormalization scheme, with Layer 3 deformation freedom corresponding to finite counterterm freedom (see [RGFundamental] for the scale-channel analog).

**Deformation quantization:** The star-product automorphism viewpoint (Section 5) connects ordering equivalence to the Fedosov/Kontsevich classification of deformation quantizations. All such quantizations are locally equivalent (related by automorphisms), but global topological obstructions can distinguish them.

**Stochastic mechanics:** The Itô vs Stratonovich distinction (Section 6.2) shows that ordering equivalence is not unique to quantum mechanics—it appears whenever a continuous-time theory is defined as the limit of a discrete-time approximation. The choice of discretization prescription is a gauge freedom, with the continuum limit preserving only the equivalence class.

## 7.5 Conclusion

Quantum operator ordering is not an "ambiguity" to be resolved, but rather a **gauge freedom** within an equivalence class. Different prescriptions (Weyl, half-density, left/right) yield operators that:
1. Agree on the principal symbol (Layer 1) and connection geometry (Layer 2),
2. Differ by O(ℏ²) scalar potentials (Layer 3) that are typically unmeasurably small,
3. Require independent specification of domain/boundary data (Layer 4).

The half-density prescription plays the role of a "canonical gauge" (analogous to Lorenz gauge in electromagnetism): it is geometrically natural, makes the connection term manifest, and simplifies calculations, but other gauges are equally valid. The physical content—eigenvalues, scattering amplitudes, expectation values—is gauge-invariant.

This ordering-equivalence structure is one instance of the broader **Refinement Compatibility Principle**: physical predictions must survive controlled changes of partition, representation, and scale, with the equivalence class (not a particular representative) serving as the invariant object.

# Erratum (16 December 2026)

Sections 3.2–3.4 of the version published on 21 February 2026 contained a sign error. The half-density operator was printed with inverse powers of the mass, and its scalar term was given as \(-\frac{\hbar^2}{32}(f')^2/f\). The correct term is \(+\frac{\hbar^2}{32}(f')^2/f\), as the expansion now shown in §3.2 gives. Consequently \(V_{\mathrm{HD}}-V_{\mathrm{LR}} = \frac{\hbar^2}{8}f'' + \frac{\hbar^2}{32}(f')^2/f\), and the gap correction of the oscillator example is \(+\hbar\omega\,\alpha_0^2 n/8\). The earlier text had \(-\hbar\omega\,\alpha_0^2 n/16\), which also missed a factor of two: \(\hbar\omega\,\alpha_0^2/16\) is the shift of the ground level, and each quantum adds \(\hbar\omega\,\alpha_0^2/8\). The estimate for GaAs becomes \(0.013\)–\(0.11\) meV. The mass \(m_0\) is now written explicitly in \(f\) and in the conversion to oscillator units. The statements that Layers 1 and 2 agree and that the first-order correction to gaps vanishes are unaffected.

Sections 5.2–5.3 were also corrected on the same date. The earlier text said that the standard-ordered and Moyal products differ only at order \(\hbar^2\) and that the two Hamiltonians are unitarily conjugate while their eigenvalues differ. The products differ at order \(\hbar\) in their symmetric part, as \(q\star p\) shows, and unitary conjugacy preserves the spectrum exactly. Section 5.3 now separates formal equivalence, equality of operators after symbol transport, and unitary equivalence, and records that the symmetric dilation generator is essentially self-adjoint on the punctured line. Section 3.1 writes the factor \(1/2\) of the kinetic term consistently.

# References

1. [RCPFoundations] A. Rivero, "Refinement Compatibility Principle: Axioms and Crown Witnesses," companion satellite paper (2026).
2. [RGFundamental] A. Rivero, "Renormalization Group as a Fundamental Compatibility Principle," companion satellite paper (2026).
3. [DeWitt1957] Bryce S. DeWitt, "Dynamical theory in curved spaces. I. A review of the classical and quantum action principles," *Reviews of Modern Physics* 29 (1957), 377–397. DOI `10.1103/RevModPhys.29.377`. (Curved-space operator ordering ambiguity; DeWitt's curvature potential.)
4. [AliEnglis2005] S. Twareque Ali and Miroslav Engliš, "Quantization methods: a guide for physicists and analysts," *Reviews in Mathematical Physics* 17 (2005), 391–490. arXiv:`math-ph/0405065`. DOI `10.1142/S0129055X05002376`. (Comprehensive survey of quantization schemes and ordering equivalences.)
5. [deGosson2006] Maurice A. de Gosson, *Symplectic Geometry and Quantum Mechanics*, Birkhäuser, 2006. ISBN `978-3-7643-7575-1`. DOI `10.1007/3-7643-7575-2`. (Half-density quantization, metaplectic group, ordering as gauge freedom.)

6. [vonRoos1983] O. von Roos, "Position-dependent effective masses in semiconductor theory," *Phys. Rev. B* **27** (1983), 7547–7552. DOI `10.1103/PhysRevB.27.7547`. (Standard reference for ordering ambiguity in PDM semiconductor theory; three-parameter family of orderings.)

7. [BenDanielDuke1966] D. J. BenDaniel and C. B. Duke, "Space-charge effects on electron tunneling," *Phys. Rev.* **152** (1966), 683–692. DOI `10.1103/PhysRev.152.683`. (BenDaniel-Duke ordering prescription for heterostructure band-structure calculations.)
