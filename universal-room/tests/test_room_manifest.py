import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from room_manifest import validate  # noqa: E402


def base_manifest():
    return {
        "schema_version": "1.0",
        "room_id": "sample-room",
        "project": "NEBULA N-001",
        "repository": "OWNER/REPOSITORY",
        "branch": "feature-room-contract",
        "state": "HOLD",
        "purpose": "Test fixture only.",
        "authorization": {
            "read": False,
            "write": False,
            "scope": "NONE",
            "evidence_ref": []
        },
        "sources": [
            {"source_id": "unknown", "kind": "UNKNOWN", "verification": "HOLD"}
        ],
        "connectors": [],
        "governance": {
            "mode": "SIMULATION_ONLY",
            "version": "NO_VERSION",
            "change_policy": "ADD_MORE_NEVER_ERASE",
            "unknown_source": "HOLD",
            "pdpa_zero_store": True
        }
    }


class RoomManifestTests(unittest.TestCase):
    def test_hold_template_is_valid(self):
        self.assertEqual(validate(base_manifest()), [])

    def test_unknown_source_cannot_be_verified(self):
        manifest = base_manifest()
        manifest["sources"][0]["verification"] = "SOURCE_VERIFIED"
        self.assertTrue(any("UNKNOWN source must be HOLD" in e for e in validate(manifest)))

    def test_write_requires_room_scoped_evidence(self):
        manifest = base_manifest()
        manifest["state"] = "WRITE_APPROVED"
        manifest["authorization"] = {
            "read": True, "write": True, "scope": "ROOM_WRITE", "evidence_ref": []
        }
        self.assertTrue(any("WRITE_APPROVED requires" in e or "write requires" in e for e in validate(manifest)))

    def test_registered_room_cannot_have_write_permission(self):
        manifest = base_manifest()
        manifest["state"] = "REGISTERED"
        manifest["authorization"] = {
            "read": True, "write": True, "scope": "ROOM_WRITE", "evidence_ref": ["approval-123"]
        }
        self.assertTrue(any("cannot carry write permission" in e for e in validate(manifest)))

    def test_unknown_connector_is_rejected(self):
        manifest = base_manifest()
        manifest["connectors"] = ["UNLISTED_CONNECTOR"]
        self.assertTrue(any("supported connector" in e for e in validate(manifest)))

    def test_governance_cannot_be_weakened(self):
        manifest = base_manifest()
        manifest["governance"]["unknown_source"] = "ALLOW"
        self.assertTrue(any("governance.unknown_source" in e for e in validate(manifest)))


if __name__ == "__main__":
    unittest.main()
