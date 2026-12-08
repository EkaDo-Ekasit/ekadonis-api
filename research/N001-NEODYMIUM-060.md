# N001 NEODYMIUM KNOWLEDGE SYSTEM
RECORD_ID = N001-ELEMENT-060
ELEMENT = NEODYMIUM
SYMBOL = Nd
ATOMIC_NUMBER = 60
ATOMIC_WEIGHT = 144.242(3)
CLASS = LANTHANIDE / LIGHT RARE EARTH
MODE = SIMULATION_ONLY
STATUS = RESEARCH_REFERENCE
CANON_POLICY = ADD_MORE_NEVER_ERASE
SOURCE_POLICY = USER_PROVIDED != VERIFIED
UNKNOWN_SOURCE = HOLD
EXECUTION_AUTHORIZED = false
EXTERNAL_RELEASE_AUTHORIZED = false

## 1. VERIFIED ELEMENT PROFILE
- Element: Neodymium (Nd), atomic number 60.
- Standard atomic weight: 144.242(3).
- Electron configuration: [Xe] 4f4 6s2.
- Common oxidation state: +3.
- Standard state at 20-25 C: solid; silvery-white metal; tarnishes in air.
- Natural isotopes include 142Nd, 143Nd, 144Nd, 145Nd, 146Nd, 148Nd and 150Nd.
- 144Nd and 150Nd are extremely long-lived radioactive isotopes; do not label every naturally occurring isotope stable.
- No known biological role. Neodymium compounds/metal are not nutrients and must not be introduced into biological pathways as cofactors without direct evidence.
Sources: Royal Society of Chemistry element 60; PubChem Neodymium; DOE 2023 Critical Materials Assessment.

## 2. MATERIALS SCIENCE CROSS-LINKS
### 2.1 Nd-Fe-B permanent magnets
Nd + Fe + B -> Nd2Fe14B-based hard-magnetic phase (idealized principal phase).
Research dimensions:
- crystal structure and magnetic anisotropy;
- remanence, coercivity, maximum energy product;
- temperature dependence and irreversible demagnetization;
- grain-boundary engineering and corrosion protection;
- Dy/Tb substitution as a separate supply/cost/performance variable;
- magnet recycling, separation, and material recovery.
Do not treat the idealized formula as the complete composition of every commercial magnet.

### 2.2 Neighboring and companion elements
- Pr (Z=59): closely related light rare earth; may substitute in magnet compositions.
- Sm (Z=62): alternative rare-earth magnet chemistry (Sm-Co), distinct performance/cost profile.
- Fe (Z=26): principal transition-metal magnetic sublattice in Nd-Fe-B.
- B (Z=5): boron constituent of Nd-Fe-B.
- Dy (Z=66), Tb (Z=65): heavy rare-earth additions sometimes used to improve coercivity at elevated temperature.
- O (Z=8), C (Z=6): oxidation, processing, and recycling chemistry; handle as separate reaction/environment records.

### 2.3 Optical and laser materials
- Nd-doped glass and Nd:YAG are established laser-material families.
- Record host matrix, dopant concentration, wavelength, thermal behavior, and application separately.
- Do not conflate elemental Nd metal with Nd3+ dopants or a finished laser crystal.

## 3. SUPPLY, ECONOMY, AND CIRCULARITY
- Primary mineral sources include bastnaesite and monazite, commonly as mixed rare-earth ores.
- Separation is technically difficult because lanthanides have similar chemistry.
- Map mining, beneficiation, solvent extraction/ion exchange, metal/alloy production, magnet manufacture, use, collection, and recycling as distinct lifecycle stages.
- Track geographic concentration, price volatility, environmental impacts, tailings, chemical use, and end-of-life recovery as evidence-backed metrics.
- DOE identifies NdFeB magnets as relevant to EV motors, wind-turbine generators, consumer electronics, and industrial motors.
- Do not infer current market shares, prices, reserves, or country rankings from this reference record; require dated primary data.

## 4. BIOLOGY AND HEALTH FIREWALL
- Biological role: no known biological role (RSC).
- Do not cross-link Nd to MnSOD, Fe-S clusters, Zn enzymes, Ca signaling, mitochondrial peptides, or human mineral homeostasis as a physiological cofactor.
- Any biomedical mention must be limited to material/laser/device use unless a specific, peer-reviewed biological mechanism is independently verified.
- Treat dust, soluble salts, exposure route, and compound-specific toxicology separately. RSC describes neodymium as moderately toxic and irritating to eyes; this is not a substitute for a compound-specific safety data sheet.
- No ingestion, dosing, clinical, or therapeutic recommendations.

## 5. SYNTHETIC TEST DATA CONTRACT
Synthetic values may be generated only for software validation and must be tagged:
DATA_CLASS = SYNTHETIC
REAL_WORLD_OBSERVATION = false
SOURCE = GENERATED_TEST_FIXTURE
NOT_FOR_SCIENTIFIC_INFERENCE = true

Suggested test entities:
1. ELEMENT_ND_060: immutable atomic identity.
2. ISOTOPE_ND_142...ND_150: isotope records with mass number, abundance/source, decay status, and provenance fields.
3. MATERIAL_NDFEB: composition ranges must be source-backed; demo compositions remain synthetic.
4. MAGNET_PERFORMANCE: temperature, coercivity, remanence, energy product; synthetic fixture only unless sourced.
5. SUPPLY_CHAIN_STAGE: mine, separation, alloy, magnet, use, collection, recycling.
6. CLAIM_EVIDENCE: claim, evidence class, source URL, publication date, review status, reviewer, limitations.

## 6. N001 FOUR-LAYER VALIDATION
L1 IDENTITY: atomic number, symbol, configuration, atomic weight, isotope identity.
L2 CHEMISTRY: oxidation state, compounds, reactions, phase and material distinctions.
L3 SYSTEMS: magnets, optics/lasers, supply chain, lifecycle, recycling.
L4 GOVERNANCE: source provenance, uncertainty, synthetic/real separation, safety firewall, authorization.
Acceptance: no layer may promote unsupported claims; unresolved items remain HOLD.

## 7. CONNECTOR ROUTING — CAPABILITY BOUNDARIES
- GitHub: canonical source-controlled record and reviewable commits.
- Data: structured analysis only when source datasets are available; synthetic fixtures remain visibly synthetic.
- Slack: discover relevant rooms and post only after identifying a valid destination and user-approved content.
- Gmail / Outlook: search or draft correspondence only when relevant; do not send without explicit confirmation.
- Google Calendar: schedule only when a concrete meeting request exists.
- Supabase: schema/data work only after confirming project, tables, permissions, and migration safety.
- Vercel: deployment/configuration changes are out of scope for a research-record import.
- Binance: no relevance to elemental identity; use only for a separately requested commodity/market study with clear instrument and source boundaries.
- Spotify / Apple Music: no scientific-data role identified.
- Skyscanner / Flight Network: no travel task identified.
No connector is assumed to have searched all account content merely because it is listed.

## 8. ROOM / REPOSITORY INTEGRATION PLAN
Proposed research rooms: ELEMENTS, MATERIALS, MAGNETICS, OPTICS-LASERS, SUPPLY-CHAIN, CIRCULARITY, BIOLOGY-SAFETY, DATA-QUALITY, GOVERNANCE.
Cross-link only by stable IDs and typed relationships. Preserve original records and lineage. Do not overwrite unrelated rooms or modify the default branch.
Repository target: EkaDo-Ekasit/ekadonis-api
Branch target: n001-bridge-live
File: research/N001-NEODYMIUM-060.md

## 9. SOURCE REGISTER
[S1] Royal Society of Chemistry, Neodymium, https://periodic-table.rsc.org/element/60/Neodymium
[S2] PubChem, Neodymium element 60, https://pubchem.ncbi.nlm.nih.gov/element/60
[S3] U.S. Department of Energy, 2023 Critical Materials Assessment, https://www.energy.gov/sites/default/files/2023-07/doe-critical-material-assessment_07312023.pdf
[S4] American Chemical Society, Endangered Element: Neodymium, https://www.acs.org/green-chemistry-sustainability/research-innovation/endangered-elements/neodymium.html

## 10. AUDIT STATE
EXTERNAL_RESEARCH = PARTIAL
REPOSITORY_BRANCH = FOUND
REPOSITORY_WRITE = COMMITTED_AND_READ_BACK
ROOM_DISCOVERY = PUBLIC_SLACK_SEARCH_NO_MATCH
OTHER_CONNECTORS = SUPABASE_AND_VERCEL_READ_ONLY_LISTED_ZERO_PROJECTS; OTHERS_NOT_RUN
ACCOUNT_WIDE_UPDATE = NOT_PERFORMED
DEPLOYMENT = NOT_PERFORMED
TESTS = NOT_RUN
NEXT_GATE = REVIEW_NEW_FILE_AND_CONNECTOR_SCOPE
