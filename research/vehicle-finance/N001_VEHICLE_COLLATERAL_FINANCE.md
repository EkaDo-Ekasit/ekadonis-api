# N001 VEHICLE COLLATERAL FINANCE & 24H INTAKE SYSTEM

- Record: N001-VEHICLE-COLLATERAL-FINANCE-001
- Canon: NO_VERSION
- Mode: SIMULATION_ONLY
- State: DESIGN_AND_RECORD_VALIDATION_ONLY
- Parent: 1co-TGPSC-Hold / NEBULA N-001
- Scope: cars and other registered vehicles; 24-hour inquiry and case intake.
- Governance: ADD_MORE_NEVER_ERASE; VERIFY_BEFORE_INTEGRATION; UNKNOWN_SOURCE=HOLD.

## Critical legal distinction — Thailand
Do not label all vehicle-backed lending as "pawnshop business". The Pawnshop Act B.E. 2505 defines and regulates licensed pawnbrokers. Its Section 18(1) prohibits taking pledges or allowing redemption between 18:00 and 08:00. The law also contains restrictions on taking pledged property outside the pawnshop premises, subject to statutory exceptions/permission. Therefore, a 24-hour service must not automatically accept a pledge, execute a pawn transaction, take possession as a pawnbroker, issue a pawn ticket or permit redemption at prohibited hours. 24-hour digital inquiry, callback, preliminary document upload through a secure channel, appointment scheduling and incident/security intake are separate service functions, subject to privacy and legal review.

A separate product may be a loan secured by vehicle registration/title (สินเชื่อที่มีทะเบียนรถเป็นประกัน / title loan), with the owner retaining and using the vehicle. The Bank of Thailand identifies this as a regulated personal-loan-under-supervision category for non-bank providers, subject to permission/notification and applicable BOT requirements. BOT's official materials describe title loan and an effective annual ceiling of 24% for the combined interest, penalties, service charges, fees and expenses for title loans under the cited framework. The exact provider eligibility, current notification, scope, calculation and exemptions must be confirmed with BOT/legal counsel before launch. Do not use this ceiling as a generic rate for a pawnshop, private loan, hire purchase or other contract.

Government Pawnshop (TGP) expressly says it does not accept cars or motorcycles because it does not accept registered property. That is a statement about TGP's own acceptance policy; it is not a universal statement that every vehicle-backed credit product is unlawful.

## Product classification gate
Every enquiry must be classified into exactly one provisional pathway, then reviewed:
1. `BOT_TITLE_LOAN`: credit secured by vehicle registration/title; vehicle generally remains with borrower. Require the lender's applicable BOT authorization/notification and compliance review.
2. `LICENSED_PAWNSHOP_PLEDGE`: actual pawnshop pledge with possession/ticket. Require a valid pawnshop licence and strict Pawnshop Act workflow, including restricted hours and premises rules. Registered vehicles are not to be presumed acceptable.
3. `HIRE_PURCHASE_OR_LEASING`: distinct regulated product; route to its own legal/compliance framework, not this loan path.
4. `OTHER_COLLATERAL_OR_PRIVATE_CONTRACT`: legal classification HOLD; no contract or money until counsel confirms legal basis.
No pathway may be selected by sales staff solely to bypass licensing, interest caps, hours, disclosure or consumer protection rules.

## 24-hour service design
Allowed for this system design: receive an enquiry, provide neutral service information, issue a case reference, collect minimum contact details with clear privacy notice/consent where required, schedule a callback/inspection during permitted hours, route urgent security incidents, and show status. Do not represent this as 24-hour loan approval, contract signing, vehicle seizure, pawn acceptance, cash disbursement or redemption.

## Vehicle coverage and intake
Vehicle classes: passenger car, pickup, van, SUV, motorcycle, truck, bus, trailer/special vehicle, EV/hybrid and fleet vehicle. These are intake categories only; lender product eligibility is configured separately and may exclude categories.
Capture: make/model/year, registration province and plate (restricted access), chassis/VIN and engine number (restricted access), odometer, condition, photographs, current registered owner, co-owner/encumbrance, finance balance, insurance, tax/inspection status, keys, accessories, vehicle location, declared use and valuation evidence.
Never store full identity documents, registration scans, VIN, plate or geolocation in public logs, GitHub issues, Slack or board posts. Store document pointers in an access-controlled vault, encrypt at rest/in transit, define retention/deletion, access audit and incident response. Collect only what is necessary. Do not collect biometrics or unrelated sensitive data.

## Ownership, authority and fraud controls
- Verify identity using approved process and document authenticity.
- Verify registered owner against original registration and authorized DLT/legally available checks; no assumption of API access.
- Confirm all co-owners' legally required consent/authority.
- Check outstanding finance, lien/encumbrance, stolen-vehicle or law-enforcement flags through lawful channels; no informal database scraping.
- Confirm vehicle is not government, leased, hire-purchase, stolen, cloned, altered or subject to a court order; unresolved status = HOLD.
- Verify power of attorney and representative identity when applicable.
- Preserve source, time, reviewer, method and result for each verification; distinguish customer declaration from independent verification.

## Responsible underwriting and valuation
Record independent valuation source, valuation date, comparable basis, condition, mileage, market liquidity, outstanding debt, insurance, expected recovery cost, vehicle use and repayment affordability. Separate vehicle market estimate from approved credit limit. No automatic valuation or credit approval is implemented. Human reviewer must document affordability, suitability, explanation of terms and reasons for decision. Do not use discriminatory or irrelevant data.

## Contract and disclosure controls
Before any offer, verify product pathway and authorization; disclose principal, annual effective rate, all fees/charges, payment schedule, total amount payable, late/default consequences, early repayment, repossession/realization procedure, complaint channel and privacy notice. No blank transfer forms, blank powers of attorney, undisclosed fees, misleading "guaranteed approval", or coercive collection. Contract templates require Thai legal review and product-specific approval.

## Custody pathway — only if separately lawful
If a product legitimately requires taking custody of a vehicle, record legal basis, authorization, signed handover, time/location, odometer, fuel/charge level, keys, accessories, existing damage, photos, inventory, secure storage, insurance, access log, movement authorization, incident log and release identity check. Never move, drive, tow, sell or dispose of a vehicle based solely on an intake record. Custody is disabled until legal pathway and insurance/storage controls are approved.

## Payments, collections and redemption/release
Payment integrations are disabled. In production, use licensed payment channels, reconcile transaction IDs, issue receipts, separate staff duties, maintain audit trails and follow applicable collection rules. Release vehicle/registration documents only after verified settlement and identity/authority checks, with dual control. No collection, repossession, redemption or vehicle release is initiated by this simulation.

## State machine
`INQUIRY → CLASSIFICATION_HOLD → IDENTITY_AND_AUTHORITY_CHECK → VEHICLE_VERIFICATION → ENCUMBRANCE_CHECK → VALUATION → AFFORDABILITY_REVIEW → COMPLIANCE_APPROVAL → OFFER_DISCLOSURE → CUSTOMER_ACCEPTANCE → CONTRACT_EXECUTION → FUNDING → PERIODIC_SERVICING → SETTLEMENT → COLLATERAL_RELEASE → ARCHIVE`
Alternative states: `DECLINED`, `WITHDRAWN`, `FRAUD_ESCALATION`, `LEGAL_HOLD`, `COMPLAINT`. State transitions require actor, timestamp, evidence references and approval. Intake is not approval.

## Risk gates
- `HOLD_UNLICENSED_OR_UNVERIFIED_PRODUCT`
- `HOLD_RESTRICTED_PAWNSHOP_HOURS`
- `HOLD_UNVERIFIED_OWNER_OR_AUTHORITY`
- `HOLD_STOLEN_OR_ENCUMBERED_VEHICLE`
- `HOLD_MISSING_CONSENT`
- `HOLD_UNSUPPORTED_VALUATION`
- `HOLD_UNDISCLOSED_COST_OR_RATE`
- `HOLD_AFFORDABILITY_REVIEW`
- `HOLD_UNSAFE_CUSTODY_OR_INSURANCE`
- `HOLD_PRIVACY_OR_SECURITY_INCIDENT`

## Official external references
- Pawnshop Act B.E. 2505, unofficial English translation hosted by Department of Provincial Administration: https://report.dopa.go.th/laws/document/2/233.pdf (see Sections 17–20; Section 18(1) restricted hours): https://report.dopa.go.th/laws/document/2/233.pdf#page=6
- Bank of Thailand, financial businesses under BOT supervision — vehicle registration-backed loans: https://www.bot.or.th/th/our-roles/financial-institutions/Thailand-financial-institutions-and-financial-service-providers/financial-business-under-the-BOT-supervision.html
- BOT, title loan rules and definitions (Notification 2563/185): https://www.bot.or.th/content/dam/bot/fipcs/documents/FPG/2563/EngPDF/25630185.pdf#page=3
- BOT, personal loan under supervision handbook and required notifications: https://www.bot.or.th/th/our-services/public-handbook/bank-and-nonbank/personal-loan.html
- BOT, 24% effective annual ceiling for title loan charges in cited framework: https://www.bot.or.th/content/dam/bot/fipcs/documents/FPG/2563/EngPDF/25630184.pdf#page=7
- TGP list of accepted and excluded property (cars/motorcycles excluded by TGP): https://www.tgp.go.th/items
- BOT overview of secured loans and vehicle registration pledge: https://www.bot.or.th/th/satang-story/managing-debt/secured-loan.html

## Validation boundary
This system validates records, evidence references, workflow gates and role separation only. It does not verify DLT records, run credit bureau checks, value vehicles, make lending decisions, calculate a legal quote, approve a licence, sign contracts, receive vehicles, transfer registration, disburse funds, collect debts or release collateral. No live financial service is enabled.

## Canon
ADD_MORE_NEVER_ERASE; VERIFY_BEFORE_INTEGRATION; UNKNOWN_SOURCE=HOLD; SIMULATION_ONLY; NO_VERSION.
