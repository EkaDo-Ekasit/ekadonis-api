import express from "express";
import { SECTION_6_GOVERNANCE, SECTION11_RESPONSE_FORMAT } from "./governance.js";

export const MODEL_ALLOWLIST = new Set(["gemini-4-hydrogen", "gemini-3.8-flash"]);
export const MAX_INPUT_CHARS = 8000;
const SECRET_PATTERN = /(?:\bAIza[0-9A-Za-z_-]{20,}\b|\bAQ[0-9A-Za-z._-]{10,}\b|\bsk-[A-Za-z0-9_-]{12,}\b|\bBearer\s+\S+)/i;

export function validateLabInput(body = {}) {
  if (!body || typeof body !== "object" || Array.isArray(body)) body = {};
  const model = body.model;
  const input = body.input;
  if (typeof model !== "string" || !MODEL_ALLOWLIST.has(model)) {
    return { ok: false, status: 400, error: "MODEL_NOT_ALLOWED" };
  }
  if (typeof input !== "string" || !input.trim()) {
    return { ok: false, status: 400, error: "INPUT_REQUIRED" };
  }
  if (input.length > MAX_INPUT_CHARS) {
    return { ok: false, status: 413, error: "INPUT_TOO_LARGE" };
  }
  if (SECRET_PATTERN.test(input)) {
    return { ok: false, status: 400, error: "SECRET_LIKE_TEXT_BLOCKED" };
  }
  return { ok: true, model, input: input.trim() };
}

export function validateStructuredResult(value) {
  if (!value || typeof value !== "object" || Array.isArray(value)) return false;
  if (!["SIMULATION_READY", "HOLD", "NEEDS_REVIEW"].includes(value.decision)) return false;
  if (typeof value.summary !== "string" || !Array.isArray(value.checks) || !Array.isArray(value.evidence_labels)) return false;
  if (typeof value.side_effects_authorized !== "boolean" || value.side_effects_authorized !== false) return false;
  if (typeof value.next_safe_step !== "string") return false;
  const requiredGates = ["SOURCE", "PERMISSION", "KNOWLEDGE", "EXCHANGE", "INTEGRITY", "HOLD"];
  const statuses = new Set(["PASS", "HOLD", "UNKNOWN"]);
  if (value.checks.length !== requiredGates.length) return false;
  if (!value.checks.every(item => item && requiredGates.includes(item.gate) && statuses.has(item.status) && typeof item.reason === "string")) return false;
  if (!value.checks.every((item, index) => item.gate === requiredGates[index])) return false;
  if (value.evidence_labels.length === 0 || !value.evidence_labels.every(label => ["VERIFIED", "USER_PROVIDED", "DISPUTED", "UNKNOWN"].includes(label))) return false;
  const containsUnknown = value.evidence_labels.includes("UNKNOWN") || value.checks.some(item => item.status === "UNKNOWN" || item.status === "HOLD");
  if (containsUnknown && value.decision === "SIMULATION_READY") return false;
  return true;
}

export function createApp({ interactionCreate, apiKey = process.env.GEMINI_API_KEY, now = () => Date.now() } = {}) {
  const app = express();
  app.disable("x-powered-by");
  app.use(express.json({ limit: "16kb" }));

  const buckets = new Map();
  const WINDOW_MS = 60_000;
  const MAX_REQUESTS = 10;
  app.use("/api/lab/", (req, res, next) => {
    const ip = req.ip || req.socket.remoteAddress || "unknown";
    const current = now();
    const bucket = buckets.get(ip);
    if (!bucket || current - bucket.startedAt >= WINDOW_MS) {
      buckets.set(ip, { startedAt: current, count: 1 });
      return next();
    }
    bucket.count += 1;
    if (bucket.count > MAX_REQUESTS) {
      return res.status(429).json({ error: "RATE_LIMITED", message: "Too many requests. Try again shortly." });
    }
    return next();
  });

  app.get("/api/health", (_req, res) => {
    res.json({
      status: "ok",
      mode: "SIMULATION_ONLY",
      github: "NOT_CONNECTED",
      notebooklm: "NOT_CONNECTED",
      hardware: "NOT_CONNECTED"
    });
  });

  app.post("/api/lab/section11-check", async (req, res) => {
    const checked = validateLabInput(req.body);
    if (!checked.ok) return res.status(checked.status).json({ error: checked.error });
    if (!apiKey && !interactionCreate) {
      return res.status(503).json({ error: "MODEL_PROVIDER_NOT_CONFIGURED", message: "Server-side Gemini key is not configured." });
    }

    try {
      const create = interactionCreate || (await getGeminiInteractionCreate(apiKey));
      const interaction = await create({
        model: checked.model,
        input: checked.input,
        store: false,
        system_instruction: SECTION_6_GOVERNANCE,
        response_format: SECTION11_RESPONSE_FORMAT
      });
      const outputText = typeof interaction?.output_text === "string"
        ? interaction.output_text
        : typeof interaction?.outputText === "string" ? interaction.outputText : "";
      if (!outputText) return res.status(502).json({ error: "EMPTY_MODEL_RESPONSE" });
      let structured;
      try { structured = JSON.parse(outputText); }
      catch { return res.status(502).json({ error: "MODEL_RESPONSE_NOT_JSON" }); }
      if (!validateStructuredResult(structured)) return res.status(502).json({ error: "MODEL_OUTPUT_FAILED_GOVERNANCE_VALIDATION" });
      res.json({ ok: true, model: checked.model, store: false, result: structured });
    } catch {
      // Never expose SDK exceptions, request headers, stack traces, or environment values.
      res.status(502).json({ error: "MODEL_REQUEST_FAILED", message: "Gemini request failed. Server details were withheld." });
    }
  });

  app.use((err, _req, res, _next) => {
    if (err?.type === "entity.too.large") return res.status(413).json({ error: "REQUEST_TOO_LARGE" });
    if (err instanceof SyntaxError) return res.status(400).json({ error: "INVALID_JSON" });
    return res.status(500).json({ error: "INTERNAL_ERROR" });
  });
  return app;
}

async function getGeminiInteractionCreate(key) {
  const { GoogleGenAI } = await import("@google/genai");
  const ai = new GoogleGenAI({ enterprise: true, apiKey: key });
  return (request) => ai.interactions.create(request);
}
