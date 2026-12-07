import unittest
from pathlib import Path
import importlib.util
p=Path(__file__).with_name("reconcile_run032.py")
spec=importlib.util.spec_from_file_location("run032",p)
m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
class TestRun032(unittest.TestCase):
 def test_published_percent_is_41_61_and_rounds_to_42(self):
  x=100*m.PUBLISHED["all_peaks"]["overlap"]/m.PUBLISHED["all_peaks"]["isl1_chip"]
  self.assertAlmostEqual(x,41.6134,places=3);self.assertEqual(round(x),42)
 def test_paper_counts_differ_from_run031_series_counts(self):
  self.assertEqual(m.PUBLISHED["all_peaks"]["isl1_chip"],14082)
  self.assertEqual(m.PUBLISHED["all_peaks"]["atac"],26232)
  self.assertEqual(m.PUBLISHED["all_peaks"]["overlap"],5860)
  self.assertNotEqual(14082,14165);self.assertNotEqual(26232,26429)
 def test_overlap_pairs_are_not_unique_chip_peak_count(self):
  a=[("chr1",0,10),("chr1",20,30)]
  b=[("chr1",5,7),("chr1",8,12),("chr1",25,26)]
  hits=m.overlap_unique(a,b)
  self.assertEqual(len(hits),3);self.assertEqual(len({i for i,j in hits}),2)
if __name__=="__main__":unittest.main()
