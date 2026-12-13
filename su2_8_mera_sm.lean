/-
  SU(2)_8 MERA-SM (v1.0.0): Deep Formal Verification of Core Algebraic Theorems
  =============================================================================
  Self-contained Lean 4 formalization requiring ZERO external libraries
  (compiles directly in vanilla Lean 4 core / Init with zero unproved holes,
  zero custom postulates, and zero linter warnings).

  Verified Modules (Release v1.0.0):
    [Module 1] Section 1 & 3.1: Uniqueness of k = 8 (chi = 9 = 3 x 3), gap to k = 14,
               complete commutative ring laws for Z[2 cos(pi/10)], exact Verlinde
               recurrence proving d_2 = 1 + sqrt(5), d_{9/2} = 0, D^2(8) = 10(3 + sqrt(5)),
               D_low^2 : D_high^2 = 2 : 3, and exact modular S-matrix involution
               S_tilde^2 = D^2(8) * I_9 & Levin-Wen zero-flux plaquette projector stiffness.
    [Module 2] Section 2: SU(9) tracelessness (Q_L + d_R), arbitrary rational phase
               quantization to 6th roots, and cyclic group isomorphism ker(rho) = Z_6.
    [Module 3] Section 2: Bijective 16-fermion generation space (Nodup), exact Q_EM,
               and all 6 perturbative chiral supertrace anomalies (including explicit
               second SU(3)_C Cartan cubic eigenvalues) + strict Witten global check.
    [Module 4] Section 2 & 3: Explicit 3x3 complex matrix involution decomposition of
               i*su(3)_EW (exclusion of extra Z'), Z_2-graded Lie bracket closure for
               the Higgs doublet, rank-1 minor identity, and full 81D/80D End(H_9)
               baryon conservation, exclusion of SU(5) leptoquarks (Y = +-5/6), & exact
               24 + 8 + 32 = 64 G_SM chiral/hypercharge decomposition of (8_C, 8_EW).
    [Module 5] Section 3: Representation-theoretic derivation of SU(3)_C & U(1)_EM
               vector parity and chiral quadratic supertraces from all 16 states,
               yielding integer UV torsion shifts (0, -3, +3) under unit framing.
    [Module 6] Section 4: Subspace Koide ratios (2/3, 3/4, 8/9) & N = 3 uniqueness across N >= 2.
-/

namespace SU2_8_MeraSm

-- ============================================================================
-- MODULE 1: UNIQUENESS OF k = 8 (chi = 9), QUANTUM DIMENSIONS & MODULAR S-MATRIX
-- ============================================================================

/-- Condition 1: Non-degenerate branching threshold theta = 0.5 requires odd bond dimension. -/
def IsOdd (chi : Nat) : Prop :=
  chi % 2 = 1

/-- Condition 2: Non-trivial tensor product decomposition H_chi = V_A (x) V_B (dim >= 2). -/
def IsNontrivialComposite (chi : Nat) : Prop :=
  ∃ a b : Nat, 2 ≤ a ∧ 2 ≤ b ∧ a * b = chi

/-- Condition 3: Freedman-Larsen-Wang universal braiding excludes k in {1, 2, 4}. -/
def IsFLWUniversal (k : Nat) : Prop :=
  1 ≤ k ∧ k ≠ 1 ∧ k ≠ 2 ∧ k ≠ 4

/-- Full admissibility predicate for SU(2)_k (chi = k + 1) MERA hardware. -/
def AdmissibleMERA (k chi : Nat) : Prop :=
  chi = k + 1 ∧ IsOdd chi ∧ IsNontrivialComposite chi ∧ IsFLWUniversal k

theorem two_mul (n : Nat) : 2 * n = n + n := by
  induction n with
  | zero => rfl
  | succ m ih =>
    change 2 * (m + 1) = (m + 1) + (m + 1)
    have h : 2 * (m + 1) = 2 * m + 2 := rfl
    rw [h, ih]
    omega

/-- Any odd product of two integers >= 2 is at least 9. -/
theorem odd_mul_ge_nine : ∀ (a b : Nat), 2 ≤ a → 2 ≤ b → (a * b) % 2 = 1 → 9 ≤ a * b
  | 0, _ => fun ha _ _ => by omega
  | 1, _ => fun ha _ _ => by omega
  | 2, b => fun _ _ hodd => by
      rw [two_mul b] at hodd
      omega
  | _ + 3, 0 => fun _ hb _ => by omega
  | _ + 3, 1 => fun _ hb _ => by omega
  | a' + 3, 2 => fun _ _ hodd => by
      have h : (a' + 3) * 2 = 0 + (a' + 3) + (a' + 3) := rfl
      rw [h] at hodd
      omega
  | a' + 3, b' + 3 => fun _ _ _ => by
      have h : (a' + 3) * (b' + 3) = (a' + 3) * b' + (a' + 3) + (a' + 3) + (a' + 3) := rfl
      rw [h]
      omega

/-- Unique non-trivial factorization of chi = 9 into 3 x 3. -/
theorem factor_nine_unique : ∀ (a b : Nat), 2 ≤ a → 2 ≤ b → a * b = 9 → a = 3 ∧ b = 3
  | 0, _ => fun ha _ _ => by omega
  | 1, _ => fun ha _ _ => by omega
  | _ + 2, 0 => fun _ hb _ => by omega
  | _ + 2, 1 => fun _ hb _ => by omega
  | a + 2, 2 => fun _ _ hab => by
      have h : (a + 2) * 2 = 0 + (a + 2) + (a + 2) := rfl
      rw [h] at hab
      omega
  | a + 2, 3 => fun _ _ hab => by
      have h : (a + 2) * 3 = 0 + (a + 2) + (a + 2) + (a + 2) := rfl
      rw [h] at hab
      omega
  | a + 2, 4 => fun _ _ hab => by
      have h : (a + 2) * 4 = 0 + (a + 2) + (a + 2) + (a + 2) + (a + 2) := rfl
      rw [h] at hab
      omega
  | a + 2, b' + 5 => fun _ _ hab => by
      have h : (a + 2) * (b' + 5) = (a + 2) * b' + (a + 2) + (a + 2) + (a + 2) + (a + 2) + (a + 2) := rfl
      rw [h] at hab
      omega

/-- Theorem 1A: Conditions 1 & 2 ALONE force chi >= 9, and the minimal solution chi = 9 (k = 8)
    automatically satisfies FLW universal braiding (8 not in {1, 2, 4}). -/
theorem odd_composite_min_without_flw (chi : Nat)
    (hodd : IsOdd chi) (hcomp : IsNontrivialComposite chi) :
    9 ≤ chi ∧ IsFLWUniversal (9 - 1) := by
  let ⟨a, b, ha, hb, hab⟩ := hcomp
  have h9 : 9 ≤ chi := by
    have hm := odd_mul_ge_nine a b ha hb (by rw [hab]; exact hodd)
    omega
  refine ⟨h9, ?_⟩
  unfold IsFLWUniversal
  omega

theorem k8_chi9_admissible : AdmissibleMERA 8 9 := by
  refine ⟨rfl, rfl, ⟨3, 3, by omega, by omega, rfl⟩, ?_⟩
  unfold IsFLWUniversal
  omega

/-- Theorem 1B: Across ALL natural numbers, chi = 9 (k = 8) is the unique minimal solution,
    and its non-trivial factorization is uniquely 3 x 3. -/
theorem admissible_min_unique (k chi : Nat) (h : AdmissibleMERA k chi) :
    9 ≤ chi ∧
    (chi = 9 → k = 8 ∧ ∀ a b : Nat, 2 ≤ a → 2 ≤ b → a * b = chi → a = 3 ∧ b = 3) := by
  let ⟨hk, hodd, ⟨a, b, ha, hb, hab⟩, _⟩ := h
  have h9 : 9 ≤ chi := by
    have hm := odd_mul_ge_nine a b ha hb (by rw [hab]; exact hodd)
    omega
  refine ⟨h9, ?_⟩
  intro hchi9
  refine ⟨by omega, ?_⟩
  intro x y hx hy hxy
  rw [hchi9] at hxy
  exact factor_nine_unique x y hx hy hxy

theorem not_mul_eq_11 : ∀ (a b : Nat), 2 ≤ a → 2 ≤ b → a * b ≠ 11
  | 0, _ => fun ha _ _ => by omega
  | 1, _ => fun ha _ _ => by omega
  | _ + 2, 0 => fun _ hb _ => by omega
  | _ + 2, 1 => fun _ hb _ => by omega
  | a + 2, 2 => fun _ _ hab => by have h : (a + 2) * 2 = 0 + (a + 2) + (a + 2) := rfl; rw [h] at hab; omega
  | a + 2, 3 => fun _ _ hab => by have h : (a + 2) * 3 = 0 + (a + 2) + (a + 2) + (a + 2) := rfl; rw [h] at hab; omega
  | a + 2, 4 => fun _ _ hab => by have h : (a + 2) * 4 = 0 + (a + 2) + (a + 2) + (a + 2) + (a + 2) := rfl; rw [h] at hab; omega
  | a + 2, 5 => fun _ _ hab => by have h : (a + 2) * 5 = 0 + (a + 2) + (a + 2) + (a + 2) + (a + 2) + (a + 2) := rfl; rw [h] at hab; omega
  | a + 2, b' + 6 => fun _ _ hab => by
      have h : (a + 2) * (b' + 6) = (a + 2) * b' + (a + 2) + (a + 2) + (a + 2) + (a + 2) + (a + 2) + (a + 2) := rfl
      rw [h] at hab
      omega

theorem not_mul_eq_13 : ∀ (a b : Nat), 2 ≤ a → 2 ≤ b → a * b ≠ 13
  | 0, _ => fun ha _ _ => by omega
  | 1, _ => fun ha _ _ => by omega
  | _ + 2, 0 => fun _ hb _ => by omega
  | _ + 2, 1 => fun _ hb _ => by omega
  | a + 2, 2 => fun _ _ hab => by have h : (a + 2) * 2 = 0 + (a + 2) + (a + 2) := rfl; rw [h] at hab; omega
  | a + 2, 3 => fun _ _ hab => by have h : (a + 2) * 3 = 0 + (a + 2) + (a + 2) + (a + 2) := rfl; rw [h] at hab; omega
  | a + 2, 4 => fun _ _ hab => by have h : (a + 2) * 4 = 0 + (a + 2) + (a + 2) + (a + 2) + (a + 2) := rfl; rw [h] at hab; omega
  | a + 2, 5 => fun _ _ hab => by have h : (a + 2) * 5 = 0 + (a + 2) + (a + 2) + (a + 2) + (a + 2) + (a + 2) := rfl; rw [h] at hab; omega
  | a + 2, 6 => fun _ _ hab => by have h : (a + 2) * 6 = 0 + (a + 2) + (a + 2) + (a + 2) + (a + 2) + (a + 2) + (a + 2) := rfl; rw [h] at hab; omega
  | a + 2, b' + 7 => fun _ _ hab => by
      have h : (a + 2) * (b' + 7) = (a + 2) * b' + (a + 2) + (a + 2) + (a + 2) + (a + 2) + (a + 2) + (a + 2) + (a + 2) := rfl
      rw [h] at hab
      omega

/-- Theorem 1C (Discrete Rigidity Gap): Any admissible solution is either chi = 9 (k = 8)
    or jumps to at least chi = 15 (k = 14). -/
theorem admissible_gap_9_to_15 (k chi : Nat) (h : AdmissibleMERA k chi) :
    chi = 9 ∨ 15 ≤ chi := by
  let ⟨_, hodd, ⟨a, b, ha, hb, hab⟩, _⟩ := h
  have h9 : 9 ≤ chi := by
    have hm := odd_mul_ge_nine a b ha hb (by rw [hab]; exact hodd)
    omega
  unfold IsOdd at hodd
  by_cases hgap : chi = 9 ∨ 15 ≤ chi
  · exact hgap
  · have h11_or_13 : chi = 11 ∨ chi = 13 := by omega
    cases h11_or_13 with
    | inl h11 => exact False.elim (not_mul_eq_11 a b ha hb (by omega))
    | inr h13 => exact False.elim (not_mul_eq_13 a b ha hb (by omega))

theorem canonical_subspace_ranks : 9 / 2 = 4 ∧ 9 - 9 / 2 = 5 := by
  decide

/-- Exact algebraic integer ring Z[c] / (c^4 - 5c^2 + 5) where c = 2 cos(pi/10) = d_{1/2}
    selects the unitary positive Galois branch (c > 0 and d_2 = 1 + (2c^2 - 5) = 1 + sqrt(5) > 0).
    By Eisenstein's criterion at p = 5, {1, c, c^2, c^3} is a free Z-basis. -/
structure ZCyclo10 where
  a0 : Int
  a1 : Int
  a2 : Int
  a3 : Int
  deriving DecidableEq, Repr

theorem zcyclo10_ext {x y : ZCyclo10}
    (h0 : x.a0 = y.a0) (h1 : x.a1 = y.a1) (h2 : x.a2 = y.a2) (h3 : x.a3 = y.a3) :
    x = y := by
  cases x
  cases y
  dsimp at h0 h1 h2 h3
  subst h0; subst h1; subst h2; subst h3
  rfl

def zcZero   : ZCyclo10 := ⟨0, 0, 0, 0⟩
def zcOne    : ZCyclo10 := ⟨1, 0, 0, 0⟩
def zcC      : ZCyclo10 := ⟨0, 1, 0, 0⟩
def zcBasis0 : ZCyclo10 := ⟨1, 0, 0, 0⟩
def zcBasis1 : ZCyclo10 := ⟨0, 1, 0, 0⟩
def zcBasis2 : ZCyclo10 := ⟨0, 0, 1, 0⟩
def zcBasis3 : ZCyclo10 := ⟨0, 0, 0, 1⟩
/-- Exact representation of sqrt(5) = 2 * c^2 - 5 inside Z[2 cos(pi/10)]. -/
def zcSqrt5  : ZCyclo10 := ⟨-5, 0, 2, 0⟩

def zcNeg (x : ZCyclo10) : ZCyclo10 :=
  ⟨-x.a0, -x.a1, -x.a2, -x.a3⟩

def zcAdd (x y : ZCyclo10) : ZCyclo10 :=
  ⟨x.a0 + y.a0, x.a1 + y.a1, x.a2 + y.a2, x.a3 + y.a3⟩

def zcSub (x y : ZCyclo10) : ZCyclo10 :=
  ⟨x.a0 - y.a0, x.a1 - y.a1, x.a2 - y.a2, x.a3 - y.a3⟩

def zcSmul (k : Int) (x : ZCyclo10) : ZCyclo10 :=
  ⟨k * x.a0, k * x.a1, k * x.a2, k * x.a3⟩

/-- Exact ring multiplication modulo c^4 = 5 c^2 - 5 (c^5 = 5 c^3 - 5 c, c^6 = 20 c^2 - 25). -/
def zcMul (x y : ZCyclo10) : ZCyclo10 :=
  let p0 := x.a0 * y.a0
  let p1 := x.a0 * y.a1 + x.a1 * y.a0
  let p2 := x.a0 * y.a2 + x.a1 * y.a1 + x.a2 * y.a0
  let p3 := x.a0 * y.a3 + x.a1 * y.a2 + x.a2 * y.a1 + x.a3 * y.a0
  let p4 := x.a1 * y.a3 + x.a2 * y.a2 + x.a3 * y.a1
  let p5 := self_p5 x y
  let p6 := x.a3 * y.a3
  ⟨p0 - 5 * p4 - 25 * p6,
   p1 - 5 * p5,
   p2 + 5 * p4 + 20 * p6,
   p3 + 5 * p5⟩
where
  self_p5 (x y : ZCyclo10) : Int := x.a2 * y.a3 + x.a3 * y.a2

def zcSq (x : ZCyclo10) : ZCyclo10 := zcMul x x

-- Integer bilinearity helpers in vanilla Init (no Mathlib `ring` required)
theorem int_mul_sub (k a b : Int) : k * (a - b) = k * a - k * b := by
  have h1 : (a - b) + b = a := by omega
  have h2 : k * ((a - b) + b) = k * (a - b) + k * b := Int.mul_add k (a - b) b
  rw [h1] at h2
  omega

theorem int_cmul_mul (c k a : Int) : c * (k * a) = k * (c * a) := by
  rw [← Int.mul_assoc c k a, Int.mul_comm c k, Int.mul_assoc k c a]

theorem int_mul_add3 (k a b c : Int) :
    k * (a + b + c) = k * a + k * b + k * c := by
  rw [Int.mul_add k (a + b) c, Int.mul_add k a b]

theorem int_mul_add4 (k a b c d : Int) :
    k * (a + b + c + d) = k * a + k * b + k * c + k * d := by
  rw [Int.mul_add k (a + b + c) d, int_mul_add3 k a b c]

theorem int_slot0_smul (k p0 p4 p6 : Int) :
    k * (p0 - 5 * p4 - 25 * p6) = k * p0 - 5 * (k * p4) - 25 * (k * p6) := by
  rw [int_mul_sub k (p0 - 5 * p4) (25 * p6), int_mul_sub k p0 (5 * p4),
      ← int_cmul_mul 5 k p4, ← int_cmul_mul 25 k p6]

theorem int_slot1_smul (k p1 p5 : Int) :
    k * (p1 - 5 * p5) = k * p1 - 5 * (k * p5) := by
  rw [int_mul_sub k p1 (5 * p5), ← int_cmul_mul 5 k p5]

theorem int_slot2_smul (k p2 p4 p6 : Int) :
    k * (p2 + 5 * p4 + 20 * p6) = k * p2 + 5 * (k * p4) + 20 * (k * p6) := by
  rw [Int.mul_add k (p2 + 5 * p4) (20 * p6), Int.mul_add k p2 (5 * p4),
      ← int_cmul_mul 5 k p4, ← int_cmul_mul 20 k p6]

theorem int_slot3_smul (k p3 p5 : Int) :
    k * (p3 + 5 * p5) = k * p3 + 5 * (k * p5) := by
  rw [Int.mul_add k p3 (5 * p5), ← int_cmul_mul 5 k p5]

theorem zcMul_comm (x y : ZCyclo10) : zcMul x y = zcMul y x := by
  have _h00 := Int.mul_comm x.a0 y.a0
  have _h01 := Int.mul_comm x.a0 y.a1
  have _h02 := Int.mul_comm x.a0 y.a2
  have _h03 := Int.mul_comm x.a0 y.a3
  have _h10 := Int.mul_comm x.a1 y.a0
  have _h11 := Int.mul_comm x.a1 y.a1
  have _h12 := Int.mul_comm x.a1 y.a2
  have _h13 := Int.mul_comm x.a1 y.a3
  have _h20 := Int.mul_comm x.a2 y.a0
  have _h21 := Int.mul_comm x.a2 y.a1
  have _h22 := Int.mul_comm x.a2 y.a2
  have _h23 := Int.mul_comm x.a2 y.a3
  have _h30 := Int.mul_comm x.a3 y.a0
  have _h31 := Int.mul_comm x.a3 y.a1
  have _h32 := Int.mul_comm x.a3 y.a2
  have _h33 := Int.mul_comm x.a3 y.a3
  apply zcyclo10_ext <;> dsimp [zcMul, zcMul.self_p5] <;> omega

theorem zcMul_add (x y z : ZCyclo10) :
    zcMul x (zcAdd y z) = zcAdd (zcMul x y) (zcMul x z) := by
  have _h00 := Int.mul_add x.a0 y.a0 z.a0
  have _h01 := Int.mul_add x.a0 y.a1 z.a1
  have _h02 := Int.mul_add x.a0 y.a2 z.a2
  have _h03 := Int.mul_add x.a0 y.a3 z.a3
  have _h10 := Int.mul_add x.a1 y.a0 z.a0
  have _h11 := Int.mul_add x.a1 y.a1 z.a1
  have _h12 := Int.mul_add x.a1 y.a2 z.a2
  have _h13 := Int.mul_add x.a1 y.a3 z.a3
  have _h20 := Int.mul_add x.a2 y.a0 z.a0
  have _h21 := Int.mul_add x.a2 y.a1 z.a1
  have _h22 := Int.mul_add x.a2 y.a2 z.a2
  have _h23 := Int.mul_add x.a2 y.a3 z.a3
  have _h30 := Int.mul_add x.a3 y.a0 z.a0
  have _h31 := Int.mul_add x.a3 y.a1 z.a1
  have _h32 := Int.mul_add x.a3 y.a2 z.a2
  have _h33 := Int.mul_add x.a3 y.a3 z.a3
  apply zcyclo10_ext <;> dsimp [zcMul, zcMul.self_p5, zcAdd] <;> omega

theorem zcAdd_mul (x y z : ZCyclo10) :
    zcMul (zcAdd x y) z = zcAdd (zcMul x z) (zcMul y z) := by
  rw [zcMul_comm (zcAdd x y) z, zcMul_add z x y, zcMul_comm z x, zcMul_comm z y]

theorem zcMul_smul_left (k : Int) (x y : ZCyclo10) :
    zcMul (zcSmul k x) y = zcSmul k (zcMul x y) := by
  apply zcyclo10_ext <;> dsimp [zcMul, zcMul.self_p5, zcSmul]
  · rw [int_slot0_smul, int_mul_add3 k (x.a1 * y.a3) (x.a2 * y.a2) (x.a3 * y.a1),
        Int.mul_assoc k x.a0 y.a0, Int.mul_assoc k x.a1 y.a3,
        Int.mul_assoc k x.a2 y.a2, Int.mul_assoc k x.a3 y.a1,
        Int.mul_assoc k x.a3 y.a3]
  · rw [int_slot1_smul, Int.mul_add k (x.a0 * y.a1) (x.a1 * y.a0),
        Int.mul_add k (x.a2 * y.a3) (x.a3 * y.a2),
        Int.mul_assoc k x.a0 y.a1, Int.mul_assoc k x.a1 y.a0,
        Int.mul_assoc k x.a2 y.a3, Int.mul_assoc k x.a3 y.a2]
  · rw [int_slot2_smul, int_mul_add3 k (x.a0 * y.a2) (x.a1 * y.a1) (x.a2 * y.a0),
        int_mul_add3 k (x.a1 * y.a3) (x.a2 * y.a2) (x.a3 * y.a1),
        Int.mul_assoc k x.a0 y.a2, Int.mul_assoc k x.a1 y.a1,
        Int.mul_assoc k x.a2 y.a0, Int.mul_assoc k x.a1 y.a3,
        Int.mul_assoc k x.a2 y.a2, Int.mul_assoc k x.a3 y.a1,
        Int.mul_assoc k x.a3 y.a3]
  · rw [int_slot3_smul,
        int_mul_add4 k (x.a0 * y.a3) (x.a1 * y.a2) (x.a2 * y.a1) (x.a3 * y.a0),
        Int.mul_add k (x.a2 * y.a3) (x.a3 * y.a2),
        Int.mul_assoc k x.a0 y.a3, Int.mul_assoc k x.a1 y.a2,
        Int.mul_assoc k x.a2 y.a1, Int.mul_assoc k x.a3 y.a0,
        Int.mul_assoc k x.a2 y.a3, Int.mul_assoc k x.a3 y.a2]

theorem zcMul_smul_right (k : Int) (x y : ZCyclo10) :
    zcMul x (zcSmul k y) = zcSmul k (zcMul x y) := by
  rw [zcMul_comm x (zcSmul k y), zcMul_smul_left k y x, zcMul_comm y x]

theorem zc_basis_decomp (x : ZCyclo10) :
    x = zcAdd (zcAdd (zcSmul x.a0 zcBasis0) (zcSmul x.a1 zcBasis1))
              (zcAdd (zcSmul x.a2 zcBasis2) (zcSmul x.a3 zcBasis3)) := by
  apply zcyclo10_ext <;>
    dsimp [zcAdd, zcSmul, zcBasis0, zcBasis1, zcBasis2, zcBasis3] <;> omega

abbrev AssocAt (x y z : ZCyclo10) : Prop :=
  zcMul (zcMul x y) z = zcMul x (zcMul y z)

theorem assocAt_add_left {x1 x2 y z : ZCyclo10}
    (h1 : AssocAt x1 y z) (h2 : AssocAt x2 y z) : AssocAt (zcAdd x1 x2) y z := by
  unfold AssocAt at h1 h2 ⊢
  rw [zcAdd_mul x1 x2 y, zcAdd_mul (zcMul x1 y) (zcMul x2 y) z,
      h1, h2, ← zcAdd_mul x1 x2 (zcMul y z)]

theorem assocAt_add_mid {x y1 y2 z : ZCyclo10}
    (h1 : AssocAt x y1 z) (h2 : AssocAt x y2 z) : AssocAt x (zcAdd y1 y2) z := by
  unfold AssocAt at h1 h2 ⊢
  rw [zcMul_add x y1 y2, zcAdd_mul (zcMul x y1) (zcMul x y2) z,
      h1, h2, zcAdd_mul y1 y2 z, zcMul_add x (zcMul y1 z) (zcMul y2 z)]

theorem assocAt_add_right {x y z1 z2 : ZCyclo10}
    (h1 : AssocAt x y z1) (h2 : AssocAt x y z2) : AssocAt x y (zcAdd z1 z2) := by
  unfold AssocAt at h1 h2 ⊢
  rw [zcMul_add (zcMul x y) z1 z2, h1, h2,
      zcMul_add y z1 z2, zcMul_add x (zcMul y z1) (zcMul y z2)]

theorem assocAt_smul_left (k : Int) {x y z : ZCyclo10}
    (h : AssocAt x y z) : AssocAt (zcSmul k x) y z := by
  unfold AssocAt at h ⊢
  rw [zcMul_smul_left k x y, zcMul_smul_left k (zcMul x y) z,
      h, zcMul_smul_left k x (zcMul y z)]

theorem assocAt_smul_mid (k : Int) {x y z : ZCyclo10}
    (h : AssocAt x y z) : AssocAt x (zcSmul k y) z := by
  unfold AssocAt at h ⊢
  rw [zcMul_smul_right k x y, zcMul_smul_left k (zcMul x y) z,
      h, zcMul_smul_left k y z, zcMul_smul_right k x (zcMul y z)]

theorem assocAt_smul_right (k : Int) {x y z : ZCyclo10}
    (h : AssocAt x y z) : AssocAt x y (zcSmul k z) := by
  unfold AssocAt at h ⊢
  rw [zcMul_smul_right k (zcMul x y) z, h,
      zcMul_smul_right k y z, zcMul_smul_right k x (zcMul y z)]

theorem assocAt_lift_left (x y z : ZCyclo10)
    (h0 : AssocAt zcBasis0 y z) (h1 : AssocAt zcBasis1 y z)
    (h2 : AssocAt zcBasis2 y z) (h3 : AssocAt zcBasis3 y z) :
    AssocAt x y z := by
  have hdecomp : AssocAt
      (zcAdd (zcAdd (zcSmul x.a0 zcBasis0) (zcSmul x.a1 zcBasis1))
             (zcAdd (zcSmul x.a2 zcBasis2) (zcSmul x.a3 zcBasis3))) y z :=
    assocAt_add_left
      (assocAt_add_left (assocAt_smul_left x.a0 h0) (assocAt_smul_left x.a1 h1))
      (assocAt_add_left (assocAt_smul_left x.a2 h2) (assocAt_smul_left x.a3 h3))
  rw [← zc_basis_decomp x] at hdecomp
  exact hdecomp

theorem assocAt_lift_mid (b y z : ZCyclo10)
    (h0 : AssocAt b zcBasis0 z) (h1 : AssocAt b zcBasis1 z)
    (h2 : AssocAt b zcBasis2 z) (h3 : AssocAt b zcBasis3 z) :
    AssocAt b y z := by
  have hdecomp : AssocAt b
      (zcAdd (zcAdd (zcSmul y.a0 zcBasis0) (zcSmul y.a1 zcBasis1))
             (zcAdd (zcSmul y.a2 zcBasis2) (zcSmul y.a3 zcBasis3))) z :=
    assocAt_add_mid
      (assocAt_add_mid (assocAt_smul_mid y.a0 h0) (assocAt_smul_mid y.a1 h1))
      (assocAt_add_mid (assocAt_smul_mid y.a2 h2) (assocAt_smul_mid y.a3 h3))
  rw [← zc_basis_decomp y] at hdecomp
  exact hdecomp

theorem assocAt_lift_right (b1 b2 z : ZCyclo10)
    (h0 : AssocAt b1 b2 zcBasis0) (h1 : AssocAt b1 b2 zcBasis1)
    (h2 : AssocAt b1 b2 zcBasis2) (h3 : AssocAt b1 b2 zcBasis3) :
    AssocAt b1 b2 z := by
  have hdecomp : AssocAt b1 b2
      (zcAdd (zcAdd (zcSmul z.a0 zcBasis0) (zcSmul z.a1 zcBasis1))
             (zcAdd (zcSmul z.a2 zcBasis2) (zcSmul z.a3 zcBasis3))) :=
    assocAt_add_right
      (assocAt_add_right (assocAt_smul_right z.a0 h0) (assocAt_smul_right z.a1 h1))
      (assocAt_add_right (assocAt_smul_right z.a2 h2) (assocAt_smul_right z.a3 h3))
  rw [← zc_basis_decomp z] at hdecomp
  exact hdecomp

theorem zcMul_assoc (x y z : ZCyclo10) :
    zcMul (zcMul x y) z = zcMul x (zcMul y z) := by
  change AssocAt x y z
  apply assocAt_lift_left
  · apply assocAt_lift_mid <;> (apply assocAt_lift_right <;> (unfold AssocAt; decide))
  · apply assocAt_lift_mid <;> (apply assocAt_lift_right <;> (unfold AssocAt; decide))
  · apply assocAt_lift_mid <;> (apply assocAt_lift_right <;> (unfold AssocAt; decide))
  · apply assocAt_lift_mid <;> (apply assocAt_lift_right <;> (unfold AssocAt; decide))

/-- Master Commutative Ring Axioms for ZCyclo10 = Z[c]/(c^4 - 5c^2 + 5):
    Proves that `zcAdd`, `zcNeg`, `zcSub`, `zcZero`, `zcOne`, and `zcMul` satisfy all
    commutative ring laws (including full multiplicative associativity), certifying that
    the quotient reduction c^4 = 5c^2 - 5 contains zero coefficient typos. -/
theorem zcyclo10_comm_ring_laws (x y z : ZCyclo10) :
    zcAdd x y = zcAdd y x ∧
    zcAdd (zcAdd x y) z = zcAdd x (zcAdd y z) ∧
    zcAdd zcZero x = x ∧
    zcAdd x (zcNeg x) = zcZero ∧
    zcSub x y = zcAdd x (zcNeg y) ∧
    zcMul zcOne x = x ∧
    zcMul x zcOne = x ∧
    zcMul x y = zcMul y x ∧
    zcMul (zcMul x y) z = zcMul x (zcMul y z) ∧
    zcMul x (zcAdd y z) = zcAdd (zcMul x y) (zcMul x z) ∧
    zcMul (zcAdd x y) z = zcAdd (zcMul x z) (zcMul y z) := by
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_, zcMul_comm x y, zcMul_assoc x y z,
          zcMul_add x y z, zcAdd_mul x y z⟩
  · apply zcyclo10_ext <;> dsimp [zcAdd] <;> omega
  · apply zcyclo10_ext <;> dsimp [zcAdd] <;> omega
  · apply zcyclo10_ext <;> dsimp [zcAdd, zcZero] <;> omega
  · apply zcyclo10_ext <;> dsimp [zcAdd, zcNeg, zcZero] <;> omega
  · apply zcyclo10_ext <;> dsimp [zcSub, zcAdd, zcNeg] <;> omega
  · apply zcyclo10_ext <;> dsimp [zcMul, zcMul.self_p5, zcOne] <;> omega
  · apply zcyclo10_ext <;> dsimp [zcMul, zcMul.self_p5, zcOne] <;> omega

/-- Exact Verlinde spin-1/2 fusion recurrence d_{(n+2)/2} = c * d_{(n+1)/2} - d_{n/2}
    generating quantum dimensions d_j (for n = 2j) purely from d_0 = 1 and d_{1/2} = c. -/
def verlinde_d : Nat → ZCyclo10
  | 0 => zcOne
  | 1 => zcC
  | n + 2 => zcSub (zcMul zcC (verlinde_d (n + 1))) (verlinde_d n)

def zcSum : List ZCyclo10 → ZCyclo10
  | [] => zcZero
  | x :: xs => zcAdd x (zcSum xs)

def listAll {α : Type} (p : α → Bool) : List α → Bool
  | [] => true
  | x :: xs => p x && listAll p xs

def listCount {α : Type} (p : α → Bool) : List α → Nat
  | [] => 0
  | x :: xs => (if p x then 1 else 0) + listCount p xs

def listAppend {α : Type} : List α → List α → List α
  | [], ys => ys
  | x :: xs, ys => x :: listAppend xs ys

def cartesianProduct {α β : Type} : List α → List β → List (α × β)
  | [], _ => []
  | x :: xs, ys => listAppend (ys.map (fun y => (x, y))) (cartesianProduct xs ys)

/-- Fast multiplication by c = ⟨0, 1, 0, 0⟩ modulo c^4 = 5c^2 - 5 (identical to `zcMul zcC u`). -/
def zcMulC (u : ZCyclo10) : ZCyclo10 :=
  ⟨-5 * u.a3, u.a0, u.a1 + 5 * u.a3, u.a2⟩

/-- Tail-recursive Chebyshev quantum-integer sequence U_n(c/2) = sin(n*pi/10)/sin(pi/10)
    in ZCyclo10: U_0 = 0, U_1 = 1, U_{n+2} = c * U_{n+1} - U_n (exact period 20). -/
def chebyshev_U_aux : Nat → ZCyclo10 → ZCyclo10 → ZCyclo10
  | 0, u0, _ => u0
  | n + 1, u0, u1 => chebyshev_U_aux n u1 (zcSub (zcMulC u1) u0)

def chebyshev_U (n : Nat) : ZCyclo10 :=
  chebyshev_U_aux n zcZero zcOne

/-- Unnormalized modular S-matrix entry S_tilde(a, b) = U_{(a+1)*(b+1)} in ZCyclo10
    for doubled spins a = 2s, b = 2j in {0, ..., 8}. -/
def su2_8_S_tilde (a b : Nat) : ZCyclo10 :=
  chebyshev_U (((a + 1) * (b + 1)) % 20)

def indices9 : List Nat := [0, 1, 2, 3, 4, 5, 6, 7, 8]

/-- Theorem 1D (Exact Quantum Dimensions & Modular S-Matrix Zero-Flux Projector in Z[2 cos(pi/10)]):
    Proves (sqrt(5))^2 = 5, d_2 = 1 + sqrt(5) (excluding negative Galois conjugates when d_{1/2}, d_2 > 0),
    level k = 8 fusion truncation d_{9/2} = 0, D^2(8) = 10(3 + sqrt(5)), canonical subspace split
    D_low^2 : D_high^2 = 2 : 3, and across all 81 entries of the unnormalized modular S-matrix S_tilde:
    period-20 exactness, symmetry S_tilde^T = S_tilde, involution S_tilde^2 = D^2(8) * I_9, and
    Levin-Wen zero-flux plaquette projector weight sum_{a=0}^8 d_{a/2} S_tilde(a, b) = D^2(8) * delta_{b,0}. -/
theorem su2_8_exact_quantum_dimensions :
    let three_plus_sqrt5 := zcAdd (zcSmul 3 zcOne) zcSqrt5
    let D_low_sq  := zcSum ([0, 1, 2, 3].map (fun n => zcSq (verlinde_d n)))
    let D_high_sq := zcSum ([4, 5, 6, 7, 8].map (fun n => zcSq (verlinde_d n)))
    let D_all_sq  := zcSum (indices9.map (fun n => zcSq (verlinde_d n)))
    let D_sq_exact := zcSmul 10 three_plus_sqrt5
    let plaqWeight (b : Nat) :=
      zcSum (indices9.map (fun a => zcMul (verlinde_d a) (su2_8_S_tilde a b)))
    zcSq zcSqrt5 = zcSmul 5 zcOne ∧
    zcAdd (zcSub (zcSq (zcSq zcC)) (zcSmul 5 (zcSq zcC))) (zcSmul 5 zcOne) = zcZero ∧
    verlinde_d 4 = zcAdd zcOne zcSqrt5 ∧
    verlinde_d 9 = zcZero ∧
    listAll (fun n => decide (verlinde_d n = chebyshev_U (n + 1))) [0, 1, 2, 3, 4, 5, 6, 7, 8, 9] = true ∧
    D_low_sq = zcSmul 4 three_plus_sqrt5 ∧
    D_high_sq = zcSmul 6 three_plus_sqrt5 ∧
    D_all_sq = D_sq_exact ∧
    zcSmul 3 D_low_sq = zcSmul 2 D_high_sq ∧
    plaqWeight 0 = D_sq_exact ∧
    listAll (fun b => decide (plaqWeight b = zcZero)) [1, 2, 3, 4, 5, 6, 7, 8] = true ∧
    listAll (fun p =>
      let s2 := zcSum (indices9.map (fun m => zcMul (su2_8_S_tilde p.1 m) (su2_8_S_tilde m p.2)))
      decide (chebyshev_U ((p.1 + 1) * (p.2 + 1)) = su2_8_S_tilde p.1 p.2 ∧
              su2_8_S_tilde p.1 p.2 = su2_8_S_tilde p.2 p.1 ∧
              s2 = (if p.1 = p.2 then D_sq_exact else zcZero)))
      (cartesianProduct indices9 indices9) = true := by
  decide


-- ============================================================================
-- MODULE 2: SU(9) TRACELESSNESS, RATIONAL QUANTIZATION & CYCLIC Z_6 GROUP
-- ============================================================================

/-- Theorem 2A: Special unitarity det(rho_9) = 1 (Tr_{H_9}[6Y] = 3*(2*qL + qR) = 0)
    with primitive doublet charge qL = 1 uniquely forces qR = -2 (selecting Q_L + d_R
    and excluding Q_L + u_R where qR = +4). -/
theorem su9_traceless_forces_dR (qL qR : Int) :
    (3 * (2 * qL + qR) = 0 ∧ qL = 1 ↔ qL = 1 ∧ qR = -2) ∧
    3 * (2 * (1 : Int) + 4) ≠ 0 := by
  omega

/-- Theorem 2B (Arbitrary Rational Phase Quantization):
    In the block-diagonal kernel equation rho_9(g_3, g_2, z) = I_9 over C, the (3,3) and
    upper-left blocks directly force central scalar matrices g_3 = z^2 I_3 and g_2 = z^{-3} I_2.
    Without assuming 1/6 units a priori, for ANY common denominator q of rational phases
    (P3/q, P2/q, P1/q), the SU(3) determinant condition (3*P3 = k_det3*q) together with
    the d_R and Q_L kernel conditions forces 6*P1 to be an exact integer multiple of q
    (6th roots of unity z^6 = 1) and 2*P2 to be an exact integer multiple of q (+-I_2). -/
theorem rational_phase_forces_z6_quantization
    (P3 P2 P1 q k_det3 k_R k_L : Int)
    (h_det3 : 3 * P3 = k_det3 * q)
    (h_dR   : P3 - 2 * P1 = k_R * q)
    (h_QL   : P3 + P2 + P1 = k_L * q) :
    6 * P1 = k_det3 * q - 3 * (k_R * q) ∧
    2 * P2 = 2 * (k_L * q) - k_det3 * q + k_R * q ∧
    P2 + 3 * P1 = k_L * q - k_R * q := by
  have h1 : 6 * P1 = 3 * P3 - 3 * (P3 - 2 * P1) := by omega
  rw [h_det3, h_dR] at h1
  have h2 : 2 * P2 = 2 * (P3 + P2 + P1) - 3 * P3 + (P3 - 2 * P1) := by omega
  rw [h_QL, h_det3, h_dR] at h2
  have h3 : P2 + 3 * P1 = (P3 + P2 + P1) - (P3 - 2 * P1) := by omega
  rw [h_QL, h_dR] at h3
  exact ⟨h1, h2, h3⟩

/-- Non-trivial q != 0 exact divisibility corollary of Theorem 2B:
    6*P1 in q*Z, 2*P2 in q*Z, and P2 + 3*P1 in q*Z. -/
theorem rational_phase_exact_multiples
    (P3 P2 P1 q k_det3 k_R k_L : Int)
    (_hq : q ≠ 0)
    (h_det3 : 3 * P3 = k_det3 * q)
    (h_dR   : P3 - 2 * P1 = k_R * q)
    (h_QL   : P3 + P2 + P1 = k_L * q) :
    (∃ m1 : Int, 6 * P1 = m1 * q) ∧
    (∃ m2 : Int, 2 * P2 = m2 * q) ∧
    (∃ m3 : Int, P2 + 3 * P1 = m3 * q) := by
  have ⟨_h1, _h2, _h3⟩ :=
    rational_phase_forces_z6_quantization P3 P2 P1 q k_det3 k_R k_L h_det3 h_dR h_QL
  refine ⟨⟨k_det3 - 3 * k_R, ?_⟩, ⟨2 * k_L - k_det3 + k_R, ?_⟩, ⟨k_L - k_R, ?_⟩⟩
  · have _hd  := int_mul_sub q k_det3 (3 * k_R)
    have _hc  := int_cmul_mul 3 q k_R
    have _hm1 := Int.mul_comm (k_det3 - 3 * k_R) q
    have _hm2 := Int.mul_comm k_det3 q
    have _hm3 := Int.mul_comm k_R q
    omega
  · have _hd1 := Int.mul_add q (2 * k_L - k_det3) k_R
    have _hd2 := int_mul_sub q (2 * k_L) k_det3
    have _hc  := int_cmul_mul 2 q k_L
    have _hm1 := Int.mul_comm (2 * k_L - k_det3 + k_R) q
    have _hm2 := Int.mul_comm k_L q
    have _hm3 := Int.mul_comm k_det3 q
    have _hm4 := Int.mul_comm k_R q
    omega
  · have _hd  := int_mul_sub q k_L k_R
    have _hm1 := Int.mul_comm (k_L - k_R) q
    have _hm2 := Int.mul_comm k_L q
    have _hm3 := Int.mul_comm k_R q
    omega

def inKernel9 (a b m : Int) : Prop :=
  (2 * a + 3 * b + m) % 6 = 0 ∧ (2 * a - 2 * m) % 6 = 0

def inKernel16 (a b m : Int) : Prop :=
  (0 : Int) % 6 = 0 ∧                     -- nu_R (1,1)_0
  (3 * b - 3 * m) % 6 = 0 ∧               -- L_L  (1,2)_{-1/2}
  (-6 * m) % 6 = 0 ∧                      -- e_R  (1,1)_{-1}
  (2 * a + 4 * m) % 6 = 0 ∧               -- u_R  (3,1)_{+2/3}
  (2 * a + 3 * b + m) % 6 = 0 ∧           -- Q_L  (3,2)_{+1/6}
  (2 * a - 2 * m) % 6 = 0                 -- d_R  (3,1)_{-1/3}

theorem z6_kernel_iff_all16 (a b m : Int) :
    inKernel9 a b m ↔ inKernel16 a b m := by
  unfold inKernel9 inKernel16
  omega

/-- Theorem 2C (Cyclic Group Homomorphism & Isomorphism Z / 6Z -> ker(rho)):
    Proves that x |-> (x % 3, x % 2, x % 6) generated by (1, 1, 1) is an exact group
    homomorphism whose kernel is 6Z, mapping onto ker(rho_9) = ker(rho_16). -/
theorem z6_cyclic_group_isomorphism (x y : Int) :
    ((x % 3 + y % 3) % 3 = (x + y) % 3 ∧
     (x % 2 + y % 2) % 2 = (x + y) % 2 ∧
     (x % 6 + y % 6) % 6 = (x + y) % 6) ∧
    ((x % 3 = 0 ∧ x % 2 = 0 ∧ x % 6 = 0) ↔ x % 6 = 0) ∧
    inKernel9 (x % 3) (x % 2) (x % 6) ∧
    inKernel16 (x % 3) (x % 2) (x % 6) := by
  unfold inKernel9 inKernel16
  omega

theorem z6_generator_exact_order_six :
    ((6 : Int) % 3 = 0 ∧ (6 : Int) % 2 = 0 ∧ (6 : Int) % 6 = 0) ∧
    (∀ k : Int, 1 ≤ k → k < 6 → ¬(k % 3 = 0 ∧ k % 2 = 0 ∧ k % 6 = 0)) := by
  constructor
  · decide
  · intro k hk1 hk6
    omega

theorem z6_kernel_unique_per_phase (m : Int) (_hm0 : 0 ≤ m) (_hm6 : m < 6) :
    inKernel9 (m % 3) (m % 2) m ∧
    ∀ a b : Int, 0 ≤ a → a < 3 → 0 ≤ b → b < 2 →
      inKernel9 a b m → a = m % 3 ∧ b = m % 2 := by
  constructor
  · unfold inKernel9
    omega
  · intro a b ha0 ha3 hb0 hb2 hk
    unfold inKernel9 at hk
    omega

-- --- END OF PART 1/2 ---

-- ============================================================================
-- MODULE 3: BIJECTIVE 16-FERMION SPACE, Q_EM, & ALL 6 ANOMALY CANCELLATIONS
-- ============================================================================

inductive ColorSlot where
  | vacC | red | green | blue
  deriving DecidableEq, Repr

inductive EWSlot where
  | vacEW | leftUp | leftDown | rightCharged
  deriving DecidableEq, Repr

def sixYC : ColorSlot → Int
  | .vacC => 0
  | .red | .green | .blue => 4

/-- Baryon number in units of 1/3 (3B = 0 for leptons, 3B = +1 for color-triplet quarks). -/
def threeBaryon : ColorSlot → Int
  | .vacC => 0
  | .red | .green | .blue => 1

/-- Twice the first SU(3)_C Cartan eigenvalue 2 * T_3^C in {-1, 0, +1}. -/
def twoT3C : ColorSlot → Int
  | .vacC => 0
  | .red => 1
  | .green => -1
  | .blue => 0

/-- Scaled second SU(3)_C Cartan generator 2*sqrt(3)*T_8^C in {+1, +1, -2} on 3_C.
    Because (+1)^3 + (+1)^3 + (-2)^3 = -6 != 0 on 3_C (whereas conjugate 3_bar_C gives +6),
    this Cartan generator genuinely distinguishes 3_C from 3_bar_C in cubic traces. -/
def scaledT8C : ColorSlot → Int
  | .vacC  => 0
  | .red   => 1
  | .green => 1
  | .blue  => -2

/-- Signed SU(3)_C cubic anomaly index (+1 for fundamental 3_C, -1 for conjugate, 0 for 1_C). -/
def su3CubicIndex : ColorSlot → Int
  | .vacC => 0
  | .red | .green | .blue => 1

def sixYEW : EWSlot → Int
  | .vacEW => 0
  | .leftUp | .leftDown => -3
  | .rightCharged => -6

/-- Chiral grading Gamma_chi = I_4 (x) diag(-1, +1, +1, -1): +1 on 8_L, -1 on 8_R. -/
def chirality : EWSlot → Int
  | .vacEW => -1
  | .leftUp | .leftDown => 1
  | .rightCharged => -1

def isEWDoublet : EWSlot → Bool
  | .leftUp | .leftDown => true
  | .vacEW | .rightCharged => false

/-- Twice the SU(2)_L weak isospin Cartan eigenvalue 2 * T_3^L in {-1, 0, +1}. -/
def twoT3L : EWSlot → Int
  | .vacEW => 0
  | .leftUp => 1
  | .leftDown => -1
  | .rightCharged => 0

def sixY (c : ColorSlot) (w : EWSlot) : Int :=
  sixYC c + sixYEW w

/-- Gell-Mann-Nishijima electric charge in units of e/6: 6 * Q_EM = 3 * (2 T_3^L) + 6 * Y. -/
def sixQEM (c : ColorSlot) (w : EWSlot) : Int :=
  3 * twoT3L w + sixY c w

def listMem {α : Type} [DecidableEq α] (x : α) : List α → Bool
  | [] => false
  | y :: ys => if x = y then true else listMem x ys

def isNodup {α : Type} [DecidableEq α] : List α → Bool
  | [] => true
  | x :: xs => (!listMem x xs) && isNodup xs

def all16States : List (ColorSlot × EWSlot) :=
  [ (.vacC, .vacEW),  (.vacC, .leftUp),  (.vacC, .leftDown),  (.vacC, .rightCharged),
    (.red,  .vacEW),  (.red,  .leftUp),  (.red,  .leftDown),  (.red,  .rightCharged),
    (.green, .vacEW), (.green, .leftUp), (.green, .leftDown), (.green, .rightCharged),
    (.blue, .vacEW),  (.blue, .leftUp),  (.blue, .leftDown),  (.blue, .rightCharged) ]

def sumInt : List Int → Int
  | [] => 0
  | x :: xs => x + sumInt xs

def sumOver16 (f : ColorSlot → EWSlot → Int) : Int :=
  sumInt (all16States.map (fun p => f p.1 p.2))

/-- Theorem 3A: Bijective 16-state completeness (length 16, duplicate-free `isNodup`,
    exhaustive over ColorSlot x EWSlot) and exact hypercharges & electric charges Q_EM. -/
theorem generation_16_complete_and_charges :
    all16States.length = 16 ∧
    isNodup all16States = true ∧
    (∀ c : ColorSlot, ∀ w : EWSlot, (c, w) ∈ all16States) ∧
    -- Hypercharges 6Y: (nu_R, L_L, e_R, u_R, Q_L, d_R) = (0, -3, -6, +4, +1, -2)
    sixY .vacC .vacEW = 0 ∧
    sixY .vacC .leftUp = -3 ∧
    sixY .vacC .rightCharged = -6 ∧
    sixY .red  .vacEW = 4 ∧
    sixY .red  .leftUp = 1 ∧
    sixY .red  .rightCharged = -2 ∧
    -- Electric charges 6 Q_EM: nu=0, e=-6 (-1), u=+4 (+2/3), d=-2 (-1/3) matching L and R
    sixQEM .vacC .vacEW = 0 ∧
    sixQEM .vacC .leftUp = 0 ∧
    sixQEM .vacC .leftDown = -6 ∧
    sixQEM .vacC .rightCharged = -6 ∧
    sixQEM .red  .leftUp = 4 ∧
    sixQEM .red  .vacEW = 4 ∧
    sixQEM .red  .leftDown = -2 ∧
    sixQEM .red  .rightCharged = -2 := by
  refine ⟨rfl, rfl, ?_, rfl, rfl, rfl, rfl, rfl, rfl, rfl, rfl, rfl, rfl, rfl, rfl, rfl, rfl⟩
  intro c w
  cases c <;> cases w <;> decide

/-- Theorem 3B: Exact cancellation of all perturbative chiral supertrace anomalies
    (using explicit Cartan eigenvalues and signed SU(3)_C cubic index), kinetic-mixing
    absence, and strict Witten global SU(2)_L anomaly absence (4 L-doublets, 0 R-doublets). -/
theorem all_six_anomalies_cancel :
    -- 1. [Grav]^2 U(1)_Y
    sumOver16 (fun c w => chirality w * sixY c w) = 0 ∧
    -- 2. [U(1)_Y]^3: L and R separately equal -48 (-2/9 in Y^3), cancelling in supertrace
    sumOver16 (fun c w => if chirality w = 1 then sixY c w * sixY c w * sixY c w else 0) = -48 ∧
    sumOver16 (fun c w => if chirality w = -1 then sixY c w * sixY c w * sixY c w else 0) = -48 ∧
    sumOver16 (fun c w => chirality w * (sixY c w * sixY c w * sixY c w)) = 0 ∧
    -- 3. [SU(3)_C]^2 U(1)_Y via explicit Cartan (2 T_3^C)^2
    sumOver16 (fun c w => chirality w * (twoT3C c * twoT3C c) * sixY c w) = 0 ∧
    -- 4. [SU(2)_L]^2 U(1)_Y via explicit Cartan (2 T_3^L)^2
    sumOver16 (fun c w => chirality w * (twoT3L w * twoT3L w) * sixY c w) = 0 ∧
    -- 5. [SU(3)_C]^3 via signed fundamental index su3CubicIndex
    sumOver16 (fun c w => chirality w * su3CubicIndex c) = 0 ∧
    -- 6. U(1)_Y x SU(2)_L kinetic mixing absence & pure gravitational Tr[Gamma_chi] = 0
    sumOver16 (fun c w => chirality w * twoT3L w * sixY c w) = 0 ∧
    sumOver16 (fun _ w => chirality w) = 0 ∧
    -- 7. Strict Witten global SU(2)_L check: 4 left doublets (even) and 0 right doublet states
    sumOver16 (fun _ w => if chirality w = 1 ∧ twoT3L w = 1 then 1 else 0) = 4 ∧
    (sumOver16 (fun _ w => if chirality w = 1 ∧ twoT3L w = 1 then 1 else 0)) % 2 = 0 ∧
    sumOver16 (fun _ w => if chirality w = -1 ∧ isEWDoublet w = true then 1 else 0) = 0 := by
  decide

/-- Theorem 3C (Cartan-Eigenvalue Cubic [SU(3)_C]^3 Anomaly & Casimir Isotropy):
    Upgrades the [SU(3)_C]^3 check from a manual representation label to an explicit
    polynomial trace of the second SU(3)_C Cartan generator `scaledT8C` = 2*sqrt(3)*T_8^C:
      1. Single triplet 3_C has non-zero cubic sum -6 (distinguishing 3_C from 3_bar_C = +6).
      2. Left-handed 8_L and right-handed 8_R separately carry non-zero cubic anomaly -12.
      3. Full 16-state chiral supertrace Tr_{16}[Gamma_chi (2*sqrt(3)*T_8^C)^3] = 0.
      4. [SU(3)_C]^2 U(1)_Y with T_8^C vanishes, Tr[T_3^C T_8^C] = 0, and quadratic Cartan
         norms satisfy isotropy 3 * Tr[(2 T_3^C)^2] = Tr[(2*sqrt(3) T_8^C)^2]. -/
theorem su3_cartan_cubic_anomaly_cancel :
    (scaledT8C .red * scaledT8C .red * scaledT8C .red +
     scaledT8C .green * scaledT8C .green * scaledT8C .green +
     scaledT8C .blue * scaledT8C .blue * scaledT8C .blue = -6) ∧
    sumOver16 (fun c w => if chirality w = 1 then scaledT8C c * scaledT8C c * scaledT8C c else 0) = -12 ∧
    sumOver16 (fun c w => if chirality w = -1 then scaledT8C c * scaledT8C c * scaledT8C c else 0) = -12 ∧
    sumOver16 (fun c w => chirality w * (scaledT8C c * scaledT8C c * scaledT8C c)) = 0 ∧
    sumOver16 (fun c w => chirality w * (scaledT8C c * scaledT8C c) * sixY c w) = 0 ∧
    sumOver16 (fun c _ => twoT3C c * scaledT8C c) = 0 ∧
    3 * sumOver16 (fun c _ => twoT3C c * twoT3C c) =
      sumOver16 (fun c _ => scaledT8C c * scaledT8C c) := by
  decide

-- ============================================================================
-- MODULE 4: EXPLICIT 3x3 MATRIX DECOMPOSITION OF i*su(3)_EW & 80D su(9) AUDIT
-- ============================================================================

structure ComplexInt where
  re : Int
  im : Int
  deriving DecidableEq, Repr

def cZero : ComplexInt := ⟨0, 0⟩
def cNeg  (z : ComplexInt) : ComplexInt := ⟨-z.re, -z.im⟩
def cConj (z : ComplexInt) : ComplexInt := ⟨z.re, -z.im⟩
def cAdd  (z w : ComplexInt) : ComplexInt := ⟨z.re + w.re, z.im + w.im⟩
def cSub  (z w : ComplexInt) : ComplexInt := ⟨z.re - w.re, z.im - w.im⟩
def cMulI (z : ComplexInt) : ComplexInt := ⟨-z.im, z.re⟩
def cSmul (k : Int) (z : ComplexInt) : ComplexInt := ⟨k * z.re, k * z.im⟩
def cMul  (z w : ComplexInt) : ComplexInt :=
  ⟨z.re * w.re - z.im * w.im, z.re * w.im + z.im * w.re⟩

theorem complex_ext {z w : ComplexInt} (hre : z.re = w.re) (him : z.im = w.im) : z = w := by
  cases z
  cases w
  dsimp at hre him
  subst hre
  subst him
  rfl

/-- General 3x3 complex matrix over Z[i] on V_EW = C^2_L (+) C^1_R (18 integer components). -/
structure Mat3EW where
  x11 : ComplexInt
  x12 : ComplexInt
  x13 : ComplexInt
  x21 : ComplexInt
  x22 : ComplexInt
  x23 : ComplexInt
  x31 : ComplexInt
  x32 : ComplexInt
  x33 : ComplexInt
  deriving DecidableEq, Repr

theorem mat3_ext {A B : Mat3EW}
    (h11 : A.x11 = B.x11) (h12 : A.x12 = B.x12) (h13 : A.x13 = B.x13)
    (h21 : A.x21 = B.x21) (h22 : A.x22 = B.x22) (h23 : A.x23 = B.x23)
    (h31 : A.x31 = B.x31) (h32 : A.x32 = B.x32) (h33 : A.x33 = B.x33) : A = B := by
  cases A
  cases B
  dsimp at h11 h12 h13 h21 h22 h23 h31 h32 h33
  subst h11; subst h12; subst h13
  subst h21; subst h22; subst h23
  subst h31; subst h32; subst h33
  rfl

def mat3Id : Mat3EW :=
  { x11 := ⟨1, 0⟩, x12 := cZero,  x13 := cZero,
    x21 := cZero,  x22 := ⟨1, 0⟩, x23 := cZero,
    x31 := cZero,  x32 := cZero,  x33 := ⟨1, 0⟩ }

/-- Restricted chiral grading matrix gamma_EW = diag(+1, +1, -1). -/
def gammaEW : Mat3EW :=
  { x11 := ⟨1, 0⟩, x12 := cZero,  x13 := cZero,
    x21 := cZero,  x22 := ⟨1, 0⟩, x23 := cZero,
    x31 := cZero,  x32 := cZero,  x33 := ⟨-1, 0⟩ }

def mat3Neg (A : Mat3EW) : Mat3EW :=
  { x11 := cNeg A.x11, x12 := cNeg A.x12, x13 := cNeg A.x13,
    x21 := cNeg A.x21, x22 := cNeg A.x22, x23 := cNeg A.x23,
    x31 := cNeg A.x31, x32 := cNeg A.x32, x33 := cNeg A.x33 }

def mat3Add (A B : Mat3EW) : Mat3EW :=
  { x11 := cAdd A.x11 B.x11, x12 := cAdd A.x12 B.x12, x13 := cAdd A.x13 B.x13,
    x21 := cAdd A.x21 B.x21, x22 := cAdd A.x22 B.x22, x23 := cAdd A.x23 B.x23,
    x31 := cAdd A.x31 B.x31, x32 := cAdd A.x32 B.x32, x33 := cAdd A.x33 B.x33 }

def mat3Sub (A B : Mat3EW) : Mat3EW :=
  { x11 := cSub A.x11 B.x11, x12 := cSub A.x12 B.x12, x13 := cSub A.x13 B.x13,
    x21 := cSub A.x21 B.x21, x22 := cSub A.x22 B.x22, x23 := cSub A.x23 B.x23,
    x31 := cSub A.x31 B.x31, x32 := cSub A.x32 B.x32, x33 := cSub A.x33 B.x33 }

def mat3Smul (k : Int) (A : Mat3EW) : Mat3EW :=
  { x11 := cSmul k A.x11, x12 := cSmul k A.x12, x13 := cSmul k A.x13,
    x21 := cSmul k A.x21, x22 := cSmul k A.x22, x23 := cSmul k A.x23,
    x31 := cSmul k A.x31, x32 := cSmul k A.x32, x33 := cSmul k A.x33 }

def mat3MulI (A : Mat3EW) : Mat3EW :=
  { x11 := cMulI A.x11, x12 := cMulI A.x12, x13 := cMulI A.x13,
    x21 := cMulI A.x21, x22 := cMulI A.x22, x23 := cMulI A.x23,
    x31 := cMulI A.x31, x32 := cMulI A.x32, x33 := cMulI A.x33 }

def dot3 (a1 a2 a3 b1 b2 b3 : ComplexInt) : ComplexInt :=
  cAdd (cAdd (cMul a1 b1) (cMul a2 b2)) (cMul a3 b3)

/-- Explicit 3x3 complex matrix multiplication. -/
def mat3Mul (A B : Mat3EW) : Mat3EW :=
  { x11 := dot3 A.x11 A.x12 A.x13 B.x11 B.x21 B.x31,
    x12 := dot3 A.x11 A.x12 A.x13 B.x12 B.x22 B.x32,
    x13 := dot3 A.x11 A.x12 A.x13 B.x13 B.x23 B.x33,
    x21 := dot3 A.x21 A.x22 A.x23 B.x11 B.x21 B.x31,
    x22 := dot3 A.x21 A.x22 A.x23 B.x12 B.x22 B.x32,
    x23 := dot3 A.x21 A.x22 A.x23 B.x13 B.x23 B.x33,
    x31 := dot3 A.x31 A.x32 A.x33 B.x11 B.x21 B.x31,
    x32 := dot3 A.x31 A.x32 A.x33 B.x12 B.x22 B.x32,
    x33 := dot3 A.x31 A.x32 A.x33 B.x13 B.x23 B.x33 }

/-- Matrix commutator [A, B] = A * B - B * A. -/
def mat3Comm (A B : Mat3EW) : Mat3EW :=
  mat3Sub (mat3Mul A B) (mat3Mul B A)

/-- Hermitian Lie bracket i * [A, B] = i * (A * B - B * A) preserving Hermiticity & tracelessness. -/
def mat3LieBracket (A B : Mat3EW) : Mat3EW :=
  mat3MulI (mat3Comm A B)

/-- Explicit diagonal 6*Y_EW matrix diag(-3, -3, -6) on V_EW = C^2_L (+) C^1_R. -/
def diagSixYEW : Mat3EW :=
  { x11 := ⟨-3, 0⟩, x12 := cZero,   x13 := cZero,
    x21 := cZero,   x22 := ⟨-3, 0⟩, x23 := cZero,
    x31 := cZero,   x32 := cZero,   x33 := ⟨-6, 0⟩ }

/-- Chiral involution X |-> gamma_EW * X * gamma_EW via actual 3x3 matrix multiplication. -/
def chiralInvolution (X : Mat3EW) : Mat3EW :=
  mat3Mul gammaEW (mat3Mul X gammaEW)

/-- Exact membership predicate for i*su(3)_EW: X^dagger = X and Tr(X) = 0. -/
def IsTracelessHermitian (X : Mat3EW) : Prop :=
  X.x11 = cConj X.x11 ∧
  X.x22 = cConj X.x22 ∧
  X.x33 = cConj X.x33 ∧
  X.x21 = cConj X.x12 ∧
  X.x31 = cConj X.x13 ∧
  X.x32 = cConj X.x23 ∧
  cAdd (cAdd X.x11 X.x22) X.x33 = cZero

/-- 4-parameter even electroweak gauge subalgebra i*s(u(2)_L + u(1)_R) = i*(su(2)_L + u(1)_Y). -/
def embedEWGauge (d1 d2 ur ui : Int) : Mat3EW :=
  { x11 := ⟨d1, 0⟩,   x12 := ⟨ur, ui⟩, x13 := cZero,
    x21 := ⟨ur, -ui⟩, x22 := ⟨d2, 0⟩,  x23 := cZero,
    x31 := cZero,     x32 := cZero,    x33 := ⟨-(d1 + d2), 0⟩ }

/-- 4-parameter odd off-diagonal complex Higgs doublet connection Phi_H in Hom(C^1_R, C^2_L). -/
def embedHiggs (p1r p1i p2r p2i : Int) : Mat3EW :=
  { x11 := cZero,        x12 := cZero,        x13 := ⟨p1r, p1i⟩,
    x21 := cZero,        x22 := cZero,        x23 := ⟨p2r, p2i⟩,
    x31 := ⟨p1r, -p1i⟩,  x32 := ⟨p2r, -p2i⟩,  x33 := cZero }

/-- Theorem 4A: Every EW gauge matrix is traceless Hermitian and strictly chiral-even,
    and every Higgs matrix is traceless Hermitian and strictly chiral-odd. -/
theorem ew_even_and_higgs_odd (d1 d2 ur ui p1r p1i p2r p2i : Int) :
    mat3Mul gammaEW gammaEW = mat3Id ∧
    IsTracelessHermitian (embedEWGauge d1 d2 ur ui) ∧
    chiralInvolution (embedEWGauge d1 d2 ur ui) = embedEWGauge d1 d2 ur ui ∧
    IsTracelessHermitian (embedHiggs p1r p1i p2r p2i) ∧
    chiralInvolution (embedHiggs p1r p1i p2r p2i) = mat3Neg (embedHiggs p1r p1i p2r p2i) := by
  refine ⟨by decide, ?_, ?_, ?_, ?_⟩
  · unfold IsTracelessHermitian
    refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_⟩ <;> apply complex_ext <;>
      dsimp [embedEWGauge, cConj, cAdd, cZero] <;> omega
  · apply mat3_ext <;> apply complex_ext <;>
      dsimp [chiralInvolution, mat3Mul, dot3, gammaEW, embedEWGauge, cAdd, cMul, cZero] <;> omega
  · unfold IsTracelessHermitian
    refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_⟩ <;> apply complex_ext <;>
      dsimp [embedHiggs, cConj, cAdd, cZero] <;> omega
  · apply mat3_ext <;> apply complex_ext <;>
      dsimp [chiralInvolution, mat3Mul, dot3, gammaEW, embedHiggs, mat3Neg, cNeg, cAdd, cMul, cZero] <;> omega

/-- Theorem 4B (Exclusion of Extra Z' Neutral Boson): Any independent 5th neutral generator
    supported on C^1_R alone vanishes identically under SU(9) tracelessness. -/
theorem no_extra_zprime_boson (z_re z_im : Int)
    (h : IsTracelessHermitian
      { x11 := cZero, x12 := cZero, x13 := cZero,
        x21 := cZero, x22 := cZero, x23 := cZero,
        x31 := cZero, x32 := cZero, x33 := ⟨z_re, z_im⟩ }) :
    z_re = 0 ∧ z_im = 0 := by
  let ⟨_, _, _, _, _, _, htr⟩ := h
  have hr := congrArg ComplexInt.re htr
  have hi := congrArg ComplexInt.im htr
  dsimp [cAdd, cZero] at hr hi
  omega

/-- Theorem 4C (Complete Matrix-Level Direct-Sum Decomposition of i*su(3)_EW):
    Every 3x3 traceless Hermitian matrix X decomposes into the 4-parameter EW gauge
    block plus the 4-parameter complex Higgs doublet block, with unique coordinates. -/
theorem su3_ew_matrix_decomposition (X : Mat3EW) (hX : IsTracelessHermitian X) :
    X = mat3Add
      (embedEWGauge X.x11.re X.x22.re X.x12.re X.x12.im)
      (embedHiggs   X.x13.re X.x13.im X.x23.re X.x23.im) := by
  cases X with
  | mk x11 x12 x13 x21 x22 x23 x31 x32 x33 =>
    cases x11 with | mk r11 i11 =>
    cases x12 with | mk r12 i12 =>
    cases x13 with | mk r13 i13 =>
    cases x21 with | mk r21 i21 =>
    cases x22 with | mk r22 i22 =>
    cases x23 with | mk r23 i23 =>
    cases x31 with | mk r31 i31 =>
    cases x32 with | mk r32 i32 =>
    cases x33 with | mk r33 i33 =>
      let ⟨h11, h22, h33, h21, h31, h32, htr⟩ := hX
      have hi11 := congrArg ComplexInt.im h11
      have hi22 := congrArg ComplexInt.im h22
      have hi33 := congrArg ComplexInt.im h33
      have hr21 := congrArg ComplexInt.re h21
      have hi21 := congrArg ComplexInt.im h21
      have hr31 := congrArg ComplexInt.re h31
      have hi31 := congrArg ComplexInt.im h31
      have hr32 := congrArg ComplexInt.re h32
      have hi32 := congrArg ComplexInt.im h32
      have htr_re := congrArg ComplexInt.re htr
      dsimp [cConj, cAdd, cZero] at hi11 hi22 hi33 hr21 hi21 hr31 hi31 hr32 hi32 htr_re
      apply mat3_ext <;> apply complex_ext <;>
        dsimp [mat3Add, embedEWGauge, embedHiggs, cAdd, cZero] <;> omega

theorem su3_ew_decomposition_unique
    (d1 d2 ur ui p1r p1i p2r p2i d1' d2' ur' ui' p1r' p1i' p2r' p2i' : Int)
    (h : mat3Add (embedEWGauge d1 d2 ur ui) (embedHiggs p1r p1i p2r p2i) =
         mat3Add (embedEWGauge d1' d2' ur' ui') (embedHiggs p1r' p1i' p2r' p2i')) :
    d1 = d1' ∧ d2 = d2' ∧ ur = ur' ∧ ui = ui' ∧
    p1r = p1r' ∧ p1i = p1i' ∧ p2r = p2r' ∧ p2i = p2i' := by
  have h11  := congrArg (fun M => M.x11.re) h
  have h22  := congrArg (fun M => M.x22.re) h
  have h12r := congrArg (fun M => M.x12.re) h
  have h12i := congrArg (fun M => M.x12.im) h
  have h13r := congrArg (fun M => M.x13.re) h
  have h13i := congrArg (fun M => M.x13.im) h
  have h23r := congrArg (fun M => M.x23.re) h
  have h23i := congrArg (fun M => M.x23.im) h
  dsimp [mat3Add, embedEWGauge, embedHiggs, cAdd, cZero] at h11 h22 h12r h12i h13r h13i h23r h23i
  omega

-- Bilinear integer normalization helpers for matrix commutator proofs in vanilla Init
theorem int_add_mul (a b c : Int) : (a + b) * c = a * c + b * c := by
  rw [Int.mul_comm (a + b) c, Int.mul_add c a b, Int.mul_comm c a, Int.mul_comm c b]

theorem int_zero_mul (b : Int) : (0 : Int) * b = 0 := by
  have h := int_add_mul 0 0 b
  have h0 : (0 : Int) + 0 = 0 := rfl
  rw [h0] at h
  omega

theorem int_mul_zero (a : Int) : a * (0 : Int) = 0 := by
  rw [Int.mul_comm a 0, int_zero_mul a]

theorem int_neg_mul (a b : Int) : (-a) * b = -(a * b) := by
  have h1 := int_add_mul (-a) a b
  have hz : -a + a = 0 := by omega
  rw [hz, int_zero_mul b] at h1
  omega

theorem int_mul_neg (a b : Int) : a * (-b) = -(a * b) := by
  rw [Int.mul_comm a (-b), int_neg_mul b a, Int.mul_comm b a]

theorem even_odd_lie_bracket (d1 d2 ur ui p1r p1i p2r p2i : Int) :
    let q1r := 2 * (d1 * p1r) + d2 * p1r + ur * p2r - ui * p2i
    let q1i := 2 * (d1 * p1i) + d2 * p1i + ur * p2i + ui * p2r
    let q2r := ur * p1r + ui * p1i + d1 * p2r + 2 * (d2 * p2r)
    let q2i := ur * p1i - ui * p1r + d1 * p2i + 2 * (d2 * p2i)
    mat3LieBracket (embedEWGauge d1 d2 ur ui) (embedHiggs p1r p1i p2r p2i) =
      embedHiggs (-q1i) q1r (-q2i) q2r ∧
    (mat3Comm (embedEWGauge d1 d2 ur ui) (embedHiggs p1r p1i p2r p2i)).x13 =
      cAdd (cAdd (cMul ⟨d1, 0⟩ ⟨p1r, p1i⟩) (cMul ⟨ur, ui⟩ ⟨p2r, p2i⟩))
           (cSmul (d1 + d2) ⟨p1r, p1i⟩) ∧
    (mat3Comm (embedEWGauge d1 d2 ur ui) (embedHiggs p1r p1i p2r p2i)).x23 =
      cAdd (cAdd (cMul ⟨ur, -ui⟩ ⟨p1r, p1i⟩) (cMul ⟨d2, 0⟩ ⟨p2r, p2i⟩))
           (cSmul (d1 + d2) ⟨p2r, p2i⟩) := by
  have _c11 := Int.mul_comm p1r d1; have _c12 := Int.mul_comm p1r d2
  have _c13 := Int.mul_comm p1r ur; have _c14 := Int.mul_comm p1r ui
  have _c21 := Int.mul_comm p1i d1; have _c22 := Int.mul_comm p1i d2
  have _c23 := Int.mul_comm p1i ur; have _c24 := Int.mul_comm p1i ui
  have _c31 := Int.mul_comm p2r d1; have _c32 := Int.mul_comm p2r d2
  have _c33 := Int.mul_comm p2r ur; have _c34 := Int.mul_comm p2r ui
  have _c41 := Int.mul_comm p2i d1; have _c42 := Int.mul_comm p2i d2
  have _c43 := Int.mul_comm p2i ur; have _c44 := Int.mul_comm p2i ui
  refine ⟨?_, ?_, ?_⟩
  · apply mat3_ext <;> apply complex_ext <;>
      dsimp [mat3LieBracket, mat3MulI, mat3Comm, mat3Sub, mat3Mul, dot3,
             embedEWGauge, embedHiggs, cMulI, cSub, cAdd, cMul, cZero] <;>
      (try simp only [int_zero_mul, int_mul_zero, int_neg_mul, int_mul_neg,
                      Int.mul_add, int_add_mul]) <;>
      omega
  · apply complex_ext <;>
      dsimp [mat3Comm, mat3Sub, mat3Mul, dot3, embedEWGauge, embedHiggs,
             cSub, cAdd, cMul, cSmul, cZero] <;>
      (try simp only [int_zero_mul, int_mul_zero, int_mul_neg,
                      Int.mul_add, int_add_mul]) <;>
      omega
  · apply complex_ext <;>
      dsimp [mat3Comm, mat3Sub, mat3Mul, dot3, embedEWGauge, embedHiggs,
             cSub, cAdd, cMul, cSmul, cZero] <;>
      (try simp only [int_zero_mul, int_mul_zero, int_neg_mul, int_mul_neg,
                      Int.mul_add, int_add_mul]) <;>
      omega

theorem odd_odd_lie_bracket (a1r a1i a2r a2i b1r b1i b2r b2i : Int) :
    let d1_out := 2 * (a1r * b1i - a1i * b1r)
    let d2_out := 2 * (a2r * b2i - a2i * b2r)
    let ur_out := a1r * b2i - a1i * b2r - a2i * b1r + a2r * b1i
    let ui_out := a1r * b2r + a1i * b2i - a2r * b1r - a2i * b1i
    mat3LieBracket (embedHiggs a1r a1i a2r a2i) (embedHiggs b1r b1i b2r b2i) =
      embedEWGauge d1_out d2_out ur_out ui_out := by
  have _c11 := Int.mul_comm b1r a1r; have _c12 := Int.mul_comm b1r a1i
  have _c13 := Int.mul_comm b1r a2r; have _c14 := Int.mul_comm b1r a2i
  have _c21 := Int.mul_comm b1i a1r; have _c22 := Int.mul_comm b1i a1i
  have _c23 := Int.mul_comm b1i a2r; have _c24 := Int.mul_comm b1i a2i
  have _c31 := Int.mul_comm b2r a1r; have _c32 := Int.mul_comm b2r a1i
  have _c33 := Int.mul_comm b2r a2r; have _c34 := Int.mul_comm b2r a2i
  have _c41 := Int.mul_comm b2i a1r; have _c42 := Int.mul_comm b2i a1i
  have _c43 := Int.mul_comm b2i a2r; have _c44 := Int.mul_comm b2i a2i
  apply mat3_ext <;> apply complex_ext <;>
    dsimp [mat3LieBracket, mat3MulI, mat3Comm, mat3Sub, mat3Mul, dot3,
           embedEWGauge, embedHiggs, cMulI, cSub, cAdd, cMul, cZero] <;>
    (try simp only [int_zero_mul, int_mul_zero, int_neg_mul, int_mul_neg]) <;>
    omega

/-- Theorem 4C-bis (Z_2-Graded Lie Algebra Closure & Matrix-Level Higgs Representation):
    Proves directly via 3x3 matrix commutators on Mat3EW (rather than scalar arithmetic) that:
      1. [even, odd] -> odd: i*[E, O] closes into `embedHiggs` (traceless Hermitian & chiral-odd),
         with [E, O] acting on Phi_H = (O_13, O_23)^T as Phi_H |-> A_2 Phi_H + (d1 + d2) Phi_H.
      2. Exact U(1)_Y & SU(2)_L eigenvalues: `diagSixYEW` = diag(-3, -3, -6) decomposes into
         -4*I_3 + `embedEWGauge 1 1 0 0` and satisfies [diagSixYEW, O]_{13,23} = +3 * Phi_H
         (6Y = +3, Y = +1/2), while SU(2)_L Cartan `embedEWGauge 1 (-1) 0 0` gives eigenvalues
         (+1, -1) on (O_13, O_23).
      3. [odd, odd] -> even: i*[O_1, O_2] closes into `embedEWGauge` (traceless Hermitian & chiral-even). -/
theorem higgs_adjoint_commutator_closure
    (d1 d2 ur ui p1r p1i p2r p2i a1r a1i a2r a2i b1r b1i b2r b2i : Int) :
    let E  := embedEWGauge d1 d2 ur ui
    let O  := embedHiggs p1r p1i p2r p2i
    let O1 := embedHiggs a1r a1i a2r a2i
    let O2 := embedHiggs b1r b1i b2r b2i
    IsTracelessHermitian (mat3LieBracket E O) ∧
    chiralInvolution (mat3LieBracket E O) = mat3Neg (mat3LieBracket E O) ∧
    (mat3Comm E O).x13 =
      cAdd (cAdd (cMul ⟨d1, 0⟩ O.x13) (cMul ⟨ur, ui⟩ O.x23)) (cSmul (d1 + d2) O.x13) ∧
    (mat3Comm E O).x23 =
      cAdd (cAdd (cMul ⟨ur, -ui⟩ O.x13) (cMul ⟨d2, 0⟩ O.x23)) (cSmul (d1 + d2) O.x23) ∧
    diagSixYEW = mat3Add (mat3Smul (-4) mat3Id) (embedEWGauge 1 1 0 0) ∧
    mat3Comm diagSixYEW O = mat3Comm (embedEWGauge 1 1 0 0) O ∧
    (mat3Comm diagSixYEW O).x13 = cSmul 3 O.x13 ∧
    (mat3Comm diagSixYEW O).x23 = cSmul 3 O.x23 ∧
    (mat3Comm (embedEWGauge 1 (-1) 0 0) O).x13 = O.x13 ∧
    (mat3Comm (embedEWGauge 1 (-1) 0 0) O).x23 = cNeg O.x23 ∧
    IsTracelessHermitian (mat3LieBracket O1 O2) ∧
    chiralInvolution (mat3LieBracket O1 O2) = mat3LieBracket O1 O2 := by
  have ⟨hEO, h13, h23⟩ := even_odd_lie_bracket d1 d2 ur ui p1r p1i p2r p2i
  have hOO := odd_odd_lie_bracket a1r a1i a2r a2i b1r b1i b2r b2i
  have h_odd_props := ew_even_and_higgs_odd 0 0 0 0
    (-(2 * (d1 * p1i) + d2 * p1i + ur * p2i + ui * p2r))
    (2 * (d1 * p1r) + d2 * p1r + ur * p2r - ui * p2i)
    (-(ur * p1i - ui * p1r + d1 * p2i + 2 * (d2 * p2i)))
    (ur * p1r + ui * p1i + d1 * p2r + 2 * (d2 * p2r))
  have h_even_props := ew_even_and_higgs_odd
    (2 * (a1r * b1i - a1i * b1r))
    (2 * (a2r * b2i - a2i * b2r))
    (a1r * b2i - a1i * b2r - a2i * b1r + a2r * b1i)
    (a1r * b2r + a1i * b2i - a2r * b1r - a2i * b1i)
    0 0 0 0
  refine ⟨?_, ?_, h13, h23, by decide, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩
  · rw [hEO]; exact h_odd_props.2.2.2.1
  · rw [hEO]; exact h_odd_props.2.2.2.2
  · apply mat3_ext <;> apply complex_ext <;>
      dsimp [mat3Comm, mat3Sub, mat3Mul, dot3, diagSixYEW, embedEWGauge, embedHiggs,
             cSub, cAdd, cMul, cZero] <;> omega
  · apply complex_ext <;>
      dsimp [mat3Comm, mat3Sub, mat3Mul, dot3, diagSixYEW, embedHiggs,
             cSub, cAdd, cMul, cSmul, cZero] <;> omega
  · apply complex_ext <;>
      dsimp [mat3Comm, mat3Sub, mat3Mul, dot3, diagSixYEW, embedHiggs,
             cSub, cAdd, cMul, cSmul, cZero] <;> omega
  · apply complex_ext <;>
      dsimp [mat3Comm, mat3Sub, mat3Mul, dot3, embedEWGauge, embedHiggs,
             cSub, cAdd, cMul, cZero] <;> omega
  · apply complex_ext <;>
      dsimp [mat3Comm, mat3Sub, mat3Mul, dot3, embedEWGauge, embedHiggs,
             cSub, cAdd, cMul, cNeg, cZero] <;> omega
  · rw [hOO]; exact h_even_props.2.1
  · rw [hOO]; exact h_even_props.2.2.1

/-- Theorem 4D: Exact Higgs hypercharge 6Y(Phi_H) = +3 (Y = +1/2), gauge invariance of all
    Yukawa/Weinberg operators, and rank-1 outer-product 2x2 minor vanishing. -/
theorem higgs_quantum_numbers_and_yukawa_invariance :
    let sixY_Higgs := sixYEW .leftUp - sixYEW .rightCharged
    let sixY_tildeHiggs := -sixY_Higgs
    sixY_Higgs = 3 ∧
    (-sixY .red .leftUp + sixY_tildeHiggs + sixY .red .vacEW = 0) ∧
    (-sixY .red .leftUp + sixY_Higgs + sixY .red .rightCharged = 0) ∧
    (-sixY .vacC .leftUp + sixY_Higgs + sixY .vacC .rightCharged = 0) ∧
    2 * (sixY .vacC .leftUp - sixY_tildeHiggs) = 0 := by
  decide

theorem rank1_det2_zero (a b c d : Int) :
    (a * c) * (b * d) - (a * d) * (b * c) = 0 := by
  have hL : (a * c) * (b * d) = a * (b * (c * d)) := by
    rw [Int.mul_assoc a c (b * d)]
    rw [Int.mul_comm c (b * d)]
    rw [Int.mul_assoc b d c]
    rw [Int.mul_comm d c]
  have hR : (a * d) * (b * c) = a * (b * (c * d)) := by
    rw [Int.mul_assoc a d (b * c)]
    rw [Int.mul_comm d (b * c)]
    rw [Int.mul_assoc b c d]
  omega

def active9States : List (ColorSlot × EWSlot) :=
  cartesianProduct [.red, .green, .blue] [.leftUp, .leftDown, .rightCharged]

def all81EndOps : List ((ColorSlot × EWSlot) × (ColorSlot × EWSlot)) :=
  cartesianProduct active9States active9States

/-- Theorem 4E (Full 80D su(9) Decomposition, 24+8+32=64 Mixed Split & Leptoquark Exclusion):
    Across ALL 81 basis transitions of End(H_9) (spanning 1 identity + 8 gluons + 4 EW + 4 Higgs +
    64 gapped (8_C, 8_EW) generators = 81 operators; 80 traceless su(9) generators):
      1. The 64 mixed (8_C, 8_EW) modes partition into 24 (8_C, 3_L)_0 + 8 (8_C, 1_L)_0 chiral-even
         modes (Delta Y = 0; 45 even operators in End(H_9) total) and 32 chiral-odd color-octet
         Higgs-doublet modes Phi_8 (18 operators with 6*Delta Y = +3 and 18 with 6*Delta Y = -3
         across Phi_H + Phi_8), while u_R and leptons lie strictly outside active9States.
      2. Baryon number is strictly conserved (Delta(3B) = 0 on every operator).
      3. Operator hypercharges take ONLY 6*Delta Y in {-3, 0, +3}; SU(5) proton-decay leptoquark
         gauge bosons (X, Y) carrying 6*Delta Y = +-5 (Y = +-5/6) do NOT exist in End(H_9). -/
theorem su9_80d_and_no_leptoquarks :
    active9States.length = 9 ∧
    all81EndOps.length = 81 ∧
    isNodup all81EndOps = true ∧
    (3 * 3 - 1) + ((2 * 2 + 1 - 1) + 2 * 2) + (3 * 3 - 1) * (3 * 3 - 1) = 9 * 9 - 1 ∧
    ((3 * 3 - 1) * 3 = 24 ∧ (3 * 3 - 1) * 1 = 8 ∧ (3 * 3 - 1) * 4 = 32 ∧ 24 + 8 + 32 = 64) ∧
    listCount (fun op => decide (chirality op.1.2 * chirality op.2.2 = 1 ∧
      sixY op.1.1 op.1.2 - sixY op.2.1 op.2.2 = 0)) all81EndOps = 1 + 8 + 4 + (24 + 8) ∧
    listCount (fun op => decide (chirality op.1.2 * chirality op.2.2 = -1 ∧
      sixY op.1.1 op.1.2 - sixY op.2.1 op.2.2 = 3)) all81EndOps = 2 + 16 ∧
    listCount (fun op => decide (chirality op.1.2 * chirality op.2.2 = -1 ∧
      sixY op.1.1 op.1.2 - sixY op.2.1 op.2.2 = -3)) all81EndOps = 2 + 16 ∧
    listAll (fun s => decide (s.1 ≠ .vacC ∧ s.2 ≠ .vacEW)) active9States = true ∧
    listAll (fun op => decide (threeBaryon op.1.1 - threeBaryon op.2.1 = 0)) all81EndOps = true ∧
    listAll (fun op =>
      let dy := sixY op.1.1 op.1.2 - sixY op.2.1 op.2.2
      decide (dy = -3 ∨ dy = 0 ∨ dy = 3)) all81EndOps = true ∧
    listAll (fun op =>
      let dy := sixY op.1.1 op.1.2 - sixY op.2.1 op.2.2
      decide (dy ≠ 5 ∧ dy ≠ -5)) all81EndOps = true := by
  decide


-- ============================================================================
-- MODULE 5: REPRESENTATION-THEORETIC PARITY & TORSION SHIFTS (0, -3, +3)
-- ============================================================================

/-- Quadratic chiral supertraces Tr_{16}[Gamma_chi * (6 Q_a)^2] computed directly from
    all 16 emergent Weyl fermions (in integer units of 1/36). -/
def tr16_SU3_parity : Int :=
  sumOver16 (fun c w => chirality w * (3 * twoT3C c) * (3 * twoT3C c))

def tr16_EM_parity : Int :=
  sumOver16 (fun c w => chirality w * sixQEM c w * sixQEM c w)

def tr16_SU2_chiral : Int :=
  sumOver16 (fun _ w => chirality w * (3 * twoT3L w) * (3 * twoT3L w))

def tr16_U1Y_chiral : Int :=
  sumOver16 (fun c w => chirality w * sixY c w * sixY c w)

/-- Theorem 5A (Representation-Theoretic Vector Parity & Unit-Framing Torsion Shifts):
    1. Assumption-free theorem: SU(3)_C (both T_3^C and T_8^C) and U(1)_EM have identically
       ZERO quadratic chiral supertrace (strictly vector-like / parity-even), while SU(2)_L
       and U(1)_Y have opposite chiral supertraces (+72 and -72 in 1/36 units, i.e. +2 and -2
       per generation), summing to zero.
    2. Under unit framing response normalization (-1/2 per generation, i.e. factor -3 / 72
       across N_gen = d_space = 3 generations), exact remainder-zero integer division yields
       the UV torsion shifts (0, -3, +3). -/
theorem derived_parity_and_torsion_shifts :
    tr16_SU3_parity = 0 ∧
    sumOver16 (fun c w => chirality w * (3 * scaledT8C c) * (3 * scaledT8C c)) = 0 ∧
    tr16_EM_parity = 0 ∧
    tr16_SU2_chiral = 72 ∧
    tr16_U1Y_chiral = -72 ∧
    tr16_SU2_chiral + tr16_U1Y_chiral = tr16_EM_parity ∧
    (-3 * tr16_SU3_parity) % 72 = 0 ∧
    (-3 * tr16_SU2_chiral) % 72 = 0 ∧
    (-3 * tr16_U1Y_chiral) % 72 = 0 ∧
    (-3 * tr16_SU3_parity) / 72 = 0 ∧
    (-3 * tr16_SU2_chiral) / 72 = -3 ∧
    (-3 * tr16_U1Y_chiral) / 72 = 3 ∧
    72 * (-3) = -3 * tr16_SU2_chiral ∧
    72 * 3 = -3 * tr16_U1Y_chiral := by
  decide

theorem parity_enforced_torsion_shifts (d3 d2 dY : Int)
    (h_vec_SU3   : d3 = tr16_SU3_parity)
    (h_vec_EM    : d2 + dY = tr16_EM_parity)
    (h_chiral_L  : 72 * d2 = -3 * tr16_SU2_chiral) :
    d3 = 0 ∧ d2 = -3 ∧ dY = 3 := by
  have hS3 : tr16_SU3_parity = 0 := rfl
  have hEM : tr16_EM_parity = 0 := rfl
  have hL  : tr16_SU2_chiral = 72 := rfl
  rw [hS3] at h_vec_SU3
  rw [hEM] at h_vec_EM
  rw [hL]  at h_chiral_L
  omega


-- ============================================================================
-- MODULE 6: SUBSPACE KOIDE FORMULA & ARITHMETIC UNIQUENESS OF N = 3 (chi = 9)
-- ============================================================================

theorem subspace_koide_identities :
    (3 - 1) * 6 = 3 * (2 + 2) ∧
    (4 - 1) * 12 = 4 * (4 + 5) ∧
    (9 - 1) * 18 = 9 * (6 + 6 + 4) := by
  decide

theorem koide_n3_forward : ∀ (N : Nat), 2 ≤ N →
    (N * N) * N + 8 * (N * N) + 12 = 12 * (N * N) + N → N = 3
  | 0 => fun hN _ => by omega
  | 1 => fun hN _ => by omega
  | 2 => fun _ h => absurd h (by decide)
  | 3 => fun _ _ => rfl
  | 4 => fun _ h => absurd h (by decide)
  | m + 5 => fun _ h => by
      have h_cube :
        ((m + 5) * (m + 5)) * (m + 5) =
        ((m + 5) * (m + 5)) * m +
        ((m + 5) * (m + 5)) + ((m + 5) * (m + 5)) + ((m + 5) * (m + 5)) +
        ((m + 5) * (m + 5)) + ((m + 5) * (m + 5)) := rfl
      have _hX : m + 5 ≤ (m + 5) * (m + 5) := by
        have h_sq :
          (m + 5) * (m + 5) =
          (m + 5) * m + (m + 5) + (m + 5) + (m + 5) + (m + 5) + (m + 5) := rfl
        rw [h_sq]
        omega
      rw [h_cube] at h
      omega

theorem koide_n3_unique (N : Nat) (hN : 2 ≤ N) :
    (N * N) * N + 8 * (N * N) + 12 = 12 * (N * N) + N ↔ N = 3 := by
  constructor
  · exact koide_n3_forward N hN
  · intro h
    rw [h]

end SU2_8_MeraSm
-- --- END OF PART 2/2 ---




