# ECHO_TIMESTAMP_EVENT=ECHO-EMBEDDED-TIMESTAMP-2026-12-08; ECHO_TIMESTAMP=2026-12-08T02:54:27.711829+07:00; TIMEZONE=Asia/Bangkok
import unittest
from tools.tgpsc_cell_time_echo import encode_capsule, decode_capsule


class TGPSCCellTimeEchoTests(unittest.TestCase):
    def test_round_trip_unicode(self):
        source = "NEBULA N-001\\nเซลล์เวลา ECHO 🌌\\nADD MORE, NEVER ERASE"
        self.assertEqual(decode_capsule(encode_capsule(source)), source)

    def test_safe_chunks_out_of_order(self):
        source = "ก" * 12000
        chunks = encode_capsule(source, chunk_size=32)
        self.assertGreater(len(chunks), 1)
        self.assertEqual(decode_capsule(reversed(chunks)), source)

    def test_missing_chunk_holds(self):
        chunks = encode_capsule("portable echo " * 100, chunk_size=40)
        self.assertGreater(len(chunks), 1)
        with self.assertRaisesRegex(ValueError, "MISSING_CHUNK_HOLD"):
            decode_capsule(chunks[:-1])

    def test_duplicate_chunk_holds(self):
        chunks = encode_capsule("duplicate guard " * 100, chunk_size=40)
        self.assertGreater(len(chunks), 1)
        with self.assertRaisesRegex(ValueError, "DUPLICATE_CHUNK_HOLD"):
            decode_capsule(chunks + [chunks[0]])

    def test_corrupt_payload_holds(self):
        chunks = encode_capsule("checksum guard " * 100, chunk_size=40)
        fields = chunks[0].split("|")
        fields[4] = ("A" if fields[4][0] != "A" else "B") + fields[4][1:]
        chunks[0] = "|".join(fields)
        with self.assertRaises(ValueError):
            decode_capsule(chunks)


if __name__ == "__main__":
    unittest.main()
