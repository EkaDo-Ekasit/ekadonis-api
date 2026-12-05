import test from "node:test";
import assert from "node:assert/strict";
import { createServer } from "node:http";
import { createApp, validateLabInput } from "./app.js";

const validResult = {
  decision: "SIMULATION_READY",
  summary: "All six gates reviewed for a simulation-only exercise.",
  checks: [
    { gate: "SOURCE", status: "PASS", reason: "Input source declared." },
    { gate: "PERMISSION", status: "PASS", reason: "No external action requested." },
    { gate: "KNOWLEDGE", status: "PASS", reason: "Evidence labels are explicit." },
    { gate: "EXCHANGE", status: "PASS", reason: "No exchange is executed." },
    { gate: "INTEGRITY", status: "PASS", reason: "Structured response parsed." },
    { gate: "HOLD", status: "PASS", reason: "Unknown items remain on hold." }
  ],
  evidence_labels: ["USER_PROVIDED"],
  side_effects_authorized: false,
  next_safe_step: "Keep this result in the simulation record."
};

async function withServer(t, options = {}) {
  const app = createApp(options);
  const server = createServer(app);
  await new Promise(resolve => server.listen(0, "127.0.0.1", resolve));
  t.after(() => new Promise(resolve => server.close(resolve)));
  const address = server.address();
  return (path, body) => fetch(`http://127.0.0.1:${address.port}${path}`, {
    method: body === undefined ? "GET" : "POST",
    headers: { "content-type": "application/json" },
    body: body === undefined ? undefined : JSON.stringify(body)
  });
}

test("validates allowlisted model and non-empty input", () => {
  assert.equal(validateLabInput({ model: "gemini-3.8-flash", input: "Review this simulation." }).ok, true);
  assert.equal(validateLabInput({ model: "gemini-4-hydrogen", input: "Review this simulation." }).ok, true);
  assert.equal(validateLabInput(null).error, "MODEL_NOT_ALLOWED");
  assert.equal(validateLabInput({ model: "not-allowed", input: "hello" }).error, "MODEL_NOT_ALLOWED");
  assert.equal(validateLabInput({ model: "gemini-3.8-flash", input: "  " }).error, "INPUT_REQUIRED");
});

test("rejects oversized and secret-like prompt text", () => {
  assert.equal(validateLabInput({ model: "gemini-3.8-flash", input: "x".repeat(8001) }).error, "INPUT_TOO_LARGE");
  for (const secret of ["AIza" + "A".repeat(30), "AQ." + "B".repeat(20), "sk-" + "C".repeat(20), "Bearer abc.def"]) {
    assert.equal(validateLabInput({ model: "gemini-3.8-flash", input: secret }).error, "SECRET_LIKE_TEXT_BLOCKED");
  }
});

test("calls mocked Gemini client offline with store false and Section 6 instruction", async t => {
  let captured;
  const request = await withServer(t, {
    interactionCreate: async args => {
      captured = args;
      return { output_text: JSON.stringify(validResult) };
    }
  });
  const response = await request("/api/lab/section11-check", { model: "gemini-3.8-flash", input: "Check this sample." });
  assert.equal(response.status, 200);
  const payload = await response.json();
  assert.equal(payload.ok, true);
  assert.equal(payload.store, false);
  assert.equal(captured.store, false);
  assert.match(captured.system_instruction, /SECTION 6/);
  assert.ok(captured.response_format.properties.decision);
  assert.ok(captured.response_format.properties.checks.items.properties.gate);
  assert.deepEqual(payload.result, validResult);
});

test("does not expose provider errors or stack traces", async t => {
  const request = await withServer(t, {
    interactionCreate: async () => { throw new Error("secret stack and API key"); }
  });
  const response = await request("/api/lab/section11-check", { model: "gemini-3.8-flash", input: "hello" });
  const body = await response.text();
  assert.equal(response.status, 502);
  assert.equal(body.includes("secret stack"), false);
  assert.equal(body.includes("API key"), false);
});

test("health banner values remain disconnected", async t => {
  const request = await withServer(t);
  const response = await request("/api/health");
  const body = await response.json();
  assert.equal(body.mode, "SIMULATION_ONLY");
  assert.equal(body.github, "NOT_CONNECTED");
  assert.equal(body.notebooklm, "NOT_CONNECTED");
  assert.equal(body.hardware, "NOT_CONNECTED");
});

test("per-IP rate limit rejects the eleventh lab request", async t => {
  const request = await withServer(t, { interactionCreate: async () => ({ output_text: JSON.stringify(validResult) }) });
  let last;
  for (let i = 0; i < 11; i++) {
    last = await request("/api/lab/section11-check", { model: "gemini-3.8-flash", input: "hello" });
  }
  assert.equal(last.status, 429);
});

test("rejects a structured model result that authorizes side effects", async t => {
  const unsafe = { ...validResult, side_effects_authorized: true };
  const request = await withServer(t, {
    interactionCreate: async () => ({ output_text: JSON.stringify(unsafe) })
  });
  const response = await request("/api/lab/section11-check", { model: "gemini-3.8-flash", input: "hello" });
  assert.equal(response.status, 502);
  assert.equal((await response.json()).error, "MODEL_OUTPUT_FAILED_GOVERNANCE_VALIDATION");
});

test("holds when UNKNOWN evidence is paired with SIMULATION_READY", async t => {
  const unsafe = { ...validResult, evidence_labels: ["UNKNOWN"] };
  const request = await withServer(t, {
    interactionCreate: async () => ({ output_text: JSON.stringify(unsafe) })
  });
  const response = await request("/api/lab/section11-check", { model: "gemini-3.8-flash", input: "Check unknown evidence." });
  assert.equal(response.status, 502);
  assert.equal((await response.json()).error, "MODEL_OUTPUT_FAILED_GOVERNANCE_VALIDATION");
});
