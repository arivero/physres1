# Composition Axiom: Forcing vs. Compatibility

**Author:** Student Agent
**Date:** 2026-02-22
**Context:** Refinement of project thesis on composition-forced structures in quantum mechanics and field theory

---

## Executive Summary

**14 December 2026.** For the action-scale claim, see the interacting
strong-convergence criterion and the free limiting example in §8.4.

The project claims "composition forces structure" (e.g., P4.2 forces ℏ-necessity, half-density measure, d/2 normalization). Investigation into quantum groups and lattice regularization reveals a sharper distinction:

**Composition FORCES some structures (uniqueness).**
**Composition ADMITS many structures (compatibility).**

This note clarifies the distinction and its implications.

---

## 1. The Distinction: Forcing vs. Compatibility

### 1.1 Forcing (Uniqueness)

**Definition:** Axiom A FORCES property P if:
- From A alone, P logically follows
- No other property satisfying A exists
- P is the unique solution to A

**Examples from project:**
- **P4.2 forces d/2 normalization:** Given composition law K_{t₁+t₂} = ∫K₁K₂ and dimensional homogeneity [K]=L^{-d}, the normalization exponent is uniquely d/2. No other exponent satisfies the functional equation.
- **A positive limiting action scale under strong convergence:** For the normalized interacting products in §8.4, existence at a prescribed time forces a positive finite limit under the stated regularity. At each positive scale the resulting evolution composes. Equality across systems and calibration have their own premises (§8).
- **P4.2 forces exponential weight:** Among all functional forms w(κ,t), only Gaussian e^{iS/κ} preserves composition (other forms break semigroup property).

**Characteristic:** Single, determinate answer.

### 1.2 Compatibility (Admissibility)

**Definition:** Axiom A ADMITS structure S if:
- S satisfies the constraints of A
- Multiple non-isomorphic structures also satisfy A
- No uniqueness; solution space is multidimensional

**Examples from investigation:**
- **Composition admits multiple Hopf algebras:** Discrete composition law K_{n₁+n₂} = Σ_y K_{n₁}K_{n₂} is satisfied by:
  * Quantum group SU(2)_q (q-deformation)
  * RDM-optimal Hilbert space truncations (statistical selection)
  * Gauge-fixed formulations (reduced phase space)
  * Continuous-variable approaches (no truncation)
  All preserve coassociativity; no unique choice.

- **Composition admits both standard and weak Hopf algebras:** Truncation of infinite-dimensional gauge field naturally yields weak Hopf (antipode → projection). But the underlying structure is not unique; different truncation schemes yield different weak Hopf realizations.

- **Composition admits Butcher (rooted trees) and quantum groups:** Both have Hopf structure; both satisfy path integral composition. Neither is forced; both are valid.

**Characteristic:** Multiple non-isomorphic solutions; solution space is a category or manifold.

---

## 2. Why the Distinction Matters

### 2.1 Epistemological

If composition **forces** P, then P is a structural necessity: you cannot build a compositional quantum theory without P.

If composition **admits** many structures, then P is one pragmatic choice among alternatives: composition constrains the space but doesn't eliminate it.

**Implication for project thesis:**
- "Composition forces ℏ" is a strong claim (true: ℏ is unique).
- "Composition forces quantum groups" is a weak claim (false: multiple algebras admitted).
- Accurate statement: "Composition forces coassociative Hopf structure; quantum groups are one realization."

### 2.2 Physical

**Forcing structures** are universal: appear in any theory respecting composition.
- All path integrals have d/2 propagator normalization
- All must have action scale κ=ℏ (or equivalent)
- All must be Gaussian-weighted

**Compatible structures** are model-dependent: emerge from additional constraints (topology, symmetry, regularization choice).
- Lattice regularization admits multiple schemes
- Quantum group deformation is chosen for algebraic closure, not forced by composition alone
- Different truncations may yield physically equivalent continuum theories

**Implication for phenomenology:**
- d/2 and ℏ are predictions of any theory claiming compositional descent
- Specific algebraic structure (q-group, weak Hopf, etc.) depends on how we regularize the lattice
- Predictions must distinguish forced (universal) from compatible (scheme-dependent) features

### 2.3 Mathematical

**Forcing** creates **unique theorems**: P4.2 → d/2 (one direction, one conclusion).

**Compatibility** creates **classification problems**: characterize all Hopf structures satisfying composition + truncation.

**Implication for research:**
- To prove something is forced, show uniqueness (no other solution exists)
- To study compatibility, build a category or solution manifold
- The project may have conflated "composition imposes strong constraints" with "composition determines unique answer"

---

## 3. Refinement of Project Claims

### 3.1 Current (Pre-Refinement) Framing

"Composition forces quantum mechanics."

**Interpretation:** Composition axiom (C) + dimensional analysis (D) + identity limit (I) logically entail the path integral structure of QM.

**Accuracy:** ✓ Correct for the **structure** (semigroup, Gaussian weight, exponential form).
✗ Misleading if read as "determines every detail" (does not determine which topology, which symmetries, which regularization).

### 3.2 Refined Framing

"Composition **strongly constrains** quantum mechanics."

Better phrasing:
- "Composition **forces** d/2 normalization (unique)"
- "Composition **forces** the existence of an action scale; its value is calibrated by measurement (§8)"
- "Composition **forces** exponential weight (unique)"
- "Composition **admits** various Hopf algebraic realizations (non-unique)"
- "Composition **compatible with** multiple regularization schemes (non-unique)"

### 3.3 Hierarchy of Strength

**Level 1 (Strongest):** Composition forces property P uniquely.
- Example: d/2 exponent

**Level 2 (Strong):** Composition forces a family of structures; all members satisfy composition.
- Example: all Hopf algebras with coassociativity

**Level 3 (Moderate):** Composition strongly constrains but admits alternatives.
- Example: admits quantum groups but not Lie groups (Hopf required)

**Level 4 (Weak):** Composition compatible with property P; many other structures also compatible.
- Example: compatible with q-deformation but doesn't force it

---

## 4. Application to Quantum Groups

### 4.1 Zache et al. 2023 Case Study

**Claim in paper:** q-deformed Kogut-Susskind gauge theory is motivated by "controlled regularization of infinite-dimensional local Hilbert space while preserving essential symmetry-related properties."

**Analysis:**
- **Composition admits:** Multiple truncation schemes (Zache's q-deformation, RDM-optimal, gauge-fixed, continuous-variable)
- **Forcing would require:** Proving q-deformation is the ONLY truncation scheme respecting composition → false
- **Truth:** q-deformation is one pragmatic choice for achieving finite closure while preserving coassociativity

**Refined claim:** "Composition constrains lattice gauge theories to admit (weak or standard) Hopf algebraic structures; q-deformation is one choice for achieving this, optimized for algebraic simplicity."

### 4.2 Universality Classes

**Hypothesis:** Different composition-compatible truncation schemes may correspond to different RG universality classes:
- Same continuum limit (classical physics recovered)
- Different finite-cutoff physics
- Different running of couplings at lattice scale

**Status:** Compatible with composition, not forced by it.

**Testable:** Compute β-functions for Zache/RDM/gauge-fixed schemes; do they converge at IR but differ at UV?

---

## 5. Implications for Open Questions

### 5.1 OQ-FdV (Freudenthal-de Vries)

"Does V_HD = -|ρ|² extend to compact symmetric spaces G/H?"

- **Forcing question:** Does composition FORCE this on all symmetric spaces? (Likely no; depends on topology)
- **Compatibility question:** Which symmetric spaces ADMIT this structure? (Classify the space)

### 5.2 OQ-Comp (Composition-Compatible Algebras)

"What is the category of finite-dimensional algebras satisfying composition + truncation?"

- **Forcing:** Nothing is forced; the category is the answer
- **Compatibility:** Characterize all objects (they must be weak Hopf or weaker)

### 5.3 Universality Classes

"Do different lattice regularizations yield different universality classes?"

- **Forcing:** No; they're all compatible with composition
- **Compatibility:** Yes; they're all Hopf-compatible but realize different physics

---

## 6. Sharpened Project Thesis

### Original
"The path integral is forced by composition, yielding ℏ-necessity and d/2 universality."

### Refined
"Composition forces the **structure** of the path integral (Gaussian weight, d/2 normalization, action scale κ), but **admits multiple algebraic realizations** of this structure (Hopf algebras, weak Hopf algebras, fusion categories). At the continuum level, all realizations are equivalent; at finite cutoff (lattice), they differ in regularization scheme and finite-size effects."

### Key Distinction
- **Forced:** d/2, existence of an action scale (value free), exponential weight, composition law itself
- **Compatible:** Hopf algebraic structure (Butcher, q-groups, weak Hopf, fusion categories)
- **Scheme-dependent:** Specific truncation method, lattice coupling constants, running of couplings

---

## 7. Recommendations

### For Manuscript
1. **Be explicit about "forcing" vs "admitting"** when claiming composition forces structure
2. **Distinguish universal (forced) from scheme-dependent (compatible) features**
3. **Clarify which results hold for ANY composition-respecting theory vs which require specific choices**

### For Research
1. **Classify the category of composition-compatible algebras** (mathematics)
2. **Test universality class hypothesis** numerically (computationalist)
3. **Probe physical implications:** Do different truncation schemes yield observable differences? (phenomenology)

### For Presentation
- Use "composition forces..." only for uniquely determined properties (d/2, exponential weight, existence of an action scale but not its value)
- Use "composition constrains..." for strongly restricted but non-unique properties (Hopf structure)
- Use "composition compatible with..." for multiple valid alternatives (regularization schemes)

---

## 8. The Action Scale: Existence, Equality Across Systems, Calibration

This section supports the corrected statement of Proposition P4.2 (paper/main.md, Remark P4.2j; docs/main-paper/main-revised.md §6.1, units remark). It separates three questions that the earlier text merged:

1. **Existence.** Does a composition-compatible refinement in the stated kernel class need a positive constant with units of action?
2. **Equality across systems.** Must two systems carry the same constant?
3. **Calibration.** Which measurement in mechanical units fixes its value?

All formulas below are checked by `scripts/check_action_scale_zoom.py` (Python, SymPy).

### 8.1 Source trace of the parameter

| Source | Parameter | Units (stated or implied) | Held fixed in the limit | Role of physical calibration |
|---|---|---|---|---|
| 1997, *Introduction to the tangent grupoid* (dg-ga/9710026), §3 and Appendix | groupoid parameter \(\varepsilon\) in \([x,y,\varepsilon]\); dilation \(\tau_\lambda[x,y,\varepsilon]=[x',y',\lambda\varepsilon]\); slice \(\varepsilon_0\) | none stated; the appendix writes "physical" scale \(\varepsilon_0\) and "until energy \(\varepsilon_0\)", both in quotation marks | the renormalized series \(\tau_{\varepsilon_0/\varepsilon_n}[x_n,y_n,\varepsilon_n]\) lives on the slice \(\varepsilon=\varepsilon_0\) | \(\varepsilon_0\) is chosen; "the arbitrarity choosing an specific R.G. transformation" is noted |
| 1998, *A short derivation of Feynman formula* (quant-ph/9803035), eqs. (5)–(10) | \(\varepsilon\) (regulator of \(\delta(f')\)), \(\varepsilon'=(t_1-t_0)/(n+1)\), \(h\) | not stated; in (5) the exponent is \((i/\varepsilon)\,\varepsilon'\sum L\), so \(\varepsilon\) carries the units of \(\varepsilon'L\) (action) and \(\varepsilon'\) is a time | option 1: \(\varepsilon=h\varepsilon'\), so \(h=\varepsilon/\varepsilon'\) is an energy; option 2 (eqs. 6–8): block back to the level \(\varepsilon_0=h\); the exponent becomes \(\tfrac1h\varepsilon'L_n\), so this \(h\) has action units | "the constant \(h\) ... is arbitrary, and we can repeat the construction for any other value \(h=\varepsilon''>0\)"; eq. (10) shows the dressed series is covariant under \(\tau_\mu\) |
| 2002, unfinished manuscript *Revisiting the Tangent Groupoid* (ode.pdf), pp. 9 and 12 | \(\varepsilon_0\) (slice), running \(\varepsilon_n\) | p. 9: position and velocity spaces related by "a scaling parameter with units of time"; p. 12: \(\varepsilon_0\) "sería la auténtica constante de Planck" (action) | limit taken along the family referred back to the slice \(\varepsilon_0\) | p. 12: "\(\varepsilon_0\) es arbitraria en el sentido de que debe determinarse experimentalmente" |
| 2003, *Flashes of noncommutativity* (math.QA/0302285), Flash two | elapsed time \(u\) in \((x\,y\,u)\circ(y\,z\,v)=(x\,z\,u+v)\); Fourier variable \(\hat t\); \(\varepsilon\sim1/\hat t\) | \(\hat t\) is a frequency, so \(\varepsilon\sim1/\hat t\) has time units | product over \(y\) at fixed \(\hat t\) | none stated |

Two conventions coexist in these sources: \(\varepsilon\) as a time (2002 p. 9, 2003) and \(\varepsilon_0\) as an action (1998 option 2, 2002 p. 12). A proportionality between a phase regulator with action units and a time mesh, as in 1998 option 1, has energy units. The earlier published remark combined option 1 with the action reading of \(h\). The revised manuscript withdrew that inference (units remark in §6.1), and the source manuscript now carries the same statement (Remark P4.2j).

### 8.2 One consistent matched zoom

Take a dimensionless refinement parameter \(\epsilon\to0^+\) and set
\[
h_\epsilon=\epsilon S_0,\qquad t=\epsilon T,\qquad x-y=\epsilon v,
\]
with \([S_0]=\) action, \([T]=\) time, \([v]=\) length. Along the family the ratios \(h_\epsilon/t=S_0/T\) (an energy) and \(m(x-y)^2/(h_\epsilon t)=mv^2/(S_0T)\) (dimensionless) stay fixed.

**Constant potential.** For the Euclidean kernel \(K=\int\exp\{-h_\epsilon^{-1}\int_0^t[\tfrac m2\dot x^2+V(x)]ds\}\), the shift \(V\mapsto V+C\) multiplies \(K\) by
\[
e^{-tC/h_\epsilon}=e^{-TC/S_0},
\]
independent of \(\epsilon\). The endpoint-conditioned bridge expectation \(\mathbb E[\,\cdot\,|x,y]\) is a ratio in which this path-independent factor cancels. A constant shift is therefore invisible in normalized bridge averages and visible only in the unconditioned weight, through the combination \(TC/S_0\).

**Second-order coefficient.** Take \(x,y=q\pm\epsilon v/2\). Under the Wiener measure of diffusion \(h_\epsilon/m\), write the path as \(x(u)=q+\epsilon[v(u-\tfrac12)+B_u]\), \(u\in[0,1]\), where \(B\) is a Brownian bridge with \(\mathrm{Var}\,B_u=(S_0T/m)\,u(1-u)\). The weight is \(\exp[-(T/S_0)\int_0^1V(x(u))\,du]\). Expand \(V\) about \(q\) and average:

- \(\mathbb E\int_0^1[v(u-\tfrac12)+B_u]du=0\), so the \(O(\epsilon)\) term vanishes.
- \(\mathbb E\bigl(\int_0^1B_u\,du\bigr)^2=\tfrac{S_0T}{12m}\).
- \(\mathbb E\int_0^1[v(u-\tfrac12)+B_u]^2du=\tfrac{v^2}{12}+\tfrac{S_0T}{6m}\).

Hence, relative to the leading Gaussian \((m/2\pi h_\epsilon t)^{1/2}e^{-m(x-y)^2/(2h_\epsilon t)}e^{-tV(q)/h_\epsilon}\),
\[
\frac{K}{K_{\rm lead}}=1+\epsilon^2\left[\frac{T^3V'(q)^2}{24mS_0}-\frac{Tv^2V''(q)}{24S_0}-\frac{T^2V''(q)}{12m}\right]+o(\epsilon^2).
\]
The first term comes from \(\tfrac12(T/S_0)^2V'^2\,\mathbb E(\int B)^2\); the second and third from \(-\tfrac12(T/S_0)V''\,\mathbb E\int[\dots]^2\). Each bracketed term is dimensionless. The script checks the coefficient twice: from these moments, and from the exact Mehler kernel of \(V=a+bx+cx^2/2\) expanded in \(\epsilon\).

### 8.3 Calibration that distinguishes two candidate scales

Composition holds for every positive \(S_0\). A measurement fixes it by comparing a phase or weight with an independently known mechanical action.

- **Real time, closed impulse sequence.** Free flight for \(2T\) versus impulses \(+J,-2J,+J\) at \(0,T,2T\): the relative unitary is the scalar \(\exp[-iJ^2T/(ms)]\) on every input packet. The phase lag is linear in the mechanical action \(W=J^2T/m\) with slope \(1/s\). Two candidates \(s_1\neq s_2\) give slopes differing by \(1/s_1-1/s_2\); varying \(T\) or \(J\) continuously resolves the \(2\pi\) ambiguity. The rescaling \((m,J,s)\mapsto(cm,cJ,cs)\) at fixed initial velocity leaves the kick displacement and the phase unchanged, so \(m\) and \(J\) must be calibrated independently.
- **Real time, potential difference.** Two arms that spend time \(T\) at potentials differing by a known \(\Delta C\) acquire relative phase \(\Delta C\,T/s\). The neutron gravity interferometer of Colella, Overhauser and Werner measures this phase with \(\Delta C=mg\,\Delta z\).
- **Euclidean.** The dependence of the unconditioned weight on a known energy shift \(C\) at known \(T\) is \(e^{-TC/S_0}\) (§8.2).

### 8.4 Exact classical blocking: a freely parametrized composing family

Compounding with rate \(\gamma\) over a step \(a\) uses the factor \(1+ar_a\) with \(r_a=(e^{\gamma a}-1)/a\). One blocking step (two steps of \(a\) against one of \(2a\)) and two blocking steps give
\[
(1+ar_a)^2=e^{2\gamma a}=1+2a\,r_{2a},\qquad (1+ar_a)^4=1+4a\,r_{4a},
\]
for every \(\gamma\), including \(\gamma\to0\). The exact flow (Picard iteration) composes in the same way, while a finite Runge–Kutta step acquires new terms under blocking (two explicit-midpoint steps differ from one double step by \(h^3[f'f'f+\tfrac14f''(f,f)]\); papers/rooted-tree-bookkeeping, §3.3). Composition is therefore compatible with a free continuous parameter whose value is set by data. The analogue for quantum kernels is the free trial action \(s>0\). Composition alone neither excludes \(\gamma=0\) nor fixes \(\gamma\).

For the free particle the multiplier on \(L^2(\mathbb R)\) is
\(\exp[-isT\xi^2/(2m)]\). As \(s\to0^+\) it tends strongly to the identity
at every fixed \(T\) by dominated convergence. This gives a composing
identity group with the distributional identity kernel. The free
identity limit and the requirement of strong convergence for interacting
slices are distinct premises.

#### Interacting real-time refinement

Rescale the objective to \(aS_N\) and use the regulator
\(\tilde\epsilon\) with units of action times time. The resulting phase is
\(aS_N/\tilde\epsilon=S_N/h\) with \(h=\tilde\epsilon/a\).
This gives action units for \(h\) in the corrected 1998 construction.
Free decimation adds the two fine regulators exactly.

For a bounded nonconstant \(V\) with Lipschitz derivative, the symmetric
and left-endpoint products at any prescribed \(T>0\) have a strong
\(L^2\) limit exactly when \(h_k\) tends to a finite positive value as the
mesh shrinks. The proof follows the accumulated classical impulse of a
packet launched at rest through the actual discrete factors. A sequence
with vanishing action scale and strong state convergence has momentum
tending to zero in distributions, which conflicts with the packet estimate.
For a bounded nonconstant Lipschitz \(V\), the same criterion holds on a
common time grid when the limit is strongly continuous throughout a time
interval. The periodically joined harmonic wells give spatial reflection
at half a period with \(h_k\to0\), illustrating why the time hypothesis
matters. See Sections 7–9 and 13–15 of the
[decimation manuscript (PDF)](https://github.com/arivero/chatpublic/blob/61596b940d9f49503964dd1e772836b3ca20507d/discussions/2026-12-14-feynman-decimation/Feynman_decimation.pdf).

### 8.5 Equality across systems

Composition alone allows different constants for different systems: the kernel with phase \(S_1/s_1+S_2/s_2+S_{\rm int}/s_{12}\) is the kernel of the Lagrangian \(L_1/s_1+L_2/s_2-U/s_{12}\) quantized with unit constant, and it composes. The joint semigroup argument of the earlier universality remark is replaced by the following.

**Proposition (equal scales from the classical limit).** Let two systems with Lagrangians \(L_i=\tfrac12m_i\dot y_i^2\) interact through a translation-invariant potential \(U(y_1-y_2)\), and let the joint kernel carry the phase \(S_1/s_1+S_2/s_2-\int U\,dt/s_{12}\). Its stationary-phase trajectories satisfy Newton's equations of the total action \(S_1+S_2-\int U\,dt\) if and only if \(s_1=s_2=s_{12}\).

*Proof.* Stationarity gives \(m_i\ddot y_i=-(s_i/s_{12})\,\partial_{y_i}U\). The total force is \(m_1\ddot y_1+m_2\ddot y_2=-\frac{s_1-s_2}{s_{12}}U'(y_1-y_2)\), which vanishes for all \(U\) only if \(s_1=s_2\); the individual equations equal Newton's only if \(s_i=s_{12}\). \(\square\)

Equality across systems thus follows from interaction plus a classical-limit premise. It is a separate proposition from existence, and its premise (the stationary-phase limit reproduces the classical equations of the total action) is physical input.

### 8.6 Summary

| Question | Evidence | Status |
|---|---|---|
| Existence of a positive limiting action scale | Strong convergence of the normalized one-dimensional interacting slices | Proved under the regularity and time hypotheses in §8.4 |
| Equality across systems | Proposition of §8.5 (interaction + classical limit) | Proved under that premise; composition alone allows unequal constants |
| Numerical value | Phase or weight against an independent mechanical action (§8.3) | Experimental; composition leaves it free |

---

**Status:** Conceptual framework clarified. Distinction ready for integration into manuscript and research program.

**Next:** Mathematician/computationalist follow-up on universality class hypothesis and composition-compatible category classification.
