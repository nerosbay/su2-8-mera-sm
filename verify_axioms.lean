/-
  Axiom Audit Script for SU(2)_8 MERA-SM (v1.0.0)
  ===============================================
  Usage (from repository root):
    lake build
    lake env lean verify_axioms.lean

  Prints the axiom dependencies of all 30 formal theorems in `su2_8_mera_sm.lean`,
  confirming complete absence of `sorryAx` and any custom axioms.
-/
import su2_8_mera_sm

-- Module 1: Uniqueness, Ring Axioms & Exact Quantum Dimensions
#print axioms SU2_8_MeraSm.odd_composite_min_without_flw
#print axioms SU2_8_MeraSm.k8_chi9_admissible
#print axioms SU2_8_MeraSm.admissible_min_unique
#print axioms SU2_8_MeraSm.admissible_gap_9_to_15
#print axioms SU2_8_MeraSm.canonical_subspace_ranks
#print axioms SU2_8_MeraSm.zcyclo10_comm_ring_laws
#print axioms SU2_8_MeraSm.su2_8_exact_quantum_dimensions

-- Module 2: SU(9) Tracelessness, Rational Quantization & Cyclic Z_6 Group
#print axioms SU2_8_MeraSm.su9_traceless_forces_dR
#print axioms SU2_8_MeraSm.rational_phase_forces_z6_quantization
#print axioms SU2_8_MeraSm.rational_phase_exact_multiples
#print axioms SU2_8_MeraSm.z6_kernel_iff_all16
#print axioms SU2_8_MeraSm.z6_cyclic_group_isomorphism
#print axioms SU2_8_MeraSm.z6_generator_exact_order_six
#print axioms SU2_8_MeraSm.z6_kernel_unique_per_phase

-- Module 3: Bijective 16-Fermion Space, Q_EM & All 6 Anomaly Cancellations
#print axioms SU2_8_MeraSm.generation_16_complete_and_charges
#print axioms SU2_8_MeraSm.all_six_anomalies_cancel
#print axioms SU2_8_MeraSm.su3_cartan_cubic_anomaly_cancel

-- Module 4: 3x3 Matrix Decomposition, Lie Bracket Closure & 80D su(9) Audit
#print axioms SU2_8_MeraSm.ew_even_and_higgs_odd
#print axioms SU2_8_MeraSm.no_extra_zprime_boson
#print axioms SU2_8_MeraSm.su3_ew_matrix_decomposition
#print axioms SU2_8_MeraSm.su3_ew_decomposition_unique
#print axioms SU2_8_MeraSm.higgs_adjoint_commutator_closure
#print axioms SU2_8_MeraSm.higgs_quantum_numbers_and_yukawa_invariance
#print axioms SU2_8_MeraSm.rank1_det2_zero
#print axioms SU2_8_MeraSm.su9_80d_and_no_leptoquarks

-- Module 5: Representation-Theoretic Parity & Torsion Shifts
#print axioms SU2_8_MeraSm.derived_parity_and_torsion_shifts
#print axioms SU2_8_MeraSm.parity_enforced_torsion_shifts

-- Module 6: Subspace Koide Formula & Arithmetic Uniqueness of N = 3
#print axioms SU2_8_MeraSm.subspace_koide_identities
#print axioms SU2_8_MeraSm.koide_n3_forward
#print axioms SU2_8_MeraSm.koide_n3_unique