# Standard Model Structure from $SU(2) _ 8$ Entanglement Renormalization (Paper I & Paper II Series)

[![Paper I DOI](https://img.shields.io/badge/Paper_I_DOI-10.5281%2Fzenodo.25146657-007ec6)](https://doi.org/10.5281/zenodo.25146657)
[![Paper II DOI](https://img.shields.io/badge/Paper_II_DOI-10.5281%2Fzenodo.25673404-007ec6)](https://doi.org/10.5281/zenodo.25673404)

**Author:** Kent Abe (Independent Researcher, Japan)  
**ORCID:** [0009-0007-3800-2342](https://orcid.org/0009-0007-3800-2342) | **Contact:** `nerosbay@gmail.com`  
**Repository:** `https://github.com/nerosbay/su2-8-mera-sm`

---

## Series Index & Open Problems Roadmap

This repository serves as the unified code, formal proof, and manuscript hub for the $SU(2) _ 8$ **Entanglement Renormalization Standard Model** series. **Paper I** (`v1.0.0`, root directory) is preserved untouched as an immutable baseline, and **Paper II** (`v1.0.0`) is archived under [`paper2/`](paper2/).

### Published Manuscripts & Verification Archives

| Series Entry | Release / Date | Official Zenodo DOI | Repository Path & Verification Artifacts |
| :--- | :--- | :--- | :--- |
| **Paper I** (Immutable Baseline)<br>"Standard Model Structure from $SU(2) _ 8$ Entanglement Renormalization" | `v1.0.0`<br>Dec 13, 2026 | [`10.5281/zenodo.25146657`](https://doi.org/10.5281/zenodo.25146657) | Root directory (`su2_8_mera_sm.pdf`, `.tex`, `.lean` [30 theorems, `0 sorry`], `.py`) |
| **Paper II** (UV Thresholds & Strong-CP)<br>"... II. One-Loop UV Lattice Thresholds, Higgs Quartic Matching, and Strong-CP Parity Protection" | `v1.0.0`<br>Dec 27, 2026 | [`10.5281/zenodo.25673404`](https://doi.org/10.5281/zenodo.25673404) | [`paper2/`](paper2/) (`su2_8_mera_sm_ii.pdf`, `.tex`, and frozen archive `prob1_complete_v2_1.tar.gz` [10 Lean 4 theorems + 10 Python/JAX/mpmath scripts]) |

### Series-Wide Open Problems Taxonomy (Paper I $\to$ Paper II Mapping)

To maintain stable cross-paper referencing without retroactively altering Paper I (`v1.0.0`), Paper II refines the research program into fixed sector IDs (`1`, `2a`–`2b`, `3a`–`3b`, `4`):

| Fixed ID | Physics Sector & Core Technical Target | Paper I Origin | Current Status |
| :--- | :--- | :--- | :--- |
| **Problem 1** | **One-Loop UV Gauge/Higgs Lattice Thresholds & One-Loop Strong-CP Protection**: Refined Postulate 3.1', 165-state single-link KRV No-Go $\to$ $\overline{\mathcal{H}} _ {16}$, `K3` ($\phi = 2\pi/5$) coset inversion, Landau-gauge 4D box Higgs matching (`V4`: $\Delta\lambda _ H^{\mathrm{lat}} = -0.017475$, $M _ H^{\mathrm{pole}} = 125.85\text{--}125.90\text{ GeV}$), 60-digit 1-loop Strong-CP ($\lvert\Delta\bar{\theta} _ {\mathrm{UV}}^{(1)}\rvert < 4\times 10^{-60}\text{ rad}$), and 3-loop SM audit. | Sec. 6.1 (Open Problem 1) | **Resolved in Paper II (`v1.0.0`)** |
| **Problem 2a** | **Multi-Plaquette Algebraic Contraction**: Derive $\mathcal{U} _ {\mathrm{cond}}$, ribbon-framing shift $(0,-3,+3)$, active-bulk odd-coset braid `K3` ($\phi = 2\pi/5$), and collective compact-coset quartic flattening $A _ 1 + 16 A _ 2 = 0$ from 2,241-block $(F,R)$ contraction. | Secs. 1.3, 2.4 & 6.3 | Open (Sequel Track 1) |
| **Problem 2b** | **(3+1)D Spatial MERA & Two-Loop UV Lattice Thresholds**: Reflection-positivity-free $(3+1)\mathrm{D}$ spatial MERA transfer/Hamiltonian network, emergent $z=1$ Gauss-law kinematics, finite-stiffness light-cone locking ($\Delta c _ {ab}^{\mathrm{rad}} \to 0$), $\pm 18\%\text{--}20\%$ dispersion window test, `DW4`–`DW6` locking, and 2-loop UV QCD thresholds ($\mu _ {*}$ vs. $\mu _ {\mathrm{topo}}$). | Sec. 6.3 (Open Problem 3) | Open (Sequel Track 2) |
| **Problem 3a** | **One-Loop Flavor & QED Thresholds (Paper III)**: Infrared $M _ Z$ horizon $\sin^2\hat{\theta} _ W$ projection, one-loop quark/lepton Yukawa thresholds (bridging the remaining $\sim 13\%$ $m _ c/m _ u$ offset after Paper II's $70.8\%\text{--}72.5\%$ gap reduction), and microscopic cMERA cancellation of the $-1.86\%$ one-loop QED running shift in $\delta _ \ell = 2/9$. | Secs. 4.1–4.2 & 6.1 | **Next Target (Paper III)** |
| **Problem 3b** | **Mirror-Boundary SMG & Spontaneous Microscopic Parity Breaking**: Explicit Gauss-law-preserving multi-fermion lattice SMG Hamiltonian on $\overline{\mathcal{H}} _ {16}$ fixing $M _ {\mathrm{SMG}}/\mu _ {*}$, and spontaneous microscopic parity breaking (Nelson–Barr-type 2-loop suppression and $F\tilde{F}(x)$ slab response). | Secs. 2.3, 5 & 6.3 | Open (Sequel Track 4) |
| **Problem 4** | **Non-Perturbative** $\mathbb{Z} _ 9$ **Bion Determinant & Closed-Loop Dark Matter**: Fluctuation determinant $K _ {\mathrm{bion}}$, pure hypercharge cocenter projection $S _ {\mathrm{frac}}^{(Y)} = \frac{2\pi}{9}\lbrack\mathcal{D}^2(8)+3\rbrack$ across broken $S(U(6) _ L\times U(3) _ R)$ core holonomy, and closed-loop relic abundance. | Secs. 3.2, 6.2 (Open Problem 2) & 6.4 | Open (Sequel Track 5) |

---

## Paper II Summary (`v1.0.0`, [`paper2/`](paper2/))

**Paper II** resolves **Open Problem 1** at one-loop UV accuracy without altering any Paper I equation or introducing adjustable continuous dimensionless parameters:

- **Layer I — Lean 4 / Mathlib4 Formal Proof Kernel (`MeraMathlib/Prob1Thresholds.lean`, 10 Theorems, `0 sorry`, `0 Classical.choice`, `0 warnings`, toolchain `v4.37.0-rc2`):**
  Certifies cyclotomic $\mathbb{Z}\lbrack 2\cos(\pi/10)\rbrack$ equipartition $\mathcal{D} _ {\mathrm{int}}^2 = \mathcal{D} _ {\mathrm{half}}^2 = 15 + 5\sqrt{5}$, exact isotropic Sugawara (`Base_M2`) and active-bulk odd-coset (`K3`, $\phi = 2\pi/5$) $\mathbb{Q}(\sqrt{5})$ eigenvalues inverting $M _ 8^2 > M _ {32}^2 > M _ {24}^2 > \mu _ {*}^2$ ($\Delta _ 3^{\mathrm{heavy}} > 0, \Delta _ 2^{\mathrm{heavy}} < 0$), the bare KRV polynomial $(10\lambda - 10)(10\lambda + 1)$ and $81 = 9+20+12+40$ split, $\mathbf{80} _ {\mathfrak{su}(9)}$ Dynkin indices $(27,27,9)$, the 64-mode Higgs portal sum $\sum \kappa _ r^2 = 18\,g _ {\mathrm{UV}}^4$ ($27:9$ Landau-gauge vector/scalar split), mirror disentangler determinant cancellation, ring-theoretic one-loop Strong-CP spatial/cross-flavor trace vanishing, and 48-Weyl chiral neutrality $\Delta _ 3^{\mathrm{DW}} = \Delta _ {\mathrm{EM}}^{\mathrm{DW}} = 0$.
- **Layer II — One-Loop UV Thresholds, 4D Overlap/PV Lattice Perturbation & 3-Loop SM Audit (`prob1_complete_v2_1.tar.gz`, SHA-256: `ec159261a897e7fecaa8b53d4d0ee67b3c61e61af819dcd4599cbca3c41c4fe1`):**
  - **Mirror-SMG-Invariant Bulk Predictions (`S8`, 2-loop NLL / partial 3-loop RGE):** $\alpha _ s^{(5)}(M _ Z) = 0.11948\ (0.11947)$, $\alpha _ {\mathrm{EM}}^{-1}(0) = 137.0368\ (137.0573)$, $M _ t^{\mathrm{pole}} = 173.54\ (173.53)\text{ GeV}$, and $M _ H^{\mathrm{pole}} = 125.90\ (125.89)\text{ GeV}$ (`125.85 GeV` on `S6`; `125.25 GeV` and $M _ t^{\mathrm{pole}} = 172.71\text{ GeV}$ at external PDG $\alpha _ s^{(5)}(M _ Z)$ input), with electroweak vacuum lifetime $\tau / T _ U \sim 10^{425.8}$.
  - **SMG-Conditional Chiral Benchmarks** ($M _ {\mathrm{SMG}} \approx \mu _ {*}$): Pure $\rho = 2$ offset `S6` gives $\sin^2\hat{\theta} _ W(M _ Z) = 0.23163$ ($m _ c/m _ u = 589.7$, $64.5\%$ PDG gap reduction); `S8` gives $\sin^2\hat{\theta} _ W(M _ Z) = 0.23131\ (0.23138)$ and common-scale $m _ c(2\text{ GeV})/m _ u(2\text{ GeV}) = 571.11\ (575.06)$, eliminating $70.8\%\text{--}72.5\%$ of the `S0` discrepancy vs. PDG 2024 ($68.5\%\text{--}70.2\%$ vs. FLAG 2024).
  - **One-Loop Strong-CP Audit:** $\lvert\Delta\bar{\theta} _ {\mathrm{UV}}^{(1)}\rvert \le 3.88 \times 10^{-60}\text{ rad}$ across all six quark-determinant channels at $J _ {\mathrm{CKM}} = 3.07 \times 10^{-5}$.

### Quick Reproduction for Paper II (`paper2/prob1_complete_v2_1.tar.gz`)

```bash
tar -xzf paper2/prob1_complete_v2_1.tar.gz
cd prob1_complete_v2_1/lean_work/mera_mathlib && lake build
cd ../../python_suite
for s in step1_1_*.py step1_2a_*.py step1_2b_*.py step1_3_*.py step1_4a_*.py step1_4b_*.py step1_6a_*.py step1_6b_*.py step1_7_*.py step1_8_*.py; do python3 "$s"; done
```

---

## Paper I Overview (`v1.0.0`, Immutable Baseline in Root Directory)

The root directory contains the complete formal proof kernel, multi-loop numerical verification suite, and manuscript source for "Standard Model Structure from $SU(2) _ 8$ Entanglement Renormalization" (initial public release `v1.0.0`, December 13, 2026).

In this mathematical physics framework, the internal algebraic structure and low-energy dimensionless parameters of the Standard Model (SM) co-emerge without adjustable continuous dimensionless parameters from a single, arithmetically selected discrete tensor network: a foliated string-net Multi-scale Entanglement Renormalization Ansatz (MERA) built on the modular tensor category $SU(2) _ 8$ ($k = 8$, bond dimension $\chi = 9 = 3 \times 3$), forming a $(4+1)\mathrm{D}$ topological slab whose gapless gauge and chiral matter modes localize on an emergent $(3+1)\mathrm{D}$ Lorentzian physical IR boundary.

To maintain strict methodological transparency, Paper I separates its results into two tiers:

1. **Layer I — Dependency-Free Formal Verification (`su2_8_mera_sm.lean`, 30 Main Theorems, `0 sorry`):**  
   Machine-checked purely in the standard Lean 4 core (`Init`, `v4.36.0`) with **zero external library dependencies (`Mathlib`-free)** and **zero custom axioms**:
   - Minimal arithmetic uniqueness of $k = 8$ ($\chi = 9 = 3 \times 3$) from oddness and nontrivial compositeness alone (automatically satisfying Freedman–Larsen–Wang braiding universality, independently reinforced by chiral electroweak-Higgs exclusion of $\chi = 6$), plus the discrete gap to $k = 14$ ($\chi = 15$).
   - Complete commutative ring laws in $\mathbb{Z}\lbrack c\rbrack/(c^4 - 5c^2 + 5)$ (`ZCyclo10`), exact Verlinde/Chebyshev proofs of $d _ 2 = 1 + \sqrt{5}$ (selecting the positive unitary Galois branch), level-8 truncation $d _ {9/2} = 0$, $\mathcal{D}^2(8) = 10(3+\sqrt{5})$, $\mathcal{D} _ {\mathrm{low}}^2 : \mathcal{D} _ {\mathrm{high}}^2 = 2 : 3$, unnormalized modular $S$ matrix involution $\tilde{S}^2 = \mathcal{D}^2(8)\hat{I} _ 9$, and Levin–Wen zero-flux plaquette projector stiffness $\sum _ {2s=0}^8 d _ s \tilde{S} _ {2s,2j} = \mathcal{D}^2(8)\delta _ {j,0}$.
   - Special-unitary selection of $Q _ L \oplus d _ R$ from $\det\rho _ 9 = 1$, forced sixth-root phase quantization, and cyclic group isomorphism $\ker\rho _ 9 = \ker\overline{\rho} _ {16} \cong \mathbb{Z} _ 6$, yielding $G _ {\mathrm{SM}} = \lbrack SU(3) _ C \times SU(2) _ L \times U(1) _ Y\rbrack/\mathbb{Z} _ 6$.
   - Duplicate-free emergence of all 16 Weyl fermions per generation, exact left/right electromagnetic charges $Q _ {\mathrm{EM}}$, and cancellation of all local perturbative gauge/gravitational anomalies (including explicit cubic Cartan traces of $2\sqrt{3}T _ 8^C$) alongside Witten's global $SU(2) _ L$ check (complemented in the continuum slab by $\Omega _ 5^{\mathrm{Spin}}(BG _ {\mathrm{SM}}) = 0$).
   - Explicit $3 \times 3$ complex matrix involution and $\mathbb{Z} _ 2$ graded Lie bracket closure of $i\mathfrak{su}(3) _ {\mathrm{EW}}$ into a 4D even electroweak gauge subalgebra (excluding extra $Z'$ bosons) and a 4D odd single inter-layer Higgs doublet $\Phi _ H$ ($Y = +1/2$), together with exact baryon conservation $\Delta B = 0$, exclusion of $SU(5)$ proton-decay leptoquarks ($6\Delta Y \neq \pm 5$), and the $24 + 8 + 32 = 64$ $G _ {\mathrm{SM}}$ decomposition of $(\mathbf{8} _ C, \mathbf{8} _ {\mathrm{EW}})$ across all 81 endomorphisms in $\mathrm{End}(\mathcal{H} _ 9^{\mathrm{eff}})$.
   - Assumption-free $SU(3) _ C$ and $U(1) _ {\mathrm{EM}}$ vector parity supertraces, integer unit-framing shifts $(\Delta _ 3, \Delta _ 2, \Delta _ Y) = (0, -3, +3)$, and all-integer uniqueness of $N = 3$ ($\chi = 9$) in the rational Koide subspace formula $Q _ f = 1 - 1/D _ f = (2/3, 3/4, 8/9)$.

2. **Layer II — Quantum 6j Verification, 8-Variable Two-Loop RGEs & Pole-Mass Solver (`su2_8_mera_sm.py`):**  
   Self-contained in the **Python 3 Standard Library only** (`math`, `cmath`, `fractions`; 100% offline-safe):
   - Exhaustively verifies all $2,241$ $SU(2) _ 8$ quantum $6j$ ($F$ matrix) orthogonality blocks, disentangler $u = F^\dagger R F$ unitarity, **255,629 pentagon identities**, and **6,105 × 2 hexagon identities** to double-precision machine epsilon ($\lesssim 2.7 \times 10^{-15}$).
   - Evaluates 19 representative SM and electroweak observables using **zero adjustable continuous dimensionless parameters** and strictly **7 external reference inputs** ($M _ P$, $M _ Z$, $v _ \mu$, $m _ e$, $\Delta m _ {21}^2$, $\Delta m _ {31}^2$, and $\Delta\alpha _ {\mathrm{had}}^{(5)}(M _ Z^2)$ values), cleanly isolated from post-hoc experimental benchmarks.
   - Solves self-consistent 8-variable two-loop SM RGEs from the holographic UV scale $\mu _ {*} = 2/a _ {\mathrm{bond}} = M _ P/\sqrt{\ln 9} = 0.6746\,M _ P$ to the seed-independent outer fixed point $\mu _ {\mathrm{match}} = M _ t^{\mathrm{pole}}$, coupled to analytical 2-loop QCD + 1-loop EW top pole-mass conversion, 1-loop EW + 2-loop QCD + 2-loop gaugeless Yukawa/scalar Higgs pole-mass matching, UV lattice threshold inversion diagnostics, and $+2\pi/3$ $\mathbb{Z} _ 3$ central-flux-aligned flavor mixing without post-hoc sorting.

---

## Repository Structure

| Path / File | Description |
| :--- | :--- |
| `paper2/su2_8_mera_sm_ii.pdf` | Compiled PDF of **Paper II** (`v1.0.0`, 18 pages, 28 references). |
| `paper2/su2_8_mera_sm_ii.tex` | Single-file English LaTeX source of **Paper II** (`v1.0.0`). |
| `paper2/prob1_complete_v2_1.tar.gz` | Frozen verification archive for **Paper II** (Lean 4 `v4.37.0-rc2` Mathlib4 proofs + 10 Python/JAX/mpmath scripts & JSON telemetry logs). |
| `su2_8_mera_sm.tex` | Main English LaTeX manuscript of **Paper I** (Sections 1–7, Appendices A–B, 60 individual references). |
| `su2_8_mera_sm.pdf` | Compiled PDF of **Paper I** (`v1.0.0`). |
| `su2_8_mera_sm_ja.md` | Comprehensive Japanese technical monograph synchronized 1-to-1 with Paper I (`su2_8_mera_sm.tex`). |
| `su2_8_mera_sm.lean` | Vanilla Lean 4 (`v4.36.0`, `Init` only) formal verification kernel for Paper I (Modules 1–6, 30 main theorems, `0 sorry`). |
| `verify_axioms.lean` | Axiom-audit script printing `#print axioms` for all 30 formal theorems in `su2_8_mera_sm.lean`. |
| `lakefile.toml` | Lean 4 Lake package configuration for Paper I (`su2-8-mera-sm`, `v1.0.0`). |
| `lean-toolchain` | Pinned Lean 4 toolchain for Paper I (`leanprover/lean4:v4.36.0`). |
| `su2_8_mera_sm.py` | Standalone Python 3 verifier for Paper I (quantum $6j$, 8-var 2-loop RGE, 2-loop pole masses, flavor & blind tests). |
| `README.md` | Series-wide repository documentation, roadmap taxonomy, and reproduction instructions. |

---

## Quick Reproduction Guide for Paper I (100% Offline-Capable)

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

## Summary of Paper I Zero-Threshold (`[0-th]`) Results & Experimental Blind Predictions

### Key Paper I 2-Loop / Algebraic Baseline Results (at $\mu _ {*} = M _ P/\sqrt{\ln 9}$, before Paper II UV thresholds)
- **Fine-structure constant** $\alpha _ {\mathrm{EM}}^{-1}(0)$: `137.12` (`[0-th]` | Paper II `S8` 2L/3L: `137.0368 / 137.0573` | CODATA: `137.035999`)
- **Strong coupling** $\alpha _ s^{(5)}(M _ Z)$: `0.1205` (`[0-th]` | Paper II `S8` 2L/3L: `0.11948 / 0.11947` | PDG: `0.1180 +- 0.0009`)
- **Effective Weinberg angle** $\sin^2\hat{\theta} _ W(M _ Z)$: `0.2338` (`[0-th]` | Paper II `S6`–`S8` at $M _ {\mathrm{SMG}}\approx\mu _ {*}$: `0.23163 – 0.23131` | PDG: `0.23122 +- 0.00004`)
- **Magnetic bion EW scale** ($\mathbb{Z} _ 9$, $\Lambda _ {\mathrm{EW}}$): `135.1 GeV` ($\mu _ {*}$) – `200.3 GeV` ($M _ P$)
- **Top-quark pole mass** $M _ t^{\mathrm{pole}}$ **(2-loop):** `173.89 GeV` (`[0-th]` | Paper II `S8`: `173.54 / 173.53 GeV`, `172.71 GeV` on PDG $\alpha _ s$ | PDG: `172.57 +- 0.29 GeV`)
- **Higgs-boson pole mass** $M _ H^{\mathrm{pole}}$ **(2-loop):** `131.47 GeV` (`[0-th]` | Paper II `V4` on `S6`–`S8`: `125.85 – 125.90 GeV`, `125.25 GeV` on PDG gauge | PDG: `125.20 +- 0.11 GeV`)
- **Charged-lepton mass ratios (IR on-shell,** $\delta _ \ell = 2/9$ **):** $m _ \mu/m _ e = 206.770$ (`206.76828`), $m _ \tau/m _ e = 3477.47$ (`3477.23 +- 0.23`), $Q _ \ell = 2/3$
- **Quark rational Koide & CKM Jarlskog invariant:** $(Q _ d, Q _ u) = (3/4, 8/9)$, $J _ {\mathrm{CKM}} = 3.07 \times 10^{-5}$ (`(3.08 +- 0.15)e-5`)

### Strict Falsification Criteria & Experimental Blind Predictions
1. **Lepton Dirac CP phase & Jarlskog invariant:** $\delta _ {\mathrm{CP}}^\nu = 259.08^\circ \pm 5.0^\circ$ ($-100.92^\circ$), $J _ {\mathrm{CP}}^\nu = -0.0341 \pm 0.0020$ (*Hyper-Kamiokande, DUNE*).
2. **Neutrino Mass Ordering & Sum:** **Normal Ordering** ($m _ 1 = 0.36\text{ meV} < m _ 2 = 8.62\text{ meV} < m _ 3 = 50.07\text{ meV}$, $\sum m _ \nu = 0.0590 \pm 0.0004\text{ eV}$); confirmation of Inverted Ordering falsifies the theory (*JUNO, Hyper-K, DUNE, Euclid, DESI, CMB-S4*).
3. **Neutrinoless Double-Beta Decay** ($0\nu\beta\beta$): $m _ {\beta\beta} = 1.10\text{ meV}$ (envelope $\lbrack 1.03, 3.95\rbrack\text{ meV}$), predicting a **strict null signal at LEGEND-1000 and nEXO** (any detection at $m _ {\beta\beta} > 9\text{ meV}$ falsifies the framework).
4. **Five Absence Falsifiers:** A $5\sigma$ discovery of (i) $SU(5)$ gauge-mediated proton decay $p \to e^+\pi^0$ in $10^{34}\text{--}10^{35}\text{ yr}$, (ii) TeV SUSY particles, (iii) QCD axions, (iv) WIMP nuclear recoil, or (v) a chiral 4th generation / extra $Z'$ / second Higgs doublet immediately falsifies this framework.

---

## Citation

```bibtex
@misc{Abe2026SU2_8MERA_I,
  author       = {Abe, Kent},
  title        = {Standard Model Structure from {$SU(2)_8$} Entanglement Renormalization},
  year         = {2026},
  month        = dec,
  publisher    = {Zenodo},
  version      = {v1.0.0},
  doi          = {10.5281/zenodo.25146657},
  url          = {https://doi.org/10.5281/zenodo.25146657},
  note         = {Paper I: Dependency-free Lean 4 formal proof kernel (30 theorems, 0 sorry) and Python 3 two-loop pole-mass verification suite}
}

@misc{Abe2026SU2_8MERA_II,
  author       = {Abe, Kent},
  title        = {Standard Model Structure from {$SU(2)_8$} Entanglement Renormalization. {II}. {O}ne-Loop {UV} Lattice Thresholds, {H}iggs Quartic Matching, and {S}trong-{CP} Parity Protection},
  year         = {2026},
  month        = dec,
  publisher    = {Zenodo},
  version      = {v1.0.0},
  doi          = {10.5281/zenodo.25673404},
  url          = {https://doi.org/10.5281/zenodo.25673404},
  note         = {Paper II: Lean 4 / Mathlib4 formal proof kernel (10 theorems, 0 sorry) and Python/JAX/mpmath 4D overlap/PV lattice threshold & 3-loop SM audit suite}
}
```
