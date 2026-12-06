/*
 * ARAYA Echo Room A — ESP32 receiver example
 * Board: ESP32 DevKit (Arduino core 2.x/3.x)
 * Libraries: ArduinoJson 7.x (plus ESP32 Arduino core)
 *
 * DATA-ONLY: verifies SHA-256, prints accepted payload to Serial.
 * No GPIO actuator, remote command execution, Bluetooth, or GitHub write token.
 */
#include <WiFi.h>
#include <WiFiClientSecure.h>
#include <HTTPClient.h>
#include <ArduinoJson.h>
#include <SHA256.h>
#if __has_include("secrets.h")
  #include "secrets.h"
#else
  #include "secrets.example.h" // Demo placeholders; create local secrets.h for hardware.
#endif

static const char* ROOM_INDEX_URL =
  "https://raw.githubusercontent.com/EkaDo-Ekasit/ekadonis-api/n001-bridge-live/echo/room-index.json";
static const char* ROOT_CA_PEM = "PASTE_CURRENT_ROOT_CA_PEM_FOR_RAW_GITHUB_HERE";
static const uint32_t POLL_INTERVAL_MS = 30000;
static const size_t MAX_INDEX_BYTES = 8192;

WiFiClientSecure tlsClient;
uint32_t lastSequence = 0;
uint32_t lastPoll = 0;

String sha256Hex(const String& input) {
  uint8_t digest[32];
  SHA256 sha256;
  sha256.reset();
  sha256.update(reinterpret_cast<const uint8_t*>(input.c_str()), input.length());
  sha256.finalize(digest, sizeof(digest));
  char output[65];
  for (size_t i = 0; i < 32; ++i) {
    snprintf(output + (i * 2), 3, "%02x", digest[i]);
  }
  output[64] = '\0';
  return String(output);
}

bool safeEvent(JsonDocument& event) {
  if (String(event["protocol"] | "") != "ARAYA-ECHO-ROOM-A") return false;
  if (!event["sequence"].is<uint32_t>()) return false;
  if (!event["event_id"].is<const char*>()) return false;
  if (!event["payload"].is<const char*>()) return false;
  if (event["execution_authorized"].is<bool>() != true) return false;
  if (event["execution_authorized"].as<bool>() != false) return false;
  if (event.containsKey("code") || event.containsKey("script") ||
      event.containsKey("shell") || event.containsKey("command") ||
      event.containsKey("executable")) return false;
  return true;
}

void receiveRoomEcho() {
  if (WiFi.status() != WL_CONNECTED) {
    Serial.println("[ECHO] no internet route; waiting");
    return;
  }

  HTTPClient https;
  https.setTimeout(10000);
  if (!https.begin(tlsClient, ROOM_INDEX_URL)) {
    Serial.println("[ECHO] HTTPS begin failed");
    return;
  }

  const int status = https.GET();
  if (status != HTTP_CODE_OK) {
    Serial.printf("[ECHO] HTTP status: %d\n", status);
    https.end();
    return;
  }

  const String raw = https.getString();
  https.end();
  if (raw.length() == 0 || raw.length() > MAX_INDEX_BYTES) {
    Serial.println("[ECHO] empty or oversized room index");
    return;
  }

  JsonDocument indexDoc;
  if (deserializeJson(indexDoc, raw)) {
    Serial.println("[ECHO] invalid room-index JSON");
    return;
  }
  if (String(indexDoc["room_protocol"] | "") != "ARAYA-ECHO-ROOM-A") {
    Serial.println("[ECHO] unsupported room protocol");
    return;
  }

  const String canonicalBody = indexDoc["canonical_body"] | "";
  const String expectedHash = indexDoc["sha256"] | "";
  if (canonicalBody.length() == 0 || sha256Hex(canonicalBody) != expectedHash) {
    Serial.println("[ECHO] SHA-256 check failed; HOLD");
    return;
  }

  JsonDocument eventDoc;
  if (deserializeJson(eventDoc, canonicalBody) || !safeEvent(eventDoc)) {
    Serial.println("[ECHO] invalid or executable event; HOLD");
    return;
  }

  const uint32_t sequence = eventDoc["sequence"].as<uint32_t>();
  if (sequence <= lastSequence) {
    Serial.println("[ECHO] no new sequence");
    return;
  }

  lastSequence = sequence;
  Serial.println("\n===== ARAYA ECHO RECEIVED =====");
  Serial.printf("sequence: %lu\n", (unsigned long)sequence);
  Serial.printf("event_id: %s\n", eventDoc["event_id"].as<const char*>());
  Serial.printf("source: %s\n", eventDoc["source"] | "UNKNOWN");
  Serial.printf("destination: %s\n", eventDoc["destination"] | "UNKNOWN");
  Serial.printf("payload: %s\n", eventDoc["payload"].as<const char*>());
  Serial.println("execution_authorized: false");
  Serial.println("receipt: DATA_ONLY / NOT EXECUTED");
  Serial.println("===============================\n");
}

void setup() {
  Serial.begin(115200);
  delay(500);
  Serial.println("\nARAYA ESP32 Echo Receiver — SIM/DEMO firmware");
  Serial.println("Configure a valid root CA in ROOT_CA_PEM before use.");
  if (String(WIFI_SSID).length() == 0) {
    Serial.println("Wi-Fi SSID missing in local secrets.h; HOLD");
    return;
  }
  tlsClient.setCACert(ROOT_CA_PEM); // Certificate verification remains enabled.
  WiFi.mode(WIFI_STA);
  WiFi.begin(WIFI_SSID, WIFI_PASSWORD);
  Serial.print("Connecting to configured network");
  const uint32_t start = millis();
  while (WiFi.status() != WL_CONNECTED && millis() - start < 20000) {
    delay(400);
    Serial.print(".");
  }
  Serial.println();
  if (WiFi.status() == WL_CONNECTED) {
    Serial.print("Network connected; IP: ");
    Serial.println(WiFi.localIP());
  } else {
    Serial.println("No network. GitHub Echo Room is unreachable until a route exists.");
  }
}

void loop() {
  if (millis() - lastPoll >= POLL_INTERVAL_MS) {
    lastPoll = millis();
    receiveRoomEcho();
  }
  delay(20);
}
