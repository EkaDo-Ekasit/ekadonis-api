import unittest
from validate_manifest import validate

class ManifestTests(unittest.TestCase):
    def test_manifest_contract(self):
        from pathlib import Path
        import json
        data = json.loads((Path(__file__).parent / "distributed-map.json").read_text(encoding="utf-8"))
        self.assertTrue(validate(data))

if __name__ == "__main__":
    unittest.main()
