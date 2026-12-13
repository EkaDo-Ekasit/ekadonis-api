# N001 DOOR SURFACE — เนื้อสัมผัสประตู

- Record: `N001-DOOR-SURFACE-SYSTEM-001`
- Parent: `1co-TGPSC-Hold / NEBULA N-001`
- Canon: `NO_VERSION`
- Mode: `SIMULATION_ONLY`
- State: `DESIGN_AND_MATERIAL_SCREENING_ONLY`

## 1. Surface dimensions

Record these separately; do not collapse them into a single aesthetic label:

- Substrate: solid/engineered wood, steel, aluminum, glass, composite or other.
- Texture: smooth, matte microtexture, wood grain, fabric grain, embossed, perforated or unknown.
- Tactile profile: flush, low relief, high relief, soft, rigid or unknown.
- Finish: uncoated, painted, powder-coated, laminated, veneered, brushed metal, glazed or unknown.
- Location: push side, pull side, both sides, edge, lower kick zone or glazing.

## 2. Performance evidence

For abrasion, impact, moisture, cleaning chemicals and corrosion, record the actual test method, specimen, result, date and source in a later evidence record. Until then use NOT_TESTED/UNKNOWN. Do not infer performance from a material name or a product photograph.

## 3. Accessibility and touch safety

The ADA reference requires applicable swinging-door push-side surfaces within the bottom 10 in (255 mm) to be smooth across the door width, with stated exceptions. Screen for sharp edges, splinters, snag points, exposed fasteners and projections. Do not add high-relief decoration or tactile strips in this zone without checking the applicable standard and certified assembly instructions.

Transparent glazing may need durable visual indicators so it is not mistaken for an open passage. Consider glare and visual contrast; tactile and visual wayfinding are separate design questions.

## 4. Fire-rated assemblies

Thailand's TISI listing identifies TIS 1335 Part 1-2567, Fire Resistance Tests — Door and Shutter Assemblies, Part 1: General Requirements, effective 22 February 2025. Verify the certified complete door assembly and applicable rating. A surface material by itself does not establish a fire rating.

Do not drill, sand, route, laminate, veneer, paint, coat, apply film or attach plates to a fire-rated door unless the listing/manufacturer and authority explicitly permit that exact change. Such work can invalidate the tested assembly or its listing.

## 5. Synthesis matrix

| Surface concept | Typical benefit to evaluate | Main risk / evidence needed |
|---|---|---|
| Smooth matte | Easier wiping; reduced glare compared with gloss | Chemical compatibility, abrasion and cleaning tests |
| Wood grain / veneer | Warm appearance and tactile identity | Moisture, wear, fire assembly compatibility |
| Powder-coated metal | Durable finish potential | Coating adhesion, corrosion and repair compatibility |
| Laminate / compact panel | Pattern variety and cleanability potential | Edge delamination, impact, fire classification |
| Brushed metal | Distinctive visual/tactile finish | Glare, fingerprints, corrosion and contrast |
| Embossed / high relief | Tactile recognition potential | Snagging, cleaning traps, accessibility conflicts |

This is a screening matrix, not a ranked product recommendation or verified material performance claim.

## 6. Simulation contract

`scripts/door_surface.py` records declared surface attributes and returns `SURFACE_PROFILE_RECORDED` only when required metadata is present and no explicit safety conflict is identified. It never certifies compliance, rates fire resistance, chooses a real product or installs a finish.

## References

- TISI: TIS 1335 Part 1-2567, Fire Resistance Tests — Door and Shutter Assemblies: https://a.tisi.go.th/t/?n=7997
- U.S. Access Board: ADA Standards, including door surface requirements: https://www.access-board.gov/guidelines-and-standards/buildings-and-sites/about-the-ada-standards/ada-standards/
- U.S. Access Board: Floor and Ground Surfaces: https://www.access-board.gov/ada/guides/chapter-3-floor-and-ground-surfaces/
- U.S. Access Board: Entrances, Doors and Gates: https://www.access-board.gov/ada/guides/chapter-4-entrances-doors-and-gates/
- Singapore BCA: Universal Design Guide for Public Places: https://www1.bca.gov.sg/docs/default-source/universaldesign/udguide2016.pdf

Governance: `ADD_MORE_NEVER_ERASE`; `VERIFY_BEFORE_INTEGRATION`; `UNKNOWN_SOURCE=HOLD`; `SIMULATION_ONLY`; `NO_VERSION`.
