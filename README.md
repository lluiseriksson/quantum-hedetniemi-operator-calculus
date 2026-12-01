# Non-Commutative $s$-List Operator Calculus, Polar-Decomposition Trace-Norm Stability, and the Quantum Wide-Coloring Hierarchy for Hedetniemi's Conjecture

[![CI](https://github.com/lluiseriksson/quantum-hedetniemi-operator-calculus/actions/workflows/ci.yml/badge.svg)](https://github.com/lluiseriksson/quantum-hedetniemi-operator-calculus/actions/workflows/ci.yml)

**Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden)  
**License:** Code & Lean 4 formalization under MIT; manuscript under CC-BY-4.0.

## Summary of Main Results

Building directly on Julius A. Zeiss's refutation of the quantum Hedetniemi conjecture (`arXiv:2609.20690`), this repository provides exact zero-float computational certificates and a standalone Lean 4.36.0 formalization (20 theorems, zero `sorry`, zero warnings, zero `Classical.choice`, zero `Lean.ofReduceBool`) for five structural advances:

1. **Universal Quantum Wide-Coloring & Purely Analytic All-$c$ Refutation:** Lifts Tardif's 3-wide $m$-coloring construction (odd or even $m$, arbitrary $c \ge \max\{m+q+1, 3q+2\}$) into arbitrary nonzero unital $C^*$-algebras. Applying principal submatrices of Zeiss's analytic $M = A + 10I$ on the truncated binary Golay coset graph $F_{1024}$ (zero SDP) slashes Zeiss's analytic counterexample from $c = 1538$ to **$c = 1352$** ($p = 901$ odd, $q = 450$) and proves failure for **every integer $c \ge 1358$** across $\chi_{C^*}, \chi_{qc}, \chi_{qa}, \chi_{qs}, \chi_q, \chi$.
2. **Non-Commutative $s$-List Cauchy–Schwarz Operator Lemma & Quantum Tardif $c = 4$ Theorem:** Extends Zeiss's 2-list operator calculus to $s$-element lists via $\Phi^2 \le |\Theta|\Phi(\sum_{r\in\Theta} D_{v,r})\Phi$, proving $\chi_{C^*}(H^{\mathrm{Tar}}_{4,k}) = \chi_q(H^{\mathrm{Tar}}_{4,k}) = \chi(H^{\mathrm{Tar}}_{4,k}) = 5$ for all $k \ge 1$ ($|V| = 14\cdot 2^{k-1}-1$: $13, 27, 55$ vertices) inside $K_4^{\Omega_{4k+1}(K_{2^k})}$. This reduces Zeiss's Question 16 at $c = 4$ to whether $\chi_{C^*}(\Omega_{4k+1}(K_{2^k})) \ge 5$.
3. **Quantum Wrochna Theorem for All $c \ge 5$ & the 30-Vertex Graph $H_{30}$:** Lifts Wrochna (2020) into arbitrary unital $C^*$-algebras and certifies inside $K_5^{\Omega_7(K_6)}$ ($4686$ vertices, $36{,}015$ edges) that the 30-vertex induced subgraph $H_{30}$ ($153$ edges) satisfies $\omega = \overline{\vartheta} = \xi_f = \chi_f = 5 < 6 = \xi = \chi_{C^*} = \chi_q = \chi$.
4. **Polar-Decomposition Trace-Norm Stability & Linear Quantum-Fractional Separation:** Using the exact isometry $W = V(I + S_A)^{-1/2}$ in the GNS finite von Neumann algebra $\mathcal{M} = \pi_\tau(\mathcal{A})''$, establishes $\|I - D_{v,i} - D_{v,b}\|_1 \le 3\tau(S_A) + 2\sqrt{\tau(S_A)}$ independently of dimension $d$ and color count $k$. Combined with disjoint-support orthogonality ($P_{u,a} R_a P_{v,a} = 0$), this proves linear super-additivity above $\chi_f = \xi_f = \overline{\vartheta} = \omega$:
   - $\chi_{qc}(H_{13}^{\vee r}) \ge (4 + 1/324)r$,
   - $\chi_{qc}(H_1^{\vee r}) \ge (5 + 1/105{,}000)r$,
   - $\chi_{qc}(H_{30}^{\vee r}) \ge (5 + 1/4{,}700{,}000)r$ and $\chi_{qc}(K_N^{\Omega_7(K_6)}) \ge N + \lfloor N/5\rfloor / 4{,}700{,}000$,
   - $\chi_{qc}(H_{55}^{\vee r}) \ge (4 + 1/6{,}800{,}000{,}000)r$ and $\chi_{qc}(K_N^{\Omega_{13}(K_8)}) \ge N + \lfloor N/4\rfloor / 6{,}800{,}000{,}000$.
5. **Spectral Anatomy of Universal Wide-Coloring Graphs $\Omega_{2d+1}(K_m)$:** Proves $\overline{\vartheta}(\Omega_{2d+1}(K_m)) = \Omega(m^{1/(4d+2)}) \to \infty$ via non-bipartite LPS Ramanujan graphs, contrasted with small-$m$ saturation.

## Reproducibility

```bash
python scripts/verify_quantum_hedetniemi.py
pytest -v
```
