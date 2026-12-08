# N001 Amino Acid Biosynthesis Atlas
Date: 2026-12-08
Mode: SIMULATION_ONLY
Version: NO_VERSION
Rule: ADD_MORE_NEVER_ERASE
Branch: n001-bridge-live

## Scope and critical distinction
This is a human amino-acid metabolism research atlas, not a laboratory synthesis protocol and not a claim that every amino acid can be synthesized by humans. Humans synthesize several nonessential amino acids but require nine essential amino acids from diet in ordinary healthy-adult physiology. Conditional essentiality depends on growth, illness, injury and metabolic capacity. Plants and many microorganisms have additional de novo pathways that humans do not possess.

## Human amino-acid groups
**Nine essential amino acids:** histidine, isoleucine, leucine, lysine, methionine, phenylalanine, threonine, tryptophan and valine. These must be supplied by diet in healthy adults.

**Common endogenous nonessential synthesis routes:**
| Product | Human precursor / route | Key interpretation |
|---|---|---|
| Glutamate | α-ketoglutarate + amino nitrogen; glutamate dehydrogenase and transamination | Central nitrogen donor/acceptor |
| Glutamine | Glutamate + ammonia + ATP via glutamine synthetase (GLUL) | Nitrogen transport and biosynthesis |
| Alanine | Pyruvate + amino group via alanine aminotransferases (GPT1/2) | Links glycolysis and nitrogen transfer |
| Aspartate | Oxaloacetate + amino group via aspartate aminotransferases (GOT1/2) | Links TCA cycle and nitrogen metabolism |
| Asparagine | Aspartate + glutamine nitrogen + ATP via ASNS | Requires energy and nitrogen donor |
| Serine | 3-phosphoglycerate via PHGDH, PSAT1 and PSPH | Glycolysis-linked; feeds one-carbon metabolism |
| Glycine | Serine↔glycine via SHMT1/2 and tetrahydrofolate | One-carbon metabolism; mitochondrial/cytosolic compartments matter |
| Proline | Glutamate-derived pathway | Capacity and demand can vary |
| Cysteine | Serine + sulfur from methionine via transsulfuration (CBS/CTH) | Conditional on sulfur amino-acid supply and pathway capacity |
| Tyrosine | Phenylalanine hydroxylation via PAH | Depends on phenylalanine availability and PAH function |
| Arginine | Citrulline/urea-cycle-linked synthesis, including intestine–kidney axis | Often conditionally essential in growth, stress or illness |

## Pathway families — species firewall
- **Glutamate/α-ketoglutarate family:** glutamate, glutamine, proline and arginine-related pathways.
- **Oxaloacetate/aspartate family:** aspartate and asparagine in humans; plants/microbes extend this family to lysine, threonine, methionine and isoleucine, which humans cannot synthesize de novo.
- **Pyruvate family:** alanine is made by humans through transamination; plants/microbes can use pyruvate-derived pathways for branched-chain essential amino acids.
- **3-phosphoglycerate family:** serine and glycine; SHMT1/2 connect serine/glycine to folate one-carbon metabolism.
- **Aromatic amino acids:** plants and microbes use shikimate→chorismate to make tryptophan and phenylalanine/tyrosine. Humans lack this pathway; human tyrosine is made from dietary phenylalanine.

## Cross-links to existing NEBULA research
1. **Genome & Epigenome:** pathway genes and enzyme variants can be annotated, but genotype alone does not establish enzyme activity or metabolic flux.
2. **Mitochondrial Peptides:** amino acids are translation substrates for MDP candidate ORFs. Amino-acid biosynthesis is not the same as translation of Humanin, SHLP1–6 or MOTS-c.
3. **Energy & Ions:** glycolysis/TCA intermediates (3-phosphoglycerate, pyruvate, oxaloacetate, α-ketoglutarate), ATP, NAD(P)H and nitrogen transfer support pathway reactions.
4. **Organelle & Vesicles:** SHMT2 and glycine/one-carbon metabolism have mitochondrial context; amino-acid transport across membranes is not automatically vesicular cargo transport.
5. **Organ & Signals:** liver urea-cycle/nitrogen handling, gut–liver axis, tryptophan→serotonin, tyrosine→catecholamines, arginine→nitric oxide, and cysteine+glutamate+glycine→glutathione.
6. **Cell Time & Aging:** feeding/fasting, circadian phase, growth, pregnancy, illness, exercise, stress and sample collection time can change amino-acid pools and pathway flux.

## Measurements needed before sample-level conclusions
- Plasma/serum/tissue/cell amino-acid concentrations with matrix, units, fasting status and collection time.
- Isotope tracing (e.g. stable-isotope precursor incorporation) to estimate synthesis/turnover flux; concentration alone is not flux.
- Enzyme/transporter expression and activity, compartment and tissue provenance.
- Nitrogen balance and renal/hepatic function where relevant; microbiome-derived amino acids must be distinguished from host synthesis.
- For claims involving MDPs: independently verify peptide sequence, translation evidence, peptide detection and genomic origin.

## Evidence and sources
- NCBI Bookshelf, Amino Acid Synthesis and Degradation: https://www.ncbi.nlm.nih.gov/books/NBK559250/
- NCBI Bookshelf, Essential Amino Acids: https://www.ncbi.nlm.nih.gov/books/NBK557845/
- Reactome R-HSA-71291, Amino acid and derivative metabolism: https://pubchem.ncbi.nlm.nih.gov/pathway/REACTOME:R-HSA-71291
- Amino Acid Metabolism (2021): https://pmc.ncbi.nlm.nih.gov/articles/PMC8015690/
- Amino Acid Metabolism in Health and Disease (2026): https://pmc.ncbi.nlm.nih.gov/articles/PMC13522846/
- Plant aromatic amino acid biosynthesis review (2025): https://www.sciencedirect.com/science/article/pii/S0968000425001859

## Evidence status
Literature/pathway-level evidence only. No individual assay dataset, isotope-tracing data, enzyme activity, patient sample or metabolomics matrix was supplied. Sample-level flux, tissue-specific activity and clinical interpretation remain UNMEASURED / HOLD.
