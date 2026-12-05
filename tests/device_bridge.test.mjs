import test from "node:test";
import assert from "node:assert/strict";
import {
  ARAYA_BLE, createEnvelope, verifyEnvelope, validateEnvelope,
  frameBytes, FrameAssembler
} from "../connectors/araya-device-bridge.mjs";

test("creates and verifies a data-only envelope", async () => {
  const envelope = await createEnvelope({
    message_id: "TEST-001",
    source_cell_id: "TC-HOME",
    source_fingerprint: "LOCAL-TEST",
    destination_system: "TEST-GATEWAY",
    lineage_reference: "N001-ROOT",
    payload_reference: "hello test"
  });
  assert.equal(envelope.protocol, ARAYA_BLE.protocol);
  assert.equal(envelope.execution_authorized, false);
  assert.equal(await verifyEnvelope(envelope), true);
});

test("rejects an altered envelope", async () => {
  const envelope = await createEnvelope({
    message_id: "TEST-002",
    source_cell_id: "TC-HOME",
    destination_system: "TEST-GATEWAY",
    payload_reference: "original"
  });
  envelope.payload_reference = "tampered";
  await assert.rejects(() => verifyEnvelope(envelope), /INTEGRITY_CHECK_FAILED/);
});

test("rejects executable authorization and fields", () => {
  assert.throws(() => validateEnvelope({
    protocol: ARAYA_BLE.protocol, message_id: "x", source_cell_id: "x",
    destination_system: "x", execution_authorized: true
  }), /EXECUTION_MUST_REMAIN_DISABLED/);
  assert.throws(() => validateEnvelope({
    protocol: ARAYA_BLE.protocol, message_id: "x", source_cell_id: "x",
    destination_system: "x", execution_authorized: false, command: "run"
  }), /EXECUTABLE_FIELDS_FORBIDDEN/);
});

test("reassembles BLE frames even when received out of order", () => {
  const source = new TextEncoder().encode("ARAYA BLE frame assembly test payload");
  const frames = frameBytes(source, 23, 7);
  const assembler = new FrameAssembler();
  let result = null;
  for (const frame of [...frames].reverse()) result = assembler.push(frame) || result;
  assert.deepEqual(result, source);
});

test("rejects invalid BLE frame metadata", () => {
  const assembler = new FrameAssembler();
  assert.throws(() => assembler.push(new Uint8Array([2, 1, 1, 0, 9])), /INVALID_BLE_FRAME/);
});
