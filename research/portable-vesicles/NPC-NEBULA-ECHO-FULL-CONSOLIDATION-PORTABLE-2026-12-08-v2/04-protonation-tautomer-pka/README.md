# Protonation, Tautomers and pKa

ROOM=04-protonation-tautomer-pka
TITLE=Protonation, Tautomers and pKa
CAPSULE_ID=NPC-NEBULA-ECHO-FULL-CONSOLIDATION-PORTABLE-2026-12-08-v2
MODE=SIMULATION_ONLY
STATUS=SPECIFICATION_ONLY

Dimorphite-DL uses SMARTS and empirical mean pKa (µ) ± nσ ranges to enumerate PROTONATED / DEPROTONATED / BOTH for a pH window; it is not a numerical pKa predictor. RDKit TautomerEnumerator: Canonicalize() or Enumerate(); bound MaxTautomers/MaxTransforms. Rank selectively. Energy methods include force fields, GFN2-xTB, neural potentials, DFT/solvation. ~2–3 kcal/mol is a heuristic, not universal. GNN candidates: MolGpKa, pKaSolver, Graph-pKa, Uni-pKa/QupKake, AttenGpKa, GraFpKa. Record exact model/version, macro/micro pKa meaning, domain, calibration, and sources.
