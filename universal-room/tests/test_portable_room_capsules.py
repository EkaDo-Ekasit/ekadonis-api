import importlib.util
from pathlib import Path
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / "universal-room" / "validate_portable_room_capsules.py"
SPEC = importlib.util.spec_from_file_location("validate_portable_room_capsules", SCRIPT)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)

class PortableRoomCapsuleTests(unittest.TestCase):
    def test_all_known_room_capsules(self):
        self.assertEqual(MODULE.validate(), 0)

if __name__ == "__main__":
    unittest.main()
