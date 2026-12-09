# Safety and state model

## State
`USER_PROVIDED_UNVERIFIED` → `HOLD_FOR_YEAR_AND_ENTITY_RESOLUTION`

## Allowed
- Preserve the exact original wording and provenance.
- Separate user statement from public company/venue information.
- Append evidence and future clarifications without erasing prior entries.
- Re-run bounded searches when the user supplies a year, date, employer name, or meeting context.

## Not allowed without new evidence and explicit authorization
- Treating public EU Wellness company information as proof of the user's employment.
- Treating the Polish Willa Medica search result as the user's workplace.
- Guessing which InterContinental property is meant.
- Identifying `คุณมายด์` from a first name alone.
- Claiming the user resigned, was terminated, completed an HR process, or was legally required to wait until after 18:00.
- Contacting the employer, hotel, or meeting person.
- Sending email/Slack messages, creating a calendar event, editing external HR records, merging to `main`, or deploying.

## Verification gates
1. Year/date evidence.
2. Exact legal employer and workplace relationship.
3. Exact hotel property / site.
4. Evidence for the final-working-day status.
5. Meaning and source of the 18:00 boundary.
6. Meeting context and whether it was rescheduled.

Passing one gate does not automatically pass the others.
