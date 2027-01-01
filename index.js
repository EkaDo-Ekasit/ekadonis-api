const express = require("express");
const { timingSafeEqual } = require("node:crypto");
const { sendHealthEvent } = require("./src/nexusBridge");
const app = express();

app.use(express.json());

function authorizedInternalRequest(req) {
  const expected = process.env.NEXUS_INTERNAL_API_TOKEN;
  const header = req.get("authorization") || "";
  const supplied = header.startsWith("Bearer ") ? header.slice(7) : "";
  if (!expected || expected.length < 32) return false;
  const left = Buffer.from(expected);
  const right = Buffer.from(supplied);
  return left.length === right.length && timingSafeEqual(left, right);
}

app.get("/health", (_req, res) => {
  res.status(200).json({
    status: "ok",
    service: "ekadonis-api",
    runtime: "node"
  });
});

app.get("/hello", (_req, res) => {
  res.json({
    message: "🔱 Ekadonis Communicator Online. Welcome to the Universal AI Grid."
  });
});

// This endpoint is disabled until an operator configures a private bearer token,
// an ECDSA P-256 signing key, and the private Umbilical webhook URL.
app.post("/internal/nexus/health-event", async (req, res) => {
  if (!process.env.NEXUS_INTERNAL_API_TOKEN ||
      process.env.NEXUS_INTERNAL_API_TOKEN.length < 32) {
    return res.status(503).json({ error: "nexus_bridge_disabled" });
  }
  if (!authorizedInternalRequest(req)) {
    return res.status(401).json({ error: "unauthorized" });
  }
  try {
    const receipt = await sendHealthEvent();
    return res.status(202).json(receipt);
  } catch (error) {
    const code = String(error && error.message || "NEXUS_BRIDGE_FAILED");
    const allowed = /^(NEXUS_[A-Z0-9_]+)$/.test(code);
    return res.status(502).json({
      error: "nexus_delivery_failed",
      code: allowed ? code : "NEXUS_BRIDGE_FAILED"
    });
  }
});

if (require.main === module) {
  const port = Number(process.env.PORT) || 3000;
  app.listen(port, () => {
    console.log(`Ekadonis API listening on port ${port}`);
  });
}

module.exports = app;
