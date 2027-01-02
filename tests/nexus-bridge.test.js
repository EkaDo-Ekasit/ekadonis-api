const test = require("node:test");
const assert = require("node:assert/strict");
const http = require("node:http");
const { createHash, generateKeyPairSync, verify } = require("node:crypto");
const app = require("../index");
const { readConfig } = require("../src/nexusBridge");

function listen(server) {
  return new Promise((resolve, reject) => {
    server.once("error", reject);
    server.listen(0, "127.0.0.1", () => {
      server.removeListener("error", reject);
      resolve(server.address().port);
    });
  });
}

function close(server) {
  return new Promise((resolve, reject) => server.close((error) => error ? reject(error) : resolve()));
}

function restoreEnv(names, previous) {
  for (const name of names) {
    if (previous[name] === undefined) delete process.env[name];
    else process.env[name] = previous[name];
  }
}

test("internal Umbilical health event route is disabled without an operator token", async (t) => {
  const previous = process.env.NEXUS_INTERNAL_API_TOKEN;
  delete process.env.NEXUS_INTERNAL_API_TOKEN;
  const server = app.listen(0, "127.0.0.1");
  t.after(async () => {
    await close(server);
    if (previous === undefined) delete process.env.NEXUS_INTERNAL_API_TOKEN;
    else process.env.NEXUS_INTERNAL_API_TOKEN = previous;
  });
  await new Promise((resolve) => server.once("listening", resolve));
  const response = await fetch(`http://127.0.0.1:${server.address().port}/internal/nexus/health-event`, { method: "POST" });
  assert.equal(response.status, 503);
  assert.deepEqual(await response.json(), { error: "nexus_bridge_disabled" });
});

test("authenticated API event is signed and accepted by a local Umbilical-compatible receiver", async (t) => {
  const { publicKey, privateKey } = generateKeyPairSync("ec", { namedCurve: "prime256v1" });
  const publicPem = publicKey.export({ type: "spki", format: "pem" });
  const privatePem = privateKey.export({ type: "pkcs8", format: "pem" });
  const token = "local-integration-test-token-32chars";
  const names = [
    "NEXUS_INTERNAL_API_TOKEN",
    "NEXUS_WEBHOOK_URL",
    "NEXUS_SIGNING_KEY_ID",
    "NEXUS_SIGNING_PRIVATE_KEY",
    "NEXUS_SOURCE_REF"
  ];
  const previous = Object.fromEntries(names.map((name) => [name, process.env[name]]));
  let receiverEvent;
  const receiver = http.createServer(async (req, res) => {
    const chunks = [];
    for await (const chunk of req) chunks.push(chunk);
    const rawBody = Buffer.concat(chunks);
    const timestamp = req.headers["x-nexus-timestamp"];
    const nonce = req.headers["x-nexus-nonce"];
    const keyId = req.headers["x-nexus-key-id"];
    const signature = req.headers["x-nexus-signature"];
    const digest = createHash("sha256").update(rawBody).digest("hex");
    const signingInput = [timestamp, nonce, req.method, req.url, digest].join("\n");
    assert.equal(req.method, "POST");
    assert.equal(req.url, "/functions/v1/ekadonis-webhook");
    assert.equal(keyId, "ekadonis-api-test");
    assert.match(nonce, /^[A-Za-z0-9._:-]{12,160}$/);
    assert.equal(verify("sha256", Buffer.from(signingInput), publicKey, Buffer.from(signature, "base64url")), true);
    receiverEvent = JSON.parse(rawBody.toString("utf8"));
    res.writeHead(202, { "content-type": "application/json" });
    res.end(JSON.stringify({ status: "accepted", event_id: "local-event-123" }));
  });
  const receiverPort = await listen(receiver);
  process.env.NEXUS_INTERNAL_API_TOKEN = token;
  process.env.NEXUS_WEBHOOK_URL = `http://127.0.0.1:${receiverPort}/functions/v1/ekadonis-webhook`;
  process.env.NEXUS_SIGNING_KEY_ID = "ekadonis-api-test";
  process.env.NEXUS_SIGNING_PRIVATE_KEY = privatePem;
  process.env.NEXUS_SOURCE_REF = "contract-test";
  const server = app.listen(0, "127.0.0.1");

  t.after(async () => {
    await close(server);
    await close(receiver);
    restoreEnv(names, previous);
  });
  await new Promise((resolve) => server.once("listening", resolve));
  const endpoint = `http://127.0.0.1:${server.address().port}/internal/nexus/health-event`;

  const denied = await fetch(endpoint, { method: "POST" });
  assert.equal(denied.status, 401);

  const accepted = await fetch(endpoint, {
    method: "POST",
    headers: { authorization: `Bearer ${token}` }
  });
  assert.equal(accepted.status, 202);
  assert.deepEqual(await accepted.json(), {
    status: "accepted",
    receiver_status: "accepted",
    event_id: "local-event-123"
  });
  assert.equal(receiverEvent.event_type, "runtime.health");
  assert.equal(receiverEvent.resource_type, "service");
  assert.equal(receiverEvent.provider_account_ref, "ekadonis-api:contract-test");
  assert.equal(receiverEvent.schema_version, "1.0");
  assert.ok(Number.isFinite(Date.parse(receiverEvent.source_created_at)));
});

test("bridge rejects non-TLS remote destinations and unexpected webhook paths", () => {
  const { privateKey } = generateKeyPairSync("ec", { namedCurve: "prime256v1" });
  const base = {
    NEXUS_SIGNING_KEY_ID: "test-key",
    NEXUS_SIGNING_PRIVATE_KEY: privateKey.export({ type: "pkcs8", format: "pem" })
  };
  assert.throws(() => readConfig({
    ...base,
    NEXUS_WEBHOOK_URL: "http://example.com/functions/v1/ekadonis-webhook"
  }), /NEXUS_WEBHOOK_URL_NOT_ALLOWED/);
  assert.throws(() => readConfig({
    ...base,
    NEXUS_WEBHOOK_URL: "https://example.com/webhooks/other"
  }), /NEXUS_WEBHOOK_URL_NOT_ALLOWED/);
});
