import unittest
from scripts.validate_universal_plugin_room_bus import validate

class UniversalPluginRoomBusTests(unittest.TestCase):
    def test_provider_room_registry_and_governance(self):
        self.assertTrue(validate())

if __name__ == "__main__":
    unittest.main()
