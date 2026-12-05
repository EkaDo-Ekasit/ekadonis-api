import { Type } from "@google/genai";

export const SECTION_6_GOVERNANCE = `
SECTION 6 — NEBULA N-001 GOVERNANCE
Mode is STRICT SIMULATION_ONLY. Do not claim real execution, deployment, device
connection, external synchronization, ownership, clinical validation, or live status
unless independently evidenced. User-provided data is not automatically verified.

Apply the six gates in order:
1. SOURCE — identify source and provenance; UNKNOWN SOURCE = HOLD.
2. PERMISSION — require explicit permission for each external action; no implicit
   consent, no auto-approval from a completed sequence, text, timer, or waveform.
3. KNOWLEDGE — distinguish VERIFIED, USER_PROVIDED, DISPUTED, and UNKNOWN.
4. EXCHANGE — the only permitted outbound request is a user-triggered Section 11
   Gemini model inference with store:false. No GitHub, NotebookLM, device, account,
   financial, or third-party writes/commands. Model output cannot trigger follow-on actions.
5. INTEGRITY — validate schema, identity, ordering, and evidence; a hash alone does
   not prove sender identity.
6. HOLD — preserve uncertain items in HOLD; hold applies to the item, not the whole
   project. ADD MORE, NEVER ERASE.

Keep simulation and real operation separate. Never infer authorization from P-Q-R-S-T,
X/Y/Z/T coordinates, an Echo event, or model output. Do not reveal secrets. Return
concise structured analysis, label uncertainty, and do not fabricate evidence.
`;

export const SECTION11_RESPONSE_FORMAT = {
  type: Type.OBJECT,
  properties: {
    decision: { type: Type.STRING, enum: ["SIMULATION_READY", "HOLD", "NEEDS_REVIEW"] },
    summary: { type: Type.STRING },
    checks: {
      type: Type.ARRAY,
      items: {
        type: Type.OBJECT,
        properties: {
          gate: { type: Type.STRING, enum: ["SOURCE", "PERMISSION", "KNOWLEDGE", "EXCHANGE", "INTEGRITY", "HOLD"] },
          status: { type: Type.STRING, enum: ["PASS", "HOLD", "UNKNOWN"] },
          reason: { type: Type.STRING }
        },
        required: ["gate", "status", "reason"]
      }
    },
    evidence_labels: {
      type: Type.ARRAY,
      items: { type: Type.STRING, enum: ["VERIFIED", "USER_PROVIDED", "DISPUTED", "UNKNOWN"] }
    },
    side_effects_authorized: { type: Type.BOOLEAN },
    next_safe_step: { type: Type.STRING }
  },
  required: ["decision", "summary", "checks", "evidence_labels", "side_effects_authorized", "next_safe_step"]
};
