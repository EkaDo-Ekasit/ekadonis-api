import unittest
from scripts.catering_event import validate_event


class CateringEventTests(unittest.TestCase):
    def setUp(self):
        self.event = {
            "event_id": "SYN-EVENT-001",
            "event_type": "WEDDING_RECEPTION",
            "service_model": "BUFFET",
            "estimated_guest_count": 120,
            "guaranteed_guest_count": 100,
            "stage": "INQUIRY",
            "synthetic": True,
            "evidence_label": "SYNTHETIC_ONLY_NOT_REAL_EVENT_DATA",
            "safety_hold_conditions": [],
            "food_safety_released": False,
        }

    def test_synthetic_inquiry_is_record_only(self):
        result = validate_event(self.event)
        self.assertEqual(result["state"], "RECORD_VALIDATION_ONLY")
        self.assertFalse(result["live_booking"])

    def test_synthetic_fixture_requires_label(self):
        self.event["evidence_label"] = "REAL"
        self.assertIn("SYNTHETIC_DATA_MUST_BE_LABELLED",
                      validate_event(self.event)["errors"])

    def test_unknown_event_type_is_held(self):
        self.event["event_type"] = "UNKNOWN"
        self.assertIn("UNKNOWN_EVENT_TYPE", validate_event(self.event)["errors"])

    def test_unknown_service_model_is_held(self):
        self.event["service_model"] = "MAGIC"
        self.assertIn("UNKNOWN_SERVICE_MODEL", validate_event(self.event)["errors"])

    def test_allergen_hold_blocks_food_safety_release(self):
        self.event["safety_hold_conditions"] = ["unverified_allergen_or_cross_contact"]
        self.event["food_safety_released"] = True
        self.assertIn("FOOD_SAFETY_RELEASE_BLOCKED", validate_event(self.event)["errors"])

    def test_approved_event_requires_core_evidence(self):
        self.event["stage"] = "APPROVED"
        self.assertTrue(any(x.startswith("EVENT_EVIDENCE_MISSING:")
                            for x in validate_event(self.event)["errors"]))

    def test_closed_event_requires_client_acceptance(self):
        self.event.update({
            "stage": "CLOSED",
            "event_date": "2026-12-20",
            "venue_address": "Synthetic venue",
            "menu_revision": "SYN-MENU-01",
            "guaranteed_guest_count": 100,
            "client_approval_reference": "SYN-APPROVAL",
        })
        self.assertIn("CLIENT_ACCEPTANCE_REQUIRED",
                      validate_event(self.event)["errors"])


if __name__ == "__main__":
    unittest.main()
