import unittest
from simulator.araya_echo_receiver import (
    EchoStore, validate_event, verify_index, PROTOCOL
)

def event(sequence=1, event_id="ECHO-1"):
    return {
        "protocol": PROTOCOL, "sequence": sequence, "event_id": event_id,
        "source": "TC-HOME-SIM", "destination": "ROOM-ALL",
        "event_time": "2026-12-06T00:00:00Z", "payload": "test data only",
        "execution_authorized": False
    }

class EchoReceiverTests(unittest.TestCase):
    def test_accepts_data_only_event(self):
        self.assertEqual(validate_event(event())["event_id"], "ECHO-1")

    def test_rejects_execution(self):
        item = event()
        item["execution_authorized"] = True
        with self.assertRaisesRegex(ValueError, "EXECUTION_MUST_REMAIN_DISABLED"):
            validate_event(item)

    def test_rejects_executable_field(self):
        item = event()
        item["command"] = "run"
        with self.assertRaisesRegex(ValueError, "EXECUTABLE_FIELDS_FORBIDDEN"):
            validate_event(item)

    def test_store_is_append_only_and_rejects_duplicate(self):
        store = EchoStore()
        store.append(event())
        with self.assertRaisesRegex(ValueError, "DUPLICATE_EVENT_ID"):
            store.append(event(2, "ECHO-1"))

    def test_store_requires_increasing_sequence(self):
        store = EchoStore()
        store.append(event())
        with self.assertRaisesRegex(ValueError, "SEQUENCE_MUST_INCREASE"):
            store.append(event(1, "ECHO-2"))


    def test_committed_github_room_index_is_valid(self):
        from pathlib import Path
        index_path = Path(__file__).resolve().parents[1] / "echo" / "room-index.json"
        index = __import__("json").loads(index_path.read_text(encoding="utf-8"))
        self.assertEqual(verify_index(index)["event_id"], "ECHO-DEMO-0001")

    def test_verifies_room_index_checksum(self):
        import hashlib, json
        item = event()
        body = json.dumps(item, separators=(",", ":"), ensure_ascii=False)
        index = {"room_protocol": PROTOCOL, "canonical_body": body,
                 "sha256": hashlib.sha256(body.encode()).hexdigest()}
        self.assertEqual(verify_index(index)["event_id"], "ECHO-1")
        index["canonical_body"] += " "
        with self.assertRaisesRegex(ValueError, "SHA256_MISMATCH"):
            verify_index(index)

if __name__ == "__main__":
    unittest.main()
