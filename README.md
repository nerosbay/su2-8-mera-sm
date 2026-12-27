# Standard Model Structure from $SU(2)_8$ Entanglement Renormalization (Paper I & Paper II Series)

[![Paper I DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25146657.svg)](https://doi.org/10.5281/zenodo.25146657)
[![Paper II DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25673404.svg)](https://doi.org/10.5281/zenodo.25673404)

**Author:** Kent Abe (Independent Researcher, Japan)  
**ORCID:** [0009-0007-3800-2342](https://orcid.org/0009-0007-3800-2342) | **Contact:** `nerosbay@gmail.com`  
**Repository:** `https://github.com/nerosbay/su2-8-mera-sm`

---

## Series Index & Open Problems Roadmap

This repository serves as the unified code, formal proof, and manuscript hub for the **$SU(2)_8$ Entanglement Renormalization Standard Model** series. Paper I (`v1.0.0`, root directory) is preserved untouched as an immutable baseline, and Paper II (`v1.0.0`) is archived under [`paper2/`](paper2/).

### Published Manuscripts & Verification Archives

| Series Entry | Release / Date | Official Zenodo DOI | Repository Path & Verification Artifacts |
| :--- | :--- | :--- | :--- |
| **Paper I** *(Immutable Baseline)*<br>*"Standard Model Structure from $SU(2)_8$ Entanglement Renormalization"* | `v1.0.0`<br>Dec 13, 2026 | [`10.5281/zenodo.25146657`](https://doi.org/10.5281/zenodo.25146657) | Root directory (`su2_8_mera_sm.pdf`, `.tex`, `.lean` [30 theorems, `0 sorry`], `.py`) |
| **Paper II** *(UV Thresholds & Strong-CP)*<br>*"... II. One-Loop UV Lattice Thresholds, Higgs Quartic Matching, and Strong-CP Parity Protection"* | `v1.0.0`<br>Dec 27, 2026 | [`10.5281/zenodo.25673404`](https://doi.org/10.5281/zenodo.25673404) | [`paper2/`](paper2/) (`su2_8_mera_sm_ii.pdf`, `.tex`, and frozen archive `prob1_complete_v2_1.tar.gz` [10 Lean 4 theorems + 10 Python/JAX/mpmath scripts]) |

### Series-Wide Open Problems Taxonomy (Paper I $\to$ Paper II Mapping)

To maintain stable cross-paper referencing without retroactively altering Paper I (`v1.0.0`), Paper II refines the research program into fixed sector IDs (`1`, `2a–2b`, `3a–3b`, `4`):

| Fixed ID | Physics Sector & Core Technical Target | Paper I Origin | Current Status |
| :---: | :--- | :--- | :--- |
| **Problem 1** | **One-Loop UV Gauge/Higgs Lattice Thresholds & One-Loop Strong-CP Protection:** Refined Postulate 3.1', 165-state single-link KRV No-Go $\to$ $\overline{\mathcal{H}}_{16}$, `K3` ($\phi=2\pi/5$) coset inversion, Landau-gauge 4D box Higgs matching (`V4`: $\Delta\lambda_H^{\mathrm{lat}} = -0.017475$, $M_H^{\mathrm{pole}} = 125.85\text{--}125.90\text{ GeV}$), 60-digit 1-loop Strong-CP ($|\Delta\bar{\theta}_{\mathrm{UV}}^{(1)}| < 4\times 10^{-60}\text{ rad}$), and 3-loop SM audit. | Sec. 6.1 (Open Problem 1) | **Resolved at 1-loop UV accuracy in Paper II** |
| **Problem 2a** | **Multi-Plaquette Algebraic Contraction:** Derive $\mathcal{U}_{\mathrm{cond}}$, ribbon framing shift $(0,-3,+3)$, active-bulk odd-coset braid `K3` ($\phi=2\pi/5$), and collective compact-coset quartic flattening $A_1 + 16A_2 = 0$ from $2,241$-block $(F,R)$ contraction. | Secs. 1.3, 2.4 & 6.1 | Open (Sequel Track 1) |
| **Problem 2b** | **$(3+1)$D Spatial MERA & Two-Loop UV Lattice Thresholds:** Reflection-positivity-free $(3+1)$D transfer/Hamiltonian network, emergent $z=1$ Gauss-law kinematics & light-cone locking ($\Delta c_{ab}^{\mathrm{rad}}\to 0$), $\pm 18\%\text{--}20\%$ cutoff-dispersion test, `DW4`–`DW6` locking, and 1L finite scheme / 2L UV QCD thresholds ($\mu_*$ vs. $\mu_{\mathrm{topo}}$). | Secs. 2–3 & 6.1 | Open (Sequel Track 2) |
| **Problem 3a** | **Flavor & One-Loop QED Thresholds (*Target of Paper III*):** Infrared $M_Z$-horizon $\sin^2\hat{\theta}_W$ phase projection, one-loop quark/lepton Yukawa thresholds (bridging the residual $\sim 13\%$ common-scale $m_c/m_u$ offset after Paper II's $64.5\%\text{--}72.5\%$ gap reduction), and microscopic cMERA cancellation of the $-1.86\%$ one-loop QED UV-to-pole running shift in $\delta_\ell = 2/9$. | Sec. 4 & Sec. 6.3 | **In preparation (Paper III)** |
| **Problem 3b** | **Mirror-Boundary SMG & Spontaneous Microscopic Parity:** Gauss-law-preserving mirror Symmetric Mass Generation on $\overline{\mathcal{H}}_{16}$ fixing $M_{\mathrm{SMG}}/\mu_*$, and spontaneous breaking of exact microscopic parity (Nelson–Barr-type two-loop Strong-CP suppression & $F\tilde{F}(x)$ slab linear-response audit). | Secs. 2.3, 5 & 6.3 | Open (Sequel Track 4) |
| **Problem 4** | **Non-Perturbative $\mathbb{Z}_9$ Magnetic Bion Determinant & Dark Matter:** Fluctuation prefactor $K_{\mathrm{bion}}$, pure hypercharge cocenter projection $S_{\mathrm{frac}}^{(Y)} = \frac{2\pi}{9}[\mathcal{D}^2(8)+3]$ across broken $S(U(6)_L\times U(3)_R)$ core holonomy, and closed-loop dark-matter relic abundance. | Sec. 3.2 & Sec. 6.2 (Paper I Original Problem 2) | Open (Sequel Track 5) |

---

## Paper II Highlights (`paper2/`, `v1.0.0`)

Paper II addresses **Open Problem 1** without altering any Paper I equation or introducing adjustable continuous dimensionless parameters:

- **Layer I Formal Proof Kernel (`MeraMathlib/Prob1Thresholds.lean`):** 10 finite-dimensional algebraic, cyclotomic, Dynkin-index, eigenvalue-ordering, and ring-theoretic matrix-trace theorems certified in Lean 4 (`v4.37.0-rc2` / `Mathlib4`) with **`0 sorry`, `0 Classical.choice`, and `0 warnings`**.
- **Mirror-SMG-Invariant Bulk Predictions (`S8` NLL 2-Loop / Partial 3-Loop RGEs):**
  - $\alpha_s^{(5)}(M_Z) = 0.11948$ (`0.11947` at 3L)
  - $\alpha_{\mathrm{EM}}^{-1}(0) = 137.0368$ (`137.0573` at 3L, within the $\pm(0.02\text{--}0.07)$ NNLL matching uncertainty)
  - $M_t^{\mathrm{pole}} = 173.54\text{ GeV}$ (`173.53 GeV` at 3L)
  - $M_H^{\mathrm{pole}} = 125.90\text{ GeV}$ (`125.89 GeV` at 3L on `S8`; `125.85 GeV` on pure $\rho=2$ `S6`; `125.79 / 125.78 GeV` on `S7`) from $\Delta\lambda_H^{\mathrm{lat}}(\mu_*) = -0.017475$ (`V4`, disclosed alongside `V1`–`V5`), with metastable EW vacuum lifetime $\tau/T_U \sim 10^{425.8}$.
- **SMG-Conditional Chiral Benchmarks ($M_{\mathrm{SMG}} \approx \mu_*$):** Span pure $\rho=2$ offset `S6` ($\sin^2\hat{\theta}_W(M_Z) = 0.23163$, $64.5\%$ PDG $m_c/m_u$ gap reduction) to `S8` ($\sin^2\hat{\theta}_W(M_Z) = 0.23131 / 0.23138$, reducing the `S0` common-scale $m_c(2\text{ GeV})/m_u(2\text{ GeV})$ discrepancy by $70.8\%\text{--}72.5\%$ vs. PDG 2024 and $68.5\%\text{--}70.2\%$ vs. FLAG 2024).
- **One-Loop Strong-CP Audit:** Enforces $|\Delta\bar{\theta}_{\mathrm{UV}}^{(1)}| \le 3.88 \times 10^{-60}\text{ rad}$ across all six quark/gluon UV channels at $J_{\mathrm{CKM}} = 3.07 \times 10^{-5}$, while proving that two-loop UV protection requires spontaneous microscopic parity breaking beyond variational truncation.

### Quick Reproduction for Paper II (`prob1_complete_v2_1.tar.gz`)

Verify archive integrity (`SHA-256: ec159261a897e7fecaa8b53d4d0ee67b3c61e61af819dcd4599cbca3c41c4fe1`), extract, and run:

```bash
sha256sum paper2/prob1_complete_v2_1.tar.gz
tar -xzf paper2/prob1_complete_v2_1.tar.gz
cd prob1_complete_v2_1/lean_work/mera_mathlib && lake build
cd ../../python_suite && for s in step1_*.py; do python3 "$s"; done
```

---

## Paper I Overview (Root Directory Baseline, `v1.0.0`)

The root directory preserves the initial public release (`v1.0.0`, December 13, 2026) of **"Standard Model Structure from $SU(2)_8$ Entanglement Renormalization"**.

In this mathematical physics framework, the internal algebraic structure and low-energy dimensionless parameters of the Standard Model (SM) co-emerge without adjustable continuous dimensionless parameters from a single, arithmetically selected discrete tensor network: a foliated string-net Multi-scale Entanglement Renormalization Ansatz (MERA) built on the modular tensor category $SU(2)_8$ ($k = 8$, bond dimension $\chi = 9 = 3 \times 3$), forming a $(4+1)$D topological slab whose gapless gauge and chiral matter modes localize on an emergent $(3+1)$D Lorentzian physical IR boundary.

To maintain strict methodological transparency, Paper I separates its results into two tiers:

1. **Layer I — Dependency-Free Formal Verification (`su2_8_mera_sm.lean`, 30 Main Theorems, `0 sorry`):**  
   Machine-checked purely in the standard Lean 4 core (`Init`, `v4.36.0`) with **zero external library dependencies (`Mathlib`-free)** and **zero custom axioms**:
   - Minimal arithmetic uniqueness of $k = 8$ ($\chi = 9 = 3 \times 3$) from oddness and nontrivial compositeness alone (automatically satisfying Freedman–Larsen–Wang braiding universality, independently reinforced by chiral electroweak-Higgs exclusion of $\chi = 6$), plus the discrete gap to $k = 14$ ($\chi = 15$).
   - Complete commutative ring laws in $\mathbb{Z}[c]/(c^4 - 5c^2 + 5)$ (`ZCyclo10`), exact Verlinde/Chebyshev proofs of $d_2 = 1 + \sqrt{5}$ (selecting the positive unitary Galois branch), level-$8$ truncation $d_{9/2} = 0$, $\mathcal{D}^2(8) = 10(3+\sqrt{5})$, $\mathcal{D}_{\mathrm{low}}^2 : \mathcal{D}_{\mathrm{high}}^2 = 2 : 3$, unnormalized modular $S$-matrix involution $\tilde{S}^2 = \mathcal{D}^2(8)\hat{I}_9$, and Levin–Wen zero-flux plaquette projector stiffness $\sum_{2s=0}^8 d_s \tilde{S}_{2s,2j} = \mathcal{D}^2(8)\delta_{j,0}$.
   - Special-unitary selection of $Q_L \oplus d_R$ from $\det\rho_9 = 1$, forced sixth-root phase quantization, and cyclic group isomorphism $\ker\rho_9 = \ker\overline{\rho}_{16} \cong \mathbb{Z}_6$, yielding $G_{\mathrm{SM}} = [SU(3)_C \times SU(2)_L \times U(1)_Y]/\mathbb{Z}_6$.
   - Duplicate-free emergence of all 16 Weyl fermions per generation, exact left/right electromagnetic charges $Q_{\mathrm{EM}}$, and cancellation of all local perturbative gauge/gravitational anomalies (including explicit cubic Cartan traces of $2\sqrt{3}T_8^C$) alongside Witten's global $SU(2)_L$ check (complemented in the continuum slab by $\Omega_5^{\mathrm{Spin}}(BG_{\mathrm{SM}}) = 0$).
   - Explicit $3 \times 3$ complex matrix involution and $\mathbb{Z}_2$-graded Lie bracket closure of $i\mathfrak{su}(3)_{\mathrm{EW}}$ into a 4D even electroweak gauge subalgebra (excluding extra $Z'$ bosons) and a 4D odd single inter-layer Higgs doublet $\Phi_H$ ($Y = +1/2$), together with exact baryon conservation $\Delta B = 0$, exclusion of $SU(5)$ proton-decay leptoquarks ($6\Delta Y \neq \pm 5$), and the $24 + 8 + 32 = 64$ $G_{\mathrm{SM}}$ decomposition of $(\mathbf{8}_C, \mathbf{8}_{\mathrm{EW}})$ across all 81 endomorphisms in $\mathrm{End}(\mathcal{H}_9^{\mathrm{eff}})$.
   - Assumption-free $SU(3)_C$ and $U(1)_{\mathrm{EM}}$ vector parity supertraces, integer unit-framing shifts $(\Delta_3, \Delta_2, \Delta_Y) = (0, -3, +3)$, and all-integer uniqueness of $N = 3$ ($\chi = 9$) in the rational Koide subspace formula $Q_f = 1 - 1/D_f = (2/3, 3/4, 8/9)$.

2. **Layer II — Quantum-$6j$ Verification, 8-Variable Two-Loop RGEs & Pole-Mass Solver (`su2_8_mera_sm.py`):**  
   Self-contained in the **Python 3 Standard Library only** (`math`, `cmath`, `fractions`; 100% offline-safe):
   - Exhaustively verifies all $2,241$ $SU(2)_8$ quantum-$6j$ ($F$-matrix) orthogonality blocks, disentangler $u = F^\dagger R F$ unitarity, **$255,629$ pentagon identities**, and **$6,105 \times 2$ hexagon identities** to double-precision machine epsilon ($\lesssim 2.7 \times 10^{-15}$).
   - Evaluates 19 representative SM and electroweak observables using **zero adjustable continuous dimensionless parameters** and strictly **7 external reference inputs** ($M_P, M_Z, v_\mu, m_e, \Delta m_{21}^2, \Delta m_{31}^2, \Delta\alpha_{\mathrm{had}}^{(5)}(M_Z^2)$), cleanly isolated from post-hoc experimental benchmarks.
   - Solves self-consistent 8-variable two-loop SM RGEs from the holographic UV scale $\mu_* = 2/a_{\mathrm{bond}} = M_P/\sqrt{\ln 9} = 0.6746\,M_P$ to the seed-independent outer fixed point $\mu_{\mathrm{match}} = M_t^{\mathrm{pole}}$, coupled to analytical 2-loop QCD + 1-loop EW top pole-mass conversion, 1-loop EW + 2-loop QCD + 2-loop gaugeless Yukawa/scalar Higgs pole-mass matching, UV lattice threshold inversion diagnostics, and $+2\pi/3$ $\mathbb{Z}_3$ central-flux-aligned flavor mixing without post-hoc sorting.

---

## Repository Structure

| Path / File | Description |
| :--- | :--- |
| `paper2/su2_8_mera_sm_ii.pdf` | **Paper II** compiled English manuscript (18 pages, 28 references, `v1.0.0`). |
| `paper2/su2_8_mera_sm_ii.tex` | **Paper II** single-file LaTeX manuscript source. |
| `paper2/prob1_complete_v2_1.tar.gz` | **Paper II** standalone frozen verification archive (`Lean 4 v4.37.0-rc2` + 10 Python/JAX/mpmath drivers & JSON logs). |
| `su2_8_mera_sm.tex` | **Paper I** main English LaTeX manuscript (Sections 1–7, Appendices A–B, 60 individual references). |
| `su2_8_mera_sm.pdf` | **Paper I** compiled PDF of the English manuscript. |
| `su2_8_mera_sm_ja.md` | **Paper I** comprehensive Japanese technical monograph synchronized 1-to-1 with `su2_8_mera_sm.tex`. |
| `su2_8_mera_sm.lean` | **Paper I** vanilla Lean 4 (`v4.36.0`, `Init` only) formal verification kernel (Modules 1–6, 30 main theorems, `0 sorry`). |
| `verify_axioms.lean` | **Paper I** axiom-audit script printing `#print axioms` for all 30 formal theorems in `su2_8_mera_sm.lean`. |
| `lakefile.toml` / `lean-toolchain` | **Paper I** Lean 4 Lake configuration (`su2-8-mera-sm`, `v1.0.0`, `leanprover/lean4:v4.36.0`). |
| `su2_8_mera_sm.py` | **Paper I** standalone Python 3 verifier (quantum-$6j$, 8-var 2-loop RGE, 2-loop pole masses, flavor & blind tests). |
| `README.md` | Series documentation, roadmap taxonomy, and reproduction instructions. |

---

## Quick Reproduction Guide for Paper I (Root Directory, 100% Offline-Capable)

### 1. Formal Verification in Lean 4 (`v4.36.0`)

Requires [elan / Lean 4](https://leanprover-community.github.io/get_started.html) (`leanprover/lean4:v4.36.0`). No internet connection or `Mathlib` download is required once the toolchain is installed.

```bash
lake build
lake env lean verify_axioms.lean
```

### 2. Numerical Verification & Multi-Loop Solver in Python 3

Requires Python 3.9+ (uses **only the Python Standard Library**: `math`, `cmath`, `fractions`).

```bash
python3 su2_8_mera_sm.py
```

All unit tests and assertions execute sequentially and terminate with:

```text
[ALL SU(2)_8 MERA-SM v1.0.0 UNIT TESTS & ASSERTIONS PASSED SUCCESSFULLY]
```

### 3. Manuscript Compilation (LaTeX)

```bash
pdflatex su2_8_mera_sm.tex
pdflatex su2_8_mera_sm.tex
```

---

## Summary of Paper I Zero-Threshold (`[0-th]`) Baseline & Blind Predictions

### Key 2-Loop / Algebraic Baseline Results (at $\mu_* = M_P/\sqrt{\ln 9}$, Prior to Paper II UV Thresholds)
- **Fine-structure constant $\alpha_{\mathrm{EM}}^{-1}(0)$:** `137.12` (`[0-th]` | Paper II 1L UV: `137.0368` [2L] / `137.0573` [3L] | CODATA: `137.035999`)
- **Strong coupling $\alpha_s^{(5)}(M_Z)$:** `0.12055` (`[0-th]` | Paper II 1L UV: `0.11948` [2L] / `0.11947` [3L] | PDG: `0.1180 +- 0.0009`)
- **Effective Weinberg angle $\sin^2\hat{\theta}_W(M_Z)$:** `0.23376` (`[0-th]` | Paper II conditional `S6`–`S8`: `0.23163`–`0.23131` | PDG: `0.23122 +- 0.00004`)
- **$\mathbb{Z}_9$ magnetic bion EW scale $\Lambda_{\mathrm{EW}}$:** `135.1 GeV` ($\mu_*$) – `200.3 GeV` ($M_P$)
- **Top-quark pole mass $M_t^{\mathrm{pole}}$:** `173.89 GeV` (`[0-th]` | Paper II: `173.54 / 173.53 GeV` | PDG: `172.57 +- 0.29 GeV`)
- **Higgs-boson pole mass $M_H^{\mathrm{pole}}$:** `131.47 GeV` (`[0-th]` | Paper II `V4`: `125.85–125.90 GeV` | PDG: `125.20 +- 0.11 GeV`)
- **Charged-lepton mass ratios (IR on-shell, $\delta_\ell = 2/9$):** $m_\mu/m_e = 206.770$ (`206.76828`), $m_\tau/m_e = 3477.47$ (`3477.23 +- 0.23`), $Q_\ell = 2/3$
- **Quark rational Koide & CKM Jarlskog invariant:** $(Q_d, Q_u) = (3/4, 8/9)$, $J_{\mathrm{CKM}} = 3.07 \times 10^{-5}$ (`(3.08 +- 0.15)e-5`)

### Strict Falsification Criteria & Experimental Blind Predictions
1. **Lepton Dirac CP phase & Jarlskog invariant:** $\delta_{\mathrm{CP}}^\nu = 259.08^\circ \pm 5.0^\circ$ ($-100.92^\circ$), $J_{\mathrm{CP}}^\nu = -0.0341 \pm 0.0020$ (*Hyper-Kamiokande, DUNE*).
2. **Neutrino Mass Ordering & Sum:** **Normal Ordering** ($m_1 = 0.36\text{ meV} < m_2 = 8.62\text{ meV} < m_3 = 50.07\text{ meV}$, $\sum m_\nu = 0.0590 \pm 0.0004\text{ eV}$); confirmation of Inverted Ordering falsifies the theory (*JUNO, Hyper-K, DUNE, Euclid, DESI, CMB-S4*).
3. **Neutrinoless Double-Beta Decay ($0\nu\beta\beta$):** $m_{\beta\beta} = 1.10\text{ meV}$ (envelope $[1.03, 3.95]\text{ meV}$), predicting a **strict null signal at LEGEND-1000 and nEXO** (any detection at $m_{\beta\beta} > 9\text{ meV}$ falsifies the framework).
4. **Five Absence Falsifiers:** A $5\sigma$ discovery of (i) $SU(5)$ gauge-mediated proton decay $p \to e^+\pi^0$ in $10^{34}\text{--}10^{35}\text{ yr}$, (ii) TeV SUSY particles, (iii) QCD axions, (iv) WIMP nuclear recoil, or (v) a chiral 4th generation / extra $Z'$ / second Higgs doublet immediately falsifies this framework.

---

## Citation

```bibtex
@misc{Abe2026SU2_8MERA_I,
  author       = {Abe, Kent},
  title        = {Standard Model Structure from {$SU(2)_8$} Entanglement Renormalization},
  year         = {2026},
  month        = dec,
  version      = {v1.0.0},
  publisher    = {Zenodo},
  doi          = {10.5281/zenodo.25146657},
  url          = {https://doi.org/10.5281/zenodo.25146657}
}

@misc{Abe2026SU2_8MERA_II,
  author       = {Abe, Kent},
  title        = {Standard Model Structure from {$SU(2)_8$} Entanglement Renormalization. {II}. {O}ne-Loop {UV} Lattice Thresholds, {H}iggs Quartic Matching, and {S}trong-{CP} Parity Protection},
  year         = {2026},
  month        = dec,
  version      = {v1.0.0},
  publisher    = {Zenodo},
  doi          = {10.5281/zenodo.25673404},
  url          = {https://doi.org/10.5281/zenodo.25673404}
}
```
