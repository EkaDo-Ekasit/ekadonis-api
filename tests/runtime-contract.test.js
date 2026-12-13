const test = require("node:test");
const assert = require("node:assert/strict");
const app = require("../index");

async function withServer(t) {
  const server = app.listen(0, "127.0.0.1");
  t.after(() => new Promise((resolve, reject) => {
    server.close((error) => error ? reject(error) : resolve());
  }));
  await new Promise((resolve) => server.once("listening", resolve));
  const address = server.address();
  return `http://127.0.0.1:${address.port}`;
}

test("GET /health returns a local runtime health receipt", async (t) => {
  const base = await withServer(t);
  const response = await fetch(`${base}/health`);
  assert.equal(response.status, 200);
  assert.deepEqual(await response.json(), {
    status: "ok",
    service: "ekadonis-api",
    runtime: "node"
  });
});

test("GET /hello preserves the original communicator response", async (t) => {
  const base = await withServer(t);
  const response = await fetch(`${base}/hello`);
  assert.equal(response.status, 200);
  assert.deepEqual(await response.json(), {
    message: "🔱 Ekadonis Communicator Online. Welcome to the Universal AI Grid."
  });
});
