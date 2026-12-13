import unittest
from scripts.hypothalamus_network import simulate

class NetworkTests(unittest.TestCase):
    def test_light_to_scn(self):
        self.assertGreater(simulate(4,{"LIGHT_INPUT":1})["history"][-1]["SCN"],0)
    def test_bounds(self):
        for frame in simulate(8,{"STRESS_INPUT":1,"LEPTIN_INPUT":-1})["history"]:
            self.assertTrue(all(-1<=v<=1 for v in frame.values()))
    def test_unknown_node(self):
        with self.assertRaises(ValueError): simulate(1,{"UNKNOWN":1})
    def test_out_of_range(self):
        with self.assertRaises(ValueError): simulate(1,{"LIGHT_INPUT":1.1})

if __name__=="__main__": unittest.main()
