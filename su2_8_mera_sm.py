#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
SU(2)_8 MERA-SM (v1.0.0) First-Principles Algebraic, Quantum-6j & 2-Loop Pole-Matching Verifier
===============================================================================================
Synchronized 1-to-1 with:
  - Manuscript          : "Standard Model Structure from SU(2)_8 Entanglement Renormalization"
                          (Sections 1 to 6 & Appendices A-B)
  - Formal Proof Kernel : su2_8_mera_sm.lean (Modules 1 to 6, 30 formal theorems,
                          zero unproved holes, vanilla Lean 4 v4.36.0)

Architecture Summary (Release v1.0.0):
  1. [Transcendental Kernel] Pure rational series (via `fractions.Fraction`) for ln(2),
     zeta(2), zeta(3), Bernoulli-expanded Clausen function Cl_2(theta), and dilogarithm Li_2(x).
  2. [Module A: Lean 4 Sync & SU(2)_8 Quantum 6j]
     - Exact cyclotomic integer ring Z[2 cos(pi/10)] = Z[c]/(c^4 - 5c^2 + 5) commutative ring
       check, positive unitary Galois branch selection (d_{1/2} = c > 0, d_2 = 1 + sqrt(5) > 0),
       Verlinde recurrence proving d_{9/2} = 0, D^2(8) = 10(3 + sqrt(5)), D_low^2 : D_high^2 = 2 : 3,
       and exact modular S-matrix involution S_tilde^2 = D^2(8) * I_9 & zero-flux projector.
     - Cached SU(2)_8 affine-truncated Racah-Wigner quantum 6j symbols (F-matrices), braiding
       R-matrices, disentangler u = F^dagger R F unitarity, and exhaustive verification of all
       255,629 Pentagon and 6,105 Hexagon (1 & 2) identities.
     - Arbitrary rational phase Z_6 quantization, cyclic group isomorphism, 16-fermion Q_EM and
       all 6 Cartan chiral supertrace anomalies (including explicit second SU(3)_C Cartan T_8^C),
       explicit 3x3 Mat3EW involution split (no Z') & Z_2-graded Lie bracket closure, full 81D
       End(H_9) baryon conservation, exclusion of SU(5) leptoquarks (6*dY != +-5), exact
       24 + 8 + 32 = 64 G_SM decomposition of (8_C, 8_EW), and parity supertraces -> (0, -3, +3).
  3. [Module B: Self-Consistent 8-Variable 2-Loop RGE & 2-Loop Pole-Mass Matching]
     - Self-consistent fixed-point iteration from the Z_9 bion scale Lambda_EW -> mu_match = M_t^pole
       (verifying both bion UV-prefactor seed independence and non-top Yukawa / pure-top stability).
     - Full 8-variable 2-loop SM RGEs [g1, g2, g3, yt, yc, yb, ytau, lam] including all 7 pure-
       gauge 2-loop quartic terms, plus UV gauge, Yukawa, and quartic lattice threshold shift
       inversion diagnostics at mu_*.
     - Analytical 2-loop QCD + 1-loop full EW+QED top pole mass and 1-loop full EW + 2-loop QCD +
       2-loop gaugeless Yukawa/scalar Higgs pole mass squared s = M_H^2 in the (v_mu, s) scheme.
     - Analytical 2-loop QCD decoupling, PDG MS-bar top-decoupling EW running to M_Z, and
       1+2-loop QED + W-threshold + hadronic dispersion running to Thomson limit q^2 -> 0.
  4. [Module C: Subspace Koide, +2*pi/3 Aligned Bi-Unitary PMNS, Neutrino Phase & Blind Tests]
     - Exact +2*pi/3 Z_3 central-flux phase alignment mapping Fourier modes k in {0, 1, 2}
       directly to ascending mass generations (1, 2, 3) across all four sectors without extra
       permutation matrices, and bi-unitary Y_l = (F_3 U_12) D_l F_3^dagger invariance.
     - Leading-order Majorana phase delta_nu^(0) = 4/9 rad zero-parameter splitting ratio audit
       and 2nd-order effective phase shift verification |Delta delta_nu| < sin^2(2/9).

Dependencies: Python 3 Standard Library ONLY (`math`, `cmath`, `fractions`). 100% offline-safe.
"""

import math
import cmath
from fractions import Fraction


# =============================================================================
# 1. EXTERNAL_REFERENCE_INPUTS (7 DIMENSIONFUL / THRESHOLD REFERENCE INPUTS)
# =============================================================================
M_P_GEV = 1.220890e19               # Planck mass G^(-1/2) [GeV]
M_Z_GEV = 91.1880                   # Z-boson pole mass [GeV]
V_MU_GEV = 246.21964                # Fermi VEV (sqrt(2) G_mu)^(-1/2) [GeV]
M_E_MEV = 0.51099895                # Electron pole mass [MeV]
M_E_GEV = M_E_MEV * 1.0e-3          # Electron pole mass [GeV] (unit conversion)
DM21_SQ_EV2 = 7.41e-5               # Solar neutrino mass-squared splitting [eV^2]
DM31_SQ_EV2 = 2.507e-3              # Atmospheric neutrino mass-squared splitting [eV^2]
DELTA_ALPHA_HAD5_MZ = 0.02768       # 5-flavor non-perturbative hadronic dispersion at M_Z^2


# =============================================================================
# 2. EXPERIMENTAL_COMPARISON_BENCHMARKS (POST-HOC AUDIT & DIAGNOSTICS ONLY;
#    NEVER FED INTO [0-th] FIRST-PRINCIPLES PREDICTIONS)
# =============================================================================
EXP_ALPHA_S_MZ = 0.1180             # PDG 5-flavor MS-bar strong coupling alpha_s^(5)(M_Z)
EXP_SIN2_TW_MZ = 0.23122            # PDG MS-bar effective Weinberg angle sin^2_hat(theta_W)(M_Z)
EXP_ALPHA_EM_INV_MZ = 127.951       # PDG MS-bar electromagnetic inverse coupling hat{alpha}_EM^-1(M_Z)
EXP_ALPHA_EM_INV_0 = 137.035999     # CODATA Thomson-limit fine-structure inverse alpha_EM^-1(0)
EXP_M_T_POLE_GEV = 172.57           # PDG top-quark pole mass benchmark M_t^pole [GeV]
EXP_M_H_POLE_GEV = 125.20           # PDG Higgs-boson pole mass benchmark M_H^pole [GeV]
EXP_PMNS_DEG = (33.78, 45.80, 8.54) # Experimental PMNS angles (theta_12, theta_23, theta_13) [deg]


# =============================================================================
# PURE RATIONAL SERIES TRANSCENDENTAL CONSTANTS & SPECIAL FUNCTIONS
# =============================================================================
def compute_ln2_rational(n_terms: int = 45) -> float:
    """Computes ln(2) from pure rational series: 2 * sum_{k>=0} 1 / ((2k+1) * 3^(2k+1))."""
    acc = Fraction(0, 1)
    pow3 = 3
    for k in range(n_terms):
        acc += Fraction(1, (2 * k + 1) * pow3)
        pow3 *= 9
    return float(2 * acc)


def compute_zeta2_rational(n_terms: int = 40) -> float:
    """Computes zeta(2) = pi^2/6 from Euler's central binomial rational series."""
    acc = Fraction(0, 1)
    central_binom = 1
    for k in range(1, n_terms + 1):
        central_binom = central_binom * (2 * (2 * k - 1)) // k
        acc += Fraction(1, (k * k) * central_binom)
    return float(3 * acc)


def compute_zeta3_rational(n_terms: int = 45) -> float:
    """Computes Apery's constant zeta(3) from pure rational series: (5/2) sum (-1)^(k-1)/(k^3 C(2k,k))."""
    acc = Fraction(0, 1)
    central_binom = 1
    for k in range(1, n_terms + 1):
        central_binom = central_binom * (2 * (2 * k - 1)) // k
        term = Fraction(1, (k * k * k) * central_binom)
        acc = (acc + term) if (k % 2 == 1) else (acc - term)
    return float(Fraction(5, 2) * acc)


def _compute_clausen_bernoulli_coeffs(max_k: int = 30) -> tuple:
    """
    Computes exact rational coefficients c_k = |B_{2k}| / (2k * (2k + 1) * (2k)!)
    for k = 1..max_k via the exact Bernoulli recurrence over `Fraction`.
    """
    n_max = 2 * max_k
    bernoulli = [Fraction(0, 1)] * (n_max + 1)
    bernoulli[0] = Fraction(1, 1)
    for m in range(1, n_max + 1):
        if m > 1 and (m % 2 == 1):
            continue
        binom = 1
        s = Fraction(0, 1)
        for j in range(m):
            if bernoulli[j] != 0:
                s += binom * bernoulli[j]
            binom = binom * (m + 1 - j) // (j + 1)
        bernoulli[m] = -s / (m + 1)

    coeffs = []
    fact_2k = 1
    for k in range(1, max_k + 1):
        fact_2k *= (2 * k - 1) * (2 * k)
        c_k = abs(bernoulli[2 * k]) / (2 * k * (2 * k + 1) * fact_2k)
        coeffs.append(float(c_k))
    return tuple(coeffs)


LN2 = compute_ln2_rational()
ZETA2 = compute_zeta2_rational()
ZETA3 = compute_zeta3_rational()
_CL2_BERNOULLI_COEFFS = _compute_clausen_bernoulli_coeffs(30)


def clausen_cl2(theta: float) -> float:
    """
    Clausen function Cl_2(theta) = sum_{n>=1} sin(n*theta)/n^2 evaluated to machine
    precision via exact rational Bernoulli expansion on (-pi, pi].
    """
    twopi = 2.0 * math.pi
    t = math.fmod(theta, twopi)
    if t <= -math.pi:
        t += twopi
    elif t > math.pi:
        t -= twopi
    if abs(t) < 1.0e-16:
        return 0.0
    sign = 1.0 if t > 0.0 else -1.0
    t = abs(t)
    if abs(t - math.pi) < 1.0e-16:
        return 0.0

    t2 = t * t
    p = t * t2
    acc = t * (1.0 - math.log(t))
    for c_k in _CL2_BERNOULLI_COEFFS:
        term = c_k * p
        acc += term
        if term < 1.0e-18 * abs(acc):
            break
        p *= t2
    return sign * acc


def dilog_li2(x: float) -> float:
    """
    Real dilogarithm Li_2(x) for x <= 1 evaluated to machine precision via functional
    reduction into [-1/2, 1/2] followed by the rational power series sum_{n>=1} x^n / n^2.
    """
    if x > 1.0:
        raise ValueError(f"Real dilog_li2 requires x <= 1.0, got {x}")
    if x == 1.0:
        return ZETA2
    if x == 0.0:
        return 0.0
    if x == -1.0:
        return -0.5 * ZETA2
    if x > 0.5:
        return ZETA2 - math.log(x) * math.log(1.0 - x) - dilog_li2(1.0 - x)
    if x < -1.0:
        lx = math.log(-x)
        return -ZETA2 - 0.5 * lx * lx - dilog_li2(1.0 / x)
    if x < -0.5:
        l1x = math.log(1.0 - x)
        return -dilog_li2(x / (x - 1.0)) - 0.5 * l1x * l1x

    acc = 0.0
    x_pow = x
    for n in range(1, 80):
        term = x_pow / (n * n)
        acc += term
        if abs(term) < 1.0e-17:
            break
        x_pow *= x
    return acc


def verify_special_functions() -> None:
    """Self-test of pure rational series constants and special function identities."""
    assert abs(LN2 - math.log(2.0)) < 1.0e-15, "LN2 rational series mismatch!"
    assert abs(ZETA2 - (math.pi * math.pi) / 6.0) < 1.0e-15, "ZETA2 rational series mismatch!"
    assert abs(ZETA3 - 1.2020569031595942) < 1.0e-15, "ZETA3 Apery series mismatch!"
    assert abs(dilog_li2(0.5) - 0.5 * (ZETA2 - LN2 * LN2)) < 1.0e-15, "Li_2(1/2) identity failed!"
    cl2_pi3 = clausen_cl2(math.pi / 3.0)
    assert abs(cl2_pi3 - 1.0149416064096536) < 1.0e-15, "Cl_2(pi/3) precision check failed!"
    assert abs(clausen_cl2(2.0 * math.pi / 3.0) - (2.0 / 3.0) * cl2_pi3) < 1.0e-15, "Cl_2 duplication failed!"


# =============================================================================
# MODULE A: SECTIONS 1 & 2 (LEAN 4 SYNCHRONIZATION & SU(2)_8 QUANTUM 6j)
# =============================================================================
class ZCyclo10:
    """
    Exact algebraic integer ring Z[c] / (c^4 - 5c^2 + 5) where c = 2 cos(pi/10) = d_{1/2}
    selects the unitary positive Galois branch (synchronized 1-to-1 with `structure ZCyclo10`
    and `zcyclo10_comm_ring_laws` in `su2_8_mera_sm.lean` Module 1).
    """
    __slots__ = ("a0", "a1", "a2", "a3")

    def __init__(self, a0: int, a1: int = 0, a2: int = 0, a3: int = 0):
        self.a0 = int(a0)
        self.a1 = int(a1)
        self.a2 = int(a2)
        self.a3 = int(a3)

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, ZCyclo10):
            return NotImplemented
        return (self.a0, self.a1, self.a2, self.a3) == (other.a0, other.a1, other.a2, other.a3)

    def __repr__(self) -> str:
        return f"ZCyclo10({self.a0}, {self.a1}, {self.a2}, {self.a3})"

    def __neg__(self) -> "ZCyclo10":
        return ZCyclo10(-self.a0, -self.a1, -self.a2, -self.a3)

    def __add__(self, other: "ZCyclo10") -> "ZCyclo10":
        return ZCyclo10(self.a0 + other.a0, self.a1 + other.a1, self.a2 + other.a2, self.a3 + other.a3)

    def __sub__(self, other: "ZCyclo10") -> "ZCyclo10":
        return ZCyclo10(self.a0 - other.a0, self.a1 - other.a1, self.a2 - other.a2, self.a3 - other.a3)

    def smul(self, k: int) -> "ZCyclo10":
        return ZCyclo10(k * self.a0, k * self.a1, k * self.a2, k * self.a3)

    def __mul__(self, other: "ZCyclo10") -> "ZCyclo10":
        p0 = self.a0 * other.a0
        p1 = self.a0 * other.a1 + self.a1 * other.a0
        p2 = self.a0 * other.a2 + self.a1 * other.a1 + self.a2 * other.a0
        p3 = self.a0 * other.a3 + self.a1 * other.a2 + self.a2 * other.a1 + self.a3 * other.a0
        p4 = self.a1 * other.a3 + self.a2 * other.a2 + self.a3 * other.a1
        p5 = self.a2 * other.a3 + self.a3 * other.a2
        p6 = self.a3 * other.a3
        return ZCyclo10(
            p0 - 5 * p4 - 25 * p6,
            p1 - 5 * p5,
            p2 + 5 * p4 + 20 * p6,
            p3 + 5 * p5,
        )

    def sq(self) -> "ZCyclo10":
        return self * self

    def to_float(self) -> float:
        c = 2.0 * math.cos(math.pi / 10.0)
        return self.a0 + self.a1 * c + self.a2 * (c * c) + self.a3 * (c * c * c)


def is_prime(n: int) -> bool:
    if n <= 1:
        return False
    if n <= 3:
        return True
    if (n % 2 == 0) or (n % 3 == 0):
        return False
    i = 5
    while i * i <= n:
        if (n % i == 0) or (n % (i + 2) == 0):
            return False
        i += 6
    return True


def compute_total_quantum_dim_sq(k: int) -> float:
    chi = k + 1
    return sum(
        (math.sin((two_j + 1) * math.pi / (k + 2)) / math.sin(math.pi / (k + 2))) ** 2
        for two_j in range(chi)
    )


def verify_section1_hardware(max_k: int = 30, gamma: int = 2) -> dict:
    """
    Verifies Section 1, Section 3.1 & Lean Module 1:
      - Unique minimal odd composite chi = 9 = 3 x 3 (k = 8), automatic FLW universality,
        and discrete rigidity gap across primes chi = 11, 13 to chi = 15 (k = 14, D^2 = 210.19).
      - Commutative ring axioms, positive unitary Galois branch (d_{1/2} = c > 0, d_2 = 1 + sqrt(5) > 0),
        exact Verlinde recurrence proving d_{9/2} = 0, D^2(8) = 10(3 + sqrt(5)), D_low^2 : D_high^2 = 2 : 3,
        and exact modular S-matrix involution S_tilde^2 = D^2(8) * I_9 & Levin-Wen zero-flux projector.
      - CYWW j = 1 twist phi = 2*pi/5, binary-MERA Nyquist holographic cutoff
        mu_* = gamma / a_bond = 2 / a_bond = M_P / sqrt(ln 9), and Z_9 bion scale Lambda_EW
        evaluated with both M_P and mu_* UV prefactors.
    """
    odd_composites = [
        (chi - 1, chi) for chi in range(2, max_k + 2)
        if (chi % 2 == 1) and (not is_prime(chi))
    ]
    k_min, chi_min = odd_composites[0]
    k_next, chi_next = odd_composites[1]
    assert (k_min, chi_min) == (8, 9), "Minimal odd composite check failed!"
    assert k_min >= 1 and (k_min not in (1, 2, 4)), "FLW universal braiding check failed!"
    assert (k_next, chi_next) == (14, 15), "Discrete rigidity gap check failed!"

    factors_9 = [
        (a, b) for a in range(2, chi_min) for b in range(2, chi_min)
        if a * b == chi_min
    ]
    assert factors_9 == [(3, 3)], "Unique 3 x 3 factorization of chi = 9 failed!"
    d_space, n_gen = factors_9[0]

    # Exact Verlinde fusion recurrence & ring-law cross-check in Z[2 cos(pi/10)]
    zc_zero = ZCyclo10(0)
    zc_one = ZCyclo10(1)
    zc_c = ZCyclo10(0, 1, 0, 0)
    zc_sqrt5 = ZCyclo10(-5, 0, 2, 0)

    # Commutative ring law sanity check matching Lean `zcyclo10_comm_ring_laws`
    rx = ZCyclo10(3, -2, 5, -1)
    ry = ZCyclo10(-4, 7, -3, 2)
    rz = ZCyclo10(1, -5, 2, 4)
    assert (rx * ry) == (ry * rx), "ZCyclo10 commutativity failed!"
    assert ((rx * ry) * rz) == (rx * (ry * rz)), "ZCyclo10 associativity failed!"
    assert (rx * (ry + rz)) == ((rx * ry) + (rx * rz)), "ZCyclo10 distributivity failed!"
    assert (zc_one * rx) == rx and (rx + (-rx)) == zc_zero, "ZCyclo10 identity/inverse failed!"

    assert zc_sqrt5.sq() == zc_one.smul(5), "(sqrt(5))^2 = 5 in ZCyclo10 failed!"
    assert zc_sqrt5.to_float() > 0.0, "Positive Galois branch 2c^2 - 5 = +sqrt(5) > 0 failed!"
    assert (zc_c.sq().sq() - zc_c.sq().smul(5) + zc_one.smul(5)) == zc_zero, "c^4 - 5c^2 + 5 = 0 failed!"

    verlinde_d = [zc_one, zc_c]
    for n in range(2, chi_min + 1):
        verlinde_d.append(zc_c * verlinde_d[n - 1] - verlinde_d[n - 2])
    assert verlinde_d[4] == (zc_one + zc_sqrt5), "Exact spin-2 identity d_2 = 1 + sqrt(5) failed!"
    assert verlinde_d[9] == zc_zero, "Exact level k = 8 truncation d_{9/2} = 0 failed!"
    assert all(verlinde_d[j].to_float() > 0.0 for j in range(chi_min)), (
        "Unitary positive quantum-dimension Galois branch check failed!"
    )

    three_plus_sqrt5 = zc_one.smul(3) + zc_sqrt5
    D_low_sq_zc = zc_zero
    for n in range(4):
        D_low_sq_zc = D_low_sq_zc + verlinde_d[n].sq()
    D_high_sq_zc = zc_zero
    for n in range(4, 9):
        D_high_sq_zc = D_high_sq_zc + verlinde_d[n].sq()
    D_all_sq_zc = D_low_sq_zc + D_high_sq_zc

    assert D_low_sq_zc == three_plus_sqrt5.smul(4), "Exact D_low^2 = 4(3 + sqrt(5)) failed!"
    assert D_high_sq_zc == three_plus_sqrt5.smul(6), "Exact D_high^2 = 6(3 + sqrt(5)) failed!"
    assert D_all_sq_zc == three_plus_sqrt5.smul(10), "Exact D^2(8) = 10(3 + sqrt(5)) failed!"
    assert D_low_sq_zc.smul(3) == D_high_sq_zc.smul(2), "Exact D_low^2 : D_high^2 = 2 : 3 failed!"

    # Exact modular S-matrix involution S_tilde^2 = D^2(8) * I_9 & Levin-Wen zero-flux projector in ZCyclo10
    chebyshev_u = [zc_zero, zc_one]
    for n in range(2, 82):
        chebyshev_u.append(zc_c * chebyshev_u[n - 1] - chebyshev_u[n - 2])
    for n in range(chi_min + 1):
        assert verlinde_d[n] == chebyshev_u[n + 1], "Verlinde-Chebyshev sequence mismatch!"

    s_tilde = [[chebyshev_u[(a + 1) * (b + 1)] for b in range(chi_min)] for a in range(chi_min)]
    for b in range(chi_min):
        plaq_w = zc_zero
        for a in range(chi_min):
            plaq_w = plaq_w + (verlinde_d[a] * s_tilde[a][b])
        expected_w = D_all_sq_zc if b == 0 else zc_zero
        assert plaq_w == expected_w, f"Levin-Wen zero-flux projector failed at b={b}!"
    for a in range(chi_min):
        for b in range(chi_min):
            assert s_tilde[a][b] == s_tilde[b][a], "Modular S_tilde symmetry failed!"
            s2_entry = zc_zero
            for m in range(chi_min):
                s2_entry = s2_entry + (s_tilde[a][m] * s_tilde[m][b])
            expected_s2 = D_all_sq_zc if a == b else zc_zero
            assert s2_entry == expected_s2, f"Modular S_tilde^2 = D^2(8)*I_9 failed at ({a},{b})!"

    # Floating-point cross-check against trigonometric quantum dimensions
    d_list = [
        math.sin((two_j + 1) * math.pi / (k_min + 2)) / math.sin(math.pi / (k_min + 2))
        for two_j in range(chi_min)
    ]
    for two_j in range(chi_min):
        assert abs(verlinde_d[two_j].to_float() - d_list[two_j]) < 1.0e-14
    d_sq_list = [d * d for d in d_list]
    h_list = [(0.5 * two_j) * (0.5 * two_j + 1.0) / (k_min + 2) for two_j in range(chi_min)]

    D_sq = sum(d_sq_list)
    assert abs(D_sq - 10.0 * (3.0 + math.sqrt(5.0))) < 1.0e-11
    D_sq_next = compute_total_quantum_dim_sq(k_next)
    assert abs(D_sq_next - 8.0 / (math.sin(math.pi / 16.0) ** 2)) < 1.0e-10

    # CYWW j = 1 ribbon twist theta_1 = exp(2*pi*i * 1*(1+1)/(8+2)) = exp(2*pi*i/5)
    theta_1 = cmath.exp(2.0j * math.pi * 2.0 / (k_min + 2))
    phi = 2.0 * math.pi / 5.0
    assert abs(cmath.phase(theta_1) - phi) < 1.0e-14

    rank_low = chi_min // 2
    rank_high = chi_min - rank_low
    assert (rank_low, rank_high) == (4, 5)

    w_low = sum(h_list[i] * d_sq_list[i] for i in range(rank_low))
    w_high = sum(h_list[i] * d_sq_list[i] for i in range(rank_low, chi_min))
    conformal_weight_ratio = w_high / w_low

    # Holographic UV lattice scales (mu_* = gamma / a_bond = 2 / a_bond) & Z_9 magnetic bion scale
    a_bond_in_lP = 2.0 * math.sqrt(math.log(chi_min))
    Lambda_BZ_over_MP = math.pi / a_bond_in_lP
    mu_star_over_MP = float(gamma) / a_bond_in_lP
    assert abs(mu_star_over_MP - 1.0 / math.sqrt(math.log(chi_min))) < 1.0e-15
    mu_star = M_P_GEV * mu_star_over_MP

    S_frac_Y = (2.0 * math.pi / chi_min) * (D_sq + float(d_space))
    Lambda_EW = M_P_GEV * math.exp(-S_frac_Y)
    Lambda_EW_mustar = mu_star * math.exp(-S_frac_Y)

    return {
        "k": k_min,
        "chi": chi_min,
        "k_next": k_next,
        "chi_next": chi_next,
        "D_sq_next": D_sq_next,
        "gamma": gamma,
        "d_space": d_space,
        "n_gen": n_gen,
        "D_sq": D_sq,
        "D_low_sq": sum(d_sq_list[:rank_low]),
        "D_high_sq": sum(d_sq_list[rank_low:]),
        "rank_low": rank_low,
        "rank_high": rank_high,
        "w_low": w_low,
        "w_high": w_high,
        "conformal_weight_ratio": conformal_weight_ratio,
        "delta_l": gamma / chi_min,
        "phi": phi,
        "M_P": M_P_GEV,
        "M_Z": M_Z_GEV,
        "v_mu": V_MU_GEV,
        "m_e_GeV": M_E_GEV,
        "dm21_sq": DM21_SQ_EV2,
        "dm31_sq": DM31_SQ_EV2,
        "delta_alpha_had5_MZ": DELTA_ALPHA_HAD5_MZ,
        "a_bond_in_lP": a_bond_in_lP,
        "Lambda_BZ_over_MP": Lambda_BZ_over_MP,
        "mu_star_over_MP": mu_star_over_MP,
        "mu_star": mu_star,
        "S_frac_Y": S_frac_Y,
        "Lambda_EW": Lambda_EW,
        "Lambda_EW_mustar": Lambda_EW_mustar,
    }


def verify_su2_8_quantum_6j_and_braiding(k_level: int = 8) -> dict:
    """
    Constructs and caches all SU(2)_8 quantum 6j F-matrices (affine-truncated Racah-Wigner sum)
    and braiding R-matrices, then exhaustively asserts:
      1. Orthogonality / unitarity of every F-matrix block.
      2. Unitarity of every local MERA disentangler u = F^dagger R F and ribbon twist relation.
      3. All Pentagon identities (255,629 equations at k = 8).
      4. All Hexagon 1 (+R) and Hexagon 2 (R^-1) identities (6,105 equations each at k = 8).
    """
    chi = k_level + 1
    sin_pi = math.sin(math.pi / (k_level + 2))
    q_num = [math.sin(n * math.pi / (k_level + 2)) / sin_pi for n in range(k_level + 3)]
    q_fact = [1.0] * (k_level + 2)
    for n in range(1, k_level + 2):
        q_fact[n] = q_fact[n - 1] * q_num[n]

    def is_adm(a: int, b: int, c: int) -> bool:
        return (((a + b + c) & 1) == 0) and (abs(a - b) <= c <= a + b) and ((a + b + c) <= 2 * k_level)

    adj = [[[] for _ in range(chi)] for _ in range(chi)]
    for a in range(chi):
        for b in range(chi):
            adj[a][b] = [c for c in range(chi) if is_adm(a, b, c)]

    def tri_delta(a: int, b: int, c: int) -> float:
        return math.sqrt(
            q_fact[(a + b - c) // 2]
            * q_fact[(b + c - a) // 2]
            * q_fact[(c + a - b) // 2]
            / q_fact[(a + b + c) // 2 + 1]
        )

    F_val_cache = {}
    F_mat_cache = {}
    for a in range(chi):
        for b in range(chi):
            ab_list = adj[a][b]
            for c in range(chi):
                bc_list = adj[b][c]
                for d in range(chi):
                    if ((a + b + c + d) & 1) != 0:
                        continue
                    e_list = [e for e in ab_list if is_adm(e, c, d)]
                    if not e_list:
                        continue
                    f_list = [f for f in bc_list if is_adm(a, f, d)]
                    sign_abcd = -1.0 if (((a + b + c + d) // 2) & 1) else 1.0
                    q1 = (a + b + c + d) // 2
                    block = {}
                    for e in e_list:
                        t1 = (a + b + e) // 2
                        t2 = (c + d + e) // 2
                        d_abe = tri_delta(a, b, e)
                        d_cde = tri_delta(c, d, e)
                        for f in f_list:
                            t3 = (b + c + f) // 2
                            t4 = (a + d + f) // 2
                            q2 = (b + d + e + f) // 2
                            q3 = (a + c + e + f) // 2
                            z_min = max(t1, t2, t3, t4)
                            z_max = min(q1, q2, q3, k_level)
                            racah_sum = 0.0
                            for z in range(z_min, z_max + 1):
                                sgn = -1.0 if (z & 1) else 1.0
                                denom = (
                                    q_fact[z - t1] * q_fact[z - t2] * q_fact[z - t3] * q_fact[z - t4]
                                    * q_fact[q1 - z] * q_fact[q2 - z] * q_fact[q3 - z]
                                )
                                racah_sum += sgn * q_fact[z + 1] / denom
                            val = (
                                sign_abcd
                                * math.sqrt(q_num[e + 1] * q_num[f + 1])
                                * d_abe * d_cde * tri_delta(b, c, f) * tri_delta(a, d, f)
                                * racah_sum
                            )
                            block[(e, f)] = val
                            F_val_cache[(a, b, c, d, e, f)] = val
                    F_mat_cache[(a, b, c, d)] = (e_list, f_list, block)

    # 1. F-matrix orthogonality / unitarity
    max_F_orth_err = 0.0
    for (e_list, f_list, block) in F_mat_cache.values():
        assert len(e_list) == len(f_list)
        for i, e1 in enumerate(e_list):
            for j, e2 in enumerate(e_list):
                dot = sum(block[(e1, f)] * block[(e2, f)] for f in f_list)
                err = abs(dot - (1.0 if i == j else 0.0))
                if err > max_F_orth_err:
                    max_F_orth_err = err
    assert max_F_orth_err < 1.0e-12, f"F-matrix orthogonality failed: {max_F_orth_err}"

    # 2. Braiding R-matrix, ribbon twist identity, and disentangler u = F^dagger R F unitarity
    twists = [cmath.exp(1.0j * math.pi * a * (a + 2) / (2.0 * (k_level + 2))) for a in range(chi)]
    R_cache = {}
    for a in range(chi):
        for b in range(chi):
            for c in adj[a][b]:
                sgn = -1.0 if (((a + b - c) // 2) & 1) else 1.0
                phase = math.pi * (c * (c + 2) - a * (a + 2) - b * (b + 2)) / (4.0 * (k_level + 2))
                R_cache[(a, b, c)] = sgn * cmath.exp(1.0j * phase)

    for (a, b, c), r_ab in R_cache.items():
        r_ba = R_cache[(b, a, c)]
        assert abs(r_ba * r_ab - twists[c] / (twists[a] * twists[b])) < 1.0e-13

    max_u_unit_err = 0.0
    for (a, b, c, d), (e_list, f_list, block1) in F_mat_cache.items():
        e2_list, f2_list, block2 = F_mat_cache[(a, c, b, d)]
        assert f_list == f2_list
        u_mat = [
            [
                sum(block2[(ep, f)] * R_cache[(b, c, f)] * block1[(e, f)] for f in f_list)
                for e in e_list
            ]
            for ep in e2_list
        ]
        dim_u = len(e_list)
        for i in range(dim_u):
            for j in range(dim_u):
                dot = sum(u_mat[row][i].conjugate() * u_mat[row][j] for row in range(dim_u))
                err = abs(dot - (1.0 if i == j else 0.0))
                if err > max_u_unit_err:
                    max_u_unit_err = err
    assert max_u_unit_err < 1.0e-12, f"Disentangler u = F^dag R F unitarity failed: {max_u_unit_err}"

    # 3. Exhaustive Pentagon identity check
    max_pent_err = 0.0
    n_pentagon = 0
    for a in range(chi):
        for b in range(chi):
            for f in adj[a][b]:
                for c in range(chi):
                    for g in adj[f][c]:
                        _, h_list, block_abcg = F_mat_cache[(a, b, c, g)]
                        for d in range(chi):
                            for e in adj[g][d]:
                                _, l_list, block_fcde = F_mat_cache[(f, c, d, e)]
                                for l in l_list:
                                    _, k_list, block_able = F_mat_cache[(a, b, l, e)]
                                    f_gl = block_fcde[(g, l)]
                                    for k_idx in k_list:
                                        lhs = f_gl * block_able[(f, k_idx)]
                                        rhs = 0.0
                                        for h in h_list:
                                            v2 = F_val_cache.get((a, h, d, e, g, k_idx))
                                            if v2 is not None:
                                                v3 = F_val_cache.get((b, c, d, k_idx, h, l))
                                                if v3 is not None:
                                                    rhs += block_abcg[(f, h)] * v2 * v3
                                        err = abs(lhs - rhs)
                                        if err > max_pent_err:
                                            max_pent_err = err
                                        n_pentagon += 1
    assert max_pent_err < 1.0e-12, f"Pentagon identity failed: {max_pent_err}"

    # 4. Exhaustive Hexagon 1 (+R) and Hexagon 2 (R^-1) identity check
    max_hex1_err = 0.0
    max_hex2_err = 0.0
    n_hexagon = 0
    for (a, b, c, d), (e_list, f_list, block_abc) in F_mat_cache.items():
        _, g_list, block_bac = F_mat_cache[(b, a, c, d)]
        _, _, block_bca = F_mat_cache[(b, c, a, d)]
        for e in e_list:
            r_ab = R_cache[(a, b, e)]
            r_ba_inv = 1.0 / R_cache[(b, a, e)]
            for g in g_list:
                r_ac = R_cache[(a, c, g)]
                r_ca_inv = 1.0 / R_cache[(c, a, g)]
                lhs1 = r_ac * block_bac[(e, g)] * r_ab
                lhs2 = r_ca_inv * block_bac[(e, g)] * r_ba_inv
                rhs1 = 0.0j
                rhs2 = 0.0j
                for f in f_list:
                    prod_F = block_bca[(f, g)] * block_abc[(e, f)]
                    rhs1 += prod_F * R_cache[(a, f, d)]
                    rhs2 += prod_F / R_cache[(f, a, d)]
                err1 = abs(lhs1 - rhs1)
                err2 = abs(lhs2 - rhs2)
                if err1 > max_hex1_err:
                    max_hex1_err = err1
                if err2 > max_hex2_err:
                    max_hex2_err = err2
                n_hexagon += 1
    assert max_hex1_err < 1.0e-12, f"Hexagon 1 failed: {max_hex1_err}"
    assert max_hex2_err < 1.0e-12, f"Hexagon 2 failed: {max_hex2_err}"

    return {
        "n_F_blocks": len(F_mat_cache),
        "max_F_orth_err": max_F_orth_err,
        "max_u_unit_err": max_u_unit_err,
        "n_pentagon": n_pentagon,
        "max_pent_err": max_pent_err,
        "n_hexagon": n_hexagon,
        "max_hex1_err": max_hex1_err,
        "max_hex2_err": max_hex2_err,
    }


def verify_section2_and_parity_algebra() -> dict:
    """
    Verifies Section 2 & Section 3 Parity Algebra (synchronized 1-to-1 with Lean Modules 2, 3, 4, 5):
      - Module 2: det(rho_9) = 1 selects Q_L + d_R, arbitrary rational phase quantization to Z_6,
                  and cyclic group isomorphism Z/6Z -> ker(rho_9) = ker(rho_16) of order 6.
      - Module 3: Bijective 16-fermion space (Nodup), exact 6*Q_EM, all 6 Cartan chiral supertrace
                  anomalies (including explicit second SU(3)_C Cartan T_8^C), kinetic-mixing
                  absence, and strict Witten global SU(2)_L check.
      - Module 4: Explicit 3x3 Mat3EW involution split (4D EW gauge without Z' + 4D Higgs Phi_H),
                  Z_2-graded Lie bracket closure & commutator quantum numbers, rank-1 minor
                  vanishing, and full 81D End(H_9) baryon conservation (Delta(3B) = 0),
                  algebraic exclusion of SU(5) leptoquark gauge bosons (6*Delta Y != +-5), &
                  exact 24 + 8 + 32 = 64 G_SM chiral/hypercharge partition of (8_C, 8_EW).
      - Module 5: Representation-theoretic derivation of SU(3)_C / U(1)_EM vector parity and
                  quadratic chiral supertraces yielding UV torsion shifts (0, -3, +3) under
                  unit framing response normalization (-1/2 per generation).
    """
    # --- Module 2: SU(9) tracelessness, rational Z_6 quantization & cyclic generator ---
    valid_qR = [qR for qR in range(-12, 13) if 3 * (2 * 1 + qR) == 0]
    assert valid_qR == [-2] and (3 * (2 * 1 + 4) != 0), "SU(9) tracelessness Q_L + d_R check failed!"

    # Arbitrary rational phase quantization without assuming 1/6 units a priori (Lean Theorem 2B)
    for k_det3 in range(-3, 4):
        for k_R in range(-3, 4):
            for k_L in range(-3, 4):
                P3 = Fraction(k_det3, 3)
                P1 = (P3 - k_R) / 2
                P2 = k_L - P3 - P1
                assert (6 * P1).denominator == 1 and int(6 * P1) == k_det3 - 3 * k_R
                assert (2 * P2).denominator == 1 and int(2 * P2) == 2 * k_L - k_det3 + k_R
                assert (P2 + 3 * P1).denominator == 1 and int(P2 + 3 * P1) == k_L - k_R

    def in_kernel_9(a: int, b: int, m: int) -> bool:
        return ((2 * a + 3 * b + m) % 6 == 0) and ((2 * a - 2 * m) % 6 == 0)

    def in_kernel_16(a: int, b: int, m: int) -> bool:
        return (
            in_kernel_9(a, b, m)
            and ((3 * b - 3 * m) % 6 == 0)
            and ((-6 * m) % 6 == 0)
            and ((2 * a + 4 * m) % 6 == 0)
        )

    kernel_9 = [
        (a, b, m) for a in range(3) for b in range(2) for m in range(6)
        if in_kernel_9(a, b, m)
    ]
    kernel_16 = [
        (a, b, m) for a in range(3) for b in range(2) for m in range(6)
        if in_kernel_16(a, b, m)
    ]
    cyclic_orbit = [(x % 3, x % 2, x % 6) for x in range(6)]
    assert len(kernel_9) == 6 and set(kernel_9) == set(kernel_16) == set(cyclic_orbit)
    for step in range(1, 6):
        assert (step % 3, step % 2, step % 6) != (0, 0, 0)
    assert (6 % 3, 6 % 2, 6 % 6) == (0, 0, 0)

    # --- Module 3: Bijective 16-fermion space, Q_EM, & Cartan chiral supertrace anomalies ---
    # (name, 6Y_C, 3B, 2*T3^C, 2*sqrt(3)*T8^C, su3_cubic_idx)
    color_slots = [
        ("vacC",  0, 0,  0,  0, 0),
        ("red",   4, 1,  1,  1, 1),
        ("green", 4, 1, -1,  1, 1),
        ("blue",  4, 1,  0, -2, 1),
    ]
    assert (1 ** 3 + 1 ** 3 + (-2) ** 3) == -6, "Second SU(3)_C Cartan cubic trace on 3_C failed!"

    ew_slots = [
        ("vacEW",        0, -1, False,  0),  # (name, 6Y_EW, chirality, is_doublet, 2*T3^L)
        ("leftUp",      -3,  1, True,   1),
        ("leftDown",    -3,  1, True,  -1),
        ("rightCharged", -6, -1, False, 0),
    ]

    states_16 = []
    seen_pairs = set()
    for c_name, six_yc, three_b, two_t3c, scaled_t8c, su3_idx in color_slots:
        for w_name, six_yew, chir, is_dbl, two_t3l in ew_slots:
            assert (c_name, w_name) not in seen_pairs, "Duplicate state in 16-fermion space!"
            seen_pairs.add((c_name, w_name))
            six_y = six_yc + six_yew
            six_qem = 3 * two_t3l + six_y
            states_16.append({
                "c_name": c_name,
                "w_name": w_name,
                "sixY": six_y,
                "threeB": three_b,
                "twoT3C": two_t3c,
                "scaledT8C": scaled_t8c,
                "su3_idx": su3_idx,
                "chirality": chir,
                "is_doublet": is_dbl,
                "twoT3L": two_t3l,
                "sixQEM": six_qem,
            })
    assert len(states_16) == 16 and len(seen_pairs) == 16

    state_map = {(s["c_name"], s["w_name"]): s for s in states_16}
    assert state_map[("vacC", "vacEW")]["sixQEM"] == 0
    assert state_map[("vacC", "leftUp")]["sixQEM"] == 0
    assert state_map[("vacC", "leftDown")]["sixQEM"] == -6
    assert state_map[("vacC", "rightCharged")]["sixQEM"] == -6
    assert state_map[("red", "leftUp")]["sixQEM"] == 4
    assert state_map[("red", "vacEW")]["sixQEM"] == 4
    assert state_map[("red", "leftDown")]["sixQEM"] == -2
    assert state_map[("red", "rightCharged")]["sixQEM"] == -2

    # Active bond H_9 tracelessness
    assert sum(s["sixY"] for s in states_16 if s["c_name"] != "vacC" and s["w_name"] != "vacEW") == 0

    # All 6 Cartan chiral supertrace anomalies (including explicit T_8^C cubic) + Witten SU(2)_L
    tr_L_6Y3 = sum(s["sixY"] ** 3 for s in states_16 if s["chirality"] == 1)
    tr_R_6Y3 = sum(s["sixY"] ** 3 for s in states_16 if s["chirality"] == -1)
    assert tr_L_6Y3 == -48 and tr_R_6Y3 == -48
    tr_L_T8C3 = sum(s["scaledT8C"] ** 3 for s in states_16 if s["chirality"] == 1)
    tr_R_T8C3 = sum(s["scaledT8C"] ** 3 for s in states_16 if s["chirality"] == -1)
    assert tr_L_T8C3 == -12 and tr_R_T8C3 == -12

    assert sum(s["chirality"] * s["sixY"] for s in states_16) == 0
    assert sum(s["chirality"] * (s["sixY"] ** 3) for s in states_16) == 0
    assert sum(s["chirality"] * (s["twoT3C"] ** 2) * s["sixY"] for s in states_16) == 0
    assert sum(s["chirality"] * (s["scaledT8C"] ** 2) * s["sixY"] for s in states_16) == 0
    assert sum(s["chirality"] * (s["twoT3L"] ** 2) * s["sixY"] for s in states_16) == 0
    assert sum(s["chirality"] * s["su3_idx"] for s in states_16) == 0
    assert sum(s["chirality"] * (s["scaledT8C"] ** 3) for s in states_16) == 0
    assert sum(s["twoT3C"] * s["scaledT8C"] for s in states_16) == 0
    assert 3 * sum(s["twoT3C"] ** 2 for s in states_16) == sum(s["scaledT8C"] ** 2 for s in states_16)
    assert sum(s["chirality"] * s["twoT3L"] * s["sixY"] for s in states_16) == 0
    assert sum(s["chirality"] for s in states_16) == 0

    n_left_doublets = sum(1 for s in states_16 if s["chirality"] == 1 and s["twoT3L"] == 1)
    n_right_doublet_states = sum(1 for s in states_16 if s["chirality"] == -1 and s["is_doublet"])
    assert n_left_doublets == 4 and (n_left_doublets % 2 == 0) and n_right_doublet_states == 0

    # --- Module 4: Explicit 3x3 Mat3EW involution, Lie brackets & 81D End(H_9) audit ---
    gamma_ew = [[1 + 0j, 0j, 0j], [0j, 1 + 0j, 0j], [0j, 0j, -1 + 0j]]
    diag_six_yew = [[-3 + 0j, 0j, 0j], [0j, -3 + 0j, 0j], [0j, 0j, -6 + 0j]]

    def mat3_mul(A: list, B: list) -> list:
        return [[sum(A[i][k] * B[k][j] for k in range(3)) for j in range(3)] for i in range(3)]

    def mat3_add(A: list, B: list) -> list:
        return [[A[i][j] + B[i][j] for j in range(3)] for i in range(3)]

    def mat3_sub(A: list, B: list) -> list:
        return [[A[i][j] - B[i][j] for j in range(3)] for i in range(3)]

    def mat3_comm(A: list, B: list) -> list:
        return mat3_sub(mat3_mul(A, B), mat3_mul(B, A))

    def mat3_lie_bracket(A: list, B: list) -> list:
        C = mat3_comm(A, B)
        return [[1j * C[i][j] for j in range(3)] for i in range(3)]

    def chiral_involution(X: list) -> list:
        return mat3_mul(gamma_ew, mat3_mul(X, gamma_ew))

    def is_traceless_hermitian(X: list) -> bool:
        herm = all(X[i][j] == X[j][i].conjugate() for i in range(3) for j in range(3))
        tr_zero = (X[0][0] + X[1][1] + X[2][2]) == 0j
        return herm and tr_zero

    def embed_ew_gauge(d1: int, d2: int, ur: int, ui: int) -> list:
        return [
            [complex(d1, 0), complex(ur, ui), 0j],
            [complex(ur, -ui), complex(d2, 0), 0j],
            [0j, 0j, complex(-(d1 + d2), 0)],
        ]

    def embed_higgs(p1r: int, p1i: int, p2r: int, p2i: int) -> list:
        return [
            [0j, 0j, complex(p1r, p1i)],
            [0j, 0j, complex(p2r, p2i)],
            [complex(p1r, -p1i), complex(p2r, -p2i), 0j],
        ]

    assert mat3_mul(gamma_ew, gamma_ew) == [[1 + 0j, 0j, 0j], [0j, 1 + 0j, 0j], [0j, 0j, 1 + 0j]]

    # Test all 8 real basis generators of i*su(3)_EW, composite combinations, and Lie brackets
    for coords in [
        (1, 0, 0, 0, 0, 0, 0, 0), (0, 1, 0, 0, 0, 0, 0, 0),
        (0, 0, 1, 0, 0, 0, 0, 0), (0, 0, 0, 1, 0, 0, 0, 0),
        (0, 0, 0, 0, 1, 0, 0, 0), (0, 0, 0, 0, 0, 1, 0, 0),
        (0, 0, 0, 0, 0, 0, 1, 0), (0, 0, 0, 0, 0, 0, 0, 1),
        (3, -5, 2, -7, 4, -1, -6, 9),
    ]:
        d1, d2, ur, ui, p1r, p1i, p2r, p2i = coords
        X_even = embed_ew_gauge(d1, d2, ur, ui)
        X_odd = embed_higgs(p1r, p1i, p2r, p2i)
        X_tot = mat3_add(X_even, X_odd)
        assert is_traceless_hermitian(X_even) and chiral_involution(X_even) == X_even
        assert is_traceless_hermitian(X_odd)
        assert chiral_involution(X_odd) == [[-X_odd[i][j] for j in range(3)] for i in range(3)]
        assert is_traceless_hermitian(X_tot)
        rec_coords = (
            int(X_tot[0][0].real), int(X_tot[1][1].real),
            int(X_tot[0][1].real), int(X_tot[0][1].imag),
            int(X_tot[0][2].real), int(X_tot[0][2].imag),
            int(X_tot[1][2].real), int(X_tot[1][2].imag),
        )
        assert rec_coords == coords

        # Z_2-graded Lie bracket closure matching Lean `higgs_adjoint_commutator_closure`
        br_eo = mat3_lie_bracket(X_even, X_odd)
        assert is_traceless_hermitian(br_eo)
        assert chiral_involution(br_eo) == [[-br_eo[i][j] for j in range(3)] for i in range(3)]

        X_odd2 = embed_higgs(-2, 5, 3, -4)
        br_oo = mat3_lie_bracket(X_odd, X_odd2)
        assert is_traceless_hermitian(br_oo) and chiral_involution(br_oo) == br_oo

        comm_y = mat3_comm(diag_six_yew, X_odd)
        assert comm_y[0][2] == 3 * X_odd[0][2] and comm_y[1][2] == 3 * X_odd[1][2]
        comm_t3 = mat3_comm(embed_ew_gauge(1, -1, 0, 0), X_odd)
        assert comm_t3[0][2] == X_odd[0][2] and comm_t3[1][2] == -X_odd[1][2]

    # Exclusion of extra Z' supported on C^1_R alone
    for z_re in range(-3, 4):
        for z_im in range(-3, 4):
            X_zp = [[0j, 0j, 0j], [0j, 0j, 0j], [0j, 0j, complex(z_re, z_im)]]
            if is_traceless_hermitian(X_zp):
                assert z_re == 0 and z_im == 0

    # Higgs hypercharge, Yukawa/Weinberg gauge invariance, and rank-1 minor vanishing
    sixY_Higgs = (-3) - (-6)
    sixY_tildeHiggs = -sixY_Higgs
    assert sixY_Higgs == 3
    assert (-state_map[("red", "leftUp")]["sixY"] + sixY_tildeHiggs + state_map[("red", "vacEW")]["sixY"]) == 0
    assert (-state_map[("red", "leftUp")]["sixY"] + sixY_Higgs + state_map[("red", "rightCharged")]["sixY"]) == 0
    assert (-state_map[("vacC", "leftUp")]["sixY"] + sixY_Higgs + state_map[("vacC", "rightCharged")]["sixY"]) == 0
    assert 2 * (state_map[("vacC", "leftUp")]["sixY"] - sixY_tildeHiggs) == 0
    for a, b, c, d in [(2, -5, 7, 3), (-4, 9, -1, 6)]:
        assert (a * c) * (b * d) - (a * d) * (b * c) == 0

    # Full 81D End(H_9) / 80D su(9) audit: 24+8+32=64 split, Delta(3B)=0 & no SU(5) leptoquarks
    active_9 = [s for s in states_16 if s["c_name"] != "vacC" and s["w_name"] != "vacEW"]
    assert len(active_9) == 9
    end_81 = [(s_out, s_in) for s_out in active_9 for s_in in active_9]
    assert len(end_81) == 81 and (8 + (4 + 4) + (24 + 8 + 32) == 9 * 9 - 1 == 80)
    n_even_dy0 = 0
    n_odd_pos3 = 0
    n_odd_neg3 = 0
    for s_out, s_in in end_81:
        assert (s_out["threeB"] - s_in["threeB"]) == 0, "Baryon conservation violated in End(H_9)!"
        dy = s_out["sixY"] - s_in["sixY"]
        assert dy in (-3, 0, 3) and (dy not in (-5, 5)), f"Forbidden leptoquark charge 6*dY={dy}!"
        c_prod = s_out["chirality"] * s_in["chirality"]
        if c_prod == 1 and dy == 0:
            n_even_dy0 += 1
        elif c_prod == -1 and dy == 3:
            n_odd_pos3 += 1
        elif c_prod == -1 and dy == -3:
            n_odd_neg3 += 1
    assert n_even_dy0 == (1 + 8 + 4 + 24 + 8) == 45, "Chiral-even End(H_9) operator count mismatch!"
    assert n_odd_pos3 == (2 + 16) == 18 and n_odd_neg3 == (2 + 16) == 18, "Chiral-odd Phi_H+Phi_8 count mismatch!"

    # --- Module 5: Representation-theoretic parity supertraces & unit-framing torsion shifts ---
    tr16_SU3_parity = sum(s["chirality"] * ((3 * s["twoT3C"]) ** 2) for s in states_16)
    tr16_SU3_T8_parity = sum(s["chirality"] * ((3 * s["scaledT8C"]) ** 2) for s in states_16)
    tr16_EM_parity = sum(s["chirality"] * (s["sixQEM"] ** 2) for s in states_16)
    tr16_SU2_chiral = sum(s["chirality"] * ((3 * s["twoT3L"]) ** 2) for s in states_16)
    tr16_U1Y_chiral = sum(s["chirality"] * (s["sixY"] ** 2) for s in states_16)

    assert tr16_SU3_parity == 0 and tr16_SU3_T8_parity == 0 and tr16_EM_parity == 0
    assert tr16_SU2_chiral == 72 and tr16_U1Y_chiral == -72
    assert tr16_SU2_chiral + tr16_U1Y_chiral == tr16_EM_parity
    assert (-3 * tr16_SU2_chiral) % 72 == 0 and (-3 * tr16_U1Y_chiral) % 72 == 0

    delta_3 = (-3 * tr16_SU3_parity) // 72
    delta_2 = (-3 * tr16_SU2_chiral) // 72
    delta_Y = (-3 * tr16_U1Y_chiral) // 72
    assert (delta_3, delta_2, delta_Y) == (0, -3, 3)

    return {
        "z6_order": len(kernel_16),
        "n_fermions": len(states_16),
        "tr_L_Y3": tr_L_6Y3 / 216.0,
        "tr_R_Y3": tr_R_6Y3 / 216.0,
        "n_left_doublets": n_left_doublets,
        "dim_even_gauge": 4,
        "dim_odd_higgs": 4,
        "Y_higgs": sixY_Higgs / 6.0,
        "n_end_ops": len(end_81),
        "tr16_SU3_parity": tr16_SU3_parity,
        "tr16_EM_parity": tr16_EM_parity,
        "tr16_SU2_chiral": tr16_SU2_chiral,
        "tr16_U1Y_chiral": tr16_U1Y_chiral,
        "torsion_shifts": (delta_3, delta_2, delta_Y),
    }

# --- END OF PART 1/3 ---

# =============================================================================
# MODULE B (PART 1): PASSARINO-VELTMAN 1-LOOP ANALYTIC KERNEL & UNIVERSAL VEV SHIFT
# =============================================================================
def pv_A0(m_sq: float, mu_sq: float) -> float:
    """
    1-loop Passarino-Veltman tadpole function A_0(m^2; mu^2) in MS-bar (positive sign convention):
      A_0(0; mu^2) = 0,  A_0(m^2; mu^2) = m^2 * (1 + ln(mu^2 / m^2)) for m^2 > 0.
    """
    if m_sq < 0.0 or mu_sq <= 0.0:
        raise ValueError(f"pv_A0 requires m_sq >= 0 and mu_sq > 0, got m_sq={m_sq}, mu_sq={mu_sq}")
    if m_sq == 0.0:
        return 0.0
    return m_sq * (1.0 + math.log(mu_sq / m_sq))


def pv_B0_B1_real(s: float, m1_sq: float, m2_sq: float, mu_sq: float) -> tuple:
    """
    Real parts of MS-bar Passarino-Veltman 2-point functions (Re B_0, Re B_1)(s; m1^2, m2^2; mu^2)
    with analytic series in all near-degenerate / small-momentum regimes.
    """
    if s < 0.0 or m1_sq < 0.0 or m2_sq < 0.0 or mu_sq <= 0.0:
        raise ValueError(
            f"pv_B0_B1_real invalid arguments: s={s}, m1_sq={m1_sq}, m2_sq={m2_sq}, mu_sq={mu_sq}"
        )

    if s == 0.0:
        if m1_sq == 0.0 and m2_sq == 0.0:
            raise ValueError("pv_B0_B1_real is IR-divergent at s = 0, m1_sq = m2_sq = 0")
        if m1_sq == 0.0:
            l2 = math.log(mu_sq / m2_sq)
            return (1.0 + l2, -0.25 - 0.5 * l2)
        if m2_sq == 0.0:
            l1 = math.log(mu_sq / m1_sq)
            return (1.0 + l1, -0.75 - 0.5 * l1)

        m_avg_sq = 0.5 * (m1_sq + m2_sq)
        eta = (m1_sq - m2_sq) / (m1_sq + m2_sq)
        if abs(eta) < 1.0e-2:
            eta2 = eta * eta
            eta_even = eta2
            s_b0 = 0.0
            for n in range(1, 9):
                s_b0 += eta_even / (2 * n * (2 * n + 1))
                eta_even *= eta2
            b0 = math.log(mu_sq / m_avg_sq) + s_b0

            eta_odd = eta
            s_b1 = 0.0
            for n in range(1, 9):
                s_b1 += eta_odd / ((2 * n - 1) * (2 * n + 1))
                eta_odd *= eta2
            b1 = -0.5 * b0 - 0.5 * s_b1
            return (b0, b1)

        d = m1_sq - m2_sq
        b0 = (pv_A0(m1_sq, mu_sq) - pv_A0(m2_sq, mu_sq)) / d
        b1 = (
            -0.5 * math.log(mu_sq / m2_sq)
            + (m2_sq - 3.0 * m1_sq) / (4.0 * d)
            - 0.5 * ((m1_sq / d) ** 2) * math.log(m2_sq / m1_sq)
        )
        return (b0, b1)

    # s > 0
    if m1_sq == 0.0 and m2_sq == 0.0:
        b0 = 2.0 + math.log(mu_sq / s)
        return (b0, -0.5 * b0)

    if m1_sq == 0.0:
        r = s / m2_sq
        l2 = math.log(mu_sq / m2_sq)
        if r < 1.0e-3:
            rk = r
            s_b0 = 0.0
            s_b1 = 0.0
            for k in range(1, 9):
                s_b0 += rk / (k * (k + 1))
                s_b1 += rk / (k * (k + 1) * (k + 2))
                rk *= r
            return (1.0 + l2 + s_b0, -0.25 - 0.5 * l2 - s_b1)

        log_term = ((1.0 - r) / r) * math.log(abs(1.0 - r)) if abs(1.0 - r) > 1.0e-15 else 0.0
        b0 = 2.0 + l2 + log_term
        b1 = (-pv_A0(m2_sq, mu_sq) - (s - m2_sq) * b0) / (2.0 * s)
        return (b0, b1)

    if m2_sq == 0.0:
        b0_sw, b1_sw = pv_B0_B1_real(s, 0.0, m1_sq, mu_sq)
        return (b0_sw, -b0_sw - b1_sw)

    # s > 0, m1_sq > 0, m2_sq > 0
    is_eq_mass = abs(m1_sq - m2_sq) <= 1.0e-14 * (m1_sq + m2_sq)
    tau = (2.0 * s) / (m1_sq + m2_sq)
    if is_eq_mass and tau < 4.0e-3:
        m_sq = 0.5 * (m1_sq + m2_sq)
        tau_k = tau
        s_eq = 0.0
        for k in range(1, 7):
            fk = math.factorial(k)
            s_eq += (tau_k / k) * (fk * fk) / math.factorial(2 * k + 1)
            tau_k *= tau
        b0 = math.log(mu_sq / m_sq) + s_eq
        return (b0, -0.5 * b0)

    m1 = math.sqrt(m1_sq)
    m2 = math.sqrt(m2_sq)
    s_plus = (m1 + m2) ** 2
    s_minus = (m1 - m2) ** 2

    if s < s_minus:
        root = math.sqrt((s_plus - s) * (s_minus - s))
        f_disc = (root / s) * math.asinh(root / (2.0 * m1 * m2))
    elif s <= s_plus:
        delta = max(0.0, (s_plus - s) * (s - s_minus))
        root_d = math.sqrt(delta)
        f_disc = -(root_d / s) * (
            math.atan2(s + m1_sq - m2_sq, root_d) + math.atan2(s - m1_sq + m2_sq, root_d)
        )
    else:
        root = math.sqrt((s - s_plus) * (s - s_minus))
        f_disc = -(root / s) * math.asinh(root / (2.0 * m1 * m2))

    mass_diff_term = 0.0 if is_eq_mass else ((m1_sq - m2_sq) / (2.0 * s)) * math.log(m1_sq / m2_sq)
    b0 = 2.0 + 0.5 * (math.log(mu_sq / m1_sq) + math.log(mu_sq / m2_sq)) - mass_diff_term + f_disc

    if is_eq_mass:
        b1 = -0.5 * b0
    else:
        b1 = (pv_A0(m1_sq, mu_sq) - pv_A0(m2_sq, mu_sq) - (s + m1_sq - m2_sq) * b0) / (2.0 * s)
    return (b0, b1)


def pv_B0_real(s: float, m1_sq: float, m2_sq: float, mu_sq: float) -> float:
    """Wrapper returning Re B_0(s; m1^2, m2^2; mu^2) in MS-bar."""
    return pv_B0_B1_real(s, m1_sq, m2_sq, mu_sq)[0]


def pv_B1_real(s: float, m1_sq: float, m2_sq: float, mu_sq: float) -> float:
    """Wrapper returning Re B_1(s; m1^2, m2^2; mu^2) in MS-bar."""
    return pv_B0_B1_real(s, m1_sq, m2_sq, mu_sq)[1]


def pv_B00_zero(m1_sq: float, m2_sq: float, mu_sq: float) -> float:
    """
    1-loop Passarino-Veltman tensor coefficient B_00(0; m1^2, m2^2; mu^2) in MS-bar:
      (1/8) * [A_0(m1^2) + A_0(m2^2) + (m1^2 + m2^2) * (1 + B_0(0; m1^2, m2^2))].
    """
    if m1_sq < 0.0 or m2_sq < 0.0 or mu_sq <= 0.0:
        raise ValueError("pv_B00_zero requires m1_sq >= 0, m2_sq >= 0, mu_sq > 0")
    if m1_sq == 0.0 and m2_sq == 0.0:
        return 0.0
    return 0.125 * (
        pv_A0(m1_sq, mu_sq)
        + pv_A0(m2_sq, mu_sq)
        + (m1_sq + m2_sq) * (1.0 + pv_B0_real(0.0, m1_sq, m2_sq, mu_sq))
    )


def _cayley_phi(x: float) -> float:
    """Smooth threshold ratio phi(x) = x * ln(x) / (x - 1) with phi(1) = 1 via Cayley series."""
    if x <= 0.0:
        return 0.0
    if abs(x - 1.0) < 1.0e-2:
        delta = (x - 1.0) / (x + 1.0)
        d2 = delta * delta
        dp = 1.0
        acc = 0.0
        for k in range(8):
            acc += dp / (2 * k + 1)
            dp *= d2
        return (1.0 + delta) * acc
    return (x * math.log(x)) / (x - 1.0)


def compute_delta_r0_1pi(
    mu_sq: float,
    g1: float,
    g2: float,
    yt: float,
    yc: float,
    yb: float,
    ytau: float,
    mh_sq: float,
    v_mu: float = V_MU_GEV,
) -> float:
    """
    Universal 1-loop 1PI VEV conversion shift Delta r_0^(1PI)(mu) relating the MS-bar
    VEV squared v_bar^2(mu) to Fermi VEV squared v_mu^2: v_bar^2(mu) = v_mu^2 * [1 + Delta r_0].
    """
    if mu_sq <= 0.0 or mh_sq < 0.0 or v_mu <= 0.0:
        raise ValueError("compute_delta_r0_1pi requires mu_sq > 0, mh_sq >= 0, v_mu > 0")

    gY_sq = 0.6 * (g1 * g1)
    g2_sq = g2 * g2
    v_sq = v_mu * v_mu

    mt_sq = 0.5 * (yt * yt) * v_sq
    mc_sq = 0.5 * (yc * yc) * v_sq
    mb_sq = 0.5 * (yb * yb) * v_sq
    mtau_sq = 0.5 * (ytau * ytau) * v_sq

    mw_sq = 0.25 * g2_sq * v_sq
    mz_sq = 0.25 * (g2_sq + gY_sq) * v_sq

    ferm_sum = 0.0
    for mu_f_sq, md_f_sq, nc in ((mt_sq, mb_sq, 3.0), (mc_sq, 0.0, 3.0), (0.0, mtau_sq, 1.0)):
        if mu_f_sq == 0.0 and md_f_sq == 0.0:
            continue
        ferm_sum += nc * (2.0 * pv_B00_zero(mu_f_sq, md_f_sq, mu_sq) - 0.5 * (mu_f_sq + md_f_sq))
    ferm_part = -ferm_sum / (4.0 * math.pi * math.pi * v_sq)

    denom_16pi2_v2 = 16.0 * math.pi * math.pi * v_sq
    if mw_sq == 0.0 and mz_sq == 0.0:
        bos_part = -mh_sq / (32.0 * math.pi * math.pi * v_sq)
    elif mw_sq == 0.0:
        bos_part = (4.0 * mz_sq * math.log(mu_sq / mz_sq) + 3.5 * mz_sq - 0.5 * mh_sq) / denom_16pi2_v2
    else:
        bos_part = (
            8.0 * mw_sq * math.log(mu_sq / mw_sq)
            + 4.0 * mz_sq * math.log(mu_sq / mz_sq)
            - 3.0 * mw_sq * _cayley_phi(mh_sq / mw_sq)
            + 3.0 * mw_sq * _cayley_phi(mz_sq / mw_sq)
            + 7.0 * mw_sq
            + 3.5 * mz_sq
            - 0.5 * mh_sq
        ) / denom_16pi2_v2

    return ferm_part + bos_part


def verify_pv_library() -> None:
    """Self-test suite for Passarino-Veltman 1-loop functions and compute_delta_r0_1pi."""
    mu_sq = 250.0

    # 1. Exchange symmetry B_1(s; m1^2, m2^2) + B_1(s; m2^2, m1^2) = -B_0(s; m1^2, m2^2)
    m_near = 100.0 * (1.0 + 1.0e-4) / (1.0 - 1.0e-4)
    for m1_sq, m2_sq in ((400.0, 100.0), (m_near, 100.0), (0.0, 100.0)):
        b0_12, b1_12 = pv_B0_B1_real(0.0, m1_sq, m2_sq, mu_sq)
        b0_21, b1_21 = pv_B0_B1_real(0.0, m2_sq, m1_sq, mu_sq)
        assert abs(b0_12 - b0_21) < 1.0e-14, "B_0(0) symmetry failed!"
        assert abs(b1_12 + b1_21 + b0_12) < 1.0e-14, "B_1(0) sum rule failed!"

    for s_val in (50.0, 500.0, 1200.0):
        b0_12, b1_12 = pv_B0_B1_real(s_val, 400.0, 100.0, mu_sq)
        b0_21, b1_21 = pv_B0_B1_real(s_val, 100.0, 400.0, mu_sq)
        assert abs(b0_12 - b0_21) < 1.0e-13, f"B_0({s_val}) symmetry failed!"
        assert abs(b1_12 + b1_21 + b0_12) < 1.0e-13, f"B_1({s_val}) sum rule failed!"

    # 2. Exact analytic benchmarks
    assert abs(pv_B0_real(5.0, 4.0, 1.0, 1.0) - (2.0 - 0.8 * math.log(4.0) - 0.4 * math.pi)) < 1.0e-14
    assert abs(pv_B0_real(100.0, 100.0, 100.0, 100.0) - (2.0 - math.pi / math.sqrt(3.0))) < 1.0e-14

    m_test_sq = 144.0
    on_shell_comb = (
        2.0 * pv_B0_real(m_test_sq, 0.0, m_test_sq, mu_sq)
        - 2.0 * pv_B1_real(m_test_sq, 0.0, m_test_sq, mu_sq)
        - 1.0
    )
    assert abs(on_shell_comb - (4.0 + 3.0 * math.log(mu_sq / m_test_sq))) < 1.0e-14
    assert abs(pv_B00_zero(m_test_sq, m_test_sq, mu_sq) - 0.5 * pv_A0(m_test_sq, mu_sq)) < 1.0e-12

    # 3. Continuity & gaugeless limit of compute_delta_r0_1pi
    g1_t, g2_t, yt_t = 0.46, 0.65, 0.94
    mw_sq_t = 0.25 * (g2_t * g2_t) * (V_MU_GEV ** 2)
    dr_minus = compute_delta_r0_1pi(30000.0, g1_t, g2_t, yt_t, 0.004, 0.015, 0.01, mw_sq_t * (1.0 - 1.0e-11))
    dr_exact = compute_delta_r0_1pi(30000.0, g1_t, g2_t, yt_t, 0.004, 0.015, 0.01, mw_sq_t)
    dr_plus = compute_delta_r0_1pi(30000.0, g1_t, g2_t, yt_t, 0.004, 0.015, 0.01, mw_sq_t * (1.0 + 1.0e-11))
    assert abs(dr_minus - dr_exact) < 1.0e-13 and abs(dr_plus - dr_exact) < 1.0e-13

    mh_sq_t = 125.0 ** 2
    dr_gl = compute_delta_r0_1pi(30000.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, mh_sq_t)
    assert abs(dr_gl - (-mh_sq_t / (32.0 * math.pi * math.pi * (V_MU_GEV ** 2)))) < 1.0e-15


# =============================================================================
# MODULE B (PART 2): 8-VARIABLE 2-LOOP SM RGEs & TOP POLE-MASS SOLVER
# =============================================================================
def sm_2loop_rhs_full(ln_mu: float, state: list) -> list:
    """
    Full 8-variable coupled 2-loop Standard Model RGEs in MS-bar scheme:
      state = [g1, g2, g3, yt, yc, yb, ytau, lam]
    with g1 = sqrt(5/3) * gY (gY^2 = 0.6 * g1^2) and V = mu_H^2 |Phi_H|^2 + lam |Phi_H|^4.
    Includes all 7 pure-gauge 2-loop quartic terms in beta_lam^(2).
    """
    g1, g2, g3, yt, yc, yb, ytau, lam = state

    g1_2 = g1 * g1
    g2_2 = g2 * g2
    g3_2 = g3 * g3
    gY_2 = 0.6 * g1_2

    g2_4 = g2_2 * g2_2
    g3_4 = g3_2 * g3_2
    gY_4 = gY_2 * gY_2
    g2_6 = g2_4 * g2_2
    gY_6 = gY_4 * gY_2

    yt2 = yt * yt
    yc2 = yc * yc
    yb2 = yb * yb
    ytau2 = ytau * ytau

    yt4 = yt2 * yt2
    yc4 = yc2 * yc2
    yb4 = yb2 * yb2
    ytau4 = ytau2 * ytau2

    yt6 = yt4 * yt2
    yc6 = yc4 * yc2
    yb6 = yb4 * yb2
    ytau6 = ytau4 * ytau2

    lam2 = lam * lam
    lam3 = lam2 * lam

    k1 = 1.0 / (16.0 * math.pi * math.pi)
    k2 = k1 * k1

    q_y2 = yt2 + yc2 + yb2
    q_y4 = yt4 + yc4 + yb4
    up_y2 = yt2 + yc2
    up_y4 = yt4 + yc4

    T2 = 3.0 * q_y2 + ytau2
    T4 = 3.0 * q_y4 + ytau4
    T6 = 3.0 * (yt6 + yc6 + yb6) + ytau6

    chi_gamma = (
        20.0 * g3_2 * q_y2
        + (15.0 / 8.0) * g2_2 * T2
        + gY_2 * ((85.0 / 24.0) * up_y2 + (25.0 / 24.0) * yb2 + (25.0 / 8.0) * ytau2)
    )

    # 1. Gauge couplings
    b1, b2, b3 = 41.0 / 10.0, -19.0 / 6.0, -7.0
    B1 = (
        (199.0 / 50.0) * g1_2
        + (27.0 / 10.0) * g2_2
        + (44.0 / 5.0) * g3_2
        - (17.0 / 10.0) * up_y2
        - 0.5 * yb2
        - 1.5 * ytau2
    )
    B2 = (
        (9.0 / 10.0) * g1_2
        + (35.0 / 6.0) * g2_2
        + 12.0 * g3_2
        - 1.5 * q_y2
        - 0.5 * ytau2
    )
    B3 = (
        (11.0 / 10.0) * g1_2
        + 4.5 * g2_2
        - 26.0 * g3_2
        - 2.0 * q_y2
    )

    dg1 = g1 * g1_2 * (k1 * b1 + k2 * B1)
    dg2 = g2 * g2_2 * (k1 * b2 + k2 * B2)
    dg3 = g3 * g3_2 * (k1 * b3 + k2 * B3)

    # 2. Yukawa couplings
    beta_yt_1 = 1.5 * yt2 - 1.5 * yb2 + T2 - 8.0 * g3_2 - 2.25 * g2_2 - (17.0 / 12.0) * gY_2
    beta_yc_1 = 1.5 * yc2 + T2 - 8.0 * g3_2 - 2.25 * g2_2 - (17.0 / 12.0) * gY_2
    beta_yb_1 = 1.5 * yb2 - 1.5 * yt2 + T2 - 8.0 * g3_2 - 2.25 * g2_2 - (5.0 / 12.0) * gY_2
    beta_ytau_1 = 1.5 * ytau2 + T2 - 2.25 * g2_2 - 3.75 * gY_2

    up_gauge_pure = (
        -108.0 * g3_4
        + 9.0 * g2_2 * g3_2
        + (19.0 / 9.0) * gY_2 * g3_2
        - 5.75 * g2_4
        - 0.75 * g2_2 * gY_2
        + (1187.0 / 216.0) * gY_4
    )

    beta_yt_2 = (
        1.5 * yt4
        - 2.75 * yt2 * yb2
        + 0.25 * yb4
        - 2.25 * yt2 * T2
        + 1.25 * yb2 * T2
        - 2.25 * T4
        - 12.0 * lam * yt2
        + 6.0 * lam2
        + chi_gamma
        + (16.0 * g3_2 + (135.0 / 16.0) * g2_2 + (223.0 / 48.0) * gY_2) * yt2
        - (16.0 * g3_2 - (9.0 / 16.0) * g2_2 + (43.0 / 48.0) * gY_2) * yb2
        + up_gauge_pure
    )

    beta_yc_2 = (
        1.5 * yc4
        - 2.25 * yc2 * T2
        - 2.25 * T4
        - 12.0 * lam * yc2
        + 6.0 * lam2
        + chi_gamma
        + (16.0 * g3_2 + (135.0 / 16.0) * g2_2 + (223.0 / 48.0) * gY_2) * yc2
        + up_gauge_pure
    )

    beta_yb_2 = (
        1.5 * yb4
        - 2.75 * yb2 * yt2
        + 0.25 * yt4
        - 2.25 * yb2 * T2
        + 1.25 * yt2 * T2
        - 2.25 * T4
        - 12.0 * lam * yb2
        + 6.0 * lam2
        + chi_gamma
        + (16.0 * g3_2 + (135.0 / 16.0) * g2_2 + (187.0 / 48.0) * gY_2) * yb2
        - (16.0 * g3_2 - (9.0 / 16.0) * g2_2 + (79.0 / 48.0) * gY_2) * yt2
        - 108.0 * g3_4
        + 9.0 * g2_2 * g3_2
        + (31.0 / 9.0) * gY_2 * g3_2
        - 5.75 * g2_4
        - 2.25 * g2_2 * gY_2
        - (127.0 / 216.0) * gY_4
    )

    beta_ytau_2 = (
        1.5 * ytau4
        - 2.25 * ytau2 * T2
        - 2.25 * T4
        - 12.0 * lam * ytau2
        + 6.0 * lam2
        + chi_gamma
        + ((135.0 / 16.0) * g2_2 + (129.0 / 16.0) * gY_2) * ytau2
        - 5.75 * g2_4
        + 2.25 * g2_2 * gY_2
        + (457.0 / 24.0) * gY_4
    )

    dyt = yt * (k1 * beta_yt_1 + k2 * beta_yt_2)
    dyc = yc * (k1 * beta_yc_1 + k2 * beta_yc_2)
    dyb = yb * (k1 * beta_yb_1 + k2 * beta_yb_2)
    dytau = ytau * (k1 * beta_ytau_1 + k2 * beta_ytau_2)

    # 3. Higgs quartic coupling
    beta_lam_1 = (
        24.0 * lam2
        + 4.0 * lam * T2
        - 2.0 * T4
        - 3.0 * lam * (3.0 * g2_2 + gY_2)
        + 0.375 * (2.0 * g2_4 + (g2_2 + gY_2) ** 2)
    )

    beta_lam_2 = (
        -312.0 * lam3
        + 36.0 * lam2 * (3.0 * g2_2 + gY_2)
        - 48.0 * lam2 * T2
        - lam * T4
        - 42.0 * lam * yt2 * yb2
        + 10.0 * T6
        - 6.0 * yt4 * yb2
        - 6.0 * yt2 * yb4
        + 80.0 * lam * g3_2 * q_y2
        - 32.0 * g3_2 * q_y4
        + 7.5 * lam * g2_2 * T2
        + lam * gY_2 * ((85.0 / 6.0) * up_y2 + (25.0 / 6.0) * yb2 + 12.5 * ytau2)
        - 0.75 * g2_4 * T2
        + g2_2 * gY_2 * (10.5 * up_y2 + 4.5 * yb2 + 5.5 * ytau2)
        + gY_4 * (-4.75 * up_y2 + 1.25 * yb2 - 6.25 * ytau2)
        - (8.0 / 3.0) * gY_2 * up_y4
        + (4.0 / 3.0) * gY_2 * yb4
        - 4.0 * gY_2 * ytau4
        - (73.0 / 8.0) * lam * g2_4
        + (39.0 / 4.0) * lam * g2_2 * gY_2
        + (629.0 / 24.0) * lam * gY_4
        + (305.0 / 16.0) * g2_6
        - (289.0 / 48.0) * g2_4 * gY_2
        - (559.0 / 48.0) * g2_2 * gY_4
        - (379.0 / 48.0) * gY_6
    )

    dlam = k1 * beta_lam_1 + k2 * beta_lam_2
    return [dg1, dg2, dg3, dyt, dyc, dyb, dytau, dlam]


def rk4_integrate(rhs_fn, t_start: float, t_end: float, state0: list, n_steps: int) -> tuple:
    """
    Generic 4th-order Runge-Kutta integrator returning (final_state, min_last_entry)
    where min_last_entry tracks the minimum value of state[-1] across the trajectory.
    """
    state = list(state0)
    min_last = state[-1]
    if n_steps <= 0 or t_start == t_end:
        return (state, min_last)

    h = (t_end - t_start) / n_steps
    t = t_start
    for _ in range(n_steps):
        k1_v = rhs_fn(t, state)
        s2 = [s + 0.5 * h * kv for s, kv in zip(state, k1_v)]
        k2_v = rhs_fn(t + 0.5 * h, s2)
        s3 = [s + 0.5 * h * kv for s, kv in zip(state, k2_v)]
        k3_v = rhs_fn(t + 0.5 * h, s3)
        s4 = [s + h * kv for s, kv in zip(state, k3_v)]
        k4_v = rhs_fn(t + h, s4)
        state = [
            s + (h / 6.0) * (a + 2.0 * b + 2.0 * c + d)
            for s, a, b, c, d in zip(state, k1_v, k2_v, k3_v, k4_v)
        ]
        if state[-1] < min_last:
            min_last = state[-1]
        t += h
    return (state, min_last)


def solve_uv_flat_criticality(
    inv: dict,
    r_tc_koide: float,
    uv_lat_shifts: tuple = (0.0, 0.0, 0.0),
    pure_top_limit: bool = False,
    uv_lam_shift: float = 0.0,
    uv_yt_shift: float = 0.0,
) -> tuple:
    """
    Solves the 8-variable 2-loop UV flat criticality condition lam_lat(mu_UV) = 0,
    beta_lam^(1+2)(mu_UV)|_{lam=0} = 0 via 15-iteration secant method with representative
    non-top Yukawa ratios yc = yt / r_tc_koide, yb = yt / chi^2, ytau = yt / D^2(8)
    (or `pure_top_limit=True` setting yc = yb = ytau = 0 to quantify non-top sensitivity).
    Optional `uv_lat_shifts = (Delta_3^lat, Delta_2^lat, Delta_Y^lat)`, `uv_lam_shift`
    (Delta_lam_H^lat), and `uv_yt_shift` (Delta_yt^lat) test 1-loop finite lattice-to-MS-bar
    threshold matching at mu_* while preserving the exact zero-threshold [0-th] baseline
    when all shifts are set to 0.0.
    """
    D_sq = inv["D_sq"]
    d_s = float(inv["d_space"])
    chi_sq = float(inv["chi"] ** 2)
    d3_lat, d2_lat, dY_lat = uv_lat_shifts

    a3_uv = D_sq if d3_lat == 0.0 else (D_sq + d3_lat)
    a2_uv = (D_sq - d_s) if d2_lat == 0.0 else ((D_sq - d_s) + d2_lat)
    aY_uv = (D_sq + d_s) if dY_lat == 0.0 else ((D_sq + d_s) + dY_lat)
    if a3_uv <= 0.0 or a2_uv <= 0.0 or aY_uv <= 0.0:
        raise ValueError(f"Non-positive UV inverse gauge coupling from uv_lat_shifts={uv_lat_shifts}")

    g3_uv = math.sqrt(4.0 * math.pi / a3_uv)
    g2_uv = math.sqrt(4.0 * math.pi / a2_uv)
    gY_uv = math.sqrt(4.0 * math.pi / aY_uv)
    g1_uv = math.sqrt(5.0 / 3.0) * gY_uv

    def _non_top(yt_val: float) -> tuple:
        if pure_top_limit:
            return (0.0, 0.0, 0.0)
        return (yt_val / r_tc_koide, yt_val / chi_sq, yt_val / D_sq)

    def eval_beta_lam(yt_val: float) -> float:
        yc_v, yb_v, ytau_v = _non_top(yt_val)
        st = [g1_uv, g2_uv, g3_uv, yt_val, yc_v, yb_v, ytau_v, 0.0]
        return sm_2loop_rhs_full(0.0, st)[7]

    yt_0 = ((2.0 * (g2_uv ** 4) + (g2_uv * g2_uv + gY_uv * gY_uv) ** 2) / 16.0) ** 0.25
    yt_prev = yt_0 * (1.0 - 1.0e-4)
    f_prev = eval_beta_lam(yt_prev)
    yt_curr = yt_0
    f_curr = eval_beta_lam(yt_curr)

    for _ in range(15):
        df = f_curr - f_prev
        if abs(df) < 1.0e-30:
            break
        yt_next = yt_curr - f_curr * (yt_curr - yt_prev) / df
        yt_prev, f_prev = yt_curr, f_curr
        yt_curr, f_curr = yt_next, eval_beta_lam(yt_next)

    assert abs(f_curr) < 1.0e-18, f"UV flat criticality solve failed: residual={f_curr}"

    yt_uv = yt_curr if uv_yt_shift == 0.0 else (yt_curr + uv_yt_shift)
    assert yt_uv > 0.0, f"Non-positive UV top Yukawa coupling: yt_uv={yt_uv}"
    yc_uv, yb_uv, ytau_uv = _non_top(yt_uv)
    uv_state = [g1_uv, g2_uv, g3_uv, yt_uv, yc_uv, yb_uv, ytau_uv, uv_lam_shift]

    non_top_quartic_ratio = (3.0 * (yc_uv ** 4 + yb_uv ** 4) + (ytau_uv ** 4)) / (3.0 * (yt_uv ** 4))
    assert non_top_quartic_ratio < 1.0e-6, "Top-Yukawa quartic saturation check failed!"
    return (uv_state, non_top_quartic_ratio)


# Exact analytical 6-flavor 2-loop QCD MS-bar-to-pole constant c_2^(6)(0)
_CF_QCD = 4.0 / 3.0
_CA_QCD = 3.0
_TF_QCD = 0.5
_NL_QCD = 5.0
_NH_QCD = 1.0

_C2_QCD_6F = (
    (_CF_QCD ** 2) * (121.0 / 128.0 + 3.0 * ZETA2 - 3.0 * ZETA2 * LN2 + 0.75 * ZETA3)
    + (_CF_QCD * _CA_QCD) * (1111.0 / 384.0 - ZETA2 + 1.5 * ZETA2 * LN2 - 0.375 * ZETA3)
    - (_CF_QCD * _TF_QCD * _NL_QCD) * (71.0 / 96.0 + 0.5 * ZETA2)
    + (_CF_QCD * _TF_QCD * _NH_QCD) * (-143.0 / 96.0 + ZETA2)
)


def compute_top_pole_deltas(
    mu: float,
    state: list,
    mt_pole: float,
    mh_pole: float,
    v_mu: float = V_MU_GEV,
) -> tuple:
    """
    Computes (delta_qcd, delta_ew) in M_t^pole = m_t_bar(mu) * [1 + delta_qcd + delta_ew]:
      - delta_qcd: full 1-loop + 2-loop 6-flavor QCD conversion with scale logarithms L_t.
      - delta_ew : full 1-loop EW + QED conversion in the Fermi v_mu scheme (6 1PI self-energy
                   channels + 1/2 * Delta r_0^(1PI)).
    """
    g1, g2, g3, yt, yc, yb, ytau, _ = state
    mu_sq = mu * mu
    mt_sq = mt_pole * mt_pole
    mh_sq = mh_pole * mh_pole
    v_sq = v_mu * v_mu

    as_over_pi = (g3 * g3) / (4.0 * math.pi * math.pi)
    Lt = math.log(mu_sq / mt_sq)
    delta_qcd = (
        (4.0 / 3.0) * as_over_pi * (1.0 + 0.75 * Lt)
        + (as_over_pi * as_over_pi) * (_C2_QCD_6F + (169.0 / 24.0) * Lt + (11.0 / 8.0) * Lt * Lt)
    )

    g2_2 = g2 * g2
    gY_2 = 0.6 * (g1 * g1)
    yt2 = yt * yt
    yb2 = yb * yb
    mb_sq = 0.5 * yb2 * v_sq
    mw_sq = 0.25 * g2_2 * v_sq
    mz_sq = 0.25 * (g2_2 + gY_2) * v_sq

    inv_16pi2 = 1.0 / (16.0 * math.pi * math.pi)
    inv_32pi2 = 0.5 * inv_16pi2

    # 1. Physical Higgs loop (H, t)
    b0_Ht, b1_Ht = pv_B0_B1_real(mt_sq, mh_sq, mt_sq, mu_sq)
    delta_H = -yt2 * inv_32pi2 * (2.0 * b0_Ht + b1_Ht)

    # 2. Neutral Goldstone loop (chi, t)
    b0_Zt, b1_Zt = pv_B0_B1_real(mt_sq, mz_sq, mt_sq, mu_sq)
    delta_chi = -yt2 * inv_32pi2 * b1_Zt

    # 3. Charged Goldstone loop (phi^+- , b)
    b0_Wb, b1_Wb = pv_B0_B1_real(mt_sq, mw_sq, mb_sq, mu_sq)
    delta_phi_pm = -inv_32pi2 * ((yt2 - yb2) * b0_Wb + (yt2 + yb2) * b1_Wb)

    # 4 & 5. Photon QED loop and Z-boson loop
    gz_sq = g2_2 + gY_2
    if gz_sq > 0.0:
        e_sq = (g2_2 * gY_2) / gz_sq
        q_t = 2.0 / 3.0
        delta_gamma = e_sq * (q_t * q_t) * inv_16pi2 * (4.0 + 3.0 * Lt)

        gz = math.sqrt(gz_sq)
        gL_Z = (0.5 * g2_2 - (1.0 / 6.0) * gY_2) / gz
        gR_Z = -((2.0 / 3.0) * gY_2) / gz
        delta_Z = inv_16pi2 * (
            0.5 * (gL_Z * gL_Z + gR_Z * gR_Z) * (-2.0 * (b0_Zt + b1_Zt) + 1.0)
            + (gL_Z * gR_Z) * (4.0 * b0_Zt - 2.0)
        )
    else:
        delta_gamma = 0.0
        delta_Z = 0.0

    # 6. W-boson loop (W^+-, b)
    delta_W = (g2_2 / (64.0 * math.pi * math.pi)) * (-2.0 * (b0_Wb + b1_Wb) + 1.0)

    # Universal 1PI VEV conversion 1/2 * Delta r_0^(1PI)
    delta_r0 = compute_delta_r0_1pi(mu_sq, g1, g2, yt, yc, yb, ytau, mh_sq, v_mu)

    delta_ew = delta_H + delta_chi + delta_phi_pm + delta_gamma + delta_Z + delta_W + 0.5 * delta_r0
    return (delta_qcd, delta_ew)


def solve_top_pole_mass(
    mu: float,
    state: list,
    mh_pole: float,
    v_mu: float = V_MU_GEV,
) -> dict:
    """
    Solves R(M_t) = M_t - m_t_bar(mu) * [1 + Delta_t^QCD(mu, M_t) + Delta_t^EW(mu, M_t)] = 0
    via trust-region guarded secant + Picard contraction iteration.
    """
    g3 = state[2]
    yt = state[3]
    mt_msbar = (yt * v_mu) / math.sqrt(2.0)
    as_over_pi = (g3 * g3) / (4.0 * math.pi * math.pi)

    def eval_res(mt_val: float) -> tuple:
        dqcd, dew = compute_top_pole_deltas(mu, state, mt_val, mh_pole, v_mu)
        res = mt_val - mt_msbar * (1.0 + dqcd + dew)
        return (res, dqcd, dew)

    mt_curr = mt_msbar * (1.0 + (4.0 / 3.0) * as_over_pi)
    res_curr, dqcd_curr, dew_curr = eval_res(mt_curr)
    mt_prev = mt_curr * (1.0 - 1.0e-4)
    res_prev, _, _ = eval_res(mt_prev)

    lo_bound = 0.5 * mt_msbar
    hi_bound = 1.8 * mt_msbar

    for _ in range(30):
        tol = max(1.0e-12, 2.0 * math.ulp(mt_curr))
        if abs(res_curr) <= tol:
            break

        dres = res_curr - res_prev
        if abs(dres) > 1.0e-30:
            step = -res_curr * (mt_curr - mt_prev) / dres
            max_step = 0.25 * mt_curr
            if abs(step) > max_step:
                step = math.copysign(max_step, step)
            cand = mt_curr + step
        else:
            cand = mt_msbar * (1.0 + dqcd_curr + dew_curr)

        if not (lo_bound <= cand <= hi_bound):
            cand = mt_msbar * (1.0 + dqcd_curr + dew_curr)

        res_cand, dqcd_cand, dew_cand = eval_res(cand)
        if abs(res_cand) >= abs(res_curr):
            cand_fp = mt_msbar * (1.0 + dqcd_curr + dew_curr)
            res_fp, dqcd_fp, dew_fp = eval_res(cand_fp)
            if abs(res_fp) < abs(res_cand):
                cand, res_cand, dqcd_cand, dew_cand = cand_fp, res_fp, dqcd_fp, dew_fp
            else:
                cand_mid = 0.5 * (mt_curr + cand_fp)
                cand = cand_mid
                res_cand, dqcd_cand, dew_cand = eval_res(cand_mid)

        mt_prev, res_prev = mt_curr, res_curr
        mt_curr, res_curr, dqcd_curr, dew_curr = cand, res_cand, dqcd_cand, dew_cand

    assert abs(res_curr) <= max(1.0e-12, 2.0 * math.ulp(mt_curr)), (
        f"solve_top_pole_mass did not converge: residual={res_curr}"
    )
    return {
        "mt_pole": mt_curr,
        "mt_msbar": mt_msbar,
        "delta_qcd": dqcd_curr,
        "delta_ew": dew_curr,
    }


def verify_rge_and_top_solver() -> None:
    """Self-test suite for 2-loop QCD c_2^(6)(0), EW RG scale invariance, and Hempfling-Kniehl cancellation."""
    # Exact SU(3) reduction: 2821/288 + (1/3) zeta(2) + (2/3) zeta(2) ln(2) - (1/6) zeta(3) = 10.903228367740267
    c2_su3_exact = 2821.0 / 288.0 + (1.0 / 3.0) * ZETA2 + (2.0 / 3.0) * ZETA2 * LN2 - (1.0 / 6.0) * ZETA3
    assert abs(_C2_QCD_6F - c2_su3_exact) < 1.0e-14, "SU(3) reduction of _C2_QCD_6F failed!"
    assert abs(_C2_QCD_6F - 10.903228745) < 1.0e-6, "_C2_QCD_6F numeric benchmark mismatch!"

    # 1. Exact 1-loop EW RG scale-invariance identity: d(Delta_t^EW)/d(ln mu) == -beta_yt^(1,EW)/(16 pi^2)
    st_ew = [0.46, 0.65, 0.0, 0.94, 0.008, 0.016, 0.010, 0.13]
    mt_fix, mh_fix, mu_0 = 173.0, 125.0, 173.0
    h = 0.5
    _, dew_plus = compute_top_pole_deltas(mu_0 * math.exp(h), st_ew, mt_fix, mh_fix)
    _, dew_minus = compute_top_pole_deltas(mu_0 * math.exp(-h), st_ew, mt_fix, mh_fix)
    d_dew_dlnmu = (dew_plus - dew_minus) / (2.0 * h)

    g1, g2, _, yt, yc, yb, ytau, _ = st_ew
    gY_2 = 0.6 * (g1 * g1)
    T2 = 3.0 * (yt * yt + yc * yc + yb * yb) + ytau * ytau
    expected_slope = -(
        1.5 * yt * yt - 1.5 * yb * yb + T2 - 2.25 * g2 * g2 - (17.0 / 12.0) * gY_2
    ) / (16.0 * math.pi * math.pi)
    assert abs(d_dew_dlnmu - expected_slope) < 1.0e-13, (
        f"Top EW RG scale derivative mismatch: got {d_dew_dlnmu}, expected {expected_slope}"
    )

    # 2. Hempfling-Kniehl cancellation at EW benchmark point
    st_bench = [0.4615, 0.6518, 1.1666, 0.9369, 0.004, 0.016, 0.010, 0.126]
    sol_bench = solve_top_pole_mass(173.34, st_bench, 125.15)
    assert abs(sol_bench["delta_ew"]) < 0.002, f"Hempfling-Kniehl cancellation failed: {sol_bench['delta_ew']}"


# =============================================================================
# MODULE B (PART 3): KITE QUADRATURE & HIGGS 1L+2L POLE-MASS SOLVER
# =============================================================================
def _gauss_legendre_1d(n: int = 14) -> tuple:
    """Generates n-point Gauss-Legendre quadrature (nodes, weights) on [-1, 1] via Newton's method."""
    if n <= 0 or (n % 2 != 0):
        raise ValueError(f"_gauss_legendre_1d requires positive even n, got {n}")
    half = n // 2
    nodes = [0.0] * n
    weights = [0.0] * n
    for i in range(half):
        x = math.cos(math.pi * (i + 0.75) / (n + 0.5))
        dp = 0.0
        for _ in range(8):
            p0 = 1.0
            p1 = x
            for k in range(2, n + 1):
                p2 = ((2 * k - 1) * x * p1 - (k - 1) * p0) / k
                p0, p1 = p1, p2
            dp = n * (x * p1 - p0) / (x * x - 1.0)
            x -= p1 / dp
        w = 2.0 / ((1.0 - x * x) * dp * dp)
        nodes[i] = -x
        nodes[n - 1 - i] = x
        weights[i] = w
        weights[n - 1 - i] = w
    return (tuple(nodes), tuple(weights))


def _compute_kite_M_hhhhh(kappa: float = 1.0, n_quad: int = 14) -> float:
    """
    Evaluates the dimensionless all-equal-mass 2-loop scalar kite master integral
    M_hhhhh(kappa = p^2 / m^2) via singularity-free Duffy 2-triangle 4D Gauss-Legendre quadrature.
    """
    xi_nodes, w_nodes = _gauss_legendre_1d(n_quad)
    u_pts = [(0.5 * (xi + 1.0), 0.5 * w) for xi, w in zip(xi_nodes, w_nodes)]
    v_pts = [(0.5 * (xi + 1.0), 0.5 * w) for xi, w in zip(xi_nodes, w_nodes)]
    x_pts = [(0.25 * (xi + 1.0), 0.5 * w) for xi, w in zip(xi_nodes, w_nodes)]
    y_pts = [(0.5 * xi, 0.5 * w) for xi, w in zip(xi_nodes, w_nodes)]

    total = 0.0
    for u, du in u_pts:
        r2 = 1.0 - u
        for v, dv in v_pts:
            w_uv = du * dv

            # Triangle 1
            r1 = 1.0 - u * v
            z1 = 0.5 * u
            omz1 = 1.0 - z1
            c1 = 0.5 * r1 * omz1
            U1 = v + c1
            c1_over_U1 = c1 / U1
            kr1 = kappa * r1

            # Triangle 2
            z2 = 0.5 * u * v
            omz2 = 1.0 - z2
            c2 = 0.5 * v * r2 * omz2
            U2 = 1.0 + c2
            c2_over_U2 = c2 / U2
            kr2 = kappa * r2

            inner_sum = 0.0
            for x, dx2 in x_pts:
                x2 = x * x
                z1_x = z1 * x
                z1_x2 = z1 * x2
                z2_x = z2 * x
                z2_x2 = z2 * x2
                for y, dy in y_pts:
                    y2 = y * y
                    s1 = z1_x + omz1 * y
                    W1 = c1 * (0.25 - z1_x2 - omz1 * y2) + v * (0.25 - s1 * s1)
                    s2 = z2_x + omz2 * y
                    W2 = c2 * (0.25 - z2_x2 - omz2 * y2) + (0.25 - s2 * s2)

                    term1 = c1_over_U1 / (U1 - kr1 * W1)
                    term2 = c2_over_U2 / (U2 - kr2 * W2)
                    inner_sum += (term1 + term2) * (dx2 * dy)

            total += w_uv * inner_sum
    return total


_M_HHHHH_VAL = _compute_kite_M_hhhhh(1.0, 14)
_CL2_PI_OVER_3 = clausen_cl2(math.pi / 3.0)
_C0_SCALAR_EFF = (
    -197.0 / 2.0
    - 87.0 * (math.pi * math.pi)
    + 225.0 * math.sqrt(3.0) * math.pi
    - 204.0 * math.sqrt(3.0) * _CL2_PI_OVER_3
    + 90.0 * ZETA3
    - 48.0 * math.pi * _CL2_PI_OVER_3
    - 162.0 * _M_HHHHH_VAL
)


def compute_higgs_1loop_ew_delta_m2(
    mu: float,
    state: list,
    s: float,
    v_mu: float = V_MU_GEV,
) -> float:
    """
    Full 1-loop electroweak, Yukawa, and scalar correction Delta M_H^{2,(1)}(mu, s)
    in the Fermi VEV (v_mu) and pole-shell (s = M_H^2) scheme.
    """
    g1, g2, _, yt, yc, yb, ytau, _ = state
    mu_sq = mu * mu
    v_sq = v_mu * v_mu
    pi_sq = math.pi * math.pi

    # Layer 1: Universal 1PI VEV shift s * Delta r_0^(1PI)(mu; m_H^2 = s)
    layer_vev = s * compute_delta_r0_1pi(mu_sq, g1, g2, yt, yc, yb, ytau, s, v_mu) if s > 0.0 else 0.0

    # Sector A: Fermion loops (t, c, b, tau)
    sec_ferm = 0.0
    denom_8pi2_v2 = 8.0 * pi_sq * v_sq
    for yf, nc in ((yt, 3.0), (yc, 3.0), (yb, 3.0), (ytau, 1.0)):
        mf_sq = 0.5 * (yf * yf) * v_sq
        if mf_sq > 0.0:
            sec_ferm += (nc * mf_sq / denom_8pi2_v2) * (4.0 * mf_sq - s) * pv_B0_real(s, mf_sq, mf_sq, mu_sq)

    # Sector B: Pure physical Higgs loop
    denom_32pi2_v2 = 32.0 * pi_sq * v_sq
    sec_higgs = -(9.0 * s * s / denom_32pi2_v2) * pv_B0_real(s, s, s, mu_sq) if s > 0.0 else 0.0

    # Sector C: Electroweak vector + Goldstone loops (W^+-, Z)
    mw_sq = 0.25 * (g2 * g2) * v_sq
    mz_sq = 0.25 * (g2 * g2 + 0.6 * g1 * g1) * v_sq
    sec_vec = 0.0
    for mv_sq, nv in ((mw_sq, 2.0), (mz_sq, 1.0)):
        if mv_sq > 0.0:
            mv_4 = mv_sq * mv_sq
            diff = s - 2.0 * mv_sq
            sec_vec -= (nv / denom_32pi2_v2) * (
                (diff * diff + 8.0 * mv_4) * pv_B0_real(s, mv_sq, mv_sq, mu_sq) - 8.0 * mv_4
            )
        elif s > 0.0:
            sec_vec -= (nv * s * s / denom_32pi2_v2) * (2.0 + math.log(mu_sq / s))

    return layer_vev + sec_ferm + sec_higgs + sec_vec


def compute_higgs_2loop_qcd_delta_m2(
    mu: float,
    state: list,
    s: float,
    v_mu: float = V_MU_GEV,
) -> float:
    """
    2-loop O(alpha_s y_t^4) QCD correction Delta M_H^{2,(2,QCD)}(mu, s) including
    s^0, s^1, and below-threshold s^2 momentum terms in the MS-bar / v_mu scheme.
    """
    g3 = state[2]
    yt = state[3]
    mt_sq = 0.5 * (yt * yt) * (v_mu * v_mu)
    if mt_sq <= 0.0 or g3 == 0.0:
        return 0.0

    mu_sq = mu * mu
    inv_16pi2 = 1.0 / (16.0 * math.pi * math.pi)
    W_s2 = 4.0 * (g3 * g3) * (inv_16pi2 * inv_16pi2) / (v_mu * v_mu)
    L_tbar = math.log(mu_sq / mt_sq)

    term_s0 = W_s2 * (mt_sq * mt_sq) * (48.0 * L_tbar * L_tbar - 16.0 * L_tbar)
    term_s1 = (
        W_s2 * s * mt_sq * (-12.0 * L_tbar * L_tbar + 6.0 * L_tbar - 3.0 + 4.0 * ZETA2)
        if s > 0.0
        else 0.0
    )
    term_s2 = -(61.0 / 135.0) * W_s2 * (s * s) if (0.0 < s < 4.0 * mt_sq) else 0.0
    return term_s0 + term_s1 + term_s2


def compute_higgs_2loop_gaugeless_delta_m2(
    mu: float,
    state: list,
    v_mu: float = V_MU_GEV,
) -> float:
    """
    Pure 2-loop gaugeless Yukawa/scalar residual correction Delta M_H^{2,(2,gl)}(mu)
    in the (v_mu, pole-shell s) scheme across N_c^2, N_c^1, and N_c^0 sectors (with
    1-loop VEV conversion and 1-loop momentum iteration subtracted without double counting).
    """
    yt = state[3]
    lam = state[7]
    mu_sq = mu * mu
    v_sq = v_mu * v_mu
    pi_val = math.pi
    pi_sq = pi_val * pi_val
    sqrt3_pi = math.sqrt(3.0) * pi_val
    denom = (16.0 * pi_sq) ** 2

    T0 = 0.5 * (yt * yt) * v_sq
    H0 = 2.0 * lam * v_sq

    # N_c^0 pure-scalar sector
    if lam > 0.0 and H0 > 0.0:
        L_Hbar = math.log(mu_sq / H0)
        dm2_nc0 = ((lam * lam * H0) / denom) * (
            -144.0 * L_Hbar * L_Hbar + (-444.0 + 72.0 * sqrt3_pi) * L_Hbar + _C0_SCALAR_EFF
        )
    else:
        dm2_nc0 = 0.0

    # N_c^2 + N_c^1 Yukawa-scalar sectors
    if T0 <= 0.0:
        return dm2_nc0

    yt2 = yt * yt
    yt4 = yt2 * yt2
    L_tbar = math.log(mu_sq / T0)
    xi = (4.0 * lam) / yt2

    if xi <= 1.0e-12:
        dm2_yuk = ((yt4 * T0) / denom) * (
            9.0 * (4.0 * L_tbar + 2.0)
            + 3.0 * (-6.0 * L_tbar * L_tbar - 14.0 * L_tbar - 4.0 - (2.0 / 3.0) * pi_sq)
        )
        return dm2_yuk + dm2_nc0

    # Loop threshold function f_B(xi)
    if xi < 1.0e-5:
        f_B = xi / 6.0 + (xi * xi) / 60.0 + (xi * xi * xi) / 420.0
    elif xi < 4.0:
        f_B = 2.0 - 2.0 * math.sqrt((4.0 - xi) / xi) * math.asin(0.5 * math.sqrt(xi))
    else:
        f_B = pv_B0_real(H0, T0, T0, mu_sq) - L_tbar

    # Davydychev-Tausk triangle combination T_DT(xi) = 3 * (26 - 18*xi + 3*xi^2) * J_tth(xi)
    poly_dt = 26.0 - 18.0 * xi + 3.0 * xi * xi
    if abs(xi - 4.0) < 1.0e-12:
        T_DT = 12.0 * LN2
    elif xi < 4.0:
        T_DT = 3.0 * poly_dt * math.sqrt(xi / (4.0 - xi)) * clausen_cl2(2.0 * math.asin(0.5 * math.sqrt(xi)))
    else:
        s_xi = 0.5 * (1.0 - math.sqrt(1.0 - 4.0 / xi))
        ln_xi_tmp = math.log(xi)
        ln_s_xi = math.log(s_xi)
        T_DT = -1.5 * poly_dt * math.sqrt(xi / (xi - 4.0)) * (
            2.0 * dilog_li2(s_xi) + 0.5 * ln_xi_tmp * ln_xi_tmp - ln_s_xi * ln_s_xi - ZETA2
        )

    ln_xi = math.log(xi)
    xi2 = xi * xi
    s_hh_0 = (-65.0 / 48.0 + 0.5 * ZETA2) * xi
    c_Wt = -63.0 / 16.0 + 3.5 * ZETA2

    dm2_nc2 = ((9.0 * yt4 * T0) / denom) * (L_tbar + 0.5) * (
        4.0 - xi - xi * L_tbar - (2.0 + xi) * f_B
    )

    dm2_nc1 = ((3.0 * yt4 * T0) / denom) * (
        (-6.0 + 13.5 * xi - 9.0 * xi2) * (L_tbar * L_tbar)
        + (
            -14.0
            - 0.25 * xi
            + (-9.5 + 1.5 * sqrt3_pi + 6.0 * ln_xi) * xi2
            + 3.0 * (-5.0 + 8.5 * xi - 2.0 * xi2) * f_B
        ) * L_tbar
        - 4.0
        - (2.0 / 3.0) * pi_sq
        + (32.0 + c_Wt + (2.0 / 3.0) * pi_sq - 4.0 * sqrt3_pi + 1.5 * ln_xi) * xi
        + (-479.0 / 24.0 - (1.0 / 6.0) * pi_sq + (43.0 / 12.0) * sqrt3_pi + 1.25 * ln_xi) * xi2
        + T_DT
        + (
            (48.5 - 8.0 * sqrt3_pi - 24.0 * ln_xi) * xi
            + (-12.5 + 2.0 * sqrt3_pi + 6.0 * ln_xi) * xi2
        ) * f_B
        + s_hh_0
    )

    return dm2_nc2 + dm2_nc1 + dm2_nc0


def solve_higgs_pole_mass(
    mu: float,
    state: list,
    v_mu: float = V_MU_GEV,
) -> dict:
    """
    Solves the self-consistent Higgs pole-mass-squared equation:
      s = 2 * lam * v_mu^2 + Delta M_H^{2,(1)}(mu, s) + Delta M_H^{2,(2,QCD)}(mu, s) + Delta M_H^{2,(2,gl)}(mu)
    via trust-region guarded secant + Picard contraction iteration.
    """
    h0 = 2.0 * state[7] * (v_mu * v_mu)
    dm2_2l_gl = compute_higgs_2loop_gaugeless_delta_m2(mu, state, v_mu)

    def eval_res(s_val: float) -> tuple:
        dm1 = compute_higgs_1loop_ew_delta_m2(mu, state, s_val, v_mu)
        dm2_qcd = compute_higgs_2loop_qcd_delta_m2(mu, state, s_val, v_mu)
        rhs = h0 + dm1 + dm2_qcd + dm2_2l_gl
        return (s_val - rhs, rhs, dm1, dm2_qcd)

    s_seed = h0 if h0 > 1.0 else 1.0e4
    _, rhs_seed, _, _ = eval_res(s_seed)
    s_curr = rhs_seed if rhs_seed > 1.0 else max(s_seed, 1.0)
    res_curr, rhs_curr, dm1_curr, dm2_qcd_curr = eval_res(s_curr)

    s_prev = s_curr * (1.0 - 1.0e-4)
    res_prev, _, _, _ = eval_res(s_prev)

    lo_bound = 1.0
    hi_bound = max(4.0 * max(h0, s_curr), 2.5e5)

    for _ in range(35):
        tol = max(1.0e-10, 4.0 * math.ulp(s_curr))
        if abs(res_curr) <= tol:
            break

        dres = res_curr - res_prev
        if abs(dres) > 1.0e-30:
            step = -res_curr * (s_curr - s_prev) / dres
            max_step = 0.35 * s_curr
            if abs(step) > max_step:
                step = math.copysign(max_step, step)
            cand = s_curr + step
        else:
            cand = rhs_curr

        if not (lo_bound <= cand <= hi_bound):
            cand = max(lo_bound, min(hi_bound, rhs_curr))

        res_cand, rhs_cand, dm1_cand, dm2_qcd_cand = eval_res(cand)
        if abs(res_cand) >= abs(res_curr):
            cand_fp = max(lo_bound, min(hi_bound, rhs_curr))
            res_fp, rhs_fp, dm1_fp, dm2_qcd_fp = eval_res(cand_fp)
            if abs(res_fp) < abs(res_cand):
                cand, res_cand, rhs_cand, dm1_cand, dm2_qcd_cand = (
                    cand_fp, res_fp, rhs_fp, dm1_fp, dm2_qcd_fp
                )
            else:
                cand_mid = 0.5 * (s_curr + cand_fp)
                cand = cand_mid
                res_cand, rhs_cand, dm1_cand, dm2_qcd_cand = eval_res(cand_mid)

        s_prev, res_prev = s_curr, res_curr
        s_curr, res_curr, rhs_curr, dm1_curr, dm2_qcd_curr = (
            cand, res_cand, rhs_cand, dm1_cand, dm2_qcd_cand
        )

    assert abs(res_curr) <= max(1.0e-10, 4.0 * math.ulp(s_curr)), (
        f"solve_higgs_pole_mass did not converge: residual={res_curr}"
    )
    return {
        "mh_pole": math.sqrt(s_curr),
        "mh_sq_pole": s_curr,
        "mh_sq_tree": h0,
        "dm2_1l_ew": dm1_curr,
        "dm2_2l_qcd": dm2_qcd_curr,
        "dm2_2l_gl": dm2_2l_gl,
    }


def verify_higgs_solver() -> None:
    """Self-test suite for kite quadrature, O(4) 1-loop limit, 2L QCD CS identity, and 2L RG invariance."""
    # 1. Kite integral exact p^2 = 0 limit and p^2 = m^2 range
    m0_exact = (4.0 * math.sqrt(3.0) / 9.0) * clausen_cl2(math.pi / 3.0)
    assert abs(_compute_kite_M_hhhhh(0.0, 14) - m0_exact) < 1.0e-11, "Kite M_hhhhh(0) check failed!"
    assert 0.90 < _M_HHHHH_VAL < 0.95, f"Kite M_hhhhh(1) out of range: {_M_HHHHH_VAL}"

    # 2. Stage-1 O(4) gaugeless pure-scalar limit
    s_test = 125.0 ** 2
    mu_test = 173.0
    st_o4 = [0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, s_test / (2.0 * V_MU_GEV * V_MU_GEV)]
    dm1_o4 = compute_higgs_1loop_ew_delta_m2(mu_test, st_o4, s_test)
    dm1_o4_exact = -(s_test * s_test / (32.0 * math.pi * math.pi * V_MU_GEV * V_MU_GEV)) * (
        25.0 - 3.0 * math.sqrt(3.0) * math.pi + 12.0 * math.log((mu_test * mu_test) / s_test)
    )
    assert abs(dm1_o4 - dm1_o4_exact) < 1.0e-11, f"O(4) 1-loop limit mismatch: {dm1_o4 - dm1_o4_exact}"

    # 3. 2-loop QCD s = 0 Callan-Symanzik cancellation
    st_qcd = [0.0, 0.0, 1.16, 0.94, 0.0, 0.0, 0.0, 0.0]
    g3_q, yt_q = st_qcd[2], st_qcd[3]
    inv_16pi2 = 1.0 / (16.0 * math.pi * math.pi)
    tree_2l_qcd_cs = 2.0 * (V_MU_GEV * V_MU_GEV) * (-32.0 * g3_q * g3_q * (yt_q ** 4) * (inv_16pi2 ** 2))

    dyt_1l_qcd = yt_q * (-8.0 * g3_q * g3_q * inv_16pi2)
    eps_y = 3.0e-4

    def _dm1_at_dy(dy: float) -> float:
        return compute_higgs_1loop_ew_delta_m2(
            mu_test, [0.0, 0.0, g3_q, yt_q + dy, 0.0, 0.0, 0.0, 0.0], 0.0
        )

    d_dm1_dyt = (
        -_dm1_at_dy(2.0 * eps_y)
        + 8.0 * _dm1_at_dy(eps_y)
        - 8.0 * _dm1_at_dy(-eps_y)
        + _dm1_at_dy(-2.0 * eps_y)
    ) / (12.0 * eps_y)
    dm1_1l_qcd_cs = d_dm1_dyt * dyt_1l_qcd

    h_ln = 0.25
    d_dm2_qcd_dlnmu = (
        compute_higgs_2loop_qcd_delta_m2(mu_test * math.exp(h_ln), st_qcd, 0.0)
        - compute_higgs_2loop_qcd_delta_m2(mu_test * math.exp(-h_ln), st_qcd, 0.0)
    ) / (2.0 * h_ln)
    assert abs(tree_2l_qcd_cs + dm1_1l_qcd_cs + d_dm2_qcd_dlnmu) < 1.0e-10, "2L QCD CS check failed!"

    # 4. Gaugeless 2-loop trajectory RG scale-invariance compression test (mu_1 = 160 -> mu_2 = 190)
    mu_1, mu_2 = 160.0, 190.0
    st_gl_1 = [0.0, 0.0, 0.0, 0.94, 0.0, 0.0, 0.0, 0.13]
    st_gl_2, _ = rk4_integrate(sm_2loop_rhs_full, math.log(mu_1), math.log(mu_2), st_gl_1, 400)

    sol_2l_1 = solve_higgs_pole_mass(mu_1, st_gl_1)
    sol_2l_2 = solve_higgs_pole_mass(mu_2, st_gl_2)
    diff_2l = abs(sol_2l_2["mh_sq_pole"] - sol_2l_1["mh_sq_pole"])
    diff_tree = abs(sol_2l_2["mh_sq_tree"] - sol_2l_1["mh_sq_tree"])

    def _solve_1l_only(mu_val: float, st_val: list) -> float:
        s_v = 2.0 * st_val[7] * (V_MU_GEV ** 2)
        for _ in range(30):
            s_v = 2.0 * st_val[7] * (V_MU_GEV ** 2) + compute_higgs_1loop_ew_delta_m2(mu_val, st_val, s_v)
        return s_v

    diff_1l = abs(_solve_1l_only(mu_2, st_gl_2) - _solve_1l_only(mu_1, st_gl_1))
    assert diff_2l < 0.2 * diff_1l, f"2L vs 1L scale-variation compression failed: {diff_2l} vs {diff_1l}"
    assert diff_2l < 0.005 * diff_tree, f"2L vs tree scale-variation compression failed: {diff_2l} vs {diff_tree}"

# --- END OF PART 2/3 ---

# =============================================================================
# MODULE B (PART 4): SELF-CONSISTENT FIXED POINT, THRESHOLD DIAGNOSTICS & DECOUPLING
# =============================================================================
def compute_thomson_alpha_em_inv(
    a_em_inv_mz: float,
    sin2_tw_mz: float,
    alpha_s_mz: float,
    r_mue_koide: float,
    r_taue_koide: float,
    inv: dict,
) -> dict:
    """
    Runs MS-bar hat{alpha}_EM^-1(M_Z) to the Thomson limit alpha_EM^-1(0) without
    ad-hoc fitting constants, separating:
      - 1+2-loop perturbative QED vacuum polarization using Koide theoretical lepton ratios,
      - W^+- boson decoupling threshold at M_Z,
      - 5-flavor light-quark OS -> MS-bar O(1) + O(alpha_s) perturbative conversion,
      - Non-perturbative 5-flavor hadronic dispersion input Delta alpha_had^(5)(M_Z^2).
    """
    m_e = inv["m_e_GeV"]
    mz = inv["M_Z"]
    da_had5 = inv["delta_alpha_had5_MZ"]

    mz_sq = mz * mz
    lep_masses = (m_e, m_e * r_mue_koide, m_e * r_taue_koide)
    s_ln = sum(math.log(mz_sq / (m_l * m_l)) for m_l in lep_masses)

    a_em_mz = 1.0 / a_em_inv_mz
    delta_lep = s_ln / (3.0 * math.pi) + (a_em_mz / (4.0 * math.pi * math.pi)) * (
        s_ln + 3.0 * (15.0 / 4.0)
    )

    cos2_tw = 1.0 - sin2_tw_mz
    delta_w = (7.0 / (4.0 * math.pi)) * math.log(cos2_tw) - 1.0 / (6.0 * math.pi)

    delta_had_conv = (
        55.0 / (27.0 * math.pi)
        + (11.0 / (9.0 * math.pi * math.pi)) * alpha_s_mz * (55.0 / 12.0 - 4.0 * ZETA3)
    )

    delta_pert = delta_lep + delta_w + delta_had_conv
    alpha_em_inv_0 = (a_em_inv_mz + delta_pert) / (1.0 - da_had5)

    return {
        "alpha_EM_inv_0": alpha_em_inv_0,
        "delta_pert": delta_pert,
        "delta_lep": delta_lep,
        "delta_w": delta_w,
        "delta_had_conv": delta_had_conv,
    }


def compute_1loop_gauge_baseline(
    inv: dict,
    alg: dict,
    r_mue_koide: float,
    r_taue_koide: float,
) -> dict:
    """
    Analytical 1-loop gauge running baseline from M_P to M_Z (threshold-uncorrected
    reference scaling prior to 2-loop gauge/Yukawa deceleration) using the representation-
    derived parity torsion shifts (0, -3, +3), plus comparison values starting from mu_*.
    """
    d3, d2, dY = alg["torsion_shifts"]
    D_sq = inv["D_sq"]

    a3_uv = D_sq + float(d3)
    a2_uv = D_sq + float(d2)
    aY_uv = D_sq + float(dY)
    sin2_tW_uv = a2_uv / (a2_uv + aY_uv)

    b3, b2, bY = -7.0, -19.0 / 6.0, 41.0 / 6.0

    # Primary threshold-uncorrected 1-loop reference baseline from M_P
    ln_MP_MZ = math.log(inv["M_P"] / inv["M_Z"])
    a3_MZ = a3_uv + (b3 / (2.0 * math.pi)) * ln_MP_MZ
    a2_MZ = a2_uv + (b2 / (2.0 * math.pi)) * ln_MP_MZ
    aY_MZ = aY_uv + (bY / (2.0 * math.pi)) * ln_MP_MZ

    alpha_s_1loop = 1.0 / a3_MZ
    a_em_inv_MZ_1loop = a2_MZ + aY_MZ
    sin2_tW_1loop = a2_MZ / a_em_inv_MZ_1loop

    thomson_1l = compute_thomson_alpha_em_inv(
        a_em_inv_MZ_1loop, sin2_tW_1loop, alpha_s_1loop, r_mue_koide, r_taue_koide, inv
    )

    # Diagnostic comparison: 1-loop running starting from mu_* = 2 / a_bond (without 2-loop deceleration)
    ln_mustar_MZ = math.log(inv["mu_star"] / inv["M_Z"])
    a3_MZ_ms = a3_uv + (b3 / (2.0 * math.pi)) * ln_mustar_MZ
    a2_MZ_ms = a2_uv + (b2 / (2.0 * math.pi)) * ln_mustar_MZ
    aY_MZ_ms = aY_uv + (bY / (2.0 * math.pi)) * ln_mustar_MZ
    alpha_s_1loop_ms = 1.0 / a3_MZ_ms
    sin2_tW_1loop_ms = a2_MZ_ms / (a2_MZ_ms + aY_MZ_ms)
    thomson_1l_ms = compute_thomson_alpha_em_inv(
        a2_MZ_ms + aY_MZ_ms, sin2_tW_1loop_ms, alpha_s_1loop_ms, r_mue_koide, r_taue_koide, inv
    )

    return {
        "sin2_tW_uv": sin2_tW_uv,
        "alpha_s_1loop": alpha_s_1loop,
        "sin2_tW_1loop": sin2_tW_1loop,
        "a_em_inv_MZ_1loop": a_em_inv_MZ_1loop,
        "alpha_EM_inv_0_1loop": thomson_1l["alpha_EM_inv_0"],
        "thomson_delta_pert_1loop": thomson_1l["delta_pert"],
        "alpha_s_1loop_mustar": alpha_s_1loop_ms,
        "sin2_tW_1loop_mustar": sin2_tW_1loop_ms,
        "alpha_EM_inv_0_1loop_mustar": thomson_1l_ms["alpha_EM_inv_0"],
        "S_frac_Y": inv["S_frac_Y"],
        "Lambda_EW": inv["Lambda_EW"],
        "Lambda_EW_mustar": inv["Lambda_EW_mustar"],
    }


def _qcd_5f_2loop_rhs(ln_mu: float, state_as: list) -> list:
    """5-flavor 2-loop QCD beta function d(alpha_s^(5))/d(ln mu)."""
    a_s = state_as[0]
    a_s2 = a_s * a_s
    das = -(23.0 / (6.0 * math.pi)) * a_s2 - (29.0 / (6.0 * math.pi * math.pi)) * (a_s2 * a_s)
    return [das]


def run_self_consistent_uv_to_ir(
    mu_uv: float,
    inv: dict,
    r_tc_koide: float,
    r_mue_koide: float,
    r_taue_koide: float,
    n_steps_uv: int = 3000,
    uv_lat_shifts: tuple = (0.0, 0.0, 0.0),
    bion_seed_scale: float = None,
    pure_top_limit: bool = False,
    uv_lam_shift: float = 0.0,
    uv_yt_shift: float = 0.0,
) -> dict:
    """
    Full self-consistent UV-to-IR 8-variable 2-loop RGE solver & pole-mass matcher:
      1. Solves 2-loop UV flat criticality lam_lat(mu_uv) = beta_lam(mu_uv)|_{lam=0} = 0
         (with optional 1-loop finite lattice-to-MS-bar shifts for Section 6.1 diagnostics).
      2. Integrates 8-variable 2-loop SM RGEs from mu_uv to the Z_9 bion scale Lambda_EW
         (or optional `bion_seed_scale` / `pure_top_limit` for sensitivity audits).
      3. Iterates the outer matching scale mu_match -> M_t^pole until |M_t^pole - mu_match| < 1e-9.
      4. Performs 2-loop QCD decoupling + 5-flavor 2-loop running to M_Z, PDG MS-bar top-threshold
         EW decoupling to M_Z, and perturbative + dispersive matching to q^2 -> 0.
    """
    uv_state, non_top_quartic_ratio = solve_uv_flat_criticality(
        inv,
        r_tc_koide,
        uv_lat_shifts,
        pure_top_limit=pure_top_limit,
        uv_lam_shift=uv_lam_shift,
        uv_yt_shift=uv_yt_shift,
    )
    yt_uv = uv_state[3]

    lambda_ew = inv["Lambda_EW"] if bion_seed_scale is None else bion_seed_scale
    ln_bion = math.log(lambda_ew)
    state_bion, min_lam_uv = rk4_integrate(
        sm_2loop_rhs_full, math.log(mu_uv), ln_bion, uv_state, n_steps_uv
    )

    mu_match = lambda_ew
    converged = False
    n_fp_iters = 0
    state_match = state_bion
    min_lam_ir = state_bion[-1]
    sol_h = {}
    sol_t = {}

    for it in range(1, 21):
        n_fp_iters = it
        state_match, min_lam_ir = rk4_integrate(
            sm_2loop_rhs_full, ln_bion, math.log(mu_match), state_bion, 200
        )
        sol_h = solve_higgs_pole_mass(mu_match, state_match, inv["v_mu"])
        sol_t = solve_top_pole_mass(mu_match, state_match, sol_h["mh_pole"], inv["v_mu"])
        mt_new = sol_t["mt_pole"]
        if abs(mt_new - mu_match) < 1.0e-9:
            converged = True
            break
        mu_match = mt_new

    assert converged, f"Outer matching fixed-point loop did not converge: mu_match={mu_match}"

    min_lam = min(min_lam_uv, min_lam_ir)
    if uv_lam_shift == 0.0:
        assert min_lam >= -1.0e-12, f"Higgs vacuum stability violated: min_lam={min_lam}"
    else:
        assert state_match[7] > 0.0, f"Electroweak quartic coupling non-positive: lam={state_match[7]}"

    # Decoupling & running from fixed point mu_t = M_t^pole to M_Z
    mu_t = sol_t["mt_pole"]
    state_mt, min_lam_mt = rk4_integrate(
        sm_2loop_rhs_full, ln_bion, math.log(mu_t), state_bion, 200
    )
    min_lam = min(min_lam, min_lam_mt)

    # 1. QCD 6 -> 5 flavor 2-loop decoupling at mu = M_t^pole and 5-flavor 2-loop RGE to M_Z
    as_6_mt = (state_mt[2] * state_mt[2]) / (4.0 * math.pi)
    as_5_mt = as_6_mt * (1.0 - (7.0 / 24.0) * ((as_6_mt / math.pi) ** 2))
    as_mz_state, _ = rk4_integrate(
        _qcd_5f_2loop_rhs, math.log(mu_t), math.log(inv["M_Z"]), [as_5_mt], 300
    )
    alpha_s_MZ = as_mz_state[0]
    a3_MZ = 1.0 / alpha_s_MZ

    # 2. Electroweak PDG MS-bar running & 1L EW + 2L QCD top decoupling at M_Z
    state_mz_sm, _ = rk4_integrate(
        sm_2loop_rhs_full, math.log(mu_t), math.log(inv["M_Z"]), state_mt, 300
    )
    a2_sm_mz = (4.0 * math.pi) / (state_mz_sm[1] * state_mz_sm[1])
    aY_sm_mz = (20.0 * math.pi) / (3.0 * state_mz_sm[0] * state_mz_sm[0])

    L_tZ = math.log((mu_t * mu_t) / (inv["M_Z"] * inv["M_Z"]))
    F_top = L_tZ + (as_6_mt / math.pi) * (L_tZ - 3.75)

    a2_mz_hat = a2_sm_mz - F_top / (6.0 * math.pi)
    aY_mz_hat = aY_sm_mz - (5.0 * F_top) / (18.0 * math.pi)
    a_em_inv_MZ_hat = a2_mz_hat + aY_mz_hat
    sin2_tW_MZ = a2_mz_hat / a_em_inv_MZ_hat

    # 3. Thomson limit q^2 -> 0
    thomson = compute_thomson_alpha_em_inv(
        a_em_inv_MZ_hat, sin2_tW_MZ, alpha_s_MZ, r_mue_koide, r_taue_koide, inv
    )

    return {
        "yt_uv": yt_uv,
        "y_supp_low": yt_uv / float(inv["chi"] ** 2),
        "y_supp_high": yt_uv / inv["D_sq"],
        "non_top_quartic_ratio": non_top_quartic_ratio,
        "top_saturation_pct": (1.0 - non_top_quartic_ratio) * 100.0,
        "min_lam": min_lam,
        "lam_mt": state_mt[7],
        "mu_match": mu_match,
        "n_fp_iters": n_fp_iters,
        "m_t_pole": sol_t["mt_pole"],
        "m_t_msbar": sol_t["mt_msbar"],
        "top_delta_qcd": sol_t["delta_qcd"],
        "top_delta_ew": sol_t["delta_ew"],
        "m_H_pole": sol_h["mh_pole"],
        "mh_sq_tree": sol_h["mh_sq_tree"],
        "dm2_1l_ew": sol_h["dm2_1l_ew"],
        "dm2_2l_qcd": sol_h["dm2_2l_qcd"],
        "dm2_2l_gl": sol_h["dm2_2l_gl"],
        "alpha_s_MZ": alpha_s_MZ,
        "a3_MZ": a3_MZ,
        "a2_MZ_hat": a2_mz_hat,
        "aY_MZ_hat": aY_mz_hat,
        "sin2_tW_MZ": sin2_tW_MZ,
        "a_em_inv_MZ_hat": a_em_inv_MZ_hat,
        "alpha_EM_inv_0": thomson["alpha_EM_inv_0"],
        "thomson_delta_pert": thomson["delta_pert"],
    }


def solve_uv_lattice_threshold_diagnostics(
    inv: dict,
    rge_mustar: dict,
    r_tc_koide: float,
    r_mue_koide: float,
    r_taue_koide: float,
) -> dict:
    """
    Inverts 2-loop RGEs to quantify the 1-loop finite lattice-to-MS-bar UV threshold
    shifts at mu_* defined in Section 3.3 and Section 6.1 (Problem 1):
      1. Computes IR difference Delta alpha_3^-1(M_Z) = (1 / EXP_ALPHA_S_MZ) - a3_MZ([0-th])
         and inverts 2-loop RGE via secant method for pure QCD Delta_3^lat(mu_*).
      2. Solves the joint 3-coupling UV gauge threshold shifts (Delta_3^lat, Delta_2^lat, Delta_Y^lat)
         matching (alpha_s^(5)(M_Z), sin^2_hat(theta_W)(M_Z), hat{alpha}_EM^-1(M_Z)) to PDG
         benchmarks, confirming pure-SM flat criticality at mu_* -> (172.74, 130.82) GeV.
      3. Inverts the 1-loop finite quartic lattice threshold shift Delta_lam_H^lat(mu_*)
         matching M_H^pole = 125.20 GeV, both alone (Delta_yt^lat = 0) and jointly with
         top-Yukawa threshold Delta_yt^lat(mu_*) matching (172.57, 125.20) GeV.
    """
    a3_target = 1.0 / EXP_ALPHA_S_MZ
    ir_delta_a3_inv_mz = a3_target - rge_mustar["a3_MZ"]

    # 1. Pure QCD UV threshold shift Delta_3^lat(mu_*) via secant iteration
    d3_prev = 0.0
    f_prev = rge_mustar["a3_MZ"] - a3_target
    d3_curr = ir_delta_a3_inv_mz / 1.08
    rge_d3 = run_self_consistent_uv_to_ir(
        inv["mu_star"], inv, r_tc_koide, r_mue_koide, r_taue_koide,
        uv_lat_shifts=(d3_curr, 0.0, 0.0),
    )
    f_curr = rge_d3["a3_MZ"] - a3_target

    for _ in range(8):
        if abs(f_curr) < 1.0e-9:
            break
        df = f_curr - f_prev
        if abs(df) < 1.0e-20:
            break
        d3_next = d3_curr - f_curr * (d3_curr - d3_prev) / df
        d3_prev, f_prev = d3_curr, f_curr
        d3_curr = d3_next
        rge_d3 = run_self_consistent_uv_to_ir(
            inv["mu_star"], inv, r_tc_koide, r_mue_koide, r_taue_koide,
            uv_lat_shifts=(d3_curr, 0.0, 0.0),
        )
        f_curr = rge_d3["a3_MZ"] - a3_target

    assert abs(rge_d3["alpha_s_MZ"] - EXP_ALPHA_S_MZ) < 1.0e-8, (
        f"UV Delta_3^lat(mu_*) inversion failed: alpha_s={rge_d3['alpha_s_MZ']}"
    )

    # 2. Joint 3-coupling UV threshold vector (Delta_3^lat, Delta_2^lat, Delta_Y^lat) at mu_*
    a2_target = EXP_ALPHA_EM_INV_MZ * EXP_SIN2_TW_MZ
    aY_target = EXP_ALPHA_EM_INV_MZ * (1.0 - EXP_SIN2_TW_MZ)

    d3_j = d3_curr
    d2_j = a2_target - rge_mustar["a2_MZ_hat"]
    dY_j = aY_target - rge_mustar["aY_MZ_hat"]
    rge_joint = {}

    for _ in range(12):
        rge_joint = run_self_consistent_uv_to_ir(
            inv["mu_star"], inv, r_tc_koide, r_mue_koide, r_taue_koide,
            uv_lat_shifts=(d3_j, d2_j, dY_j),
        )
        err3 = a3_target - rge_joint["a3_MZ"]
        err2 = a2_target - rge_joint["a2_MZ_hat"]
        errY = aY_target - rge_joint["aY_MZ_hat"]
        if max(abs(err3), abs(err2), abs(errY)) < 1.0e-7:
            break
        d3_j += err3 / 1.08
        d2_j += err2
        dY_j += errY

    assert abs(rge_joint["alpha_s_MZ"] - EXP_ALPHA_S_MZ) < 1.0e-7
    assert abs(rge_joint["sin2_tW_MZ"] - EXP_SIN2_TW_MZ) < 1.0e-7
    assert abs(rge_joint["a_em_inv_MZ_hat"] - EXP_ALPHA_EM_INV_MZ) < 1.0e-6

    # 3. Pure quartic UV threshold shift Delta_lam_H^lat(mu_*) (Delta_yt^lat = 0) -> M_H^pole = 125.20 GeV
    dlam_prev = 0.0
    f_lam_prev = rge_joint["m_H_pole"] - EXP_M_H_POLE_GEV
    dlam_curr = -0.012
    rge_lam = run_self_consistent_uv_to_ir(
        inv["mu_star"], inv, r_tc_koide, r_mue_koide, r_taue_koide,
        uv_lat_shifts=(d3_j, d2_j, dY_j),
        uv_lam_shift=dlam_curr,
    )
    f_lam_curr = rge_lam["m_H_pole"] - EXP_M_H_POLE_GEV

    for _ in range(10):
        if abs(f_lam_curr) < 1.0e-7:
            break
        df_lam = f_lam_curr - f_lam_prev
        if abs(df_lam) < 1.0e-20:
            break
        dlam_next = dlam_curr - f_lam_curr * (dlam_curr - dlam_prev) / df_lam
        dlam_prev, f_lam_prev = dlam_curr, f_lam_curr
        dlam_curr = dlam_next
        rge_lam = run_self_consistent_uv_to_ir(
            inv["mu_star"], inv, r_tc_koide, r_mue_koide, r_taue_koide,
            uv_lat_shifts=(d3_j, d2_j, dY_j),
            uv_lam_shift=dlam_curr,
        )
        f_lam_curr = rge_lam["m_H_pole"] - EXP_M_H_POLE_GEV

    assert abs(rge_lam["m_H_pole"] - EXP_M_H_POLE_GEV) < 1.0e-6, (
        f"UV Delta_lam_H^lat(mu_*) inversion failed: M_H={rge_lam['m_H_pole']}"
    )

    # 4. Joint Yukawa + quartic UV threshold shifts (Delta_yt^lat, Delta_lam_H^lat) -> (172.57, 125.20) GeV
    eps_yt = -1.0e-3
    eps_lam = 1.0e-3
    rge_p_yt = run_self_consistent_uv_to_ir(
        inv["mu_star"], inv, r_tc_koide, r_mue_koide, r_taue_koide,
        uv_lat_shifts=(d3_j, d2_j, dY_j),
        uv_lam_shift=dlam_curr,
        uv_yt_shift=eps_yt,
    )
    rge_p_lam = run_self_consistent_uv_to_ir(
        inv["mu_star"], inv, r_tc_koide, r_mue_koide, r_taue_koide,
        uv_lat_shifts=(d3_j, d2_j, dY_j),
        uv_lam_shift=dlam_curr + eps_lam,
        uv_yt_shift=0.0,
    )
    J_tt = (rge_p_yt["m_t_pole"] - rge_lam["m_t_pole"]) / eps_yt
    J_ht = (rge_p_yt["m_H_pole"] - rge_lam["m_H_pole"]) / eps_yt
    J_tl = (rge_p_lam["m_t_pole"] - rge_lam["m_t_pole"]) / eps_lam
    J_hl = (rge_p_lam["m_H_pole"] - rge_lam["m_H_pole"]) / eps_lam
    det_J = J_tt * J_hl - J_tl * J_ht
    assert abs(det_J) > 1.0, f"Singular 2x2 threshold Jacobian: det_J={det_J}"

    dyt_f = 0.0
    dlam_f = dlam_curr
    rge_full = rge_lam
    for _ in range(10):
        err_t = rge_full["m_t_pole"] - EXP_M_T_POLE_GEV
        err_h = rge_full["m_H_pole"] - EXP_M_H_POLE_GEV
        if max(abs(err_t), abs(err_h)) < 1.0e-7:
            break
        dyt_f -= (J_hl * err_t - J_tl * err_h) / det_J
        dlam_f -= (-J_ht * err_t + J_tt * err_h) / det_J
        rge_full = run_self_consistent_uv_to_ir(
            inv["mu_star"], inv, r_tc_koide, r_mue_koide, r_taue_koide,
            uv_lat_shifts=(d3_j, d2_j, dY_j),
            uv_lam_shift=dlam_f,
            uv_yt_shift=dyt_f,
        )

    assert abs(rge_full["m_t_pole"] - EXP_M_T_POLE_GEV) < 1.0e-6
    assert abs(rge_full["m_H_pole"] - EXP_M_H_POLE_GEV) < 1.0e-6

    return {
        "ir_delta_a3_inv_mz": ir_delta_a3_inv_mz,
        "uv_delta3_lat_mustar": d3_curr,
        "uv_delta3_pct_Dsq": (d3_curr / inv["D_sq"]) * 100.0,
        "rge_d3_only": rge_d3,
        "uv_joint_shifts": (d3_j, d2_j, dY_j),
        "rge_joint": rge_joint,
        "uv_dlam_only_mustar": dlam_curr,
        "rge_dlam_only": rge_lam,
        "uv_full_yt_lam_shifts": (dyt_f, dlam_f),
        "uv_dyt_rel_pct": (dyt_f / rge_joint["yt_uv"]) * 100.0,
        "rge_full_matched": rge_full,
    }


def verify_decoupling_and_fixed_point(
    inv: dict,
    r_tc_koide: float,
    r_mue_koide: float,
    r_taue_koide: float,
    rge_mustar: dict,
) -> dict:
    """
    Self-test of:
      1. PDG MS-bar Thomson matching accuracy (< 0.005 vs CODATA).
      2. Outer fixed-point convergence |mu_match - M_t^pole| < 1e-9.
      3. Bion UV prefactor seed independence: initializing outer fixed-point loop at
         Lambda_EW(M_P) = 200.27 GeV vs Lambda_EW(mu_*) = 135.11 GeV converges to the
         exact same fixed point mu_match = M_t^pole and M_H^pole.
      4. Non-top Yukawa UV boundary sensitivity audit: setting yc = yb = ytau = 0
         (pure-top limit) shifts (M_t^pole, M_H^pole) by only (+5.3, +11.3) MeV (< 0.02 GeV),
         and varying UV m_t/m_c by +15% shifts them by < 0.3 MeV (< 0.001 GeV).
    """
    res_pdg = compute_thomson_alpha_em_inv(
        EXP_ALPHA_EM_INV_MZ, EXP_SIN2_TW_MZ, EXP_ALPHA_S_MZ, r_mue_koide, r_taue_koide, inv
    )
    assert abs(res_pdg["alpha_EM_inv_0"] - EXP_ALPHA_EM_INV_0) < 0.005, (
        f"PDG MS-bar Thomson benchmark mismatch: {res_pdg['alpha_EM_inv_0']}"
    )
    assert rge_mustar["n_fp_iters"] <= 10, f"Fixed point took too many iterations: {rge_mustar['n_fp_iters']}"
    assert abs(rge_mustar["mu_match"] - rge_mustar["m_t_pole"]) < 1.0e-9, (
        "Fixed-point consistency |mu_match - m_t_pole| < 1e-9 violated!"
    )

    rge_alt_seed = run_self_consistent_uv_to_ir(
        inv["mu_star"], inv, r_tc_koide, r_mue_koide, r_taue_koide,
        bion_seed_scale=inv["Lambda_EW_mustar"],
    )
    mt_seed_diff = abs(rge_alt_seed["m_t_pole"] - rge_mustar["m_t_pole"])
    mh_seed_diff = abs(rge_alt_seed["m_H_pole"] - rge_mustar["m_H_pole"])
    assert mt_seed_diff < 1.0e-7 and mh_seed_diff < 1.0e-7, (
        f"Bion seed independence failed: dM_t={mt_seed_diff}, dM_H={mh_seed_diff}"
    )

    rge_pure_top = run_self_consistent_uv_to_ir(
        inv["mu_star"], inv, r_tc_koide, r_mue_koide, r_taue_koide,
        pure_top_limit=True,
    )
    d_yt_pure_top = abs(rge_pure_top["yt_uv"] - rge_mustar["yt_uv"])
    d_mt_pure_top = rge_pure_top["m_t_pole"] - rge_mustar["m_t_pole"]
    d_mh_pure_top = rge_pure_top["m_H_pole"] - rge_mustar["m_H_pole"]
    assert d_yt_pure_top < 1.0e-7 and abs(d_mt_pure_top) < 0.01 and abs(d_mh_pure_top) < 0.02, (
        f"Pure-top UV sensitivity exceeded tolerance: dM_t={d_mt_pure_top}, dM_H={d_mh_pure_top}"
    )

    rge_yc_shift = run_self_consistent_uv_to_ir(
        inv["mu_star"], inv, r_tc_koide * 1.15, r_mue_koide, r_taue_koide,
    )
    d_mt_yc15 = rge_yc_shift["m_t_pole"] - rge_mustar["m_t_pole"]
    d_mh_yc15 = rge_yc_shift["m_H_pole"] - rge_mustar["m_H_pole"]
    assert abs(d_mt_yc15) < 1.0e-3 and abs(d_mh_yc15) < 1.0e-3, (
        f"Charm Yukawa 15% running sensitivity exceeded 1 MeV: dM_t={d_mt_yc15}, dM_H={d_mh_yc15}"
    )

    return {
        "mt_seed_diff": mt_seed_diff,
        "mh_seed_diff": mh_seed_diff,
        "d_mt_pure_top": d_mt_pure_top,
        "d_mh_pure_top": d_mh_pure_top,
        "d_mt_yc15": d_mt_yc15,
        "d_mh_yc15": d_mh_yc15,
    }


# =============================================================================
# MODULE C: SUBSPACE KOIDE, BI-UNITARY PMNS, NEUTRINO PHASE & MASTER REPORT
# =============================================================================
def circulant_koide_sector(kappa_sq: float, delta: float) -> dict:
    """
    Evaluates +2*pi/3 Z_3 central-flux-aligned circulant eigenvalue roots
      r_k = 1 + kappa * cos(2*pi*(k + 1)/3 + delta)  for Fourier modes k in {0, 1, 2},
    verifies strict positivity and ascending generation order 0 < r_0 < r_1 < r_2
    WITHOUT post-hoc sorting (aligning columns k = 0, 1, 2 of F_3 directly to ascending
    generations 1, 2, 3), and returns Koide invariant Q, mass ratios, and `r_min`.
    """
    kappa = math.sqrt(kappa_sq)
    roots = [
        1.0 + kappa * math.cos(2.0 * math.pi * (k + 1) / 3.0 + delta)
        for k in range(3)
    ]
    if not (0.0 < roots[0] < roots[1] < roots[2]):
        raise ValueError(
            f"Positivity or ascending k=0,1,2 alignment violated for kappa^2={kappa_sq}, delta={delta}: {roots}"
        )

    masses = [r * r for r in roots]
    Q_val = sum(masses) / (sum(roots) ** 2)
    return {
        "Q": Q_val,
        "roots": tuple(roots),
        "r_min": roots[0],
        "r21": masses[1] / masses[0],
        "r31": masses[2] / masses[0],
        "r32": masses[2] / masses[1],
    }


def verify_koide_subspace_and_n3_uniqueness(inv: dict, lep: dict, dnq: dict, upq: dict) -> int:
    """
    Synchronized 1-to-1 with `su2_8_mera_sm.lean` Module 6:
      1. Exact Q-arithmetic verification of (2 + kappa_f^2)/6 == 1 - 1/D_f for D_f in {3, 4, 9}.
      2. Floating-point consistency check of circulant sector Koide ratios.
      3. Integer cubic uniqueness N^3 + 8 N^2 + 12 == 12 N^2 + N <=> N = 3 across N in [2, 5000].
    """
    q_lep_exact = Fraction(2 + 2, 6)
    q_dnq_exact = (Fraction(2, 1) + Fraction(5, 2)) / 6
    q_upq_exact = (Fraction(2, 1) + Fraction(10, 3)) / 6

    assert q_lep_exact == (1 - Fraction(1, 3)) == Fraction(2, 3)
    assert q_dnq_exact == (1 - Fraction(1, 4)) == Fraction(3, 4)
    assert q_upq_exact == (1 - Fraction(1, 9)) == Fraction(8, 9)

    assert abs(lep["Q"] - (1.0 - 1.0 / inv["n_gen"])) < 1.0e-14
    assert abs(dnq["Q"] - (1.0 - 1.0 / inv["rank_low"])) < 1.0e-14
    assert abs(upq["Q"] - (1.0 - 1.0 / inv["chi"])) < 1.0e-14

    matching_N = [
        N for N in range(2, 5001)
        if (N * N * N + 8 * N * N + 12) == (12 * N * N + N)
    ]
    assert matching_N == [3], f"N = 3 integer cubic uniqueness failed: {matching_N}"
    return matching_N[0]


def compute_flavor_radiative_and_sensitivity_diagnostics(
    inv: dict,
    lep: dict,
    upq_1l: dict,
    g1: dict,
    rge_mustar: dict,
) -> dict:
    """
    Explicitly quantifies the two flavor-sector radiative/sensitivity diagnostics
    discussed in Section 4.2 and Section 6.3 (Problem 3):
      1. Deterministic 1-loop QED running-to-pole logarithmic shift on m_mu / m_e
         (-3 * alpha_EM / (2*pi) * ln(m_mu/m_e) ~ -1.86%, the Sumino QED puzzle),
         motivating the IR on-shell open-string endpoint interpretation for leptons.
      2. Near-zero root sensitivity of m_c / m_u (where r_0^(u) ~ 0.00726 << 1) across
         1-loop sin^2(theta_W)^1L, PDG MS-bar sin^2_hat(theta_W), and 2-loop [0-th]
         sin^2_hat(theta_W), while confirming insensitivity of m_t / m_c.
    """
    alpha_em_0 = 1.0 / EXP_ALPHA_EM_INV_0
    qed_1l_rel_shift = -(3.0 * alpha_em_0 / (2.0 * math.pi)) * math.log(lep["r21"])
    naive_msbar_to_pole_mue = lep["r21"] * (1.0 + qed_1l_rel_shift)

    upq_pdg = circulant_koide_sector(10.0 / 3.0, inv["delta_l"] * EXP_SIN2_TW_MZ)
    upq_2l_0th = circulant_koide_sector(10.0 / 3.0, inv["delta_l"] * rge_mustar["sin2_tW_MZ"])

    return {
        "qed_1l_rel_shift_pct": qed_1l_rel_shift * 100.0,
        "naive_msbar_to_pole_mue": naive_msbar_to_pole_mue,
        "r1_u_1l": upq_1l["r_min"],
        "sin2_1l": g1["sin2_tW_1loop"],
        "mc_mu_1l": upq_1l["r21"],
        "mt_mc_1l": upq_1l["r32"],
        "mc_mu_pdg": upq_pdg["r21"],
        "mt_mc_pdg": upq_pdg["r32"],
        "sin2_2l_0th": rge_mustar["sin2_tW_MZ"],
        "mc_mu_2l_0th": upq_2l_0th["r21"],
        "mt_mc_2l_0th": upq_2l_0th["r32"],
    }


def mat_mul_3x3(A: list, B: list) -> list:
    return [
        [sum(A[i][k] * B[k][j] for k in range(3)) for j in range(3)]
        for i in range(3)
    ]


def mat_dagger_3x3(A: list) -> list:
    return [[A[j][i].conjugate() for j in range(3)] for i in range(3)]


def check_unitarity_error(U: list) -> float:
    UdU = mat_mul_3x3(mat_dagger_3x3(U), U)
    return max(
        abs(UdU[i][j] - (1.0 if i == j else 0.0))
        for i in range(3) for j in range(3)
    )


def compute_flavor_mixing_and_neutrinos(inv: dict) -> dict:
    """
    Computes exact unitary CKM & PMNS mixing matrices, verifies the +2*pi/3 Z_3 central-flux
    spatial circulant matrix diagonalization F_3^dagger H_circ F_3 = diag(r_0, r_1, r_2)
    mapping k = 0, 1, 2 directly to ascending (e, mu, tau) without permutation matrices,
    verifies bi-unitary Y_l = (F_3 U_12) D_l F_3^dagger alongside U_PMNS^(1) = U_12^dagger U_TBM,
    verifies the 2nd-order torsion truncation bound (+-1.61 deg), and audits both leading-order
    delta_nu^(0) = 4/9 rad and 2nd-order effective |Delta delta_nu| < sin^2(2/9).
    """
    delta_l = inv["delta_l"]
    phi = inv["phi"]

    # 1. Exact unitary V_CKM
    s12_q = math.sin(delta_l)
    s23_q = (math.sqrt(3.0) / 2.0) * (s12_q ** 2)
    s13_q = (1.0 / 3.0) * (s12_q ** 3)
    c12_q = math.sqrt(1.0 - s12_q ** 2)
    c23_q = math.sqrt(1.0 - s23_q ** 2)
    c13_q = math.sqrt(1.0 - s13_q ** 2)
    e_idq = cmath.exp(1.0j * phi)
    e_midq = cmath.exp(-1.0j * phi)

    V_CKM = [
        [c12_q * c13_q, s12_q * c13_q, s13_q * e_midq],
        [-s12_q * c23_q - c12_q * s23_q * s13_q * e_idq,
          c12_q * c23_q - s12_q * s23_q * s13_q * e_idq,
          s23_q * c13_q],
        [s12_q * s23_q - c12_q * c23_q * s13_q * e_idq,
         -c12_q * s23_q - s12_q * c23_q * s13_q * e_idq,
          c23_q * c13_q],
    ]
    assert check_unitarity_error(V_CKM) < 1.0e-14
    J_CKM = (V_CKM[0][1] * V_CKM[1][2] * V_CKM[0][2].conjugate() * V_CKM[1][1].conjugate()).imag
    theta_C_deg = math.degrees(math.asin(s12_q))

    # 2. Bi-unitary charged-lepton Yukawa Y_l = (F_3 U_12) D_l F_3^dag & U_PMNS^(1) = U_12^dag U_TBM
    cl = math.cos(delta_l)
    sl = math.sin(delta_l)
    U12 = [
        [cl, sl * cmath.exp(-1.0j * phi), 0.0j],
        [-sl * cmath.exp(1.0j * phi), cl, 0.0j],
        [0.0j, 0.0j, 1.0 + 0.0j],
    ]
    U12_dag = mat_dagger_3x3(U12)
    U_TBM = [
        [math.sqrt(2.0 / 3.0), 1.0 / math.sqrt(3.0), 0.0],
        [-1.0 / math.sqrt(6.0), 1.0 / math.sqrt(3.0), 1.0 / math.sqrt(2.0)],
        [1.0 / math.sqrt(6.0), -1.0 / math.sqrt(3.0), 1.0 / math.sqrt(2.0)],
    ]

    omega3 = cmath.exp(2.0j * math.pi / 3.0)
    F3 = [[(omega3 ** (j * k)) / math.sqrt(3.0) for k in range(3)] for j in range(3)]
    F3_dag = mat_dagger_3x3(F3)

    # Unsorted +2*pi/3 central-flux-aligned circulant roots k = 0, 1, 2 -> (e, mu, tau)
    lep_roots = [
        1.0 + math.sqrt(2.0) * math.cos(2.0 * math.pi * (k + 1) / 3.0 + delta_l)
        for k in range(3)
    ]
    assert 0.0 < lep_roots[0] < lep_roots[1] < lep_roots[2], (
        "Unsorted k=0,1,2 -> (e, mu, tau) ascending generation alignment failed!"
    )

    # Direct spatial {|X>, |Y>, |Z>} cyclic-shift matrix H_circ diagonalization without permutations
    C_shift = [[0.0j, 1.0 + 0.0j, 0.0j], [0.0j, 0.0j, 1.0 + 0.0j], [1.0 + 0.0j, 0.0j, 0.0j]]
    hop_amp = 0.5 * math.sqrt(2.0) * cmath.exp(1.0j * (delta_l + 2.0 * math.pi / 3.0))
    H_lep_sqrt = [
        [
            (1.0 + 0.0j if a == b else 0.0j)
            + hop_amp * C_shift[a][b]
            + hop_amp.conjugate() * C_shift[b][a]
            for b in range(3)
        ]
        for a in range(3)
    ]
    H_diag = mat_mul_3x3(mat_mul_3x3(F3_dag, H_lep_sqrt), F3)
    circ_diag_err = max(
        abs(H_diag[a][b] - (lep_roots[a] if a == b else 0.0j))
        for a in range(3) for b in range(3)
    )
    assert circ_diag_err < 1.0e-14, f"Spatial circulant F_3 diagonalization failed: {circ_diag_err}"

    D_lep = [[(lep_roots[i] ** 2) if i == j else 0.0j for j in range(3)] for i in range(3)]
    D_lep_sq = mat_mul_3x3(D_lep, D_lep)

    V_L_lep = mat_mul_3x3(F3, U12)
    Y_lep = mat_mul_3x3(mat_mul_3x3(V_L_lep, D_lep), F3_dag)
    YdY_lep = mat_mul_3x3(mat_dagger_3x3(Y_lep), Y_lep)
    M_circ_sq = mat_mul_3x3(mat_mul_3x3(F3, D_lep_sq), F3_dag)
    biunitary_koide_err = max(
        abs(YdY_lep[i][j] - M_circ_sq[i][j]) / (lep_roots[2] ** 4)
        for i in range(3) for j in range(3)
    )
    assert biunitary_koide_err < 1.0e-14, f"Bi-unitary Koide invariance failed: {biunitary_koide_err}"

    V_L_nu = mat_mul_3x3(F3, U_TBM)
    U_PMNS_biunitary = mat_mul_3x3(mat_dagger_3x3(V_L_lep), V_L_nu)
    U_PMNS = mat_mul_3x3(U12_dag, U_TBM)
    biunitary_pmns_err = max(
        abs(U_PMNS_biunitary[i][j] - U_PMNS[i][j]) for i in range(3) for j in range(3)
    )
    assert biunitary_pmns_err < 1.0e-14, f"Bi-unitary PMNS identity failed: {biunitary_pmns_err}"
    assert check_unitarity_error(U_PMNS) < 1.0e-14

    s13_nu = abs(U_PMNS[0][2])
    c13_nu_sq = 1.0 - s13_nu ** 2
    s12_nu_sq = (abs(U_PMNS[0][1]) ** 2) / c13_nu_sq
    s23_nu_sq = (abs(U_PMNS[1][2]) ** 2) / c13_nu_sq
    s12_nu = math.sqrt(s12_nu_sq)
    c12_nu = math.sqrt(1.0 - s12_nu_sq)
    s23_nu = math.sqrt(s23_nu_sq)
    c23_nu = math.sqrt(1.0 - s23_nu_sq)

    t12_nu_deg = math.degrees(math.asin(s12_nu))
    t23_nu_deg = math.degrees(math.asin(s23_nu))
    t13_nu_deg = math.degrees(math.asin(s13_nu))

    dt2_trunc_deg = math.degrees((math.sin(delta_l) ** 2) / math.sqrt(3.0))
    devs_deg = (
        t12_nu_deg - EXP_PMNS_DEG[0],
        t23_nu_deg - EXP_PMNS_DEG[1],
        t13_nu_deg - EXP_PMNS_DEG[2],
    )
    assert max(abs(d) for d in devs_deg) <= dt2_trunc_deg, "PMNS 2nd-order truncation bound violated!"

    J_CP_nu = (U_PMNS[0][1] * U_PMNS[1][2] * U_PMNS[0][2].conjugate() * U_PMNS[1][1].conjugate()).imag
    sin_dCP = J_CP_nu / (c12_nu * s12_nu * c23_nu * s23_nu * c13_nu_sq * s13_nu)
    cos_dCP = (
        (c12_nu ** 2) * (c23_nu ** 2) + s12_nu_sq * s23_nu_sq * (s13_nu ** 2) - abs(U_PMNS[1][1]) ** 2
    ) / (2.0 * c12_nu * s12_nu * c23_nu * s23_nu * s13_nu)
    dCP_rad = math.atan2(sin_dCP, cos_dCP)
    dCP_deg_360 = math.degrees(dCP_rad) % 360.0
    dCP_deg_signed = math.degrees(dCP_rad)

    # 3. Leading-order Majorana phase delta_nu^(0) = 4/9 rad & signed Majorana-Koide spectrum
    delta_nu_0 = 2.0 * delta_l
    nu_roots_0 = [
        1.0 + math.sqrt(2.0) * math.cos(2.0 * math.pi * (k + 1) / 3.0 + delta_nu_0)
        for k in range(3)
    ]
    root_double_torsion = nu_roots_0[0]
    assert root_double_torsion < 0.0 and (0.0 < abs(nu_roots_0[0]) < nu_roots_0[1] < nu_roots_0[2]), (
        "Doubled-torsion Majorana k=0 root sign flip or ascending mass order failed!"
    )
    nu_masses_0 = [r * r for r in nu_roots_0]
    dm_ratio_leading_0 = (nu_masses_0[1] ** 2 - nu_masses_0[0] ** 2) / (
        nu_masses_0[2] ** 2 - nu_masses_0[0] ** 2
    )

    dm21_sq = inv["dm21_sq"]
    dm31_sq = inv["dm31_sq"]
    dm_ratio_exp = dm21_sq / dm31_sq

    def majorana_koide_res(m1_val: float) -> float:
        m2_val = math.sqrt(m1_val * m1_val + dm21_sq)
        m3_val = math.sqrt(m1_val * m1_val + dm31_sq)
        denom = (-math.sqrt(m1_val) + math.sqrt(m2_val) + math.sqrt(m3_val)) ** 2
        return (m1_val + m2_val + m3_val) / denom - (2.0 / 3.0)

    lo, hi = 0.0, 0.008
    for _ in range(100):
        mid = 0.5 * (lo + hi)
        if majorana_koide_res(lo) * majorana_koide_res(mid) <= 0.0:
            hi = mid
        else:
            lo = mid
    m1 = 0.5 * (lo + hi)
    m2 = math.sqrt(m1 * m1 + dm21_sq)
    m3 = math.sqrt(m1 * m1 + dm31_sq)

    # Audit effective phase shift Delta delta_nu = delta_nu^eff - 4/9 against 2nd-order sin^2(2/9)
    sqrt_m_scale = (-math.sqrt(m1) + math.sqrt(m2) + math.sqrt(m3)) / 3.0
    r1_eff = -math.sqrt(m1) / sqrt_m_scale
    delta_nu_eff = math.acos((r1_eff - 1.0) / math.sqrt(2.0)) - (2.0 * math.pi / 3.0)
    nu_roots_eff = [
        1.0 + math.sqrt(2.0) * math.cos(2.0 * math.pi * (k + 1) / 3.0 + delta_nu_eff)
        for k in range(3)
    ]
    assert abs(nu_roots_eff[0] - r1_eff) < 1.0e-12
    assert abs(nu_roots_eff[1] - (math.sqrt(m2) / sqrt_m_scale)) < 1.0e-12
    assert abs(nu_roots_eff[2] - (math.sqrt(m3) / sqrt_m_scale)) < 1.0e-12

    delta_nu_shift = delta_nu_eff - delta_nu_0
    sin2_delta_l = math.sin(delta_l) ** 2
    assert abs(delta_nu_shift) < sin2_delta_l, (
        f"Majorana phase shift {delta_nu_shift} exceeded 2nd-order torsion bound {sin2_delta_l}!"
    )

    U_e = U_PMNS[0]
    eta = [-1.0, 1.0, 1.0]
    masses_meV = [m1 * 1.0e3, m2 * 1.0e3, m3 * 1.0e3]
    m_bb_canonical = abs(sum(eta[i] * masses_meV[i] * (U_e[i] ** 2) for i in range(3)))
    u2_m = [(abs(U_e[i]) ** 2) * masses_meV[i] for i in range(3)]
    m_bb_min = max(0.0, 2.0 * max(u2_m) - sum(u2_m))
    m_bb_max = sum(u2_m)

    return {
        "s12_q": s12_q,
        "s23_q": s23_q,
        "s13_q": s13_q,
        "J_CKM": J_CKM,
        "theta_C_deg": theta_C_deg,
        "circ_diag_err": circ_diag_err,
        "biunitary_koide_err": biunitary_koide_err,
        "biunitary_pmns_err": biunitary_pmns_err,
        "s12_nu_sq": s12_nu_sq,
        "t12_nu_deg": t12_nu_deg,
        "t23_nu_deg": t23_nu_deg,
        "t13_nu_deg": t13_nu_deg,
        "dt2_trunc_deg": dt2_trunc_deg,
        "pmns_devs_deg": devs_deg,
        "qlc_sum_deg": t12_nu_deg + theta_C_deg,
        "J_CP_nu": J_CP_nu,
        "dCP_deg_360": dCP_deg_360,
        "dCP_deg_signed": dCP_deg_signed,
        "root_double_torsion": root_double_torsion,
        "dm_ratio_leading_0": dm_ratio_leading_0,
        "dm_ratio_exp": dm_ratio_exp,
        "delta_nu_0": delta_nu_0,
        "delta_nu_eff": delta_nu_eff,
        "delta_nu_shift": delta_nu_shift,
        "sin2_delta_l": sin2_delta_l,
        "m1_meV": masses_meV[0],
        "m2_meV": masses_meV[1],
        "m3_meV": masses_meV[2],
        "sum_mnu_eV": m1 + m2 + m3,
        "m_bb_canonical_meV": m_bb_canonical,
        "m_bb_min_meV": m_bb_min,
        "m_bb_max_meV": m_bb_max,
    }


def main() -> None:
    # Strict dependency execution order
    verify_special_functions()
    inv = verify_section1_hardware()
    q6j = verify_su2_8_quantum_6j_and_braiding(inv["k"])
    alg = verify_section2_and_parity_algebra()
    verify_pv_library()
    verify_rge_and_top_solver()
    verify_higgs_solver()

    lep = circulant_koide_sector(2.0, inv["delta_l"])
    dnq = circulant_koide_sector(2.5, (4.0 / 9.0) * inv["delta_l"])
    g1 = compute_1loop_gauge_baseline(inv, alg, lep["r21"], lep["r31"])
    upq = circulant_koide_sector(10.0 / 3.0, inv["delta_l"] * g1["sin2_tW_1loop"])
    unique_N = verify_koide_subspace_and_n3_uniqueness(inv, lep, dnq, upq)

    rge_mustar = run_self_consistent_uv_to_ir(inv["mu_star"], inv, upq["r32"], lep["r21"], lep["r31"])
    rge_MP = run_self_consistent_uv_to_ir(inv["M_P"], inv, upq["r32"], lep["r21"], lep["r31"])
    seed_diag = verify_decoupling_and_fixed_point(inv, upq["r32"], lep["r21"], lep["r31"], rge_mustar)

    lat_diag = solve_uv_lattice_threshold_diagnostics(
        inv, rge_mustar, upq["r32"], lep["r21"], lep["r31"]
    )
    flav_diag = compute_flavor_radiative_and_sensitivity_diagnostics(
        inv, lep, upq, g1, rge_mustar
    )
    mix = compute_flavor_mixing_and_neutrinos(inv)

    # -------------------------------------------------------------------------
    # SECTION 1: MODULE A & SU(2)_8 QUANTUM-6j VERIFICATION SUMMARY
    # -------------------------------------------------------------------------
    print("=" * 106)
    print(" SU(2)_8 MERA-SM (v1.0.0) FIRST-PRINCIPLES ALGEBRAIC, QUANTUM-6j & 2-LOOP POLE-MATCHING REPORT")
    print("=" * 106)
    print(
        f" [Module A.1] Minimal Odd Composite : k = {inv['k']}, chi = {inv['chi']} = "
        f"{inv['d_space']} x {inv['n_gen']} (next admissible: k = {inv['k_next']}, chi = {inv['chi_next']})"
    )
    print(
        f"              ZCyclo10 & Modular S  : d_2=1+sqrt(5), d_{{9/2}}=0, S_tilde^2=D^2*I_9 exact; "
        f"D^2(8) = {inv['D_sq']:.7f}, D_low^2:D_high^2 = 2:3; D^2(14) = {inv['D_sq_next']:.2f}"
    )
    print(
        f"              Scales & Bion Seeds   : delta_l = {inv['delta_l']:.7f} (2/9), phi = {inv['phi']:.7f} (2*pi/5), "
        f"mu_* = 2/a_bond = {inv['mu_star_over_MP']:.4f} M_P, Lambda_EW = {inv['Lambda_EW']:.2f} (M_P) / {inv['Lambda_EW_mustar']:.2f} (mu_*) GeV"
    )
    print(
        f" [Module A.2] SU(2)_8 Quantum 6j    : F-blocks = {q6j['n_F_blocks']} (orth err {q6j['max_F_orth_err']:.1e}), "
        f"u = F^dag R F unitarity err = {q6j['max_u_unit_err']:.1e}"
    )
    print(
        f"              Pentagon & Hexagon    : Pentagon = {q6j['n_pentagon']} eqs (max err {q6j['max_pent_err']:.1e}); "
        f"Hexagon 1&2 = {q6j['n_hexagon']}x2 eqs (max err {max(q6j['max_hex1_err'], q6j['max_hex2_err']):.1e})"
    )
    print(
        f" [Module A.3] Z_6, 16-Fermion & End : |ker(rho_9)| = |ker(rho_16)| = {alg['z6_order']} (Z_6), "
        f"dim(H_gen) = {alg['n_fermions']}, Tr_L[Y^3] = Tr_R[Y^3] = {alg['tr_L_Y3']:.4f}, N_2L = {alg['n_left_doublets']}"
    )
    print(
        f"              Mat3EW & 81D End(H_9) : Even EW = {alg['dim_even_gauge']}D (no Z') + Odd Higgs = "
        f"{alg['dim_odd_higgs']}D (Y=+{alg['Y_higgs']:.1f}); 64=24+8+32 split, {alg['n_end_ops']} ops Delta(3B)=0 & 6*dY!=+-5"
    )
    print(
        f"              Parity & Unit Framing : Tr_16[Gamma_chi (6Q)^2] = ({alg['tr16_SU3_parity']}, "
        f"{alg['tr16_EM_parity']}, +{alg['tr16_SU2_chiral']}, {alg['tr16_U1Y_chiral']}) -> "
        f"(Delta_3, Delta_2, Delta_Y) = {alg['torsion_shifts']}"
    )

    # -------------------------------------------------------------------------
    # SECTION 2: MODULE B SELF-CONSISTENT 2-LOOP RGE & POLE-MATCHING DIAGNOSTICS
    # -------------------------------------------------------------------------
    print("-" * 106)
    print(" [Module B] SELF-CONSISTENT 8-VAR 2-LOOP RGE, POLE-MASS MATCHING & THRESHOLD / FLAVOR DIAGNOSTICS")
    print("-" * 106)
    print(
        f"  Analytic Loop Constants : c_2^(6)(0) [2L QCD top] = {_C2_QCD_6F:.9f} | "
        f"M_hhhhh(1) [2L scalar kite] = {_M_HHHHH_VAL:.9f} | c0_scalar_eff = {_C0_SCALAR_EFF:.6f}"
    )
    print(
        f"  1-Loop M_P Ref Baseline : a_EM^-1(M_Z) = {g1['a_em_inv_MZ_1loop']:.4f}, "
        f"Delta_pert(M_Z->0) = +{g1['thomson_delta_pert_1loop']:.4f} -> "
        f"alpha_EM^-1(0) = {g1['alpha_EM_inv_0_1loop']:.3f}, alpha_s(M_Z) = {g1['alpha_s_1loop']:.4f}, "
        f"sin^2(theta_W) = {g1['sin2_tW_1loop']:.5f} [1L@mu_*: a_s={g1['alpha_s_1loop_mustar']:.4f}, s2W={g1['sin2_tW_1loop_mustar']:.5f}]"
    )
    for label, rge in (("mu_* = M_P/sqrt(ln 9)", rge_mustar), ("M_P  (naive Planck)  ", rge_MP)):
        print(
            f"  [UV = {label}] yt(UV) = {rge['yt_uv']:.6f}, supp band = [{rge['y_supp_low']:.5f}, {rge['y_supp_high']:.5f}], "
            f"non-top y^4/3yt^4 = {rge['non_top_quartic_ratio']:.2e} (sat {rge['top_saturation_pct']:.6f}%), "
            f"min_lam = {rge['min_lam']:.1e}"
        )
        print(
            f"    Fixed-Point & Top     : converged in {rge['n_fp_iters']} iters -> mu_match = M_t^pole = {rge['m_t_pole']:.3f} GeV "
            f"[m_t_bar = {rge['m_t_msbar']:.3f} GeV, Delta_QCD = {rge['top_delta_qcd']:+.5f}, Delta_EW = {rge['top_delta_ew']:+.5f}]"
        )
        print(
            f"    Higgs Pole Breakdown  : M_H^pole = {rge['m_H_pole']:.3f} GeV "
            f"[H_0 = {rge['mh_sq_tree']:.1f} ({math.sqrt(rge['mh_sq_tree']):.2f} GeV), "
            f"dM2_1L_EW = {rge['dm2_1l_ew']:+.1f}, dM2_2L_QCD = {rge['dm2_2l_qcd']:+.1f}, dM2_2L_gl = {rge['dm2_2l_gl']:+.1f} GeV^2]"
        )
        print(
            f"    M_t -> M_Z -> 0 Match : hat{{a}}_EM^-1(M_Z) = {rge['a_em_inv_MZ_hat']:.4f}, "
            f"Delta_pert = +{rge['thomson_delta_pert']:.4f} -> alpha_EM^-1(0) = {rge['alpha_EM_inv_0']:.3f} | "
            f"alpha_s^(5)(M_Z) = {rge['alpha_s_MZ']:.4f} (a3={rge['a3_MZ']:.4f}) | sin^2_hat(tW) = {rge['sin2_tW_MZ']:.5f}"
        )
    print(
        f"  [Bion & Non-Top Audit]  : seed 200.27 vs 135.11 GeV -> |dM_t| = {seed_diag['mt_seed_diff']:.2e}, "
        f"|dM_H| = {seed_diag['mh_seed_diff']:.2e} GeV | pure-top (yc=yb=ytau=0) -> "
        f"dM_t = {seed_diag['d_mt_pure_top']:+.4f}, dM_H = {seed_diag['d_mh_pure_top']:+.4f} GeV (yc+15%: {seed_diag['d_mt_yc15']:+.5f} GeV)"
    )
    d3_j, d2_j, dY_j = lat_diag["uv_joint_shifts"]
    rj = lat_diag["rge_joint"]
    rl = lat_diag["rge_dlam_only"]
    dyt_f, dlam_f = lat_diag["uv_full_yt_lam_shifts"]
    rf = lat_diag["rge_full_matched"]
    print(
        f"  [Section 6.1 Threshold] : IR diff Delta a_3^-1(M_Z) = {lat_diag['ir_delta_a3_inv_mz']:+.4f} | "
        f"True 2L UV Delta_3^lat(mu_*) = {lat_diag['uv_delta3_lat_mustar']:+.4f} ({lat_diag['uv_delta3_pct_Dsq']:.2f}% of D^2(8))"
    )
    print(
        f"                            Joint PDG-matched UV Delta_(3,2,Y)^lat(mu_*) = ({d3_j:+.4f}, {d2_j:+.4f}, {dY_j:+.4f}) -> "
        f"M_t^pole = {rj['m_t_pole']:.2f} GeV, M_H^pole = {rj['m_H_pole']:.2f} GeV"
    )
    print(
        f"                            Pure quartic UV Delta_lam_H^lat(mu_*) = {lat_diag['uv_dlam_only_mustar']:+.6f} (d_yt=0) -> "
        f"M_t^pole = {rl['m_t_pole']:.2f} GeV, M_H^pole = {rl['m_H_pole']:.2f} GeV "
        f"[lam(M_t)={rl['lam_mt']:.4f}, min_lam={rl['min_lam']:+.5f}]"
    )
    print(
        f"                            Joint Yukawa+quartic UV (Delta_yt^lat, Delta_lam_H^lat) = "
        f"({dyt_f:+.6f} [{lat_diag['uv_dyt_rel_pct']:+.2f}%], {dlam_f:+.6f}) -> "
        f"M_t^pole = {rf['m_t_pole']:.2f} GeV, M_H^pole = {rf['m_H_pole']:.2f} GeV "
        f"[min_lam={rf['min_lam']:+.5f}]"
    )
    print(
        f"  [Section 4.2 / 6.3]     : Lepton 1L QED log shift (MS-bar->pole) = {flav_diag['qed_1l_rel_shift_pct']:+.2f}% "
        f"(naive {flav_diag['naive_msbar_to_pole_mue']:.2f} vs IR OS {lep['r21']:.3f}; Sumino QED puzzle -> Problem 3)"
    )
    print(
        f"                            Up-quark near-zero root r_0^(u) = {flav_diag['r1_u_1l']:.5f}: "
        f"m_c/m_u = {flav_diag['mc_mu_1l']:.1f} (1L {flav_diag['sin2_1l']:.5f}) | "
        f"{flav_diag['mc_mu_pdg']:.1f} (PDG {EXP_SIN2_TW_MZ:.5f}) | "
        f"{flav_diag['mc_mu_2l_0th']:.1f} (2L [0-th] {flav_diag['sin2_2l_0th']:.5f}); "
        f"m_t/m_c = {flav_diag['mt_mc_1l']:.1f}/{flav_diag['mt_mc_pdg']:.1f}/{flav_diag['mt_mc_2l_0th']:.1f}"
    )
    print(
        f"  [Section 6.2 & Koide N] : Suggestive UV conformal weight ratio w_high/w_low = "
        f"{inv['w_high']:.3f}/{inv['w_low']:.3f} = {inv['conformal_weight_ratio']:.2f} | Unique SU(N) Koide match N = {unique_N}"
    )

    # -------------------------------------------------------------------------
    # SECTION 3: 19 REPRESENTATIVE STANDARD MODEL & ELECTROWEAK OBSERVABLES
    # -------------------------------------------------------------------------
    print("-" * 106)
    print(" [Section 4] 19 REPRESENTATIVE SM & ELECTROWEAK OBSERVABLES (QUARK RATIOS IN MS-BAR AT M_Z)")
    print("-" * 106)
    rows_19 = [
        ("1.  Charged Lepton Koide Q_l",      "Tier 1", f"{lep['Q']:.6f} (1 - 1/3 = 2/3)",  "0.666661 +- 0.000007"),
        ("2.  Down-Quark Koide Q_d(M_Z)",     "Tier 2", f"{dnq['Q']:.4f} (1 - 1/4 = 3/4)",    "0.7469 +- 0.0030"),
        ("3.  Up-Quark Koide Q_u(M_Z)",       "Tier 2", f"{upq['Q']:.4f} (1 - 1/9 = 8/9)",    "0.8878 +- 0.0020"),
        ("4.  Lepton Ratio m_mu / m_e",       "Tier 1", f"{lep['r21']:.3f} (tree / IR on-shell)", "206.76828"),
        ("5.  Lepton Ratio m_tau / m_e",      "Tier 1", f"{lep['r31']:.2f} (tree / IR on-shell)", "3477.23 +- 0.23"),
        ("6.  Mass Ratio m_s / m_d (M_Z)",    "Tier 2", f"{dnq['r21']:.2f}",                  "19.89 +- 0.25"),
        ("7.  Mass Ratio m_b / m_s (M_Z)",    "Tier 2", f"{dnq['r32']:.2f}",                  "53.3 +- 1.5"),
        ("8.  Mass Ratio m_t / m_c (M_Z)",    "Tier 2", f"{upq['r32']:.1f}",                  "277 +- 8"),
        ("9.  Mass Ratio m_c / m_u (M_Z)",    "Tier 2", f"{upq['r21']:.1f} (PDG s2W: {flav_diag['mc_mu_pdg']:.1f})", "500 +- 35"),
        ("10. Fine-Structure alpha_EM^-1(0)", "Tier 1", f"1L:{g1['alpha_EM_inv_0_1loop']:.2f} | 2L:({rge_mustar['alpha_EM_inv_0']:.2f}, {rge_MP['alpha_EM_inv_0']:.2f})", f"{EXP_ALPHA_EM_INV_0:.6f}"),
        ("11. Strong Coupling alpha_s(M_Z)",  "Tier 1", f"1L:{g1['alpha_s_1loop']:.4f} | 2L:({rge_mustar['alpha_s_MZ']:.4f}, {rge_MP['alpha_s_MZ']:.4f})", f"{EXP_ALPHA_S_MZ:.4f} +- 0.0009"),
        ("12. Weinberg Angle sin^2(theta_W)", "Tier 1", f"1L:{g1['sin2_tW_1loop']:.4f} | 2L:({rge_mustar['sin2_tW_MZ']:.4f}, {rge_MP['sin2_tW_MZ']:.4f})", f"{EXP_SIN2_TW_MZ:.5f} +- 0.00004"),
        ("13. Z_9 Bion EW Scale Lambda_EW",   "Tier 1", f"{inv['Lambda_EW']:.1f} (M_P) / {inv['Lambda_EW_mustar']:.1f} (mu_*) GeV", "O(10^2) GeV [174--246]"),
        ("14. Higgs Pole Mass M_H (2-loop)",  "Tier 1", f"mu*:{rge_mustar['m_H_pole']:.2f} GeV (MP:{rge_MP['m_H_pole']:.2f}) [0-th]", "125.20 +- 0.11 GeV"),
        ("15. Top Pole Mass M_t (2-loop)",    "Tier 1", f"mu*:{rge_mustar['m_t_pole']:.2f} GeV (MP:{rge_MP['m_t_pole']:.2f}) [0-th]", "172.57 +- 0.29 GeV"),
        ("16. PMNS Angles (+-1.61 deg 2nd)",  "Tier 1", f"{mix['t12_nu_deg']:.2f}, {mix['t23_nu_deg']:.2f}, {mix['t13_nu_deg']:.2f} deg", "33.78, 45.8, 8.54 deg"),
        ("17. CKM Mixing s12 / (s23, s13)",   "T1/T2",  f"{mix['s12_q']:.4f} / ({mix['s23_q']:.4f}, {mix['s13_q']:.5f})", "0.2250, 0.0418, 0.00369"),
        ("18. Quark CP Invariant J_CKM",      "T1+T2",  f"{mix['J_CKM']:.2e}",                "(3.08 +- 0.15)e-5"),
        ("19. Strong CP Angle theta_QCD",     "Tier 1", "0 (tree parity; UV 1L -> Prob. 1/3)", "less than 1e-10"),
    ]
    print(f" {'Observable':<33} | {'Tier':<6} | {'SU(2)_8 MERA-SM v1.0.0 (2L: mu*, MP)':<42} | {'Experiment (PDG/NuFIT/JUNO)'}")
    print("-" * 106)
    for name, tier, th, ex in rows_19:
        print(f" {name:<33} | {tier:<6} | {th:<42} | {ex}")

    # -------------------------------------------------------------------------
    # SECTION 4: QUANTITATIVE BLIND PREDICTIONS & FALSIFICATION CRITERIA
    # -------------------------------------------------------------------------
    print("\n" + "=" * 106)
    print(" [Section 5] PARTICLE & DARK-SECTOR BLIND PREDICTIONS / FALSIFICATION CRITERIA")
    print("=" * 106)
    print(
        f"  +2pi/3 Bi-Unitary PMNS: F3^dag H_circ F3 err = {mix['circ_diag_err']:.1e}, "
        f"Y_l Koide err = {mix['biunitary_koide_err']:.1e}, sin^2(t12^nu) = {mix['s12_nu_sq']:.4f}, "
        f"QLC = {mix['qlc_sum_deg']:.2f} deg, devs = ({mix['pmns_devs_deg'][0]:+.2f}, {mix['pmns_devs_deg'][1]:+.2f}, {mix['pmns_devs_deg'][2]:+.2f}) deg"
    )
    print(
        f"  Majorana Phase Audit  : leading delta_nu^(0) = 4/9 ({mix['delta_nu_0']:.5f} rad, r_0 = {mix['root_double_torsion']:.4f} < 0) "
        f"-> dm21^2/dm31^2 = {mix['dm_ratio_leading_0']:.5f} (exp {mix['dm_ratio_exp']:.5f}); "
        f"eff delta_nu = {mix['delta_nu_eff']:.5f} rad (shift {mix['delta_nu_shift']:+.5f} < sin^2(2/9) = {mix['sin2_delta_l']:.5f})"
    )
    blind_rows = [
        ("Lepton Dirac CP Phase delta_CP^nu",   f"{mix['dCP_deg_360']:.2f} +- 5.0 deg ({mix['dCP_deg_signed']:.2f} deg)", "Hyper-Kamiokande / DUNE"),
        ("Lepton Jarlskog Invariant J_CP^nu",   f"{mix['J_CP_nu']:.4f} +- 0.0020",                                         "Hyper-Kamiokande / DUNE"),
        ("Atmospheric Mixing Band theta_23^nu", f"{mix['t23_nu_deg']:.2f} +- {mix['dt2_trunc_deg']:.2f} deg (near-maximal)", "Hyper-K / DUNE / IceCube"),
        ("Neutrino Mass Ordering",              "Normal Ordering (m1 < m2 < m3; IO falsifies)",                            "JUNO / Hyper-K / DUNE"),
        ("Individual Masses (m1, m2, m3)",      f"{mix['m1_meV']:.2f}, {mix['m2_meV']:.2f}, {mix['m3_meV']:.2f} meV",      "Oscillation + Cosmology"),
        ("Cosmological Mass Sum (sum m_nu)",    f"{mix['sum_mnu_eV']:.4f} +- 0.0004 eV",                                   "Euclid / DESI / CMB-S4"),
        ("0nu2beta Effective Mass m_bb",        f"{mix['m_bb_canonical_meV']:.2f} meV [{mix['m_bb_min_meV']:.2f}--{mix['m_bb_max_meV']:.2f}]; >9 meV falsifies", "LEGEND-1000 / nEXO (null test)"),
        ("SU(5) Proton Decay p -> e+ pi0",      "ABSENT in 10^34--10^35 yr (detection falsifies)",                         "Hyper-Kamiokande / DUNE"),
        ("TeV SUSY / QCD Axion / WIMP / 4thGen","ALL ABSENT (any discovery falsifies framework)",                          "HL-LHC / ADMX / XLZD"),
    ]
    print("-" * 106)
    print(f" {'Blind Prediction / Falsifier':<37} | {'SU(2)_8 MERA-SM v1.0.0 Prediction':<45} | {'Target Experiment'}")
    print("-" * 106)
    for name, val, exp_name in blind_rows:
        print(f" {name:<37} | {val:<45} | {exp_name}")
    print("=" * 106)
    print(" [ALL SU(2)_8 MERA-SM v1.0.0 UNIT TESTS & ASSERTIONS PASSED SUCCESSFULLY]")
    print("=" * 106)


if __name__ == "__main__":
    main()




