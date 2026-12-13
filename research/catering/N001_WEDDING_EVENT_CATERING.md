# N001 WEDDING & EVENT CATERING SYSTEM

- Record: N001-WEDDING-EVENT-CATERING-001
- Canon: NO_VERSION
- Mode: SIMULATION_ONLY
- State: DESIGN_AND_RECORD_VALIDATION_ONLY
- Parent: 1co-TGPSC-Hold / NEBULA N-001
- Scope: wedding receptions, engagement ceremonies, banquets, corporate events, private parties and community events.
- Related systems: N001 Transport, Forklift & Load Handling, Roof Repair (venue readiness reference only).

## Purpose
An evidence-led event catering workflow from inquiry to close-out. It supports buffet, plated service, cocktail/finger food, food stations, boxed meals, traditional Thai ceremony meals and hybrid service. It is not a live booking marketplace, food licence, food-safety certificate or guarantee of allergen-free meals.

## External research and regulatory interpretation
The Department of Health legal clarification (January 2024) discusses wedding/banquet catering where already-cooked food is brought in and placed into serving vessels at the event venue. It says classification under the Public Health Act depends on the facts; a venue doing only that activity may not automatically be a food-selling or food-storage premises. It advises local authorities to check the source restaurant's licence/notification and advise venue operators on hygienic practices and nuisance prevention. Do not apply this interpretation universally: kitchens cooking on site, food storage, separate catering premises, repeated commercial activity and local ordinances may change the result. Confirm with the relevant local authority before operation.

The Department of Health's food sanitation rules and training system are relevant to food establishments and food handlers where applicable. Maintain records of supplier provenance, handler training, hygiene, clean water, cold/hot holding, clean utensils, pest protection, waste and transport controls. Applicability and licence requirements must be checked against the actual business model, kitchen, venue and local authority.

## Service models
- BUFFET: menu, portions, replenishment, queue flow, serving utensils, temperature control.
- PLATED: guest seating plan, dietary flags, table sequence, course timing, service crew.
- COCKTAIL: bite-size count, circulation, replenishment, allergen labels.
- FOOD_STATIONS: separate station capacity, power/water needs, hygiene barrier and queues.
- BOXED_MEALS: label, count, dietary variant, dispatch and handover.
- THAI_CEREMONY: schedule-aligned offerings, elders/VIP table and ceremony timing.

## End-to-end workflow
`INQUIRY → EVENT_BRIEF → VENUE_AND_DATE_CHECK → GUEST_COUNT_AND_DIETARY_CAPTURE → MENU_DESIGN → SUPPLIER_AND_INGREDIENT_PLAN → COSTING_AND_QUOTATION → CLIENT_APPROVAL_AND_DEPOSIT → PRODUCTION_PLAN → STAFF_AND_EQUIPMENT_ASSIGNMENT → FOOD_SAFETY_RELEASE → PACK_AND_TRANSPORT → VENUE_SETUP → SERVICE_AND_REPLENISHMENT → LEFTOVER_AND_WASTE_CONTROL → CLIENT_ACCEPTANCE → FINAL_INVOICE_AND_ARCHIVE`

## Event brief — required fields
- event_id, event type, event date, venue name/address, service window, setup access window and teardown deadline.
- estimated and guaranteed guest counts with cut-off date; table count and seating plan reference.
- service model, menu version, portion standard, number of courses/stations and replenishment assumptions.
- budget currency/amount, quotation validity, tax/service charge, deposit, balance due and cancellation/change terms.
- client contact reference and authorized decision-maker; minimize personal data.

## Menu, dietary and allergen controls
- Capture dietary requirements per guest/group only when needed: vegetarian/vegan, halal requirement, religious restrictions, allergies, intolerances, child/elderly portions and texture requirements.
- Treat allergy information as safety-critical. Record exact allergen, severity as stated by client, cross-contact risk, supplier confirmation, kitchen controls and named person who approves the plan.
- Never promise "allergen-free" solely from a menu label. If ingredients, cross-contact or supplier details cannot be verified, mark HOLD and disclose clearly; provide a safe alternative only after qualified food-safety review and client agreement.
- Separate utensils, storage, preparation and serving only where the documented process supports it. Labels must match actual prepared food and remain attached through service.
- Lock menu revision and substitutions with client approval; keep ingredient and supplier traceability.

## Food safety and logistics
- Supplier approval: legal identity, relevant local licence/notification where applicable, source, delivery schedule, product/lot, expiry/use-by, temperature and rejection record.
- Receiving: packaging integrity, supplier/lot, time, temperature where relevant, visual condition and acceptance/rejection.
- Production: recipe/ingredient version, batch, preparation time, handler, cleaning/sanitizing record, potable water, pest prevention and separation of raw/ready-to-eat foods.
- Holding/transport: validated food-specific time/temperature limits from applicable Thai requirements and approved food-safety plan; calibrated thermometer records; insulated hot/cold transport; vehicle cleanliness; dispatch and arrival timestamps. Do not invent a single universal safe temperature for every food.
- Venue: clean handwashing and water access, protected food display, covered containers, serving utensils, pest exclusion, waste bins and separation from public traffic.
- Service: replenishment batch/time, temperature checks, utensil replacement, allergen communication and incident escalation.
- Leftovers: identify food type, exposure and holding history; only reuse/return food if the approved food-safety plan and applicable rules permit. Otherwise discard safely and record.

## Staffing and event operations
Roles: event lead, kitchen lead, procurement/receiving, food-safety lead, transport lead, setup lead, service captain, servers, dishwashing/waste team and client liaison. One person may hold multiple roles only when capacity and competence are appropriate. Record shift, role, briefing, training evidence where applicable and emergency contact procedure.

## Equipment and venue logistics
Track tables, chairs, buffet line, chafers, insulated carriers, cold boxes, serving utensils, plates, cutlery, linens, signage, handwash station, lighting, power, water, waste and cleaning equipment. Check venue access, loading bay, lift/elevator, stairs, travel path, power load, water, drainage, fire egress, weather contingency and setup/teardown windows. Use the Transport and Forklift systems only when relevant; food cargo remains separate from lifting equipment. No forklift or lifting plan is implied for ordinary catering setup.

## Commercial controls
Cost ingredients, yield/waste allowance, labour hours, rentals, transport, fuel/tolls, venue access, packaging, utilities, contingency, taxes and service charges. Show assumptions and exclusions. Keep quotation, approved scope, change orders, deposits, receipts, supplier invoices and final reconciliation linked to the event ID. Never fabricate supplier prices or guarantee profit without actual inputs.

## Incident and contingency management
HOLD/ESCALATE for suspected foodborne illness, allergic reaction, temperature excursion, contamination, missing supplier traceability, power/water failure, delayed delivery, unsafe venue, severe weather, fire/egress obstruction or guest-count mismatch. Follow emergency medical response and local authority notification requirements as applicable; preserve batch/supplier/temperature/guest-count records. Do not diagnose illness or make unsupported causation claims.

## Validation boundary
Software validates record completeness, event state, arithmetic inputs and explicit approvals. It does not certify food safety, determine legal licensing, verify a supplier's licence automatically, guarantee allergen safety, calculate validated shelf-life, or replace qualified food-safety personnel and local authorities.

## Official references
- Department of Health legal clarification on wedding/banquet catering, January 2024: https://laws.anamai.moph.go.th/web-upload/14xcc0f5638f262f918558abe1085de08b4/m_document/36233/34387/file_download/dcb0f532d83d81d0c6371cc682c73551.pdf#page=2
- Public Health Act B.E. 2535 (1992), local food sanitation powers: https://www.tasaton.go.th/datacenter/doc_download/a_060914_090817.pdf#page=46
- Department of Health food handler/operator training registry: https://data.go.th/th/dataset/anamai_foodhandler
- Department of Health Food Handler e-Learning: https://fhl-elearning.one.th/
- Thai FDA GMP overview (applicability depends on production type and scale): https://en.fda.moph.go.th/our-services-new/good-manufacturing-practice-gmp

## Governance
ADD_MORE_NEVER_ERASE; VERIFY_BEFORE_INTEGRATION; UNKNOWN_SOURCE=HOLD; SIMULATION_ONLY; NO_VERSION.
No live bookings, customer notifications, payments, purchase orders, food production, dispatch, licensing or account-wide deployment are implemented.
