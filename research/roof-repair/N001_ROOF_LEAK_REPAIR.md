# N001 ROOF LEAK REPAIR — รับตรวจและซ่อมหลังคาบ้านรั่ว

- Record: `N001-ROOF-LEAK-REPAIR-001`
- Canon: `NO_VERSION`
- Mode: `SIMULATION_ONLY`
- State: `SERVICE_WORKFLOW_TEMPLATE`

## Service promise and boundary
A structured intake and evidence process for roof-leak inspection, diagnosis, quotation, repair, controlled verification and handover. This repository change does not publish an operating business, accept customer bookings, dispatch technicians, issue quotes, collect payments or activate warranties.

## Roof systems in scope
- กระเบื้องหลังคา: แตก เลื่อน ครอบสัน/ครอบข้าง และรอยต่อ
- เมทัลชีท: สกรู/แหวนยาง รอยซ้อน แฟลชชิง และการขยายตัว
- ดาดฟ้าคอนกรีต: รอยแตกร้าว ระบบกันซึม ความลาดเอียง น้ำขัง และท่อระบายน้ำ
- แผ่นไฟเบอร์ซีเมนต์หรือวัสดุเก่าไม่ทราบชนิด: ตรวจอายุและความเสี่ยงก่อนสัมผัสหรือรื้อ
- Skylight/โพลีคาร์บอเนต และจุดทะลุหลังคา: ตรวจซีล กรอบ และรายละเอียดติดตั้ง

## Workflow
`NEW_REQUEST → REMOTE_TRIAGE → SITE_INSPECTION → CAUSE_CONFIRMED → QUOTE → CUSTOMER_APPROVAL → SCHEDULE → REPAIR → CONTROLLED_TEST → HANDOVER/WARRANTY`

If cause is uncertain, retain `CAUSE_UNCONFIRMED_HOLD`; do not quote a definitive repair based only on a ceiling stain or one photograph.

## Customer intake
Capture contact reference, service location, roof type or unknown, building height, interior leak location, symptom and start time, rain/wind correlation, active leak, nearby electrical hazards, prior repairs, access limits and a safe ground-level photo if available. Do not ask a customer to climb onto a roof.

## Inspection logic
Trace the water path; inspect covering, laps, fasteners, ridge/hip/valley, flashing, wall abutments, gutters, drains, penetrations, underlay/membrane and internal ceiling void where safely accessible. Check alternatives including plumbing leaks, condensation and wall ingress. Record each finding with location and photo evidence.

## Safety HOLD
Stop roof access for lightning/thunderstorm, wet/slippery or wind-unsafe surfaces, unprotected edges, unsafe access equipment, structural instability, water near live electrical equipment, uncontrolled public access, or suspected asbestos/legacy fibre-cement that would be disturbed. For work at height from 2 m where a fall hazard exists, Thai labour-safety guidance requires hazard identification, work planning, controls and worker briefing. Use suitable access/fall-protection arrangements and competent personnel.

## Repair selection
Choose a compatible system for the substrate and failure mode. Examples include replacing damaged roof units, correcting fasteners/washers, renewing flashing or laps, clearing/repairing drainage, and repairing or replacing a roof waterproofing membrane. Follow product instructions and prepare the substrate correctly. Do not merely paint/seal the visible stain, trap moisture, obstruct ventilation or block drainage.

For bitumen sheet systems, the 2568 construction-material specification gives an example of product performance and installation requirements, including primer, substrate preparation, overlap welding and manufacturer-qualified installation. It is not a universal specification for every roof; select a system appropriate to the actual roof and verify the current manufacturer instructions.

## Quote and approval
A quote records verified diagnosis, evidence, repair scope, exclusions, product/material system, access and safety controls, labour/material costs, travel/tax if applicable, schedule/weather dependencies, written warranty terms and customer approval. No work begins until scope and price are accepted.

## Completion, test and warranty
Record before/after evidence, materials, technician/date, test method and result, unresolved observations and handover. Water testing must be controlled and suitable for the roof assembly; do not flood a roof, overload a drain or create electrical risk. If not tested, record why and keep completion in TEST_PENDING. Warranty is activated only after written terms and handover are recorded.

## Validation
`scripts/roof_leak_repair.py` validates workflow records and prevents closure without diagnostic, scope, repair, test and handover evidence. It does not diagnose a real leak, calculate structural capacity, certify compliance or authorize work.

## References
- Thai Department of Labour Protection and Welfare, FAQ: https://osh.labour.go.th/คำถามถามบ่อย/
- Ministerial Regulation B.E. 2564 (fall-from-height hazards): https://siweb.dss.go.th/index.php/th/registration-form/6011-138-015a-0051
- Department of Health Service Support, Construction Materials Specification 2568: https://dcd.hss.moph.go.th/web/attachments/article/712/200426_053153.pdf
- Building Construction Standard 2553 (roof slope/drainage/waterproofing examples): https://dnrh.go.th/v2/uploads/news_file/216_60020406.pdf

Governance: `ADD_MORE_NEVER_ERASE`; `VERIFY_BEFORE_INTEGRATION`; `UNKNOWN_SOURCE=HOLD`; `SIMULATION_ONLY`; `NO_VERSION`.
