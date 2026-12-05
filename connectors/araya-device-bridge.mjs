/**
 * ARAYA Device Bridge — browser-side transport adapter.
 * Protocol: ARAYA-TC-RIPPLE-A
 * Scope: user-initiated BLE GATT or HTTPS gateway transport only.
 *
 * No background scanning, auto-pairing, code execution, or credential persistence.
 */
export const ARAYA_BLE = Object.freeze({
  service: "7a1e0001-7b6d-4f3a-9c2d-6e4b8f0a1000",
  tx:      "7a1e0002-7b6d-4f3a-9c2d-6e4b8f0a1000",
  rx:      "7a1e0003-7b6d-4f3a-9c2d-6e4b8f0a1000",
  protocol: "ARAYA-TC-RIPPLE-A",
  maxEnvelopeBytes: 4096,
  chunkPayloadBytes: 16,
  frameHeaderBytes: 4
});

const encoder = new TextEncoder();
const decoder = new TextDecoder();
const bytesToHex = bytes => [...new Uint8Array(bytes)]
  .map(v => v.toString(16).padStart(2, "0")).join("");

export async function sha256Hex(value) {
  const bytes = typeof value === "string" ? encoder.encode(value) : value;
  if (!globalThis.crypto?.subtle) throw new Error("WEB_CRYPTO_UNAVAILABLE");
  return bytesToHex(await crypto.subtle.digest("SHA-256", bytes));
}

export function validateEnvelope(envelope) {
  if (!envelope || typeof envelope !== "object" || Array.isArray(envelope)) {
    throw new Error("INVALID_ENVELOPE");
  }
  if (envelope.protocol !== ARAYA_BLE.protocol) throw new Error("UNSUPPORTED_PROTOCOL");
  if (typeof envelope.message_id !== "string" || !envelope.message_id) {
    throw new Error("MISSING_MESSAGE_ID");
  }
  if (typeof envelope.source_cell_id !== "string" || !envelope.source_cell_id) {
    throw new Error("MISSING_SOURCE_CELL");
  }
  if (typeof envelope.destination_system !== "string" || !envelope.destination_system) {
    throw new Error("MISSING_DESTINATION");
  }
  if (envelope.execution_authorized !== false) {
    throw new Error("EXECUTION_MUST_REMAIN_DISABLED");
  }
  if (Object.keys(envelope).some(k => /^(code|script|shell|command|executable)$/i.test(k))) {
    throw new Error("EXECUTABLE_FIELDS_FORBIDDEN");
  }
  return true;
}

export async function createEnvelope(body) {
  const safeBody = {
    protocol: ARAYA_BLE.protocol,
    message_id: String(body.message_id || ""),
    source_cell_id: String(body.source_cell_id || ""),
    source_fingerprint: String(body.source_fingerprint || ""),
    destination_system: String(body.destination_system || ""),
    event_time: String(body.event_time || new Date().toISOString()),
    lineage_reference: String(body.lineage_reference || ""),
    payload_reference: String(body.payload_reference || ""),
    permission_request: "RECEIVE_DATA_ONLY",
    execution_authorized: false
  };
  validateEnvelope(safeBody);
  return { ...safeBody, integrity_sha256: await sha256Hex(JSON.stringify(safeBody)) };
}

export async function verifyEnvelope(envelope) {
  validateEnvelope(envelope);
  const { integrity_sha256, ...body } = envelope;
  if (typeof integrity_sha256 !== "string" ||
      await sha256Hex(JSON.stringify(body)) !== integrity_sha256) {
    throw new Error("INTEGRITY_CHECK_FAILED");
  }
  return true;
}

/** Split UTF-8 data into BLE-safe frames. Header: version, message id, total, index. */
export function frameBytes(input, messageId = 1, chunkSize = ARAYA_BLE.chunkPayloadBytes) {
  const bytes = input instanceof Uint8Array ? input : encoder.encode(String(input));
  if (!Number.isInteger(messageId) || messageId < 0 || messageId > 255) {
    throw new Error("INVALID_FRAME_MESSAGE_ID");
  }
  if (!Number.isInteger(chunkSize) || chunkSize < 1 || chunkSize > 180) {
    throw new Error("INVALID_CHUNK_SIZE");
  }
  const total = Math.ceil(bytes.length / chunkSize) || 1;
  if (total > 255) throw new Error("BLE_FRAME_TOO_LARGE");
  const frames = [];
  for (let index = 0; index < total; index++) {
    const part = bytes.slice(index * chunkSize, (index + 1) * chunkSize);
    const frame = new Uint8Array(4 + part.length);
    frame.set([1, messageId, total, index], 0);
    frame.set(part, 4);
    frames.push(frame);
  }
  return frames;
}

export class FrameAssembler {
  constructor({ maxBytes = ARAYA_BLE.maxEnvelopeBytes, timeoutMs = 15000 } = {}) {
    this.maxBytes = maxBytes;
    this.timeoutMs = timeoutMs;
    this.pending = new Map();
  }
  push(value) {
    const frame = value instanceof Uint8Array ? value : new Uint8Array(value);
    if (frame.length < 4 || frame[0] !== 1) throw new Error("INVALID_BLE_FRAME");
    const [, id, total, index] = frame;
    if (!total || index >= total) throw new Error("INVALID_BLE_FRAME_INDEX");
    let record = this.pending.get(id);
    if (!record) {
      record = { total, parts: new Map(), bytes: 0, created: Date.now() };
      this.pending.set(id, record);
    }
    if (record.total !== total) {
      this.pending.delete(id);
      throw new Error("BLE_FRAME_SEQUENCE_MISMATCH");
    }
    if (!record.parts.has(index)) {
      const part = frame.slice(4);
      record.parts.set(index, part);
      record.bytes += part.length;
    }
    for (const [key, item] of this.pending) {
      if (Date.now() - item.created > this.timeoutMs) this.pending.delete(key);
    }
    if (record.bytes > this.maxBytes) {
      this.pending.delete(id);
      throw new Error("BLE_MESSAGE_TOO_LARGE");
    }
    if (record.parts.size !== total) return null;
    const joined = new Uint8Array(record.bytes);
    let offset = 0;
    for (let i = 0; i < total; i++) {
      const part = record.parts.get(i);
      if (!part) return null;
      joined.set(part, offset);
      offset += part.length;
    }
    this.pending.delete(id);
    return joined;
  }
}

export class ArayaDeviceBridge extends EventTarget {
  constructor() {
    super();
    this.device = null;
    this.server = null;
    this.tx = null;
    this.rx = null;
    this.assembler = new FrameAssembler();
    this._onDisconnected = () => this._state("DISCONNECTED");
  }

  get bluetoothAvailable() {
    return typeof navigator !== "undefined" && !!navigator.bluetooth;
  }

  async connectBluetooth() {
    if (!this.bluetoothAvailable) throw new Error("WEB_BLUETOOTH_UNAVAILABLE_USE_SUPPORTED_ANDROID_CHROME");
    this._state("REQUESTING_USER_DEVICE_PERMISSION");
    // Must be called directly from a user gesture. Browser chooser owns device selection.
    this.device = await navigator.bluetooth.requestDevice({
      filters: [{ services: [ARAYA_BLE.service] }],
      optionalServices: [ARAYA_BLE.service]
    });
    this.device.addEventListener("gattserverdisconnected", this._onDisconnected);
    this.server = await this.device.gatt.connect();
    const service = await this.server.getPrimaryService(ARAYA_BLE.service);
    this.tx = await service.getCharacteristic(ARAYA_BLE.tx);
    this.rx = await service.getCharacteristic(ARAYA_BLE.rx);
    await this.rx.startNotifications();
    this.rx.addEventListener("characteristicvaluechanged", event => {
      try {
        const view = event.target.value;\n        const assembled = this.assembler.push(new Uint8Array(view.buffer, view.byteOffset, view.byteLength));
        if (assembled) {
          const message = JSON.parse(decoder.decode(assembled));
          this.dispatchEvent(new CustomEvent("message", { detail: message }));
        }
      } catch (error) {
        this.dispatchEvent(new CustomEvent("bridgeerror", { detail: error }));
      }
    });
    this._state("BLE_CONNECTED");
    return { deviceName: this.device.name || "BLE device" };
  }

  async sendBluetooth(envelope) {
    if (!this.tx) throw new Error("BLE_NOT_CONNECTED");
    await verifyEnvelope(envelope);
    const payload = encoder.encode(JSON.stringify(envelope));
    if (payload.length > ARAYA_BLE.maxEnvelopeBytes) throw new Error("ENVELOPE_TOO_LARGE");
    const id = Math.floor(Math.random() * 255);
    const frames = frameBytes(payload, id);
    this._state("BLE_SENDING");
    for (const frame of frames) {
      if (this.tx.writeValueWithResponse) await this.tx.writeValueWithResponse(frame);
      else if (this.tx.writeValue) await this.tx.writeValue(frame);
      else await this.tx.writeValueWithoutResponse(frame);
    }
    this._state("BLE_SENT_WAITING_FOR_DEVICE_ACK");
    return { frames: frames.length, bytes: payload.length, messageId: id };
  }

  async disconnectBluetooth() {
    if (this.device?.gatt?.connected) this.device.gatt.disconnect();
    this.device = this.server = this.tx = this.rx = null;
    this._state("DISCONNECTED");
  }

  async sendWifiGateway(endpoint, envelope, bearerToken = "") {
    await verifyEnvelope(envelope);
    let url;
    try { url = new URL(endpoint); } catch { throw new Error("INVALID_GATEWAY_URL"); }
    if (url.protocol !== "https:" || url.username || url.password) {
      throw new Error("GATEWAY_MUST_USE_HTTPS_WITHOUT_URL_CREDENTIALS");
    }
    if (url.hash) throw new Error("GATEWAY_URL_MUST_NOT_INCLUDE_FRAGMENT");
    const headers = { "Content-Type": "application/json", "Accept": "application/json" };
    if (bearerToken.trim()) headers.Authorization = "Bearer " + bearerToken.trim();
    this._state("WIFI_GATEWAY_SENDING");
    const response = await fetch(url.href, {
      method: "POST",
      mode: "cors",
      credentials: "omit",
      cache: "no-store",
      redirect: "error",
      headers,
      body: JSON.stringify({ protocol: ARAYA_BLE.protocol, envelope })
    });
    if (!response.ok) throw new Error("GATEWAY_HTTP_" + response.status);
    const ack = await response.json();
    if (ack?.protocol !== ARAYA_BLE.protocol ||
        ack?.message_id !== envelope.message_id ||
        ack?.status !== "ACCEPTED") {
      throw new Error("INVALID_GATEWAY_ACK");
    }
    this._state("WIFI_GATEWAY_ACKNOWLEDGED");
    return ack;
  }

  _state(state) {
    this.dispatchEvent(new CustomEvent("statechange", { detail: state }));
  }
}
