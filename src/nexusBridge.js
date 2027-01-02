const {
  createHash,
  createPrivateKey,
  randomUUID,
  sign
} = require("node:crypto");

const WEBHOOK_PATH = "/functions/v1/ekadonis-webhook";

function readConfig(env = process.env) {
  const webhookUrl = env.NEXUS_WEBHOOK_URL;
  const keyId = env.NEXUS_SIGNING_KEY_ID;
  const privatePem = env.NEXUS_SIGNING_PRIVATE_KEY;
  const sourceRef = env.NEXUS_SOURCE_REF || "primary";

  if (!webhookUrl || !keyId || !privatePem) {
    throw new Error("NEXUS_BRIDGE_NOT_CONFIGURED");
  }

  let target;
  try {
    target = new URL(webhookUrl);
  } catch {
    throw new Error("NEXUS_WEBHOOK_URL_INVALID");
  }
  const localHttp = target.protocol === "http:" &&
    ["localhost", "127.0.0.1", "[::1]"].includes(target.hostname);
  if ((target.protocol !== "https:" && !localHttp) ||
      target.pathname !== WEBHOOK_PATH || target.search || target.hash ||
      target.username || target.password) {
    throw new Error("NEXUS_WEBHOOK_URL_NOT_ALLOWED");
  }
  if (!/^[A-Za-z0-9._:-]{1,80}$/.test(keyId)) {
    throw new Error("NEXUS_SIGNING_KEY_ID_INVALID");
  }
  if (!/^[A-Za-z0-9._:-]{1,100}$/.test(sourceRef)) {
    throw new Error("NEXUS_SOURCE_REF_INVALID");
  }

  let privateKey;
  try {
    privateKey = createPrivateKey(privatePem);
  } catch {
    throw new Error("NEXUS_SIGNING_PRIVATE_KEY_INVALID");
  }
  if (privateKey.asymmetricKeyType !== "ec" ||
      privateKey.asymmetricKeyDetails?.namedCurve !== "prime256v1") {
    throw new Error("NEXUS_SIGNING_KEY_MUST_BE_P256");
  }

  return { target, keyId, privateKey, sourceRef };
}

function createSignedHealthEnvelope({ env = process.env, now = Date.now(), eventId = randomUUID(), nonce = randomUUID() } = {}) {
  const config = readConfig(env);
  const timestamp = String(Math.floor(now / 1000));
  const body = Buffer.from(JSON.stringify({
    provider_event_id: eventId,
    provider_account_ref: "ekadonis-api:" + config.sourceRef,
    event_type: "runtime.health",
    resource_type: "service",
    source_created_at: new Date(now).toISOString(),
    schema_version: "1.0"
  }));
  const digest = createHash("sha256").update(body).digest("hex");
  const signingInput = [timestamp, nonce, "POST", WEBHOOK_PATH, digest].join("\n");
  const signature = sign("sha256", Buffer.from(signingInput), config.privateKey).toString("base64url");

  return {
    url: config.target.toString(),
    body,
    headers: {
      "content-type": "application/json",
      "x-nexus-timestamp": timestamp,
      "x-nexus-nonce": nonce,
      "x-nexus-key-id": config.keyId,
      "x-nexus-signature": signature
    }
  };
}

async function sendHealthEvent({ env = process.env, fetchImpl = fetch } = {}) {
  const envelope = createSignedHealthEnvelope({ env });
  let response;
  try {
    response = await fetchImpl(envelope.url, {
      method: "POST",
      headers: envelope.headers,
      body: envelope.body,
      redirect: "error",
      signal: AbortSignal.timeout(5000)
    });
  } catch {
    throw new Error("NEXUS_RECEIVER_UNREACHABLE");
  }
  if (!response.ok) {
    throw new Error("NEXUS_RECEIVER_REJECTED_" + response.status);
  }
  let receipt = {};
  try { receipt = await response.json(); } catch {}
  return {
    status: "accepted",
    receiver_status: typeof receipt.status === "string" ? receipt.status : "accepted",
    event_id: typeof receipt.event_id === "string" ? receipt.event_id : null
  };
}

module.exports = { createSignedHealthEnvelope, sendHealthEvent, readConfig };
