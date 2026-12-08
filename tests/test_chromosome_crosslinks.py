import json
import tempfile
import unittest
from pathlib import Path
from tools.audit_chromosome_crosslinks import validate

class ChromosomeCrosslinkAuditTests(unittest.TestCase):
    def setUp(self):
        self.data = {
            "registry_id": "TEST",
            "project": "NEBULA N-001",
            "branch": "n001-bridge-live",
            "species": "DATASET_SPECIFIC_REQUIRED",
            "assembly": {},
            "chromosome_room_inventory": {
                "status": "NOT_INVENTORIED_HOLD",
                "room_ids": [],
                "file_paths": []
            },
            "crosslink_types": [],
            "required_link_fields": [],
            "crosslink_records": [],
            "integrity": {"execution_authorized": False},
            "status": "SCHEMA_CREATED"
        }

    def test_empty_inventory_is_valid_but_held(self):
        result = validate(self.data)
        self.assertEqual(result["status"], "SCHEMA_PASS_MAPPING_HOLD")
        self.assertEqual(result["crosslink_record_count"], 0)

    def test_empty_mapping_cannot_claim_inventory_complete(self):
        self.data["chromosome_room_inventory"]["status"] = "COMPLETE"
        with self.assertRaisesRegex(ValueError, "EMPTY_MAPPING_MUST_REMAIN_HOLD"):
            validate(self.data)

    def test_missing_top_level_field_fails(self):
        del self.data["assembly"]
        with self.assertRaisesRegex(ValueError, "REGISTRY_MISSING_FIELDS"):
            validate(self.data)

if __name__ == "__main__":
    unittest.main()
