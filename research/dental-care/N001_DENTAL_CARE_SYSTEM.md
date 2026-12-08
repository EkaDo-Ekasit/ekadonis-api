# N001 Dental Care System — Bangkok Hospital / Soi Soonvijai reference profile

- Record: N001-DENTAL-CARE-001
- Canonical version: NO_VERSION
- Mode: SIMULATION_ONLY / RESEARCH_AND_RECORD_VALIDATION
- Status: DESIGN_REFERENCE_ONLY
- Parent: NEBULA N-001 / 1co-TGPSC-Hold
- Governance: ADD_MORE_NEVER_ERASE; VERIFY_BEFORE_INTEGRATION; UNKNOWN_SOURCE=HOLD.

## 1. Identity and scope

This is a generic dental-care workflow, quality, safety and evidence architecture. The user-provided reference location is Bangkok Hospital Dental Center, 2nd Floor, Dental Building, Bangkok Hospital Headquarters, 2 Soi Soonvijai 7, New Phetchaburi Road, Huai Khwang, Bangkok 10310, Thailand.

The hospital's public dental pages list preventive/general dentistry, operative/restorative dentistry, endodontics, prosthodontics, periodontics, orthodontics, oral surgery, implants, pediatric dentistry, geriatric/special-care dentistry, oral medicine, digital dentistry and fresh-breath services. Published dental-center contact details: +66 2 755 1335 / +66 2 310 3000 / 1719; daily 09:00–20:00; 2nd Floor, Dental Building. Verify appointment availability, doctor schedule, prices, eligibility and current service details directly with the provider.

Important distinction: BDMS Wellness Clinic – Soi Soonvijai is a separate preventive-medicine location inside the Bangkok Hospital compound; its published page describes wellness/preventive services, not the dental center. This project does not claim that BDMS has authorized, supplied or connected any system or data.

## 2. System boundary and intended users

Intended as a neutral reference architecture for dental service teams: reception, dental assistants, dentists/specialists, radiology, sterilization/infection prevention, pharmacy/materials, billing, quality/risk, records/privacy and referral coordination.

This repository is not a clinical decision support system, EMR, patient booking system, hospital interface, medical-device controller or provider-approved workflow. It cannot diagnose, prescribe, triage emergencies, recommend a treatment plan, interpret radiographs, verify clinician credentials or authorize procedures. All patient care decisions remain with licensed professionals and the actual provider's approved policies.

## 3. External standards and Thai governance anchors

- Dental Council of Thailand: Dental Profession Act B.E.2537 and amendment, licensing/registration and professional regulations. Verify the current law and the individual practitioner's current license before practice.
- Thai Dental Clinic Accreditation / TDCA 2024 and Dental Safety Goals 2024: use as a quality and safety framework, not as proof of accreditation. Core domains include safe communication, safe treatment, safe infection control, safe record and emergency preparedness.
- Department of Medical Services / Institute of Dentistry public guidance (28 Feb 2025) emphasizes screening, instrument cleaning/sterilization, infectious waste and environmental controls, and cites TDCA 2024.
- Dental Council PDPA resources provide sample notices and consent templates for dental settings. Templates must be reviewed by the data controller/legal counsel and adapted to the actual purposes, lawful basis, retention, recipients and patient rights.
- Health Facility Act B.E.2541 and subordinate rules are relevant to facility licensing and operations; actual applicability and license status must be confirmed by the provider and competent authority.

Reference links:
1. Bangkok Hospital Dental Center overview: https://www.bangkokhospital.com/en/bangkok/center-clinic/dental-care/bangkok-hospital-dental-center/overview
2. Dental services and published contact/hours: https://www.bangkokhospital.com/en/bangkok/center-clinic/dental-care/bangkok-hospital-dental-center/dental-services
3. TDCA 2024 / Dental Safety Goals: https://dentalcouncil.or.th/pdf/TDCA2024.pdf
4. Dental Council professional acts: https://dentalcouncil.or.th/en/Professional-acts.php
5. Dental Council PDPA for dentistry: https://dentalcouncil.or.th/en/PDPA.php
6. Dental Council PDPA templates: https://dentalcouncil.or.th/Pages/PDPA
7. Department of Medical Services / Institute of Dentistry infection prevention notice (28 Feb 2025): https://www.dms.go.th/Content/Select_Landding_page?contentId=54408
8. Ministry of Public Health Health Service Support legal portal: https://law.hss.moph.go.th/

No source establishes that the named hospital has adopted this N001 design. Do not state that this system is a BDMS system, is installed at Bangkok Hospital, or is TDCA/JCI accredited.

## 4. Dental service domains

- PREVENTIVE_GENERAL: oral examination, risk assessment, prophylaxis, scaling, fluoride/sealant where indicated.
- RESTORATIVE_OPERATIVE: caries assessment, restoration, repair, follow-up.
- ENDODONTICS: pulp/root canal assessment, treatment and review.
- PERIODONTICS: periodontal assessment, non-surgical/surgical care and maintenance.
- PROSTHODONTICS: crowns, bridges, dentures and rehabilitation.
- IMPLANT_SURGERY: planning, consent, surgery, prosthetic phase and follow-up.
- ORTHODONTICS: diagnosis, treatment planning, appliance records, monitoring and retention.
- ORAL_MAXILLOFACIAL_SURGERY: oral surgery, extraction and specialist referral.
- PEDIATRIC_DENTISTRY: age-appropriate assessment, prevention, guardian/assent workflow.
- GERIATRIC_SPECIAL_CARE: medical complexity, functional needs and multidisciplinary coordination.
- ORAL_MEDICINE: mucosal/oral lesion assessment and referral pathways.
- DIGITAL_DENTISTRY_RADIOLOGY: imaging request, acquisition, interpretation by clinician, storage and traceability.
- EMERGENCY_DENTAL: recognition, escalation and referral under provider-approved emergency protocols.

These are service taxonomy labels only, not treatment instructions.

## 5. End-to-end workflow

1. INQUIRY_AND_ACCESS: request channel, language/accessibility needs and non-clinical contact.
2. IDENTITY_AND_PRIVACY: identity check inside the provider's approved secure system; privacy notice and applicable consent.
3. APPOINTMENT_AND_PREVISIT: schedule, accessibility, guardian/representative authority and pre-visit instructions approved by provider.
4. CLINICAL_INTAKE: clinician-led medical/dental history, allergies, medications, relevant conditions, prior procedures and patient concerns.
5. ASSESSMENT: extraoral/intraoral findings, odontogram, periodontal charting, imaging/lab findings where indicated.
6. DIAGNOSIS_AND_OPTIONS: clinician-authored assessment, differential where relevant, alternatives, risks, benefits and no-treatment option.
7. SHARED_DECISION_AND_CONSENT: confirm understanding, questions, decision capacity/representative where applicable, treatment consent and separate media/research consent if needed.
8. TREATMENT_PLAN_AND_ESTIMATE: staged plan, fees, expected visits, material/lab needs and patient acceptance; no automatic clinical recommendation.
9. PREPROCEDURE_SAFETY: patient/procedure/site verification, allergies/medication review, infection-control readiness, equipment/material checks and clinician sign-off.
10. PROCEDURE_RECORD: actual procedure, tooth/site, materials, medications/anesthetic details, clinician, assistants, events and post-procedure instructions.
11. POSTCARE_AND_FOLLOWUP: clinician-approved advice, warning signs, review timing and contact/escalation route.
12. REFERRAL_AND_HANDOVER: reason, urgency assigned by clinician, records/images shared securely with authorized recipient.
13. BILLING_AND_CLAIMS: itemized estimate, actual charge, payer/coverage checks and receipt; finance data segregated from clinical notes.
14. QUALITY_AND_INCIDENT: complaint, adverse event, infection-control deviation, near miss and corrective action.
15. RECORD_LOCK_AND_RETENTION: clinician attestation, amendment history, access audit, retention/legal hold and approved disposal.

## 6. Safe Treatment controls

- Confirm patient identity using the provider's approved method and verify correct tooth/site/procedure before treatment.
- Record current medical and dental history, allergies, medication and clinically relevant risk factors; clinician decides what is material.
- Require documented diagnosis, options, risks/benefits, consent and patient questions before elective treatment.
- Confirm tooth/site using an approved clinical verification process, including imaging only when clinically justified.
- Capture local anesthetic/medication name, concentration, vasoconstrictor where applicable, dose/quantity, route, time and administering clinician in the secure clinical record.
- Document materials, lot/batch/expiry when traceability is required.
- Never let the validator choose treatment, dose, anesthetic, antibiotic or imaging.
- Unresolved identity, consent, allergy, medication, tooth/site or clinical concern => HOLD for clinician review.
- Any emergency is handled under the provider's approved emergency response; this software does not provide emergency instructions.

## 7. Safe Infection Control

Maintain auditable evidence for:
- patient/staff screening and risk-based precautions under current infection-prevention policy;
- hand hygiene, PPE and environmental cleaning;
- instrument classification, cleaning, packaging, sterilization cycle, load ID, indicators, release decision and traceability to use;
- single-use item controls and safe sharps handling;
- dental unit waterline and suction maintenance under manufacturer and provider policy;
- clinical waste segregation, storage and authorized disposal;
- exposure incidents, post-exposure escalation and corrective action;
- room turnover and cleaning sign-off.

A sterilization cycle without complete required monitoring evidence remains QUARANTINED / HOLD. Do not infer sterility from a cycle being run. Do not store identifiable patient data in a public repository.

## 8. Safe Communication and consent

Record patient-friendly explanation, language/interpreter need, alternatives, risks, benefits, costs, expected duration, aftercare and teach-back/understanding where appropriate. Treatment consent is distinct from marketing, photography, teaching, research or optional data-sharing consent. Guardian/representative authority and pediatric assent are recorded according to policy and law. Do not use a pre-ticked consent or treat silence as consent.

## 9. Safe Record and privacy

The clinical record should capture relevant history, findings, odontogram, periodontal chart, investigations and images, diagnosis, plan, options, consent, treatment, medication/anesthetic details, advice, referrals, clinician attestation and amendments.

Privacy design:
- Public GitHub contains only schemas, generic procedures and clearly synthetic test fixtures.
- Never commit names, national IDs, dates of birth, phone/email, patient numbers, medical histories, radiographs, photographs, prescriptions, invoices, appointment lists, access tokens or identifiable case narratives.
- Actual clinical records belong in the provider-authorized EMR with encryption, access control, role-based permissions, audit logs, backups, retention schedules and breach response.
- Use pseudonymous synthetic IDs only in tests. Pseudonymized data remains personal data if re-identification is possible.
- Separate care, payment, quality, research and marketing purposes/permissions.
- Restrict access by least privilege; log view, export, amendment and disclosure.
- Retention, deletion, disclosure, cross-border processing and data-subject requests require controller/legal review.

## 10. Imaging and radiation governance

Capture indication, orderer, modality, region/tooth, pregnancy-related screening only when relevant under policy, justification, operator, equipment identity, acquisition date, image quality, interpretation and secure archive. Apply ALARA/optimization and applicable Thai radiation protection requirements. Imaging decisions and interpretation remain with qualified clinicians; this record validator does not decide whether an X-ray/CBCT is needed or interpret images.

## 11. Medication, materials and laboratory traceability

Maintain controlled catalogs for medications, local anesthetics, dental materials and lab work with supplier, lot/batch, expiry, storage, recall status and authorized release. Record actual administered/prescribed item in clinical record. Do not calculate doses, prescribe, substitute products or release recalled/expired stock. Allergy or uncertain medication status triggers clinician review.

## 12. Referral, emergency and incident governance

Referral record: reason, receiving service, urgency as determined by clinician, relevant summary, images/labs, consent/legal basis, secure transmission, receipt and closed-loop acknowledgement. Emergency readiness records provider-approved equipment checks, staff training, escalation contacts, event timeline and debrief. The system only records these; it does not triage or replace emergency response.

## 13. Data model and synthetic fixtures

Entities: PatientRef (pseudonymous token only), Encounter, DentalChart, Assessment, Diagnosis, ImagingOrder, Consent, TreatmentPlan, ProcedureEvent, MedicationEvent, MaterialLot, SterilizationLoad, Referral, FollowUp, InvoiceRef, Incident, AuditEvent, StaffCredentialRef.

No actual patient entities are loaded. A clinical record cannot be created or released in production by this repository. Synthetic fixture examples must use names like SYN-PAT-0001 and fake values that cannot identify a real person.

## 14. State machine and hard stops

INQUIRY → IDENTITY_CHECK → INTAKE → CLINICIAN_ASSESSMENT → CONSENT_REVIEW → PLAN_REVIEW → PREPROCEDURE_CHECK → PROCEDURE_RECORDED → FOLLOWUP → CLOSED.

Hold states: PRIVACY_HOLD, IDENTITY_HOLD, CONSENT_HOLD, ALLERGY_MEDICATION_HOLD, TOOTH_SITE_HOLD, INFECTION_CONTROL_HOLD, STERILIZATION_QUARANTINE, IMAGING_JUSTIFICATION_HOLD, CLINICIAN_SIGNOFF_HOLD, REFERRAL_ACK_HOLD, INCIDENT_HOLD.

A record validator can reject missing fields and prohibited states only. It cannot certify clinical appropriateness, sterility, diagnosis, competence, licensing or patient safety.

## 15. Release gates

G1 Provider ownership and authorization to use system verified.
G2 Facility/service scope and applicable licenses verified by provider.
G3 Dental Council professional registration verified by provider.
G4 TDCA/DSG gap assessment completed by quality lead.
G5 Infection-control and sterilization procedures approved by infection-prevention lead.
G6 Clinical documentation and consent approved by dental clinical lead.
G7 PDPA/privacy impact, processor contracts, access and retention approved by data controller/DPO.
G8 Imaging/radiation and medical-device governance approved where applicable.
G9 Emergency/referral procedures approved and staff trained.
G10 Security, backup, audit, incident response and validation reviewed.
G11 User acceptance and change control signed by provider.
G12 Deployment authorization explicitly granted by provider.

All gates remain HOLD. This repository has no provider authorization and is not deployed at BDMS/Bangkok Hospital.

## 16. Canon

ADD_MORE_NEVER_ERASE; VERIFY_BEFORE_INTEGRATION; UNKNOWN_SOURCE=HOLD; SIMULATION_ONLY; NO_VERSION.
