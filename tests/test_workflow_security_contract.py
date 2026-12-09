import importlib.util
from pathlib import Path
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "validate_workflow_security.py"
SPEC = importlib.util.spec_from_file_location("validate_workflow_security", SCRIPT)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)

class WorkflowSecurityContractTests(unittest.TestCase):
    def test_all_workflows_meet_security_contract(self):
        self.assertEqual(MODULE.audit(), 0)

if __name__ == "__main__":
    unittest.main()
