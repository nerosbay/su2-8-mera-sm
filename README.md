# Standard Model Structure from $SU(2)_8$ Entanglement Renormalization (`v1.0.0`)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25146657.svg)](https://doi.org/10.5281/zenodo.25146657)

**Author:** Kent Abe (Independent Researcher, Japan)  
**ORCID:** [0009-0007-3800-2342](https://orcid.org/0009-0007-3800-2342) | **Contact:** `nerosbay@gmail.com`  
**Repository:** `https://github.com/nerosbay/su2-8-mera-sm`

---

## Overview

This repository contains the complete formal proof kernel, multi-loop numerical verification suite, and manuscript source for **"Standard Model Structure from $SU(2)_8$ Entanglement Renormalization"** (initial public release `v1.0.0`, December 2026).

In this mathematical physics framework, the internal algebraic structure and low-energy dimensionless parameters of the Standard Model (SM) co-emerge without adjustable continuous dimensionless parameters from a single, arithmetically selected discrete tensor network: a foliated string-net Multi-scale Entanglement Renormalization Ansatz (MERA) built on the modular tensor category $SU(2)_8$ ($k = 8$, bond dimension $\chi = 9 = 3 \times 3$), forming a $(4+1)$D topological slab whose gapless gauge and chiral matter modes localize on an emergent $(3+1)$D Lorentzian physical IR boundary.

To maintain strict methodological transparency, the framework separates its results into two tiers:

1. **Layer I — Dependency-Free Formal Verification (`su2_8_mera_sm.lean`, 30 Main Theorems, `0 sorry`):**  
   Machine-checked purely in the standard Lean 4 core (`Init`, `v4.36.0`) with **zero external library dependencies (`Mathlib`-free)** and **zero custom axioms**:
   - Minimal arithmetic uniqueness of $k = 8$ ($\chi = 9 = 3 \times 3$) from oddness and nontrivial compositeness alone (automatically satisfying Freedman–Larsen–Wang braiding universality, independently reinforced by chiral electroweak-Higgs exclusion of $\chi = 6$), plus the discrete gap to $k = 14$ ($\chi = 15$).
   - Complete commutative ring laws in $\mathbb{Z}[c]/(c^4 - 5c^2 + 5)$ (`ZCyclo10`), exact Verlinde/Chebyshev proofs of $d_2 = 1 + \sqrt{5}$ (selecting the positive unitary Galois branch), level-$8$ truncation $d_{9/2} = 0$, $\mathcal{D}^2(8) = 10(3+\sqrt{5})$, $\mathcal{D}_{\mathrm{low}}^2 : \mathcal{D}_{\mathrm{high}}^2 = 2 : 3$, unnormalized modular $S$-matrix involution $\tilde{S}^2 = \mathcal{D}^2(8)\hat{I}_9$, and Levin–Wen zero-flux plaquette projector stiffness $\sum_{2s=0}^8 d_s \tilde{S}_{2s,2j} = \mathcal{D}^2(8)\delta_{j,0}$.
   - Special-unitary selection of $Q_L \oplus d_R$ from $\det\rho_9 = 1$, forced sixth-root phase quantization, and cyclic group isomorphism $\ker\rho_9 = \ker\overline{\rho}_{16} \cong \mathbb{Z}_6$, yielding $G_{\mathrm{SM}} = [SU(3)_C \times SU(2)_L \times U(1)_Y]/\mathbb{Z}_6$.
   - Duplicate-free emergence of all 16 Weyl fermions per generation, exact left/right electromagnetic charges $Q_{EM}$, and cancellation of all local perturbative gauge/gravitational anomalies (including explicit cubic Cartan traces of $2\sqrt{3}T_8^C$) alongside Witten's global $SU(2)_L$ check (complemented in the continuum slab by $\Omega_5^{\mathrm{Spin}}(BG_{\mathrm{SM}}) = 0$).
   - Explicit $3 \times 3$ complex matrix involution and $\mathbb{Z}_2$-graded Lie bracket closure of $i\mathfrak{su}(3)_{EW}$ into a 4D even electroweak gauge subalgebra (excluding extra $Z'$ bosons) and a 4D odd single inter-layer Higgs doublet $\Phi_H$ ($Y = +1/2$), together with exact baryon conservation $\Delta B = 0$, exclusion of $SU(5)$ proton-decay leptoquarks ($6\Delta Y \neq \pm 5$), and the $24 + 8 + 32 = 64$ $G_{\mathrm{SM}}$ decomposition of $(\mathbf{8}_C, \mathbf{8}_{EW})$ across all 81 endomorphisms in $\mathrm{End}(\mathcal{H}_9^{\mathrm{eff}})$.
   - Assumption-free $SU(3)_C$ and $U(1)_{EM}$ vector parity supertraces, integer unit-framing shifts $(\Delta_3, \Delta_2, \Delta_Y) = (0, -3, +3)$, and all-integer uniqueness of $N = 3$ ($\chi = 9$) in the rational Koide subspace formula $Q_f = 1 - 1/D_f = (2/3, 3/4, 8/9)$.

2. **Layer II — Quantum-$6j$ Verification, 8-Variable Two-Loop RGEs & Pole-Mass Solver (`su2_8_mera_sm.py`):**  
   Self-contained in the **Python 3 Standard Library only** (`math`, `cmath`, `fractions`; 100% offline-safe):
   - Exhaustively verifies all $2,241$ $SU(2)_8$ quantum-$6j$ ($F$-matrix) orthogonality blocks, disentangler $u = F^\dagger R F$ unitarity, **$255,629$ pentagon identities**, and **$6,105 \times 2$ hexagon identities** to double-precision machine epsilon ($\lesssim 2.7 \times 10^{-15}$).
   - Evaluates 19 representative SM and electroweak observables using **zero adjustable continuous dimensionless parameters** and strictly **7 external reference inputs** ($M_P, M_Z, v_\mu, m_e, \Delta m_{21}^2, \Delta m_{31}^2, \Delta\alpha_{\mathrm{had}}^{(5)}(M_Z^2)$), cleanly isolated from post-hoc experimental benchmarks.
   - Solves self-consistent 8-variable two-loop SM RGEs from the holographic UV scale $\mu_* = 2/a_{\mathrm{bond}} = M_P/\sqrt{\ln 9} = 0.6746\,M_P$ to the seed-independent outer fixed point $\mu_{\mathrm{match}} = M_t^{\mathrm{pole}}$, coupled to analytical 2-loop QCD + 1-loop EW top pole-mass conversion, 1-loop EW + 2-loop QCD + 2-loop gaugeless Yukawa/scalar Higgs pole-mass matching, UV lattice threshold inversion diagnostics, and $+2\pi/3$ $\mathbb{Z}_3$ central-flux-aligned flavor mixing without post-hoc sorting.

---

## Repository Structure

| File | Description |
| :--- | :--- |
| `su2_8_mera_sm.tex` | Main English LaTeX manuscript (Sections 1–7, Appendices A–B, 60 individual references). |
| `su2_8_mera_sm.pdf` | Compiled PDF of the English manuscript. |
| `su2_8_mera_sm_ja.md` | Comprehensive Japanese technical monograph synchronized 1-to-1 with `su2_8_mera_sm.tex`. |
| `su2_8_mera_sm.lean` | Vanilla Lean 4 (`v4.36.0`, `Init` only) formal verification kernel (Modules 1–6, 30 main theorems, `0 sorry`). |
| `verify_axioms.lean` | Axiom-audit script printing `#print axioms` for all 30 formal theorems in `su2_8_mera_sm.lean`. |
| `lakefile.toml` | Lean 4 Lake package configuration (`su2-8-mera-sm`, `v1.0.0`). |
| `lean-toolchain` | Pinned Lean 4 toolchain (`leanprover/lean4:v4.36.0`). |
| `su2_8_mera_sm.py` | Standalone Python 3 verifier (quantum-$6j$, 8-var 2-loop RGE, 2-loop pole masses, flavor & blind tests). |
| `README.md` | Repository documentation and reproduction instructions. |

---

## Quick Reproduction Guide (100% Offline-Capable)

### 1. Formal Verification in Lean 4 (`v4.36.0`)

Requires [elan / Lean 4](https://leanprover-community.github.io/get_started.html) (`leanprover/lean4:v4.36.0`). No internet connection or `Mathlib` download is required once the toolchain is installed.

```bash
lake build
lake env lean verify_axioms.lean
```

- `lake build` compiles `su2_8_mera_sm.lean` with **0 errors and 0 warnings**.
- `lake env lean verify_axioms.lean` audits all 30 main theorems, confirming complete absence of `sorryAx` and any custom axioms (only core logical axioms such as `propext` / `Quot.sound` where standard integer tactics are used, and `'... does not depend on any axioms'` on pure kernel reduction theorems).

### 2. Numerical Verification & Multi-Loop Solver in Python 3

Requires Python 3.9+ (tested up to Python 3.15). Uses **only the Python Standard Library** (`math`, `cmath`, `fractions`).

```bash
python3 su2_8_mera_sm.py
```

All unit tests and assertions execute sequentially and terminate with:

```text
[ALL SU(2)_8 MERA-SM v1.0.0 UNIT TESTS & ASSERTIONS PASSED SUCCESSFULLY]
```

### 3. Manuscript Compilation (LaTeX)

Compile `su2_8_mera_sm.tex` twice (to resolve all cross-references) using `pdflatex`, `lualatex`, or `xelatex`:

```bash
pdflatex su2_8_mera_sm.tex
pdflatex su2_8_mera_sm.tex
```

---

## Summary of Key Zero-Threshold (`[0-th]`) Results & Blind Predictions

### Key 2-Loop / Algebraic Results (at $\mu_* = M_P/\sqrt{\ln 9}$)
- **Fine-structure constant $\alpha_{EM}^{-1}(0)$:** `137.12` (1-loop ref: `136.82` | CODATA: `137.035999`)
- **Strong coupling $\alpha_s^{(5)}(M_Z)$:** `0.1205` (1-loop ref: `0.1187` | PDG: `0.1180 +- 0.0009`; requires only $+0.33\%$ UV lattice shift $\Delta_3^{\mathrm{lat}}(\mu_*) = +0.1728$)
- **Effective Weinberg angle $\sin^2\hat{\theta}_W(M_Z)$:** `0.2338` (1-loop ref: `0.2308` | PDG: `0.23122 +- 0.00004`)
- **$\mathbb{Z}_9$ magnetic bion EW scale $\Lambda_{EW}$:** `135.1 GeV` ($\mu_*$) – `200.3 GeV` ($M_P$)
- **Top-quark pole mass $M_t^{\mathrm{pole}}$ (2-loop):** `173.89 GeV` (`[0-th]` at $\mu_*$ | PDG: `172.57 +- 0.29 GeV`)
- **Higgs-boson pole mass $M_H^{\mathrm{pole}}$ (2-loop):** `131.47 GeV` (`[0-th]` at $\mu_*$, `130.82 GeV` at PDG-matched UV gauge couplings; bridged to `125.20 GeV` by finite UV quartic lattice threshold $\Delta\lambda_H^{\mathrm{lat}}(\mu_*) \approx -0.017$)
- **Charged-lepton mass ratios (IR on-shell, $\delta_\ell = 2/9$):** $m_\mu/m_e = 206.770$ (`206.76828`), $m_\tau/m_e = 3477.47$ (`3477.23 +- 0.23`), $Q_\ell = 2/3$
- **Quark rational Koide & CKM Jarlskog invariant:** $(Q_d, Q_u) = (3/4, 8/9)$, $J_{CKM} = 3.07 \times 10^{-5}$ (`(3.08 +- 0.15)e-5`)

### Strict Falsification Criteria & Experimental Blind Predictions
1. **Lepton Dirac CP phase & Jarlskog invariant:** $\delta_{CP}^\nu = 259.08^\circ \pm 5.0^\circ$ ($-100.92^\circ$), $J_{CP}^\nu = -0.0341 \pm 0.0020$ (*Hyper-Kamiokande, DUNE*).
2. **Neutrino Mass Ordering & Sum:** **Normal Ordering** ($m_1 = 0.36\text{ meV} < m_2 = 8.62\text{ meV} < m_3 = 50.07\text{ meV}$, $\sum m_\nu = 0.0590 \pm 0.0004\text{ eV}$); confirmation of Inverted Ordering falsifies the theory (*JUNO, Hyper-K, DUNE, Euclid, DESI, CMB-S4*).
3. **Neutrinoless Double-Beta Decay ($0\nu\beta\beta$):** $m_{\beta\beta} = 1.10\text{ meV}$ (envelope $[1.03, 3.95]\text{ meV}$), predicting a **strict null signal at LEGEND-1000 and nEXO** (any detection at $m_{\beta\beta} > 9\text{ meV}$ falsifies the framework).
4. **Five Absence Falsifiers:** A $5\sigma$ discovery of (i) $SU(5)$ gauge-mediated proton decay $p \to e^+\pi^0$ in $10^{34}\text{--}10^{35}\text{ yr}$, (ii) TeV SUSY particles, (iii) QCD axions, (iv) WIMP nuclear recoil, or (v) a chiral 4th generation / extra $Z'$ / second Higgs doublet immediately falsifies this framework.

---

## Citation

```bibtex
@misc{Abe2026SU2_8MERA,
  author       = {Abe, Kent},
  title        = {Standard Model Structure from {$SU(2)_8$} Entanglement Renormalization},
  year         = {2026},
  month        = dec,
  version      = {v1.0.0},
  url          = {https://github.com/nerosbay/su2-8-mera-sm},
  note         = {Includes dependency-free Lean 4 formal proof kernel (30 theorems, 0 sorry) and Python 3 two-loop pole-mass verification suite}
}
```
*(Once the Zenodo release archive is minted, update `doi = {10.5281/zenodo.XXXXXXX}` accordingly.)*
