# NEBULA N-001 — Portable Room Capsule Index

- Root: `1co-TGPSC-Hold`
- Project: `NEBULA N-001`
- Repository: `EkaDo-Ekasit/ekadonis-api`
- Branch: `n001-portable-room-capsules-20261209`
- Version: `NO_VERSION`
- Mode: `SIMULATION_ONLY`
- Change policy: `ADD_MORE_NEVER_ERASE`
- Source rule: `USER-PROVIDED != VERIFIED`
- Unknown source: `HOLD`
- Privacy: `PDPA_ZERO_STORE`

## Purpose

Provide five portable, room-local files (`.py`, `.txt`, `.md`, `.tzm`, `.html`) for the seven currently registered/known canonical rooms listed below. These files carry structural metadata, source pointers, a shared TGPSC letter-rhythm event and explicit permission boundaries. They do not create biological edges, transfer private content, activate a connector, or enable synchronization.

## Shared TGPSC CELL TIME ECHO

`12ST | 90/180 | y2=x3+7 | A-P`

- `ECHO_EVENT_ID=N001-LETTER-RHYTHM-ECHO-20261209`
- `TIMEZONE=Asia/Bangkok`
- `LETTER_SET=A-P`
- `LETTER_ORDER=ASCENDING`
- `VERSION=NO_VERSION`
- `MODE=SIMULATION_ONLY`
- `LIVE_SYNC=NOT_ENABLED`

## Room coverage

| Room ID | Node | Scope |
|---|---|---|
| heart-room | `echo/heart` | Heart room structural reflection |
| atlas-genome-epigenome | `.../01-genome-epigenome-atlas` | Registered atlas room |
| atlas-mitochondrial-peptide | `.../02-mitochondrial-peptide-atlas` | Registered atlas room |
| atlas-energy-ion-homeostasis | `.../03-energy-ion-homeostasis` | Registered atlas room |
| atlas-organelle-vesicle | `.../04-organelle-vesicle-network` | Registered atlas room |
| atlas-organ-signal | `.../05-organ-signal-network` | Registered atlas room |
| atlas-cell-time-aging | `.../06-cell-time-aging-atlas` | Registered atlas room |

Each room receives the same five filenames. The atlas rooms retain their existing `room-manifest.json`, README, crosslinks and original research files. The heart room's existing reflection files are not overwritten; the new capsule uses a distinct filename.

## Account and discussion boundary

The latest inventory receipt reports 178 GitHub repositories (171 private / 7 public). This implementation covers seven known canonical rooms in one repository only. The remaining repositories and any unregistered rooms require their own identity, purpose, owner, permissions and source review before per-repository PR creation.

Slack membership previously surfaced four joined public channels: `#-ekad`, `#general`, `#random`, `#n001-anomaly-validation`. Membership is not equivalent to project-room authorization. This PR does not post or draft messages. GitHub Discussions and Vercel board history are not claimed as fully enumerated or synchronized.

## Validation

`universal-room/validate_portable_room_capsules.py` checks the seven exact paths, local room IDs, TGPSC fields, HOLD/permission defaults and all five files. It performs no network calls and writes nothing.

## Six-gate pipeline

`SOURCE → PERMISSION → KNOWLEDGE → EXCHANGE → INTEGRITY → HOLD`

- `SOURCE`: retain exact repository path and source references.
- `PERMISSION`: room registration does not grant read/write permission.
- `KNOWLEDGE`: metadata and evidence remain separate; biological interpretation requires sourced review.
- `EXCHANGE`: no provider calls or cross-room copying.
- `INTEGRITY`: validate local capsule fields; do not claim a hash unless computed from exact bytes.
- `HOLD`: unknown source, permission, identity or destination remains on HOLD.

## External engineering references

- GitHub Contents API requires scoped repository contents permissions for file writes: https://docs.github.com/en/rest/repos/contents
- GitHub Actions should use least-privilege workflow permissions and pinned action SHAs: https://docs.github.com/en/code-security/tutorials/secure-your-organization/protect-against-threats
- Slack conversation visibility is permission-scope filtered; private conversations require the relevant scopes: https://docs.slack.dev/apis/web-api/using-the-conversations-api/

## Non-actions

No main/default-branch write, merge, production deployment, provider sync, Slack post, email send, database mutation, trade, booking, calendar change, secret export or private-data import.


## Heart research extension
The Heart Room capsule now carries a cardiac-specific MDEI/ATP-reserve research layer on its own feature branch. This is one-room research metadata, not a biological integration or account-wide rollout. Cardiac SR–mitochondria contact sites, MDEI candidate components, ATP reserve validation sequence, evidence sources and HOLD boundaries are recorded in the Heart Room capsule. The six Atlas room files and their existing lineage remain unchanged by this addendum.
