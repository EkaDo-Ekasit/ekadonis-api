# N001 TRANSPORT SYSTEM — รถยนต์ / ตู้คอนเทนเนอร์ / บ้าน

- Record: `N001-TRANSPORT-SYSTEM-001`
- Parent: `1co-TGPSC-Hold / NEBULA N-001`
- Canon: `NO_VERSION`
- Mode: `SIMULATION_ONLY`
- State: `DESIGN_AND_DATA_VALIDATION_ONLY`

## 1. Purpose

A single evidence-led workflow for moving:
1. Road vehicles and vehicle-carried cargo.
2. Freight containers and intermodal units.
3. Prefabricated or container-based house modules, including fully fitted modules.

The system keeps the asset class explicit. A freight container is not automatically a habitable building, and a container-shaped house is not automatically an ISO freight container.

## 2. End-to-end chain

`INTAKE → DIMENSIONS/MASS → VEHICLE MATCH → ROUTE SURVEY → PERMITS → LIFT/LOAD → SECUREMENT → DEPARTURE → TRANSIT → SITE CHECK → UNLOAD → FOUNDATION/PLACEMENT → UTILITIES → HANDOVER`

Each stage stores source, responsible party, measurement method, units, date and review status. Missing evidence remains HOLD; a successful metadata check is not an engineering approval.

## 3. Three asset layers

### A. Road vehicle
Capture registration/class, tare mass, gross vehicle rating, axle configuration and axle limits, coupling rating, actual dimensions, inspection status and operator documents. Check gross mass and each axle/axle group, not only total payload.

### B. Freight container
Capture ISO/non-standard type, external and internal dimensions, tare, payload and maximum gross mass, floor rating, corner fittings, lifting points and applicable safety evidence. ISO 668 provides the classification/dimension/rating framework; ISO 1161 specifies container corner/intermediate fittings. Neither standard approves a particular truck, route, lift or building site.

### C. House module
Capture module dimensions and actual transport mass, centre-of-gravity evidence, manufacturer-approved lifting and tie-down drawings, structural bracing, loose contents, weather protection and utility isolation. For a multi-module house, treat each module and its connection interfaces separately.


### D. Cars carried as cargo
Capture passenger car, pickup, EV or non-running vehicle separately from the truck/trailer doing the hauling. Record actual transport mass and envelope, manufacturer-approved restraint/transport points, loading-deck and ramp compatibility, wheel/brake/steering/transmission condition, and fuel/energy-storage state. Any leak, damage, uncertain battery condition or special handling requirement remains HOLD pending qualified review. This module does not prescribe battery handling or dangerous-goods procedures.

## 4. Mandatory safety gates

- **Dimensions:** loaded envelope, overhang, overhead clearance, bridges/tunnels, gates, swept path and turning radius.
- **Mass:** gross vehicle mass, payload, axle and axle-group loads, container ratings, floor and lifting ratings.
- **Structure:** approved lifting/tie-down points, load paths, bracing and corner-fitting compatibility; no unverified cutting/welding.
- **Securement:** load distribution, blocking/bracing, rated lashings, lashing angles, edge protection and inspection.
- **Route:** road authority restrictions, bridge capacity, road geometry, gradient, surface, time restrictions, escort and permit.
- **Delivery site:** access, ground bearing capacity, crane capacity, outrigger pressure, exclusion zone, foundation capacity/level and utility isolation.

## 5. External research synthesis

- The IMO/ILO/UNECE CTU Code is non-mandatory international good-practice guidance for packing, handling and securing cargo transport units across sea and land modes. It highlights load distribution, restraint, gross-mass limits and the danger of movement under longitudinal, transverse and vertical acceleration.
- ISO 668:2020 classifies Series 1 freight containers and specifies external dimensions and ratings; detailed internal dimensions are handled in the relevant ISO 1496 parts.
- ISO 1161:2026 defines functional and strength requirements for corner/intermediate fittings used on Series 1 containers.
- Thailand DLT legal materials address vehicle dimensions, gross mass, payload, axle load and approval for vehicles with non-standard dimensions. Current applicability must be confirmed for the actual vehicle, cargo, route and authority; this note does not calculate a legal limit.

## 6. HOLD rules

Stop planning/dispatch if any of these is unknown or fails:
- Actual dimensions, mass, centre of gravity or axle loads.
- Vehicle, trailer, container floor, corner fitting, lifting or restraint rating.
- Route/bridge/overhead clearance or road-authority approval.
- Approved lifting/tie-down drawings for the exact house module.
- Crane capacity at the actual working radius and ground/outrigger support.
- Foundation/site capacity, exclusion zone or utility isolation.

Never infer that a module can be lifted by its corner castings simply because it resembles a container. Use manufacturer-approved lift points and a qualified lift plan.

## 7. Validation and limits

`scripts/transport_system.py` checks record structure, allowed asset types and evidence provenance. It does not calculate structural capacity, vehicle legality, route clearance, crane charts, lashing forces, foundation design or permits.

Tests use synthetic records only. Any test value is explicitly `SYNTHETIC_ONLY_NOT_MEASURED_DATA`.

No dispatch, booking, vehicle movement, crane operation, construction, utility reconnection, permit issuance or compliance certification is implemented or authorized.

## 8. References

- IMO/ILO/UNECE CTU Code: https://www.imo.org/en/ourwork/safety/pages/ctu-code.aspx
- ISO 668:2020: https://www.iso.org/standard/76912.html
- ISO 1161:2026: https://www.iso.org/standard/86404.html
- Thailand DLT Ministerial Regulation No. 62 B.E. 2559: https://legal.dlt.go.th/gen2/article/94
- Thailand DLT vehicle inspection criteria (dimensions, mass, payload and axle load): https://legal.dlt.go.th/gen2/app/api/legal-download.php?download=1&file=article_20250924_151424_502793b0.pdf
- Thailand DLT non-standard-dimension vehicle approval notice: https://legal.dlt.go.th/gen2/article/595

## Governance

`ADD_MORE_NEVER_ERASE`; `VERIFY_BEFORE_INTEGRATION`; `UNKNOWN_SOURCE=HOLD`; `SIMULATION_ONLY`; `NO_VERSION`.


## 9. Live asset intake register — empty template

Use `N001_TRANSPORT_ASSET_REGISTER.json` to enter each real truck/trailer, carried car, freight container, house module, route and delivery site as a separate record. The register intentionally starts with empty `assets`, `routes` and `delivery_sites` arrays; no real measurements or permits were provided.

### Intake rules
- One physical asset per `asset_id`; do not reuse an ID for a different vehicle or module.
- Record measured dimensions in mm and mass in kg, with date, method, measurer and source evidence.
- Distinguish rated capacity from measured mass. Never substitute one for the other.
- Attach manufacturer drawings for lifting/tie-down points; photographs alone do not establish structural capacity.
- A route record must identify the exact loaded vehicle combination and route-specific bridge/clearance/permit evidence.
- A delivery-site record must include ground and lifting evidence for the actual crane configuration and working radius.
- Until the minimum fields and provenance exist, keep the record at `HOLD_MISSING_DATA`.
- `REVIEWED_NOT_AUTHORIZED` means evidence reviewed only; it does not authorize dispatch, lifting or construction.



## 10. Forklift and load-handling interface

The [N001 Forklift & Load Handling system](../forklift/N001_FORKLIFT_LOAD_HANDLING.md) records the lifting machine separately from the vehicle/container/house-module cargo. Use the exact OEM capacity chart, attachment configuration, load centre, lift height, actual load mass/centre of gravity and floor/site evidence. The associated [asset register](../forklift/N001_FORKLIFT_ASSET_REGISTER.json) starts empty. A valid record is not a lift plan approval or authorization; all missing or mismatched evidence remains HOLD.
