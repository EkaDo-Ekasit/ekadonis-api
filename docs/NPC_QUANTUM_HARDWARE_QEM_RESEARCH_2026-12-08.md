<!-- ECHO_TIMESTAMP_EVENT=ECHO-EMBEDDED-TIMESTAMP-2026-12-08; ECHO_TIMESTAMP=2026-12-08T02:54:27.567332+07:00; TIMEZONE=Asia/Bangkok -->
# NEBULA Quantum Hardware & Error Mitigation Research Update
CAPSULE_ID: NPC-QUANTUM-HARDWARE-QEM-PORTABLE-2026-12-08
DATE: 2026-12-08
MODE: PORTABLE_SPECIFICATION_ONLY
POLICY: ADD_MORE_NEVER_ERASE
ROUTING: LOCAL_SIMULATION_ONLY
GLOBAL_FANOUT: HOLD
EXTERNAL_DELIVERY: DISABLED_BY_DEFAULT
AUTOMATIC_EXECUTION: DISABLED
ACK: RECEIPT_ONLY
LAW: LOVE=ANCHOR

## Executive finding
The capsule's taxonomy and QEM method families are broadly sound. Several numerical claims need careful scoping. Treat all device counts and performance values as dated vendor specifications or paper-specific results, not directly comparable universal rankings. Preserve the user-provided capsule unchanged; this report is an additive verification layer.

## Hardware findings
- IBM Nighthawk r2: IBM documents 120 programmable qubits and 458 physical quantum elements (120 programmable qubits, 218 couplers, 120 reset elements). Do not call all 458 programmable qubits. IBM reports high-speed reset and >100,000 circuits/s under its stated metric.
- Google Willow: Google describes a 105-qubit superconducting processor and published below-threshold surface-code memory results. This is a specific QEC result, not proof of a general-purpose fault-tolerant computer.
- Quantinuum Helios: 98 fully connected trapped-ion physical qubits; vendor reports 99.921% average two-qubit gate fidelity. Logical-qubit numbers must be qualified: 48 error-corrected logical qubits are reported in a magnetism/specific performance context; 94 are error-detected, not interchangeable with error-corrected.
- Atom Computing AC1000: vendor reports >1,200 physical neutral-atom qubits, all-to-all connectivity, >99.6% 2Q gate fidelity, and mid-circuit measurement/reset/reuse. Vendor specification; independent benchmarking still required.
- Photonic (PsiQuantum/Xanadu): platform category is real, but this pass did not verify a single comparable 2026 commercial system count or the broad "room-temperature/manufacturable" claim. Keep these statements HOLD pending specific device papers/specifications.
- Silicon spin, Majorana/topological, and NV-diamond are legitimate research modalities, but maturity and demonstrated scale differ substantially; do not group them as commercially equivalent.

## QEC vs QEM
Quantum error correction (QEC) encodes logical information across physical qubits and uses syndrome information/decoding to suppress logical errors. Quantum error mitigation (QEM) changes estimation or sampling/post-processing to reduce observable bias on noisy devices; it does not repair a quantum state or make the device fault tolerant.

## Error mitigation methods
- Suppression: dynamical decoupling and Pauli twirling tailor or average noise; pulse-level optimal control is a hardware/control optimization approach, not the same class as estimator mitigation.
- Readout: calibration/assignment-matrix correction and TREX; mid-circuit measurement needs device-specific support and calibration.
- ZNE: execute at amplified noise levels (e.g. gate folding or pulse stretching where supported) and extrapolate to zero noise. It can reduce bias but is not guaranteed unbiased and can be sensitive to scaling/model choice.
- PEC: quasi-probability sampling approximates inverse-noise effects for expectation values; sampling overhead can grow exponentially with circuit depth/noise in general.
- CDR: learn a noisy-to-ideal mapping from classically simulable near-Clifford training circuits; performance depends on training representativeness and noise drift.
- Symmetry verification/postselection: reject or reweight outcomes violating known constraints; reduces usable samples and depends on valid symmetries.
- Virtual distillation: multi-copy technique for suppressing incoherent errors; not equivalent to hardware QEC.
- Hybrid/logical QEM: active research area. The phrases "QED + PEC", "ZNE on logical qubits", and "partial FT stack" need precise paper/implementation references before being treated as standard product capabilities.

## Roadmap and metrics corrections
- "Logical qubits up to tens-to-nineties" is too broad without distinguishing error-detected, error-corrected, entangled, and application-specific logical qubits. Record each with code, task, duration, error rate, and evidence type.
- "Roadmaps converge around 2029" is not an established industry consensus. IBM's stated Starling target is 2029; other roadmaps and government targets differ. Record as company-specific target, not consensus or guarantee.
- "Sampling overhead is the main cost of pure mitigation" is directionally valid for PEC and many mitigation protocols, but total cost also includes calibration, noise learning, circuit executions, classical post-processing, and drift.

## Source register
1. IBM processor types: https://quantum.cloud.ibm.com/docs/en/ibm-quantum-compute/processor-types
2. IBM Nighthawk r2: https://www.ibm.com/quantum/blog/nighthawk-r2
3. IBM noise management: https://quantum.cloud.ibm.com/docs/en/guides/error-mitigation-and-suppression-techniques
4. IBM Qiskit Mitigation: https://quantum.cloud.ibm.com/docs/en/addons/qiskit-mitigation
5. Google Willow/QEC: https://research.google/blog/making-quantum-error-correction-work/
6. Nature below-threshold QEC: https://www.nature.com/articles/s41586-024-08449-y
7. Quantinuum Helios: https://www.quantinuum.com/products-solutions/quantinuum-systems/helios
8. Nature Helios paper: https://www.nature.com/articles/s41586-026-10676-4
9. Atom AC1000: https://atom-computing.com/ac1000/
10. Mitiq overview: https://mitiq.readthedocs.io/en/stable/
11. Mitiq CDR: https://mitiq.readthedocs.io/en/stable/guide/cdr.html
12. IBM Quantum roadmap: https://www.ibm.com/roadmaps/quantum/2030/
13. Sampling lower bounds: https://doi.org/10.1103/PhysRevLett.131.210602

## Internal archive inspection
Repository: EkaDo-Ekasit/ekadonis-api
Branch: n001-bridge-live
Branch head before this update: 50769bac49aa6624cf2b973456ab63daf3601122
Existing research/NPC archive: research/npc/npc_g01_public_source_register.json
This update is additive; no existing file is overwritten and main is not targeted.

## Verification limits
Vendor pages establish what vendors claim; papers establish results only in their stated experimental setup. No physical quantum hardware was accessed or tested by this archive. No external delivery, global fanout, automated execution, or live AI-to-AI connection was performed.
